module

public import MediantHybrid.Fold
public import Mathlib.NumberTheory.ZetaValues
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

@[expose] public section
namespace MediantHybrid
open Real

lemma cubic_eval (x : ℝ) :
    (Polynomial.map (algebraMap ℚ ℝ) (Polynomial.bernoulli 3)).eval x = cubic x := by
  norm_num [Polynomial.bernoulli, Finset.sum_range_succ, Polynomial.map_monomial,
    Polynomial.eval_monomial, bernoulli_zero, bernoulli_one, bernoulli_two, bernoulli_three,
    Nat.choose, cubic]
  ring

lemma sine_series (x : ℝ) :
    HasSum (fun n : ℕ => 1 / (n : ℝ) ^ 3 * sin (2 * π * n * x)) (2 * π ^ 3 / 3 * B x) := by
  have e := hasSum_one_div_nat_pow_mul_sin one_ne_zero
    (show Int.fract x ∈ Set.Icc (0 : ℝ) 1 from ⟨Int.fract_nonneg _, (Int.fract_lt_one _).le⟩)
  rw [show 2 * 1 + 1 = 3 by rfl, cubic_eval] at e
  convert e using 1
  · ext n
    rw [Int.fract, show 2 * π * n * (x - ⌊x⌋) = 2 * π * n * x - ((n : ℤ) * ⌊x⌋:ℤ) * (2 * π) by push_cast; ring,
      sin_sub_int_mul_two_pi]
  · norm_num [B, Nat.factorial]
    left; ring

lemma sine_product (x y z : ℝ) :
    sin (x + y - z) + sin (x - y + z) + sin (-x + y + z) - sin (x + y + z) =
      4 * sin x * sin y * sin z := by
  simp only [sin_add, sin_sub, cos_add, cos_sub, sin_neg, cos_neg]
  ring

lemma positive_series (N a b c : ℝ) :
    HasSum (fun n : ℕ => coeff N (n * a) * coeff N (n * b) * coeff N (n * c)) (K₃ N a b c / 2) := by
  have e := (((sine_series (a / N + b / N - c / N)).add (sine_series (a / N - b / N + c / N))).add
    (sine_series (-(a / N) + b / N + c / N))).sub (sine_series (a / N + b / N + c / N))
  convert e.div_const (4 * π ^ 3 * a * b * c) using 1
  · ext n
    simp only [mul_sub, mul_add, mul_neg]
    rw [← mul_add, ← mul_add, ← mul_sub, sine_product]
    unfold coeff
    simp only [div_eq_mul_inv, mul_inv_rev, mul_assoc]
    ring
  · unfold K₃ numerator
    have hp := Real.pi_pos
    simp only [← mul_add, ← mul_sub]
    simp only [div_eq_mul_inv, mul_inv_rev]
    field_simp
    ring

lemma coeff_neg (N m : ℝ) : coeff N (-m) = coeff N m := by
  simp [coeff, neg_div, div_neg]

lemma kernel_series (N a b c : ℝ) :
    HasSum (fun n : ℤ => coeff N (n * a) * coeff N (n * b) * coeff N (n * c)) (K₃ N a b c) := by
  let f (n : ℤ) := coeff N (n * a) * coeff N (n * b) * coeff N (n * c)
  have h₁ : HasSum (fun n : ℕ => f n) (K₃ N a b c / 2) := by
    simpa [f] using positive_series N a b c
  have h₂ : HasSum (fun n : ℕ => f (-n : ℤ)) (K₃ N a b c / 2) := by
    simpa [f, neg_mul, coeff_neg] using positive_series N a b c
  have h := HasSum.of_nat_of_neg (f := f) h₁ h₂
  rw [show f 0 = 0 by simp [f, coeff], sub_zero, add_halves] at h
  exact h
