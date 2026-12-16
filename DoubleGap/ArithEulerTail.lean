import DoubleGap.ArithEulerLocal

/-! Local logarithmic estimate for primes above 2000. -/

noncomputable section
namespace LonelyRunner.DoubleGap.LocalEuler

def rho (p : ℕ) : ℝ := (p:ℝ)^(-0.81:ℝ)

theorem ratio_large {p : ℕ} (hp : p.Prime) (hl : 2000 < p) :
    ratio p (primeCap p) ≤ rho p := by
  have h : (2000:ℝ) ≤ p := by exact_mod_cast hl.le
  have hcap : primeCap p = 1/(p:ℝ) + 0.041 := by
    unfold primeCap
    split_ifs <;> first | omega | rfl
  rw [ratio_rpow hp, rho]
  apply Real.rpow_le_rpow_of_exponent_le (real_prime hp).le
  linarith [one_div_le_one_div_of_le (by norm_num : (0:ℝ) < 2000) h]

theorem jump_exp (q : ℕ → ℕ → ℝ) (p j : ℕ) :
    jump q p j / (p:ℝ)^(j+1) =
      scaled q p (j+1) * (1 - Real.exp (-(4.5 * Real.log p * q p j))) := by
  have h : rate q p (j+1) * Real.exp (-(4.5 * Real.log p * q p j)) = rate q p j := by
    rw [rate_succ, mul_assoc, ← Real.exp_add, add_neg_cancel, Real.exp_zero, mul_one]
  rw [jump, ← h, scaled]
  ring

theorem jump_large {q : ℕ → ℕ → ℝ} {p : ℕ} (hp : p.Prime) (hl : 2000 < p)
    (hq : ∀ j : ℕ, 0 ≤ q p j ∧ q p j ≤ primeCap p) (j : ℕ) :
    jump q p j / (p:ℝ)^(j+1) ≤
      0.3 * ((q p j)^2 * Real.log p) + 16.875 * Real.log p * (rho p ^ 2)^(j+1) := by
  have hl0 := Real.log_nonneg (real_prime hp).le
  have hq0 := (hq j).1
  have hr0 : 0 ≤ ratio p (primeCap p) := by unfold ratio; positivity
  have hs := (scaled_pow hp hq (j+1)).trans
    (pow_le_pow_left₀ hr0 (ratio_large hp hl) (j+1))
  let z := 4.5 * Real.log p * q p j
  have hz : 0 ≤ z := by unfold z; positivity
  have he : 1 - Real.exp (-z) ≤ z := by linarith [Real.add_one_le_exp (-z)]
  rw [jump_exp]
  refine (mul_le_mul_of_nonneg_left he (scaled_nn q p _)).trans ?_
  refine (mul_le_mul_of_nonneg_right hs hz).trans ?_
  rw [← pow_mul, Nat.mul_comm 2 (j+1), pow_mul]
  unfold z
  nlinarith only [mul_nonneg (sq_nonneg (q p j - 7.5 * rho p^(j+1))) hl0]

theorem tail_geom {p : ℕ} (hp : p.Prime) (J : ℕ) :
    (∑ j ∈ Finset.range J, (rho p ^ 2)^(j+1)) ≤ 1 / ((p:ℝ)^(1.62:ℝ) - 1) := by
  let R := (p:ℝ)^(1.62:ℝ)
  let a := rho p ^ 2
  have hp0 : (0:ℝ) ≤ p := by positivity
  have hR : 1 < R := Real.one_lt_rpow (real_prime hp) (by norm_num)
  have hR0 : R ≠ 0 := (by linarith : 0 < R).ne'
  have ha : a = R⁻¹ := by
    unfold a R rho
    rw [← Real.rpow_mul_natCast hp0, ← Real.rpow_neg hp0]
    norm_num
  have he : a * (R-1) = 1-a := by
    rw [ha]; field_simp
  apply (le_div_iff₀ (sub_pos.mpr hR)).mpr
  change (∑ j ∈ Finset.range J, a^(j+1)) * (R-1) ≤ 1
  simp_rw [pow_succ]
  rw [← Finset.sum_mul, mul_assoc, he, geom_sum_mul_neg]
  exact sub_le_self _ (pow_nonneg (sq_nonneg _) J)

theorem euler_large {q : ℕ → ℕ → ℝ} {p : ℕ} (hp : p.Prime) (hl : 2000 < p)
    (hq : ∀ j : ℕ, 0 ≤ q p j ∧ q p j ≤ primeCap p) (J : ℕ) :
    Real.log (euler q J p) ≤
      0.3 * (∑ j ∈ Finset.range J, (q p j)^2 * Real.log p) +
      16.875 * (Real.log p / ((p:ℝ)^(1.62:ℝ) - 1)) := by
  have hl0 := Real.log_nonneg (real_prime hp).le
  have hp0 := zero_lt_one.trans_le (euler_one hp hq J)
  refine (Real.log_le_sub_one_of_pos hp0).trans ?_
  rw [euler, add_sub_cancel_left]
  refine (Finset.sum_le_sum (s := Finset.range J) (fun j _ => jump_large hp hl hq j)).trans ?_
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum]
  apply add_le_add_right
  refine (mul_le_mul_of_nonneg_left (tail_geom hp J) (by positivity : 0 ≤ 16.875*Real.log p)).trans_eq ?_
  ring

end LonelyRunner.DoubleGap.LocalEuler
