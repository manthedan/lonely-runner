module

public import CoprimeOdd.WaveThirdsNine
public import CoprimeOdd.ThirdsThree

/-! # Three further prime factors, with arbitrary powers of three -/

@[expose] public section
namespace CoprimeOdd
open Finset ThirdsSplit

variable {n p q r : ℕ}

private lemma sorted_three (h : #(other n) = 3) :
    ∃ p q r : ℕ, p < q ∧ q < r ∧ other n = {p,q,r} := by
  have hne : (other n).Nonempty := card_pos.mp (by omega)
  let p := (other n).min' hne
  have hp : p ∈ other n := min'_mem _ _
  have hcard : #((other n).erase p) = 2 := by rw [card_erase_of_mem hp,h]
  obtain ⟨q,r,hne',heq⟩ := card_eq_two.mp hcard
  have hlt (x : ℕ) (hx : x ∈ (other n).erase p) : p < x :=
    lt_of_le_of_ne (min'_le _ _ (mem_erase.mp hx).2) (mem_erase.mp hx).1.symm
  rcases lt_or_gt_of_ne hne' with h|h
  · exact ⟨p,q,r,hlt q (by simp [heq]),h,by rw [← heq,insert_erase hp]⟩
  exact ⟨p,r,q,hlt r (by simp [heq]),h,by rw [Finset.pair_comm r q,← heq,insert_erase hp]⟩

private lemma three_budgets (ho : other n = {p,q,r}) (hpq : p < q) (hqr : q < r) :
    pairBudget n = n / (3*(p*q)) + n / (3*(p*r)) + n / (3*(q*r)) ∧
    budget n = n / (3*p) + n / (3*q) + n / (3*r) := by
  have hpr := hpq.trans hqr
  constructor
  · unfold pairBudget
    rw [ho,sum_insert (by simp [hpq.ne,hpr.ne]),sum_pair hqr.ne]
    simp only [filter_insert,filter_singleton,lt_self_iff_false,hpq,hpr,hqr,
      not_lt.mpr hpq.le,not_lt.mpr hpr.le,not_lt.mpr hqr.le, ↓reduceIte,
      sum_pair hqr.ne,sum_singleton,sum_empty,add_zero]
  · rw [budget,ho,sum_insert (by simp [hpq.ne,hpr.ne]),sum_pair hqr.ne,Nat.add_assoc]

private lemma three_large_primes (he : ¬2 ∣ n) (ho : other n = {p,q,r})
    (hpq : p < q) (hqr : q < r) :
    5 ≤ p ∧ 7 ≤ q ∧ 11 ≤ r ∧ (¬ 5 ∣ n → 7 ≤ p ∧ 11 ≤ q ∧ 13 ≤ r) := by
  have lp (x : ℕ) (hx : x ∈ other n) :
      5 ≤ x ∧ x % 2 = 1 ∧ x ≠ 9 ∧ x ∣ n := by
    obtain ⟨hxp,hxn,_⟩ := other_info hx
    have hodd := Nat.odd_iff.mp (hxp.odd_of_ne_two (by rintro rfl; contradiction))
    have := (mem_erase.mp hx).1
    have := hxp.two_le
    exact ⟨by omega,hodd,by rintro rfl; exact (by decide : ¬ Nat.Prime 9) hxp,hxn⟩
  obtain ⟨hp,hp',_,hpn⟩ := lp p (by simp [ho])
  obtain ⟨_,hq,hq',_⟩ := lp q (by simp [ho])
  obtain ⟨_,hr,hr',_⟩ := lp r (by simp [ho])
  refine ⟨hp,by omega,by omega,fun h => ?_⟩
  have h5 : p ≠ 5 := by rintro rfl; contradiction
  omega

private lemma three_nine_budget (hd : 9 ∣ n) (he : ¬2 ∣ n) (ho : other n = {p,q,r})
    (hpq : p < q) (hqr : q < r) :
    n/3 + 3 * pairBudget n + max (n/15) (budget n / 3) ≤ bound n := by
  obtain ⟨hpair,hbudget⟩ := three_budgets ho hpq hqr
  obtain ⟨hp,hq,hr,hf⟩ := three_large_primes he ho hpq hqr
  have upper (a b c : ℕ) (ha : a ≤ p) (hb : b ≤ q) (hc : c ≤ r)
      (ha' : 0 < a) (hb' : 0 < b) (hc' : 0 < c) :
      pairBudget n ≤ n / (3*(a*b)) + n / (3*(a*c)) + n / (3*(b*c)) ∧
      budget n ≤ n / (3*a) + n / (3*b) + n / (3*c) := by
    rw [hpair,hbudget]
    constructor <;> gcongr
  rw [bound,ite_eq_right he]
  by_cases h : 15 ∣ n
  · rw [ite_eq_left h]
    obtain ⟨h₁,h₂⟩ := upper 5 7 11 hp hq hr (by decide) (by decide) (by decide)
    norm_num at h₁ h₂
    omega
  rw [ite_eq_right h,ite_eq_left hd]
  obtain ⟨hp',hq',hr'⟩ := hf (by omega)
  obtain ⟨h₁,h₂⟩ := upper 7 11 13 hp' hq' hr' (by decide) (by decide) (by decide)
  norm_num at h₁ h₂
  omega

/-- All multiples of three with at most three other prime factors,
without restriction on any of the exponents. -/
theorem thirds_all_three_upper [NeZero n] (hd : 3 ∣ n)
    (hc : (n.primeFactors.erase 3).card ≤ 3)
    {A : Finset (ZMod n)} (hs : Symmetric A) (hf : Free A) : A.card ≤ bound n := by
  by_cases he : 2 ∣ n
  · exact even_upper he hf
  by_cases h9 : 9 ∣ n
  · rcases lt_or_eq_of_le hc with h|h
    · exact thirds_two_upper hd (by omega) hs hf
    obtain ⟨p,q,r,hpq,hqr,ho⟩ := sorted_three h
    exact thirds_nine_upper h9 (three_nine_budget h9 he ho hpq hqr) hs hf
  exact thirds_three_upper hd h9 hc hs hf

end CoprimeOdd
