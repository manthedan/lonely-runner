import DoubleGap.Scale

/-! Local factors of the multiplicative moment. -/

noncomputable section
namespace LonelyRunner.DoubleGap.LocalEuler

def ratio (p : ℕ) (x : ℝ) := Real.exp (4.5 * Real.log p * x) / (p:ℝ)

def scaled (q : ℕ → ℕ → ℝ) (p j : ℕ) := rate q p j / (p:ℝ)^j

theorem real_prime {p : ℕ} (hp : p.Prime) : 1 < (p:ℝ) := by exact_mod_cast hp.one_lt

theorem nonneg_cap (p : ℕ) : 0 ≤ primeCap p := by
  unfold primeCap
  split_ifs <;> positivity

theorem rate_pos (q : ℕ → ℕ → ℝ) (p j : ℕ) : 0 < rate q p j := Real.exp_pos _

theorem ratio_rpow {p : ℕ} (hp : p.Prime) (x : ℝ) :
    ratio p x = (p:ℝ)^(-1+4.5*x) := by
  have h := lt_trans zero_lt_one (real_prime hp)
  rw [ratio, Real.rpow_def_of_pos h,
    show Real.log p * (-1 + 4.5*x) = 4.5*Real.log p*x - Real.log p by ring,
    Real.exp_sub, Real.exp_log h]

theorem ratio_mono {p : ℕ} (hp : p.Prime) {x y : ℝ} (h : x ≤ y) :
    ratio p x ≤ ratio p y := by
  rw [ratio_rpow hp, ratio_rpow hp]
  exact Real.rpow_le_rpow_of_exponent_le (real_prime hp).le (by linarith)

theorem ratio_lo {p : ℕ} (hp : p.Prime) {x : ℝ} (hx : 0 ≤ x) :
    1/(p:ℝ) ≤ ratio p x := by
  have h := ratio_mono hp hx
  simpa [ratio] using h

theorem ratio_hi {p : ℕ} (hp : p.Prime) : ratio p (primeCap p) < 1 := by
  have h : primeCap p ≤ 0.185 := by
    by_cases h : 7 ≤ p
    · have hp7 : (7:ℝ) ≤ p := by exact_mod_cast h
      unfold primeCap
      split_ifs <;> norm_num
      rw [← one_div]
      linarith [one_div_le_one_div_of_le (by norm_num : (0:ℝ) < 7) hp7]
    · have h2 := hp.two_le
      interval_cases p <;> norm_num [primeCap] at hp ⊢ <;> revert hp <;> decide
  rw [ratio_rpow hp]
  exact Real.rpow_lt_one_of_one_lt_of_neg (real_prime hp) (by linarith)

theorem local_ge_one {p : ℕ} (hp : p.Prime) : 1 ≤ localUpper p := by
  have h : 0 < 1 - ratio p (primeCap p) := sub_pos.mpr (ratio_hi hp)
  rw [localUpper, ← ratio_rpow hp, le_div_iff₀ h]
  linarith [ratio_lo hp (nonneg_cap p)]

theorem rate_succ (q : ℕ → ℕ → ℝ) (p j : ℕ) :
    rate q p (j+1) = rate q p j * Real.exp (4.5 * Real.log p * q p j) := by
  unfold rate
  rw [Finset.sum_range_succ, mul_add, Real.exp_add]

theorem scaled_succ (q : ℕ → ℕ → ℝ) (p j : ℕ) :
    scaled q p (j+1) = scaled q p j * ratio p (q p j) := by
  rw [scaled, rate_succ, pow_succ, scaled, ratio]
  ring

theorem scaled_nn (q : ℕ → ℕ → ℝ) (p j : ℕ) : 0 ≤ scaled q p j := by
  unfold scaled rate
  positivity

theorem scaled_pow {q : ℕ → ℕ → ℝ} {p : ℕ} (hp : p.Prime)
    (hq : ∀ j : ℕ, 0 ≤ q p j ∧ q p j ≤ primeCap p) (j : ℕ) :
    scaled q p j ≤ (ratio p (primeCap p))^j := by
  induction j with
  | zero => simp [scaled, rate]
  | succ j ih =>
    rw [scaled_succ, pow_succ]
    have h0 : 0 ≤ ratio p (q p j) := by unfold ratio; positivity
    exact mul_le_mul ih (ratio_mono hp (hq j).2) h0 ((scaled_nn q p j).trans ih)

theorem jump_identity (q : ℕ → ℕ → ℝ) (p j : ℕ) :
    jump q p j / (p:ℝ)^(j+1) = scaled q p j * (ratio p (q p j) - 1/p) := by
  rw [jump, rate_succ, pow_succ, scaled, ratio]
  ring

theorem euler_one {q : ℕ → ℕ → ℝ} {p : ℕ} (hp : p.Prime)
    (hq : ∀ j : ℕ, 0 ≤ q p j ∧ q p j ≤ primeCap p) (J : ℕ) :
    1 ≤ euler q J p := by
  unfold euler
  apply le_add_of_nonneg_right
  apply Finset.sum_nonneg
  intro j _
  rw [jump_identity]
  exact mul_nonneg (scaled_nn q p j) (sub_nonneg.mpr (ratio_lo hp (hq j).1))

theorem euler_small {q : ℕ → ℕ → ℝ} {p : ℕ} (hp : p.Prime)
    (hq : ∀ j : ℕ, 0 ≤ q p j ∧ q p j ≤ primeCap p) (J : ℕ) :
    euler q J p ≤ localUpper p := by
  let r := ratio p (primeCap p)
  have hrlo : 0 ≤ r - 1/p := sub_nonneg.mpr (ratio_lo hp (nonneg_cap p))
  have hrhi : 0 < 1-r := sub_pos.mpr (ratio_hi hp)
  have hr0 : 0 ≤ r := by unfold r ratio; positivity
  have hsum : (∑ j ∈ Finset.range J, jump q p j / (p:ℝ)^(j+1)) ≤
      ∑ j ∈ Finset.range J, r^j * (r - 1/p) := by
    apply Finset.sum_le_sum
    intro j _
    rw [jump_identity]
    exact mul_le_mul (scaled_pow hp hq j) (sub_le_sub (ratio_mono hp (hq j).2) le_rfl)
      (sub_nonneg.mpr (ratio_lo hp (hq j).1)) (pow_nonneg hr0 _)
  rw [euler, localUpper, ← ratio_rpow hp]
  refine (add_le_add_right hsum 1).trans ?_
  rw [← Finset.sum_mul, le_div_iff₀ hrhi]
  have hg := geom_sum_mul_neg r J
  have ht := mul_nonneg (pow_nonneg hr0 J) hrlo
  change (1 + (∑ j ∈ Finset.range J, r^j) * (r - 1/p)) * (1-r) ≤ _
  rw [add_mul, mul_right_comm _ (r - 1/p), hg]
  linarith

end LonelyRunner.DoubleGap.LocalEuler
