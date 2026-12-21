module

public import ReplacementRigidity.Sieve
public import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Tactic.IntervalCases

/-! The six primes below 16 control the discrepancy. The odd prime product
gives a separate square bound for the reciprocal totient density. -/

public section

open Finset Real
namespace ReplacementRigidity

/-- Only six primes cost anything when comparing 16 ^ ω(q) with q. -/
theorem prime_growth {q : ℕ} (hq : 0 < q) :
    ((2 : ℝ) ^ q.primeFactors.card) ^ 4 ≤ 2 ^ 10 * (q : ℝ) := by
  let s : Finset ℕ := {2, 3, 5, 7, 11, 13}
  let f : ℕ → ℝ := fun p ↦ if p ∈ s then 16 / (p : ℝ) else 1
  have small (p : ℕ) (hp : p ∈ s) : 0 < p ∧ p < 16 := by
    simp [s] at hp
    omega
  have hf (p : ℕ) : 1 ≤ f p := by
    unfold f
    split
    · rename_i h
      obtain ⟨h₁, h₂⟩ := small p h
      rw [le_div_iff₀ (by positivity : (0 : ℝ) < p), one_mul]
      exact_mod_cast h₂.le
    · exact le_rfl
  have hb : ∏ p ∈ q.primeFactors, f p ≤ (2 : ℝ) ^ 10 := by
    apply le_trans (b := ∏ p ∈ s ∪ q.primeFactors, f p)
    · apply prod_le_prod_of_subset_of_one_le₀ subset_union_right (fun p _ ↦ zero_le_one.trans (hf p))
      exact fun p _ _ ↦ hf p
    rw [← prod_subset (subset_union_left (s₁ := s) (s₂ := q.primeFactors))
      (fun p _ hp ↦ show f p = 1 by simp [f, hp])]
    norm_num [s, f, prod_insert]
  have hp : ∏ p ∈ q.primeFactors, (p : ℝ) ≤ q := by
    rw [← Nat.cast_prod]
    exact_mod_cast Nat.le_of_dvd hq q.prod_primeFactors_dvd
  rw [← pow_mul, mul_comm, pow_mul, show (2 : ℝ) ^ 4 = 16 by norm_num,← prod_const]
  refine le_trans ?_ (mul_le_mul hb hp (by positivity) (by positivity))
  rw [← prod_mul_distrib]
  apply prod_le_prod₀ (fun _ _ ↦ by norm_num)
  intro p h
  have hh := Nat.prime_of_mem_primeFactors h
  by_cases hs : p ∈ s
  · have := hh.pos
    simp [f, hs, this.ne']
  · have hl : 16 ≤ p := by
      by_contra! hlt
      interval_cases p <;> simp [s] at hs <;> revert hh <;> decide
    simp [f, hs, show (16 : ℝ) ≤ p by exact_mod_cast hl]

theorem loss_pow (q : ℕ) : loss q ≤ 2 ^ q.primeFactors.card := by
  have h : 1 ≤ ∏ p ∈ q.primeFactors, (2 * factor p) := by
    apply one_le_prod₀
    intro p hp
    have h2 : (2 : ℝ) ≤ p := by exact_mod_cast (Nat.prime_of_mem_primeFactors hp).two_le
    unfold factor
    linarith [one_div_le_one_div_of_le (by norm_num : (0 : ℝ) < 2) h2]
  rw [prod_mul_distrib, prod_const] at h
  exact (div_le_iff₀ (freq_pos q)).mpr h

theorem discrepancy {q : ℕ} (hq : 25000000 ≤ q) :
    2 ^ q.primeFactors.card * loss q ≤ (q : ℝ) / 150 := by
  have h : (25000000 : ℝ) ≤ q := by exact_mod_cast hq
  have hg := prime_growth (show 0 < q by omega)
  apply le_trans (mul_le_mul_of_nonneg_left (loss_pow q) (by positivity))
  apply le_of_pow_le_pow_left₀ (by decide : 2 ≠ 0) (by positivity)
  nlinarith [mul_le_mul_of_nonneg_right h (Nat.cast_nonneg (α := ℝ) q)]

theorem loss_square {q : ℕ} (hq : 0 < q) :
    loss q ^ 2 ≤ 2 * logb 2 q + 16 := by
  have hlog : logb 2 2 = 1 := div_self (log_pos (by norm_num : (1 : ℝ) < 2)).ne'
  have hh := logb_le_logb_of_le (by norm_num : (1 : ℝ) < 2) (by positivity) (prime_growth hq)
  rw [logb_mul (by positivity) (by positivity), logb_pow, logb_pow, logb_pow, hlog] at hh
  let s := q.primeFactors
  let t := s.erase 2
  have ht : ∀ p ∈ t, 2 < p ∧ p % 2 = 1 := by
    intro p hp
    obtain ⟨hne, h⟩ := mem_erase.mp hp
    have h1 := Nat.prime_of_mem_primeFactors h
    exact ⟨lt_of_le_of_ne h1.two_le (Ne.symm hne), h1.eq_two_or_odd.resolve_left hne⟩
  have h1 := odd_product t ht
  have h2 := congrArg (fun x : ℝ ↦ x ^ 2) (loss_cancel q)
  change (density s * loss q) ^ 2 = 1 ^ 2 at h2
  change 1 ≤ _ * density t ^ 2 at h1
  have h3 := mul_le_mul_of_nonneg_right h1 (sq_nonneg (loss q))
  rw [one_mul, mul_assoc,← mul_pow] at h3
  change (4 : ℝ) * (s.card * 1) ≤ 10 * 1 + logb 2 q at hh
  by_cases h : 2 ∈ s
  · have he : density t = 2 * density s := by
      unfold density t
      rw [← mul_prod_erase s factor h]
      norm_num [factor]
      ring
    have hc : (t.card : ℝ) + 1 = s.card := by exact_mod_cast card_erase_add_one h
    rw [he, mul_assoc, mul_pow, h2] at h3
    linarith
  · rw [show t = s by simp [t, h], h2] at h3
    linarith [logb_nonneg (by norm_num : (1 : ℝ) < 2) (show (1 : ℝ) ≤ q by exact_mod_cast hq)]

theorem elementary_loss {q n : ℕ} (hn : 10 ^ 8 ≤ n) (hq : 0 < q) (hqn : q ≤ n) :
    loss q ≤ 0.305 * (1 + logb 2 n) := by
  have h : (10 : ℝ) ^ 8 ≤ n := by exact_mod_cast hn
  have he : (2 : ℝ) ^ 53 ≤ (n : ℝ) ^ 2 :=
    le_trans (by norm_num : (2 : ℝ) ^ 53 ≤ (10 ^ 8) ^ 2) (pow_le_pow_left₀ (by positivity) h 2)
  have hl := logb_le_logb_of_le (by norm_num : (1 : ℝ) < 2) (by positivity) he
  rw [logb_pow, logb_pow, show logb 2 2 = 1 from div_self
    (log_pos (by norm_num : (1 : ℝ) < 2)).ne'] at hl
  norm_num at hl
  have hu := logb_le_logb_of_le (by norm_num : (1 : ℝ) < 2) (by positivity)
    (show (q : ℝ) ≤ n by exact_mod_cast hqn)
  nlinarith [loss_square hq, sq_nonneg (logb 2 n - 26.5)]
