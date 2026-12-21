module

public import CoprimeOdd.Definitions
public import CoprimeOdd.Kneser

/-! # The ordinary sum-free bound

Saturating by the period of the sumset preserves disjointness from the
sumset. The quotient index controls whether Kneser's extra coset can be
used at all. If it can, the index has a prime factor two modulo three. -/

@[expose] public section

open Finset
open scoped Pointwise

namespace CoprimeOdd
open Kneser

lemma prime_two_mod_three {m : ℕ} (hm : m % 3 = 2) :
    ∃ p : ℕ, p.Prime ∧ p ∣ m ∧ p % 3 = 2 := by
  induction m using Nat.strong_induction_on with
  | ind m ih =>
    obtain ⟨p,hp,hpm⟩ := Nat.exists_prime_and_dvd (show m ≠ 1 by omega)
    by_cases he : p % 3 = 2
    · exact ⟨p,hp,hpm,he⟩
    have hu : m / p % 3 = 2 := by
      have h := Nat.mul_mod (m / p) p 3
      rw [Nat.div_mul_cancel hpm, hm] at h
      rcases (show p % 3 = 0 ∨ p % 3 = 1 by omega) with h0 | h1
      · simp [h0] at h
      · simpa [h1] using h.symm
    obtain ⟨q,hq,hqm,hq2⟩ := ih _ (Nat.div_lt_self (by omega) hp.one_lt) hu
    exact ⟨q,hq,hqm.trans (Nat.div_dvd_of_dvd hpm),hq2⟩

