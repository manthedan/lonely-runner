module

public import MediantHybrid.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

@[expose] public section
namespace MediantHybrid

lemma unit_cubic {x : ℝ} (hx : 0 ≤ x) (h : x ≤ 1) : B x = cubic x := by
  rcases h.eq_or_lt with rfl | h
  · norm_num [B, cubic]
  · rw [B, Int.fract_eq_self.mpr ⟨hx, h⟩]

lemma negative_cubic {x : ℝ} (hx : -1 ≤ x) (h : x ≤ 0) :
    B x = cubic x + 3 * x ^ 2 := by
  have he : B x = B (x + 1) := by simp [B]
  rw [he, unit_cubic (by linarith) (by linarith)]
  unfold cubic
  ring

set_option maxHeartbeats 800000 in
lemma polynomial {N a b c : ℝ} (ha : 0 < a) (hab : a ≤ b) (hbc : b ≤ c)
    (hs : a + b + c ≤ N) :
    K₃ N a b c = (4 * a * b - max (a + b - c) 0 ^ 2) / (N ^ 2 * a * b * c) - 8 / N ^ 3 := by
  have hb : 0 < b := by linarith
  have hc : 0 < c := by linarith
  have hn : 0 < N := by linarith
  unfold K₃ numerator
  rw [← add_div, ← sub_div, ← sub_div, ← add_div, ← neg_div, ← add_div, ← add_div,
    ← add_div]
  rw [unit_cubic (x := (a - b + c) / N) (by apply div_nonneg _ hn.le; linarith)
        (by rw [div_le_iff₀ hn]; linarith),
      unit_cubic (x := (-a + b + c) / N) (by apply div_nonneg _ hn.le; linarith)
        (by rw [div_le_iff₀ hn]; linarith),
      unit_cubic (x := (a + b + c) / N) (by positivity) (by rw [div_le_iff₀ hn]; linarith)]
  rcases le_total 0 (a + b - c) with h|h
  · rw [max_eq_left h, unit_cubic (div_nonneg h hn.le) (by rw [div_le_iff₀ hn]; linarith)]
    unfold cubic
    field_simp
    ring
  · rw [max_eq_right h, negative_cubic (by rw [le_div_iff₀ hn]; linarith)
        (div_nonpos_of_nonpos_of_nonneg h hn.le)]
    unfold cubic
    field_simp
    ring

lemma lobe_sign {N a b c : ℝ} (ha : 0 < a) (hab : a ≤ b) (hbc : b ≤ c)
    (hs : a + b + c ≤ N) : Real.sign (K₃ N a b c) = Real.sign (N - 2 * c) := by
  have hb : 0 < b := by linarith
  have hc : 0 < c := by linarith
  have hn : 0 < N := by linarith
  rw [polynomial ha hab hbc hs]
  rcases le_or_gt (a + b - c) 0 with h|h
  · rw [max_eq_right h, show (4 * a * b - (0 : ℝ) ^ 2) / (N ^ 2 * a * b * c) - 8 / N ^ 3 =
        4 * (N - 2 * c) / (N ^ 3 * c) by field_simp; ring]
    rcases lt_trichotomy (N - 2 * c) 0 with e|e|e
    · rw [Real.sign_of_neg (div_neg_of_neg_of_pos (by linarith) (by positivity)), Real.sign_of_neg e]
    · simp [e]
    · rw [Real.sign_of_pos (by positivity), Real.sign_of_pos e]
  · rw [max_eq_left h.le, Real.sign_of_pos (show 0 < N - 2 * c by linarith)]
    apply Real.sign_of_pos
    rw [sub_pos]
    have hq : 0 < 4 * a * b - (a + b - c) ^ 2 := by
      nlinarith [mul_le_mul (show a + b - c ≤ a by linarith) (show a + b - c ≤ b by linarith)
        h.le ha.le]
    have ht := mul_pos (mul_pos h (show 0 < 2 * a - (a + b - c) by linarith))
      (show 0 < 2 * b - (a + b - c) by linarith)
    field_simp
    nlinarith [mul_le_mul_of_nonneg_left hs hq.le]

lemma lobe_bounds {N a b c : ℝ} (ha : 0 < a) (hab : a ≤ b) (hbc : b ≤ c)
    (hs : a + b + c ≤ N) :
    3 / (N ^ 2 * c) ≤ K₃ N a b c + 8 / N ^ 3 ∧ K₃ N a b c + 8 / N ^ 3 ≤ 4 / (N ^ 2 * c) ∧
    (1 - 8 * c / (3 * N)) * (K₃ N a b c + 8 / N ^ 3) ≤ K₃ N a b c := by
  have hb : 0 < b := by linarith
  have hc : 0 < c := by linarith
  have hn : 0 < N := by linarith
  have e : max (a + b - c) 0 ^ 2 ≤ a * b := by
    rw [sq]
    exact mul_le_mul (max_le (by linarith) ha.le) (max_le (by linarith) hb.le)
      (le_max_right ..) ha.le
  rw [polynomial ha hab hbc hs, sub_add_cancel]
  refine ⟨?_,?_,?_⟩
  · field_simp
    linarith
  · field_simp
    linarith [sq_nonneg (max (a + b - c) 0)]
  · rw [sub_mul, one_mul, sub_le_sub_iff_left]
    field_simp
    linarith

lemma triangle_bound {N a b c : ℝ} (ha : 0 < a) (hab : a ≤ b) (hbc : b ≤ c)
    (hs : a + b + c ≤ N) (ht : c < a + b) :
    let x := a + b - c
    0 < x * (2 * a - x) * (2 * b - x) / (N ^ 2 * a * b * c * (a + b + c)) ∧
    x * (2 * a - x) * (2 * b - x) / (N ^ 2 * a * b * c * (a + b + c)) ≤ K₃ N a b c := by
  have hb : 0 < b := by linarith
  have hc : 0 < c := by linarith
  have hn : 0 < N := by linarith
  dsimp only
  have hx : 0 < a + b - c := by linarith
  have hy : 0 < 2 * a - (a + b - c) := by linarith
  have hz : 0 < 2 * b - (a + b - c) := by linarith
  refine ⟨by positivity, ?_⟩
  rw [polynomial ha hab hbc hs, max_eq_left hx.le]
  field_simp
  nlinarith [mul_le_mul_of_nonneg_right hs (show 0 ≤ a * b * c by positivity)]
