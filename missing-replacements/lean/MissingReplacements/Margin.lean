module

public import MissingReplacements.Rational
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/-! A quantitative uncovered interval from the integrality of the mesh. -/

@[expose] public section

namespace MissingReplacements
open MeasureTheory

/-- Strict separation between grid points costs at least one mesh step. -/
theorem integral_gap {B x y : ℝ} {a b : ℤ} (hB : 0 < B)
    (hx : B * x = a) (hy : B * y = b) (h : x < y) : x + 1 / B ≤ y := by
  have hab : (a : ℝ) < b := by rw [← hx, ← hy]; exact mul_lt_mul_of_pos_left h hB
  have h' : a + 1 ≤ b := Int.lt_iff_add_one_le.mp (by exact_mod_cast hab)
  apply (mul_le_mul_iff_right₀ hB).mp
  rw [mul_add, mul_one_div_cancel hB.ne', hx, hy]
  exact_mod_cast h'

theorem protected_interval {N H : ℕ} {V : Finset ℕ} {t B : ℝ} {a b c : ℤ}
    (hB : 0 < B) (hb : B = b) (ha : B * t = a) (hc : B * (1 / ((N : ℝ) + 1)) = c)
    (hH : 0 < H) (hv : ∀ v ∈ V, v ≤ H)
    (ht : t ∈ Set.Ioo (0 : ℝ) 1) (h : Clear N V t) :
    Set.Ioo (t - 1 / (B * H)) (t + 1 / (B * H)) ⊆
      {s ∈ Set.Ioo (0 : ℝ) 1 | Clear N V s} := by
  have hstep : 1 / (B * H) ≤ 1 / B :=
    one_div_le_one_div_of_le hB (le_mul_of_one_le_right hB.le (by exact_mod_cast hH : (1 : ℝ) ≤ H))
  have hzero : B * 0 = ((0 : ℤ) : ℝ) := by simp
  have hone : B * 1 = (b : ℝ) := by simpa using hb
  have hl := integral_gap hB hzero ha ht.1
  have hu := integral_gap hB ha hone ht.2
  rintro s ⟨hs, hs'⟩
  refine ⟨⟨by linarith, by linarith⟩, ?_⟩
  intro v hmem
  let z := round (v * s)
  have hei : B * |(v : ℝ) * t - z| = ((|(v : ℤ) * a - b * z| : ℤ) : ℝ) := by
    push_cast
    rw [← abs_of_pos hB, ← abs_mul, mul_sub, mul_left_comm, ha, hb]
  have hg := integral_gap hB hc hei ((h v hmem).trans_le (round_le _ z))
  have hmove : |(v : ℝ) * t - v * s| < 1 / B := by
    have hd : |t - s| < 1 / (B * H) := abs_lt.mpr ⟨by linarith, by linarith⟩
    rw [← mul_sub, abs_mul, Nat.abs_cast]
    calc
      _ ≤ (H : ℝ) * |t - s| :=
        mul_le_mul_of_nonneg_right (by exact_mod_cast hv v hmem) (abs_nonneg _)
      _ < H * (1 / (B * H)) := mul_lt_mul_of_pos_left hd (by positivity)
      _ = 1 / B := by field_simp
  change _ < |(v : ℝ) * s - z|
  linarith only [hg, hmove, abs_sub_le ((v : ℝ) * t) (v * s) z]

theorem mesh_bound {N d D p i H : ℕ} {V : Finset ℕ} (hd : 0 < d) (hD : 0 < D)
    (hH : 0 < H) (hv : ∀ v ∈ V, v ≤ H)
    (ht : (meshTime N d D p i : ℝ) ∈ Set.Ioo (0 : ℝ) 1)
    (h : Clear N V (meshTime N d D p i)) :
    ENNReal.ofReal (2 / ((d : ℝ) * D * (N + 1) * H)) ≤
      volume {s ∈ Set.Ioo (0 : ℝ) 1 | Clear N V s} := by
  let B : ℝ := (d : ℝ) * D * (N + 1)
  have hB : 0 < B := by unfold B; positivity
  have hb : B = (((d : ℤ) * D * (N + 1) : ℤ) : ℝ) := by simp [B]
  have ha : B * meshTime N d D p i = (((p : ℤ) * D * (N + 1) + i : ℤ) : ℝ) := by
    rw [cast_mesh, sample]
    unfold B
    push_cast
    field_simp
  have hc : B * (1 / ((N : ℝ) + 1)) = (((d : ℤ) * D : ℤ) : ℝ) := by
    unfold B
    push_cast
    field_simp
  apply le_trans _ (measure_mono (protected_interval hB hb ha hc hH hv ht h))
  rw [Real.volume_Ioo]
  apply le_of_eq
  congr 1
  unfold B
  ring

end MissingReplacements
