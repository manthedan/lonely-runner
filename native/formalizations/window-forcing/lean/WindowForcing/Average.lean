module
public import WindowForcing.Sieve

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace WindowForcing
variable {N H D M b s v x y z u d : ℕ} {V : Finset ℕ}

variable {U n : ℕ} {P : Finset ℕ}

lemma tail_square {A B : ℕ} (ha : 0 < A) :
    ∑ p ∈ Ioc A B, 1 / ((p : ℝ) - 1) / p ≤ 1 / (A : ℝ) := by
  by_cases ab : A < B
  · rw [show Ioc A B = Ico (A + 1) (B + 1) by ext; simp]
    let f := fun p : ℕ => -(1 / ((p : ℝ) - 1))
    calc
      _ = ∑ p ∈ Ico (A + 1) (B + 1), (f (p + 1) - f p) := by
        apply sum_congr rfl
        intro p hp
        have e : (1 : ℝ) < p := by exact_mod_cast (show 1 < p by have := mem_Ico.mp hp; omega)
        have := sub_pos.mpr e
        unfold f
        push_cast
        rw [add_sub_cancel_right]
        field_simp
        ring
      _ ≤ _ := by
        rw [sum_Ico_sub f (by omega)]
        unfold f
        push_cast
        simp only [add_sub_cancel_right]
        linarith [show 0 ≤ 1 / (B : ℝ) by positivity]
  · rw [Ioc_eq_empty_of_le (not_lt.mp ab), sum_empty]; positivity

def primesIn (P B : ℕ) := (Ioc P B).filter Nat.Prime

lemma paired_kernel {P : ℕ} (hp : 5 ≤ P) (B : ℕ) :
    2 * (∑ p ∈ primesIn P B, 1 / ((p : ℝ) - 1) / p) ≤ 1 / ((P : ℝ) - 1) := by
  let S := primesIn P B
  let T := S.image (fun p => p - 1)
  let f := fun p : ℕ => 1 / ((p : ℝ) - 1) / p
  have l : ∀ p ∈ S, P < p ∧ p ≤ B ∧ p%2 = 1 := by
    intro p h
    obtain ⟨a, c⟩ := mem_filter.mp h
    obtain ⟨b, d⟩ := mem_Ioc.mp a
    exact ⟨b, d, Nat.odd_iff.mp (c.odd_of_ne_two (by omega))⟩
  have dis : Disjoint S T := by
    apply Finset.disjoint_left.mpr
    intro p h t
    obtain ⟨q, k, e⟩ := mem_image.mp t
    have := l p h
    have := l q k
    omega
  have sub : S ∪ T ⊆ Ioc (P - 1) B := by
    intro p h
    apply mem_Ioc.mpr
    rcases mem_union.mp h with e|e
    · have := l p e; omega
    · obtain ⟨q, k, rfl⟩ := mem_image.mp e
      have := l q k; omega
  have g : ∀ p ∈ Ioc (P - 1) B, 0 ≤ f p := by
    intro p h
    have e := (mem_Ioc.mp h).1
    have a : (1 : ℝ) < p := by exact_mod_cast (show 1 < p by omega)
    exact div_nonneg (one_div_nonneg.mpr (by linarith)) (by positivity)
  have t := tail_square (B := B) (A := P - 1) (by omega)
  rw [Nat.cast_sub (by omega : 1 ≤ P), Nat.cast_one] at t
  refine le_trans ?_ ((sum_le_sum_of_subset_of_nonneg (f := f) sub (fun p h _ => g p h)).trans t)
  have inj : Set.InjOn (fun p => p - 1) ↑S := by
    intro p h q k e
    have := l p h
    have := l q k
    change p - 1 = q - 1 at e
    omega
  rw [sum_union dis, show T = S.image (fun p => p - 1) from rfl, sum_image inj,
    ← sum_add_distrib, mul_sum]
  apply sum_le_sum
  intro p h
  have := l p h
  have a : (2 : ℝ) < p := by exact_mod_cast (show 2 < p by omega)
  have b : 0 < (p : ℝ) - 1 := by linarith
  have c : 0 < (p : ℝ) - 1 - 1 := by linarith
  unfold f
  rw [Nat.cast_sub (by omega : 1 ≤ p), Nat.cast_one, two_mul]
  apply add_le_add le_rfl
  rw [div_div, div_div]
  gcongr <;> linarith

