import DoubleGap.WeightedExclude
import DoubleGap.RescaleBound

/-! The common scale and the remaining upper bounds for each prime. -/
noncomputable section
namespace LonelyRunner.DoubleGap

open CommonShift in
theorem commonScale {n m : ℝ} {V S : Finset ℕ}
    (hn : 24 ≤ n) (hc : 1 ≤ fracN n V) (hc' : fracN n V ≤ 1.02)
    (hv : posSpeeds V) (hD : holes n V ≤ 0.000001) (hb : Bulk n V S m)
    (hsh : ShiftBound n) : ∃ G : ℕ, Common n V G := by
  have hn1 : 1 ≤ n := by linarith
  have hsur : excess n V ≤ 0.020001 := by rw [excess_formula hn1 hv]; linarith
  apply common_of_cap hc hn1 hc' hv hD hsh
  intro p h hp hh he
  let q := fracN n (mult (p^h) V)
  have htop : q ≤ 1/(p:ℝ) + 0.041 :=
    (exc_dichotomy hn1 hc' hv hD hsh hp hh).resolve_left (not_le_of_gt he)
  have hs : q * (1-1/(p:ℝ)-q) ≤ p * 0.020001 + 0.000001 :=
    (Rescale.prime_power hn hv hp hh).trans (add_le_add
      (mul_le_mul_of_nonneg_left hsur (by positivity)) hD)
  change q ≤ primeCap p
  have htot : q + fracN n (exc (p^h) V) = fracN n V := split_frac n (p^h) V
  by_cases h₂ : p = 2
  · rw [h₂,primeCap,ite_eq_left rfl]
    rw [h₂] at hs htop
    push_cast at hs htop
    by_contra! hq
    have hlarge : 0.3999 ≤ q := by
      by_contra! hl
      nlinarith only [hs,mul_nonneg (sub_nonneg.mpr hq.le) (sub_nonneg.mpr hl.le)]
    exact exclude_middle hn1 hc' hv hb hD hsh hp hh (by linarith) (by linarith)
  by_cases h₃ : p = 3
  · rw [h₃]
    norm_num [primeCap]
    rw [h₃] at hs htop
    push_cast at hs htop
    by_contra! hq
    nlinarith only [hs,htop,hq,mul_nonneg (sub_nonneg.mpr hq.le) (sub_nonneg.mpr htop)]
  by_cases h₅ : p = 5
  · rw [h₅]
    norm_num [primeCap]
    rw [h₅] at hs htop
    push_cast at hs htop
    by_contra! hq
    nlinarith only [hs,htop,hq,mul_nonneg (sub_nonneg.mpr hq.le) (sub_nonneg.mpr htop)]
  simpa only [primeCap,ite_eq_right h₂,ite_eq_right h₃,ite_eq_right h₅] using htop

end LonelyRunner.DoubleGap
