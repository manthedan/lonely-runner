module

public import Replacement.Sieve

@[expose] public section
open Finset
namespace Replacement
noncomputable section

/-- One common majorant absorbs the sieve error times the density loss,
and also bounds the total numerator in the truncated divisor expansion. -/
def Controlled (n : ℕ) (W : ℝ) : Prop :=
  1 ≤ W ∧ ∀ q : ℕ, 0 < q → q ≤ n → (9 : ℝ) ^ q.primeFactors.card ≤ W

theorem loss_pow (q : ℕ) : loss q ≤ 2 ^ q.primeFactors.card := by
  have h : 1 ≤ ∏ p ∈ q.primeFactors, (2 * factor p) := by
    apply one_le_prod₀
    intro p hp
    have h2 : (2 : ℝ) ≤ p := by exact_mod_cast (Nat.prime_of_mem_primeFactors hp).two_le
    unfold factor
    linarith [one_div_le_one_div_of_le (by norm_num : (0 : ℝ) < 2) h2]
  rw [prod_mul_distrib,prod_const] at h
  exact (div_le_iff₀ (freq_pos q)).mpr h

theorem Controlled.error {n q : ℕ} {W : ℝ} (hw : Controlled n W)
    (hq : 0 < q) (hqn : q ≤ n) : 2 ^ q.primeFactors.card * loss q ≤ W := by
  calc
    _ ≤ (2 : ℝ) ^ q.primeFactors.card * 2 ^ q.primeFactors.card :=
      mul_le_mul_of_nonneg_left (loss_pow q) (by positivity)
    _ ≤ (9 : ℝ) ^ q.primeFactors.card := by
      rw [← mul_pow]
      exact pow_le_pow_left₀ (by norm_num) (by norm_num) _
    _ ≤ _ := hw.2 q hq hqn

theorem Controlled.loss {n q : ℕ} {W : ℝ} (hw : Controlled n W)
    (hq : 0 < q) (hqn : q ≤ n) : Replacement.loss q ≤ W :=
  (loss_pow q).trans ((pow_le_pow_left₀ (by norm_num) (by norm_num : (2 : ℝ) ≤ 9) _).trans
    (hw.2 q hq hqn))

private theorem growth (b : ℕ) (hb : 1 ≤ b) (q : ℕ) (hq : 0 < q) :
    (b : ℝ) ^ q.primeFactors.card ≤ b ^ b * (q : ℝ) := by
  let s := q.primeFactors
  let t := s.filter fun p ↦ p < b
  let u := s.filter fun p ↦ ¬ p < b
  have ht : t.card ≤ b := by
    apply le_trans _ (card_range b).le
    exact card_le_card fun _ h ↦ mem_range.mpr (mem_filter.mp h).2
  have hu : b ^ u.card ≤ q := by
    rw [← prod_const]
    apply le_trans (b := ∏ p ∈ u, p)
    · exact prod_le_prod₀ (fun _ _ ↦ Nat.zero_le _) fun _ h ↦ le_of_not_gt (mem_filter.mp h).2
    exact Nat.le_of_dvd hq ((prod_dvd_prod_of_subset u s id (filter_subset _ _)).trans
      q.prod_primeFactors_dvd)
  have he : t.card + u.card = s.card := card_filter_add_card_filter_not _
  have hn : b ^ s.card ≤ b ^ b * q := by
    rw [← he,pow_add]
    exact Nat.mul_le_mul (Nat.pow_le_pow_right hb ht) hu
  exact_mod_cast hn

/-- A constant W controlling all individual sieve errors can be taken
arbitrarily small relative to the cube root once n is sufficiently large. -/
theorem controlled_exists (D : ℝ) (hD : 1 ≤ D) :
    ∃ N : ℝ, 1 ≤ N ∧ ∀ n : ℕ, N ≤ n → ∃ W : ℝ, Controlled n W ∧ D * W ^ 3 < n := by
  obtain ⟨b,eb⟩ : ∃ b : ℕ, b = 9^4 := ⟨_,rfl⟩
  let c := (b : ℝ) ^ b
  have hb : 1 ≤ b := by rw [eb]; decide
  have hc : 1 ≤ c := one_le_pow₀ (by exact_mod_cast hb : (1 : ℝ) ≤ b)
  have hc3 := one_le_mul_of_one_le_of_one_le hD (one_le_pow₀ hc (n := 3))
  refine ⟨(D*c^3 + 1)^4, one_le_pow₀ (by nlinarith), ?_⟩
  intro n hn
  let w := Real.sqrt (Real.sqrt n)
  have hw : 0 ≤ w := Real.sqrt_nonneg _
  have he : w ^ 4 = n := by
    rw [show 4 = 2 * 2 from rfl,pow_mul,Real.sq_sqrt (Real.sqrt_nonneg _),
      Real.sq_sqrt (Nat.cast_nonneg _)]
  have hl : D * c^3 + 1 ≤ w := by
    apply le_of_pow_le_pow_left₀ (by norm_num : 4 ≠ 0) hw
    rwa [he]
  have h1 : 1 ≤ w := by nlinarith
  have h2 : 0 < w := by linarith
  refine ⟨c*w,⟨one_le_mul_of_one_le_of_one_le hc h1,?_⟩,?_⟩
  · intro q hq hqn
    apply le_of_pow_le_pow_left₀ (by norm_num : 4 ≠ 0) (by positivity)
    rw [mul_pow,he,← pow_mul,mul_comm q.primeFactors.card,pow_mul]
    have h := growth b hb q hq
    rw [← show (b : ℝ) = (9 : ℝ)^4 by exact_mod_cast eb]
    apply h.trans
    exact mul_le_mul (show c ≤ c^4 from le_self_pow₀ hc (by decide))
      (by exact_mod_cast hqn) (by positivity) (by positivity)
  · rw [mul_pow,← he, pow_succ w 3]
    have hh : D * c ^ 3 < w := by nlinarith
    rw [← mul_assoc,mul_comm (w^3)]
    exact mul_lt_mul_of_pos_right hh (by positivity)