lemma factor_bounds (U : ℕ) : 1 ≤ factor U ∧ factor U < 2 := by
  let S : Finset ℕ := {2, 3, 5, 7, 11}
  let T := primesIn 11 U
  let f := fun p : ℕ => 1 / ((p : ℝ) - 1) / p
  have nonneg : ∀ p : ℕ, 1 < p → 0 ≤ f p := by
    intro p h
    have : (1 : ℝ) < p := by exact_mod_cast h
    exact div_nonneg (one_div_nonneg.mpr (by linarith)) (by positivity)
  have sub : (Ioc 1 U).filter Nat.Prime ⊆ S ∪ T := by
    intro p hp
    obtain ⟨a, b⟩ := mem_filter.mp hp
    obtain ⟨l, r⟩ := mem_Ioc.mp a
    by_cases h : p ≤ 11
    · apply mem_union_left
      have z : ∀ i ∈ Ioc 1 11, Nat.Prime i → i ∈ S := by unfold S; decide
      exact z p (mem_Ioc.mpr ⟨l, h⟩) b
    · exact mem_union_right _ (mem_filter.mpr ⟨mem_Ioc.mpr ⟨by omega, r⟩, b⟩)
  have sm : ∀ p ∈ S, 1 < p ∧ p ≤ 11 := by unfold S; decide
  have lg : ∀ p ∈ T, 11 < p := fun _ hp => (mem_Ioc.mp (mem_filter.mp hp).1).1
  have dis : Disjoint S T := Finset.disjoint_left.mpr fun p h t => (lg p t).not_ge (sm p h).2
  have g : ∀ p ∈ S ∪ T, 1 ≤ 1 + f p := by
    intro p hp
    apply le_add_of_nonneg_right
    apply nonneg
    rcases mem_union.mp hp with h|h
    · exact (sm p h).1
    · have := lg p h; omega
  constructor
  · exact one_le_prod₀ fun p h => g p (sub h)
  have small : ∏ p ∈ S, (1 + f p) < 19 / 10 := by
    norm_num [S, f, prod_insert]
  have tail : ∏ p ∈ T, (1 + f p) ≤ 20 / 19 := by
    have k : ∑ p ∈ T, f p ≤ 1 / 20 := by
      have h : 2 * (∑ p ∈ T, f p) ≤ 1 / ((11 : ℝ) - 1) := by
        simpa only [Nat.cast_ofNat] using paired_kernel (P := 11) (by decide) U
      linarith
    calc
      _ ≤ ∏ p ∈ T, Real.exp (f p) := by
        apply prod_le_prod₀
        · exact fun _ hp => zero_le_one.trans (g _ (mem_union_right _ hp))
        · intro p _; rw [add_comm]; exact Real.add_one_le_exp _
      _ ≤ Real.exp (1 / 20) := by rw [← Real.exp_sum, Real.exp_le_exp]; exact k
      _ ≤ _ := (Real.exp_bound_div_one_sub_of_interval (by norm_num) (by norm_num)).trans
        (by norm_num)
  have u : factor U ≤ ∏ p ∈ S ∪ T, (1 + f p) :=
    prod_le_prod_of_subset_of_one_le₀ sub (fun _ h => zero_le_one.trans (g _ (sub h)))
      (fun _ h _ => g _ h)
  rw [prod_union dis] at u
  have nn : 0 ≤ ∏ p ∈ S, (1 + f p) := prod_nonneg fun _ h =>
    zero_le_one.trans (g _ (mem_union_left _ h))
  linarith [mul_le_mul_of_nonneg_left tail nn]

