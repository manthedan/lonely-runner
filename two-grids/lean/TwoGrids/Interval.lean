module

public import TwoGrids.Phase

/-! Escape an open forbidden interval at its right endpoint. -/
@[expose] public section

namespace TwoGrids

variable {a b m n D : ℕ}

/-- At a bad point choose the smallest offending index. Its right boundary is safe
even when two forbidden intervals touch or a center has several presentations. -/
theorem escape (hd : 2*n ≤ D) {y : ℝ} (hy : 1 < y) (bad : ¬Safe n D y) :
    ∃ (j : ℕ) (h : ℤ), 1 ≤ j ∧ 1 ≤ h ∧
      h * (D : ℝ) - 1 < j * y ∧ j * y < h * (D : ℝ) + 1 ∧
      Safe n D ((h * (D : ℝ) + 1) / j) := by
  classical
  unfold Safe at bad
  push Not at bad
  let j := Nat.find bad
  obtain ⟨hj, jn, h, eh⟩ := Nat.find_spec bad
  change 1 ≤ j at hj
  change j ≤ n at jn
  change |(j : ℝ) * y - h * (D : ℝ)| < 1 at eh
  have hj' : (1 : ℝ) ≤ j := by exact_mod_cast hj
  have jp : (0 : ℝ) < j := by linarith
  obtain ⟨lo, hi⟩ := abs_lt.mp eh
  have hp : 1 ≤ h := by
    by_contra! hn
    have hh : (h : ℝ) ≤ 0 := by exact_mod_cast (show h ≤ 0 by omega)
    nlinarith [mul_nonpos_of_nonpos_of_nonneg hh (Nat.cast_nonneg (α := ℝ) D)]
  refine ⟨j, h, hj, hp, by linarith, by linarith, ?_⟩
  intro k hk kn l
  have hk' : (0 : ℝ) < k := by positivity
  have hsum : (k : ℝ) + j ≤ D := by exact_mod_cast (show k + j ≤ D by omega)
  rw [← mul_div_assoc, div_sub' jp.ne', abs_div, abs_of_pos jp,
    le_div_iff₀ jp, one_mul]
  let z := (k : ℤ) * h - l * j
  have eq : (k : ℝ) * (h * (D : ℝ) + 1) - j * (l * (D : ℝ)) =
      z * (D : ℝ) + k := by unfold z; push_cast; ring
  rw [eq]
  by_cases hz : z = 0
  · have e : (k : ℝ) * h = l * (j : ℝ) := by exact_mod_cast sub_eq_zero.mp hz
    have jk : j ≤ k := by
      by_contra! lt
      have kl : (k : ℝ) < j := by exact_mod_cast lt
      apply Nat.find_min bad lt
      refine ⟨hk, kn, l, ?_⟩
      have he : (j : ℝ) * (k * y - l * (D : ℝ)) = k * (j * y - h * (D : ℝ)) := by
        linear_combination (D : ℝ) * e
      apply lt_of_mul_lt_mul_left _ jp.le
      rw [← abs_of_pos jp, ← abs_mul, abs_of_pos jp, he, abs_mul, abs_of_pos hk']
      nlinarith
    rw [hz, Int.cast_zero, zero_mul, zero_add, abs_of_pos hk']
    exact_mod_cast jk
  · have hab : (1 : ℝ) ≤ |(z : ℝ)| := by exact_mod_cast Int.one_le_abs hz
    have e := abs_add_le ((z : ℝ) * D + k) (-(k : ℝ))
    rw [add_neg_cancel_right, abs_mul, abs_of_nonneg (Nat.cast_nonneg (α := ℝ) D),
      abs_neg, abs_of_pos hk'] at e
    nlinarith [mul_le_mul_of_nonneg_right hab (Nat.cast_nonneg (α := ℝ) D)]

/-- The left endpoint and the putative obstruction at the right endpoint
give incompatible bounds. In the one-extra-speed case use integrality. -/
theorem endpoints {j : ℕ} {h : ℤ} (ha : 0 < a) (hm : 0 < m)
    (hd : m + 2 ≤ D) (room : m + 3 ≤ D ∨ a = 1) (hp : 1 ≤ h)
    (lo : h * (D : ℝ) - 1 < j * ((b : ℝ) / a)) :
    (h * (D : ℝ) + 1) / j ≤ (b : ℝ) * (D - 1 : ℝ) / (a * m) := by
  have ha' : (0 : ℝ) < a := by positivity
  rw [← mul_div_assoc, lt_div_iff₀ ha'] at lo
  have hm' : (0 : ℝ) < m := by positivity
  have hd' : (m : ℝ) + 2 ≤ D := by exact_mod_cast hd
  have hp' : (1 : ℝ) ≤ h := by exact_mod_cast hp
  have he : (D : ℝ) ≤ h * (D : ℝ) := by nlinarith
  have hj : 0 < j := by
    by_contra! h0
    rw [show j = 0 by omega, Nat.cast_zero, zero_mul] at lo
    nlinarith
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  rcases room with room | rfl
  · have hr : (m : ℝ) + 3 ≤ D := by exact_mod_cast room
    have g : 2 * (m : ℝ) ≤ (h * (D : ℝ) - 1) * (D - 1 - m : ℝ) := by
      nlinarith [mul_le_mul_of_nonneg_left (show (2 : ℝ) ≤ D - 1 - m by linarith)
        (show 0 ≤ h * (D : ℝ) - 1 by linarith)]
    linarith only [mul_le_mul_of_nonneg_left g ha'.le,
      mul_le_mul_of_nonneg_right lo.le (show (0 : ℝ) ≤ D - 1 by linarith)]
  · norm_num at lo ⊢
    have t : h * (D : ℤ) - 1 < (j : ℤ) * b := by exact_mod_cast lo
    have t' : h * (D : ℝ) ≤ (j : ℝ) * b := by
      exact_mod_cast (show h * (D : ℤ) ≤ (j : ℤ) * b by omega)
    nlinarith [mul_le_mul_of_nonneg_right t' (show (0 : ℝ) ≤ D - 1 by linarith),
      mul_le_mul_of_nonneg_left (show (m : ℝ) + 1 ≤ D - 1 by linarith)
        (show 0 ≤ h * (D : ℝ) by linarith)]

theorem win_interval (ha : 0 < a) (hab : a < b) (hm : 0 < m)
    (hd : m + 2 ≤ D) (room : m + 3 ≤ D ∨ a = 1) (hn : 2*n ≤ D) :
    Win a b m n D := by
  have ha' : (0 : ℝ) < a := by positivity
  have hb' : (0 : ℝ) < b := by exact_mod_cast ha.trans hab
  have hm' : (0 : ℝ) < m := by positivity
  have hd' : (m : ℝ) + 2 ≤ D := by exact_mod_cast hd
  have hy : (1 : ℝ) < b / (a : ℝ) := by rw [one_lt_div ha']; exact_mod_cast hab
  by_cases h : Safe n D ((b : ℝ) / a)
  · refine ⟨1/a, ?_, by simpa [div_eq_mul_inv] using h⟩
    rw [mul_one_div, div_self ha'.ne']
    exact safe_window le_rfl (by linarith)
  obtain ⟨j,k,hj,hk,lo,hi,s⟩ := escape hn hy h
  let z := (k * (D : ℝ) + 1) / j
  have hz : (b : ℝ) / a < z := (lt_div_iff₀' (by positivity)).mpr hi
  have hu := endpoints ha hm hd room hk lo
  change z ≤ _ at hu
  refine ⟨z / b, safe_window ?_ ?_, by rwa [mul_div_cancel₀ _ hb'.ne']⟩
  · rw [← mul_div_assoc, le_div_iff₀ hb', one_mul]
    exact ((div_lt_iff₀' ha').mp hz).le
  · rw [← mul_div_assoc, ← mul_div_assoc, ← le_sub_iff_add_le, div_le_iff₀ hb']
    linarith [(le_div_iff₀ (by positivity : (0 : ℝ) < a * (m : ℝ))).mp hu]

end TwoGrids