lemma third_identity {n : ℕ} (hp : (secondPrimes n).Nonempty) :
    3 * thirdSize n = n + n / (secondPrimes n).min' hp := by
  let p := (secondPrimes n).min' hp
  obtain ⟨hf,h2⟩ := mem_filter.mp ((secondPrimes n).min'_mem hp)
  have hd : p ∣ n := (Nat.mem_primeFactors.mp hf).2.1
  have hq : 3 * (p / 3 + 1) = p + 1 := by unfold p; omega
  rw [thirdSize, dite_eq_left hp]
  change 3 * (n / p * (p / 3 + 1)) = n + n / p
  rw [mul_left_comm, hq, mul_add, Nat.div_mul_cancel hd, mul_one]

/-- The quotient-index version of the ordinary sum-free bound. -/
private lemma quotient_bound {n m d k : ℕ} [NeZero n] (he : n = d * m)
    (hk : 3 * k ≤ m + 1) : d * k ≤ thirdSize n := by
  have hk' : 3 * (d * k) ≤ n + d := by
    rw [mul_left_comm, he, ← Nat.mul_succ]
    exact Nat.mul_le_mul_left d hk
  by_cases ht : 3 * k ≤ m
  · have h : 3 * (d * k) ≤ n := by
      rw [mul_left_comm, he]
      exact Nat.mul_le_mul_left d ht
    by_cases hp : (secondPrimes n).Nonempty
    · have hi := third_identity hp
      have := Nat.zero_le (n / (secondPrimes n).min' hp)
      omega
    · rw [thirdSize, dite_eq_right hp]
      omega
  obtain ⟨q,hq,hqm,hq2⟩ := prime_two_mod_three (m := m) (by omega)
  have hqn : q ∣ n := he.symm ▸ hqm.trans (Nat.dvd_mul_left m d)
  have hq' : q ∈ secondPrimes n :=
    mem_filter.mpr ⟨Nat.mem_primeFactors.mpr ⟨hq,hqn,NeZero.ne n⟩,hq2⟩
  have hp : (secondPrimes n).Nonempty := ⟨q,hq'⟩
  let p := (secondPrimes n).min' hp
  have hpp : p.Prime := (Nat.mem_primeFactors.mp
    (mem_filter.mp ((secondPrimes n).min'_mem hp)).1).1
  have hpm : p ≤ m := ((secondPrimes n).min'_le q hq').trans
    (Nat.le_of_dvd (by omega) hqm)
  have hd : d ≤ n / p := (Nat.le_div_iff_mul_le hpp.pos).mpr
    ((Nat.mul_le_mul_left d hpm).trans_eq he.symm)
  have h₃ : 3 * thirdSize n = n + n / p := third_identity hp
  omega

private lemma sumset_disjoint {n : ℕ} [NeZero n] {A : Finset (ZMod n)}
    (h : ∀ x ∈ A, ∀ y ∈ A, x + y ∉ A) :
    Disjoint (A + period (A + A)) (A + A) := by
  refine disjoint_left.mpr ?_
  intro t ht hs
  obtain ⟨a,ha,u,hu,rfl⟩ := mem_add.mp ht
  have hsum := mem_period.mp (period_neg hu) _ hs
  rw [add_neg_cancel_right] at hsum
  obtain ⟨x,hx,y,hy,rfl⟩ := mem_add.mp hsum
  exact h x hx y hy ha

/-- Kneser's inequality at the quotient by the full period of the sumset. -/
theorem ordinary_third_upper {n : ℕ} [NeZero n] {A : Finset (ZMod n)}
    (h : ∀ x ∈ A, ∀ y ∈ A, x + y ∉ A) : A.card ≤ thirdSize n := by
  rcases A.eq_empty_or_nonempty with rfl | ha
  · simp
  let H := period (A + A)
  have hp : 0 < #H := card_pos.mpr ⟨0,zero_period _⟩
  have hd : #H ∣ n := by
    have hu : period (A + A) ⊆ period univ := by
      intro x _
      exact mem_period.mpr fun _ _ => mem_univ _
    simpa [ZMod.card] using period_dvd hu
  obtain ⟨m,hm⟩ := hd
  obtain ⟨k,hk⟩ : #H ∣ #(A + H) := dvd_thickening _ _
  have hs : #(A + H) + #(A + A) ≤ n := by
    rw [← card_union_of_disjoint (sumset_disjoint h)]
    simpa [ZMod.card] using card_le_univ ((A + H) ∪ (A + A))
  have hn : #(A + H) + #(A + H) ≤ #(A + A) + #H := kneser ha ha
  have hb : 3 * k ≤ m + 1 := by
    apply Nat.le_of_mul_le_mul_left _ hp
    rw [mul_left_comm, ← hk, Nat.mul_succ, ← hm]
    omega
  apply (card_le_card (extend A (zero_period (A + A)))).trans
  rw [hk]
  exact quotient_bound hm hb

/-- For orders coprime to six the ordinary upper bound agrees with the table. -/
theorem ordinary_upper {n : ℕ} [NeZero n] (hn : n.Coprime 6) {A : Finset (ZMod n)}
    (h : ∀ x ∈ A, ∀ y ∈ A, x+y ∉ A) : A.card ≤ bound n := by
  have h₂ := Nat.prime_two.coprime_iff_not_dvd.mp
    (hn.of_dvd_right (show 2 ∣ 6 by decide)).symm
  have h₃ := Nat.prime_three.coprime_iff_not_dvd.mp
    (hn.of_dvd_right (show 3 ∣ 6 by decide)).symm
  have h₉ : ¬9 ∣ n := fun hd => h₃ (dvd_trans (by decide : 3 ∣ 9) hd)
  have h₁₅ : ¬15 ∣ n := fun hd => h₃ (dvd_trans (by decide : 3 ∣ 15) hd)
  have hne : n ≠ 3 := by omega
  simpa [bound,h₂,h₃,h₉,h₁₅,hne] using ordinary_third_upper h

private lemma prime_third_size {n : ℕ} (hn : n.Prime) :
    thirdSize n = bound n ∧ 1 ≤ thirdSize n := by
  by_cases h₂ : n = 2
  · subst n
    have h : secondPrimes 2 = {2} := by
      ext p
      simp only [secondPrimes,hn.primeFactors,mem_filter,mem_singleton]
      exact ⟨And.left,fun he => ⟨he,by rw [he]⟩⟩
    norm_num [thirdSize,h,hn.primeFactors,bound,oddPrimes]
  by_cases h₃ : n = 3
  · subst n
    have h : secondPrimes 3 = ∅ := by
      apply eq_empty_of_forall_notMem
      intro p hp
      obtain ⟨h₁,h₂⟩ := mem_filter.mp hp
      rw [hn.primeFactors,mem_singleton] at h₁
      omega
    norm_num [thirdSize,h,bound]
  have h2 := (hn.dvd_iff_eq (show 2 ≠ 1 by decide)).not.mpr h₂
  have h3 := (hn.dvd_iff_eq (show 3 ≠ 1 by decide)).not.mpr h₃
  have h9 : ¬9 ∣ n := fun hd => h3 (dvd_trans (by decide : 3 ∣ 9) hd)
  have h15 : ¬15 ∣ n := fun hd => h3 (dvd_trans (by decide : 3 ∣ 15) hd)
  constructor
  · simp [bound,h2,h3,h9,h15,h₃]
  have hge : 3 ≤ n := by have := hn.two_le; omega
  by_cases hp : (secondPrimes n).Nonempty
  · have hi := third_identity hp
    have := Nat.zero_le (n / (secondPrimes n).min' hp)
    omega
  · rw [thirdSize,dite_eq_right hp]
    omega

/-- At prime orders either zero is the only member or every sum is forbidden. -/
theorem prime_upper {n : ℕ} [NeZero n] (hn : n.Prime) {A : Finset (ZMod n)}
    (h : Free A) : A.card ≤ bound n := by
  obtain ⟨he,h1⟩ := prime_third_size hn
  rw [← he]
  have hz (x : ZMod n) (hx : x ≠ 0) : x.val.Coprime n := by
    apply Nat.Coprime.symm
    exact hn.coprime_iff_not_dvd.mpr fun hd =>
      hx ((ZMod.val_eq_zero x).mp (Nat.eq_zero_of_dvd_of_lt hd x.val_lt))
  by_cases h0 : (0 : ZMod n) ∈ A
  · have hs : A ⊆ {0} := by
      intro x hx
      apply mem_singleton.mpr
      by_contra hne
      exact h 0 h0 x hx (by simpa) ((hz x hne).gcd_left _)
    exact (card_le_card hs).trans (by simpa)
  apply ordinary_third_upper
  intro x hx y hy hxy
  exact h x hx y hy hxy ((hz y (fun he => h0 (he ▸ hy))).gcd_left _)

end CoprimeOdd