lemma ratio_expand (hn : 0 < n) (pr : ∀ p ∈ P, Nat.Prime p) (sub : n.primeFactors ⊆ P) :
    (n : ℝ) / n.totient = ∑ T ∈ P.powerset,
      if (∏ p ∈ T, p) ∣ n then ∏ p ∈ T, 1 / ((p : ℝ) - 1) else 0 := by
  have e : (n : ℝ) / n.totient = ∏ p ∈ n.primeFactors, (1 + 1 / ((p : ℝ) - 1)) := by
    have := Nat.totient_pos.mpr hn
    rw [div_eq_iff (by positivity), tot_prod, mul_left_comm, ← prod_mul_distrib]
    have g : ∏ p ∈ n.primeFactors, ((1 + 1 / ((p : ℝ) - 1)) * (1 - (p : ℝ)⁻¹)) = 1 := by
      apply prod_eq_one
      intro p hp
      have a : (1 : ℝ) < p := by exact_mod_cast (pr p (sub hp)).one_lt
      have := sub_pos.mpr a
      field_simp
      ring
    rw [g, mul_one]
  have f : P.filter (· ∣ n) = n.primeFactors := by
    ext p
    simp only [mem_filter, Nat.mem_primeFactors]
    exact ⟨fun g => ⟨pr _ g.1, g.2, hn.ne'⟩, fun g => ⟨sub (Nat.mem_primeFactors.mpr g), g.2.1⟩⟩
  rw [e, ← f, prod_filter]
  simp_rw [show ∀ p : ℕ, (if p ∣ n then 1 + 1 / ((p : ℝ) - 1) else 1) =
    1 + if p ∣ n then 1 / ((p : ℝ) - 1) else 0 by intro p; split <;> simp]
  rw [prod_one_add]
  apply sum_congr rfl
  intro T ht
  simp only [prod_ite_zero, pprod_dvd (fun p hp => pr p (mem_powerset.mp ht hp))]

lemma average (U : ℕ) : (∑ n ∈ Ioc 0 U, (n : ℝ) / n.totient) ≤ factor U * U := by
  let P := (Ioc 1 U).filter Nat.Prime
  have pr : ∀ p ∈ P, Nat.Prime p := fun _ hp => (mem_filter.mp hp).2
  have sub : ∀ n ∈ Ioc 0 U, n.primeFactors ⊆ P := by
    intro n hn p hp
    obtain ⟨a, b⟩ := mem_Ioc.mp hn
    obtain ⟨q, d, _⟩ := Nat.mem_primeFactors.mp hp
    exact mem_filter.mpr ⟨mem_Ioc.mpr ⟨q.one_lt, (Nat.le_of_dvd a d).trans b⟩, q⟩
  rw [sum_congr rfl (fun n hn => ratio_expand (mem_Ioc.mp hn).1 pr (sub n hn)), sum_comm]
  rw [factor, prod_one_add, sum_mul]
  apply sum_le_sum
  intro T ht
  have h : ∀ p ∈ T, Nat.Prime p := fun _ hp => pr _ (mem_powerset.mp ht hp)
  have g : 0 ≤ ∏ p ∈ T, 1 / ((p : ℝ) - 1) := by
    apply prod_nonneg
    intro p hp
    have : (1 : ℝ) < p := by exact_mod_cast (h p hp).one_lt
    exact one_div_nonneg.mpr (sub_nonneg.mpr this.le)
  rw [← sum_filter, sum_const, nsmul_eq_mul, multiples_card (pprod_pos h), Nat.zero_div,
    Nat.sub_zero]
  refine (mul_le_mul_of_nonneg_right (div_error (pprod_pos h) U).2 g).trans ?_
  rw [Nat.cast_prod]
  conv_rhs => rw [prod_div_distrib]
  exact le_of_eq (by ring)
