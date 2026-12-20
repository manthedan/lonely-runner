module
public import WindowForcing.Tools
public import Mathlib.Data.Nat.Squarefree
public import Mathlib.NumberTheory.Harmonic.Bounds

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace WindowForcing
variable {N H D M b s v x y z u d : ℕ} {V : Finset ℕ}

variable {A B n p : ℕ} {S T : Finset ℕ}

lemma multiples_card (hd : 0 < d) (A B : ℕ) :
    ((Ioc A B).filter (d ∣ ·)).card = B / d - A / d := by
  rw [← Nat.card_Ioc]
  apply card_bij (fun m _ => m / d)
  · intro m hm
    obtain ⟨h, g⟩ := mem_filter.mp hm
    obtain ⟨l, u⟩ := mem_Ioc.mp h
    exact mem_Ioc.mpr ⟨(Nat.div_lt_iff_lt_mul hd).mpr (by rwa [Nat.div_mul_cancel g]),
      Nat.div_le_div_right u⟩
  · intro x hx y hy e
    have a := Nat.div_mul_cancel (mem_filter.mp hx).2
    have b := Nat.div_mul_cancel (mem_filter.mp hy).2
    rwa [e, b, eq_comm] at a
  · intro m hm
    obtain ⟨l, u⟩ := mem_Ioc.mp hm
    exact ⟨m * d, mem_filter.mpr ⟨mem_Ioc.mpr ⟨(Nat.div_lt_iff_lt_mul hd).mp l,
      (Nat.le_div_iff_mul_le hd).mp u⟩, dvd_mul_left ..⟩, Nat.mul_div_cancel _ hd⟩

lemma div_error (hd : 0 < d) (A : ℕ) :
    |((A / d : ℕ) : ℝ) - A / (d : ℝ)| ≤ 1 ∧ ((A / d : ℕ) : ℝ) ≤ A / (d : ℝ) := by
  have l := Nat.div_mul_le_self A d
  have u := Nat.lt_mul_of_div_lt (Nat.lt_succ_self (A / d)) hd
  have l' : ((A / d : ℕ) : ℝ) ≤ A / (d : ℝ) := (le_div_iff₀ (by positivity)).mpr (by exact_mod_cast l)
  have u' : A / (d : ℝ) < ((A / d : ℕ) : ℝ) + 1 :=
    (div_lt_iff₀ (by positivity)).mpr (by exact_mod_cast u)
  exact ⟨abs_le.mpr ⟨by linarith, by linarith⟩, l'⟩

lemma multiple_error (hd : 0 < d) (h : A ≤ B) :
    |(((Ioc A B).filter (d ∣ ·)).card : ℝ) - (B - (A : ℝ)) / d| ≤ 1 := by
  rw [multiples_card hd, Nat.cast_sub (Nat.div_le_div_right h), sub_div]
  obtain ⟨a, b⟩ := div_error hd A
  obtain ⟨c, e⟩ := div_error hd B
  exact abs_le.mpr ⟨by linarith [(abs_le.mp c).1], by linarith [(abs_le.mp a).1]⟩

lemma pprod_pos (h : ∀ p ∈ T, Nat.Prime p) : 0 < ∏ p ∈ T, p :=
  prod_pos fun p hp => (h p hp).pos

lemma pprod_dvd (h : ∀ p ∈ T, Nat.Prime p) (x : ℕ) :
    (∀ p ∈ T, p ∣ x) ↔ (∏ p ∈ T, p) ∣ x := by
  constructor
  · intro g
    by_cases e : x = 0
    · simp [e]
    have sub : T ⊆ x.primeFactors := fun p hp => Nat.mem_primeFactors.mpr ⟨h p hp, g p hp, e⟩
    exact (prod_dvd_prod_of_subset _ _ _ sub).trans x.prod_primeFactors_dvd
  · exact fun g p hp => (dvd_prod_of_mem (fun p => p) hp).trans g

lemma tot_prod (n : ℕ) :
    (n.totient : ℝ) = n * ∏ p ∈ n.primeFactors, (1 - (p : ℝ)⁻¹) := by
  have e := congrArg (fun z : ℚ => (z : ℝ)) (Nat.totient_eq_mul_prod_factors n)
  push_cast at e
  exact e

lemma cop_indicator (hn : 0 < n) (v : ℕ) :
    (if v.Coprime n then (1 : ℝ) else 0) =
      ∏ p ∈ n.primeFactors, (1 - if p ∣ v then (1 : ℝ) else 0) := by
  by_cases h : v.Coprime n
  · rw [ite_eq_left h]
    symm
    apply prod_eq_one
    intro p hp
    obtain ⟨q, d, _⟩ := Nat.mem_primeFactors.mp hp
    rw [ite_eq_right (show ¬ p ∣ v from fun e => q.ne_one ((h.of_dvd_left e).eq_one_of_dvd d)), sub_zero]
  · rw [ite_eq_right h]
    obtain ⟨p, q, e, d⟩ := Nat.Prime.not_coprime_iff_dvd.mp h
    exact (prod_eq_zero (Nat.mem_primeFactors.mpr ⟨q, d, hn.ne'⟩) (by simp [e])).symm

lemma sieve_expand (hn : 0 < n) (A B : ℕ) :
    ((eligible (Ioc A B) n).card : ℝ) =
    ∑ T ∈ n.primeFactors.powerset, (-1 : ℝ)^T.card *
      ((Ioc A B).filter ((∏ p ∈ T, p) ∣ ·)).card := by
  rw [eligible, card_filter]
  push_cast
  simp_rw [cop_indicator hn, prod_sub]
  rw [sum_comm]
  apply sum_congr rfl
  intro T ht
  have p : ∀ q ∈ T, Nat.Prime q := fun _ h =>
    Nat.prime_of_mem_primeFactors (mem_powerset.mp ht h)
  simp only [prod_const_one, mul_one, prod_ite_zero, pprod_dvd p, ← mul_sum]
  rw [card_filter]
  push_cast
  rfl

lemma density_expand (hn : 0 < n) (L : ℝ) :
    L * (n.totient : ℝ) / n =
    ∑ T ∈ n.primeFactors.powerset, (-1 : ℝ)^T.card * (L / (∏ p ∈ T, p : ℕ)) := by
  rw [tot_prod, ← mul_assoc, mul_comm L, mul_assoc, mul_div_cancel_left₀ _ (by positivity), prod_sub,
    mul_sum]
  apply sum_congr rfl
  intro T _
  simp only [prod_const_one, mul_one, prod_inv_distrib, Nat.cast_prod, div_eq_mul_inv]
  ring

lemma sieve (hn : 0 < n) (h : A ≤ B) :
    |((eligible (Ioc A B) n).card : ℝ) - (B - (A : ℝ)) * n.totient / n| ≤
      (2 : ℝ)^n.primeFactors.card := by
  rw [density_expand hn, sieve_expand hn, ← sum_sub_distrib]
  refine (abs_sum_le_sum_abs ..).trans ?_
  calc
    _ ≤ ∑ _ ∈ n.primeFactors.powerset, (1 : ℝ) := by
      apply sum_le_sum
      intro T ht
      rw [← mul_sub, abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul]
      exact multiple_error (pprod_pos fun _ hp =>
        Nat.prime_of_mem_primeFactors (mem_powerset.mp ht hp)) h
    _ = _ := by simp
