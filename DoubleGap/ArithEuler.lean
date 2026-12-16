import DoubleGap.ArithEulerTail

/-! Combining the local estimates for the multiplicative moment.
At small primes the first jump is omitted. Every other jump then gains
one power of the prime in the denominator. -/

noncomputable section
namespace LonelyRunner.DoubleGap
namespace LocalEuler

private theorem muted_box {q : ℕ → ℕ → ℝ} {p : ℕ}
    (hq : ∀ j : ℕ, 0 ≤ q p j ∧ q p j ≤ primeCap p) (j : ℕ) :
    0 ≤ muted q p j ∧ muted q p j ≤ primeCap p := by
  unfold muted
  split
  · exact ⟨le_rfl, nonneg_cap p⟩
  · exact hq j

private theorem muted_shift (q : ℕ → ℕ → ℝ) {p : ℕ} (h : p ≤ 19) (J : ℕ) :
    euler (muted q) (J+1) p = 1 + (euler (fun a i => q a (i+1)) J p - 1)/p := by
  have hr (j : ℕ) : rate (muted q) p (j+1) = rate (fun a i => q a (i+1)) p j := by
    unfold rate
    rw [Finset.sum_range_succ']
    simp [muted, h]
  have hj (j : ℕ) : jump (muted q) p (j+1) = jump (fun a i => q a (i+1)) p j := by
    rw [jump, hr, hr, jump]
  have hz : jump (muted q) p 0 = 0 := by
    rw [jump, hr]
    simp [rate]
  rw [euler, Finset.sum_range_succ', hz, zero_div, add_zero, euler, add_sub_cancel_left,
    Finset.sum_div]
  congr 1
  apply Finset.sum_congr rfl
  intro i _
  rw [hj, pow_succ _ (i+1)]
  ring

private theorem muted_upper {q : ℕ → ℕ → ℝ} {p : ℕ} (hp : p.Prime) (h : p ≤ 19)
    (hq : ∀ j : ℕ, 0 ≤ q p j ∧ q p j ≤ primeCap p) (J : ℕ) :
    euler (muted q) J p ≤ 1 + (localUpper p - 1)/p := by
  cases J with
  | zero =>
    simpa [euler] using div_nonneg (sub_nonneg.mpr (local_ge_one hp)) (Nat.cast_nonneg (α := ℝ) p)
  | succ J =>
    rw [muted_shift q h]
    apply add_le_add_right
    exact div_le_div_of_nonneg_right (sub_le_sub
      (euler_small (q := fun a i => q a (i+1)) hp (fun i => hq (i+1)) J) le_rfl)
      (Nat.cast_nonneg _)

theorem factor_ge_one {p : ℕ} (hp : p.Prime) : 1 ≤ smallFactor p := by
  unfold smallFactor
  split
  · exact one_le_mul_of_one_le_of_one_le
      (le_add_of_nonneg_right (div_nonneg (sub_nonneg.mpr (local_ge_one hp)) (Nat.cast_nonneg _)))
      (Real.one_le_rpow (real_prime hp).le (by positivity))
  · exact local_ge_one hp

private theorem muted_log {q : ℕ → ℕ → ℝ} {p : ℕ} (hp : p.Prime)
    (hq : ∀ j : ℕ, 0 ≤ q p j ∧ q p j ≤ primeCap p) (J : ℕ) :
    Real.log (euler (muted q) J p) + firstCost p * Real.log p ≤ Real.log (smallFactor p) := by
  have he := zero_lt_one.trans_le (euler_one hp (muted_box hq) J)
  by_cases h : p ≤ 19
  · have hp0 := zero_lt_one.trans (real_prime hp)
    have hu := muted_upper hp h hq J
    rw [smallFactor, ite_eq_left h, firstCost, ite_eq_left h, Real.log_mul (he.trans_le hu).ne'
      (Real.rpow_pos_of_pos hp0 _).ne', Real.log_rpow hp0]
    exact add_le_add (Real.log_le_log he hu) le_rfl
  · rw [smallFactor, ite_eq_right h, firstCost, ite_eq_right h, zero_mul, add_zero]
    exact Real.log_le_log he (euler_small hp (muted_box hq) J)

theorem small_log (hS : SmallEulerBound) :
    (∑ p ∈ primesTo 2000, Real.log (smallFactor p)) ≤ 4.45 := by
  have hp (p) (hm : p ∈ primesTo 2000) : 0 < smallFactor p :=
    zero_lt_one.trans_le (factor_ge_one (Finset.mem_filter.mp hm).2)
  rw [← Real.log_prod (fun p hm => (hp p hm).ne')]
  exact (Real.log_le_log (Finset.prod_pos hp) hS).trans_eq (Real.log_exp _)

end LocalEuler

open LocalEuler in
theorem eulerBound (hS : SmallEulerBound) (hT : TailBound) : EulerBound := by
  intro q P J hp hq
  let A := P.filter fun p => p ≤ 2000
  let B := P.filter fun p => ¬ p ≤ 2000
  have hA : A ⊆ primesTo 2000 := by
    intro p hm
    obtain ⟨h1,h2⟩ := Finset.mem_filter.mp hm
    exact Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (Nat.lt_succ_of_le h2), hp p h1⟩
  have hBS : B ⊆ P := Finset.filter_subset _ _
  have hbl (p) (hm : p ∈ B) : 2000 < p := lt_of_not_ge (Finset.mem_filter.mp hm).2
  have hpos (p) (hm : p ∈ P) : 0 < euler (muted q) J p :=
    zero_lt_one.trans_le (euler_one (hp p hm) (muted_box (hq p hm)) J)
  let f (p : ℕ) := Real.log (euler (muted q) J p) + firstCost p * Real.log p
  have hs : (∑ p ∈ A, f p) ≤ 4.45 := by
    refine le_trans ?_ (small_log hS)
    refine le_trans ?_ (Finset.sum_le_sum_of_subset_of_nonneg hA (fun p hm _ =>
      Real.log_nonneg (factor_ge_one (Finset.mem_filter.mp hm).2)))
    apply Finset.sum_le_sum
    intro p hm
    have h1 : p ∈ P := (Finset.mem_filter.mp hm).1
    exact muted_log (hp p h1) (hq p h1) J
  have he : energy q B J ≤ energy q P J := by
    refine Finset.sum_le_sum_of_subset_of_nonneg hBS ?_
    intro p hm _
    exact Finset.sum_nonneg fun j _ => mul_nonneg (sq_nonneg _)
      (Real.log_nonneg (real_prime (hp p hm)).le)
  have hl : (∑ p ∈ B, f p) ≤
      0.3 * energy q B J + 16.875 * (∑ p ∈ B, Real.log p / ((p:ℝ)^(1.62:ℝ)-1)) := by
    rw [energy, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
    apply Finset.sum_le_sum
    intro p hm
    have h := hbl p hm
    have hn : ¬ p ≤ 19 := by omega
    simpa [f, firstCost, hn, euler, jump, rate, muted] using
      euler_large (hp p (hBS hm)) h (hq p (hBS hm)) J
  rw [Real.log_prod (fun p hm => (hpos p hm).ne'), ← Finset.sum_add_distrib,
    ← Finset.sum_filter_add_sum_filter_not P (fun p => p ≤ 2000)]
  change (∑ p ∈ A, f p) + (∑ p ∈ B, f p) ≤ _
  linarith only [hs, hl, he, hT B (fun p hm => hp p (hBS hm)) hbl]

end LonelyRunner.DoubleGap
