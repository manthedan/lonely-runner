module

public import CoprimeOdd.ThirdsPairs

/-! # Three further prime factors when three divides exactly once -/

@[expose] public section
namespace CoprimeOdd
open Finset ThirdsSplit

variable {n p q r : ℕ}

private lemma pair_budget_eval (ho : other n = {p,q,r}) (hpq : p < q) (hqr : q < r) :
    pairBudget n = n / (3*(p*q)) + n / (3*(p*r)) + n / (3*(q*r)) := by
  have hpr := hpq.trans hqr
  unfold pairBudget
  rw [ho,sum_insert (by simp [hpq.ne,hpr.ne]),sum_pair hqr.ne]
  simp only [filter_insert,filter_singleton,lt_self_iff_false,hpq,hpr,hqr,
    not_lt.mpr hpq.le,not_lt.mpr hpr.le,not_lt.mpr hqr.le, ↓reduceIte,
    sum_pair hqr.ne,sum_singleton,sum_empty,add_zero]

private lemma pair_budget_le (he : ¬2 ∣ n) (hd : 3 ∣ n) (ho : other n = {p,q,r})
    (hpq : p < q) (hqr : q < r) :
    3 * pairBudget n ≤ n / (3*p) := by
  have hp : p ∈ other n := by simp [ho]
  have hq : q ∈ other n := by simp [ho]
  have hr : r ∈ other n := by simp [ho]
  obtain ⟨hpp,hpn,hpc⟩ := other_info hp
  obtain ⟨hqp,hqn,hqc⟩ := other_info hq
  obtain ⟨hrp,hrn,hrc⟩ := other_info hr
  have hs : 3 * (r + q + p) ≤ q*r := by
    have hp₁ := hpp.odd_of_ne_two (by rintro rfl; contradiction)
    have hq₁ := hqp.odd_of_ne_two (by rintro rfl; contradiction)
    have hr₁ := hrp.odd_of_ne_two (by rintro rfl; contradiction)
    rw [Nat.odd_iff] at hp₁ hq₁ hr₁
    have := hpp.two_le
    have := (mem_erase.mp hp).1
    have h9 : r ≠ 9 := by rintro rfl; exact (by decide : ¬ Nat.Prime 9) hrp
    have hq7 : 7 ≤ q := by omega
    have hr11 : 11 ≤ r := by omega
    nlinarith [show p+2 ≤ q by omega]
  have hpqc := (Nat.coprime_primes hpp hqp).mpr hpq.ne
  have hprc := (Nat.coprime_primes hpp hrp).mpr (hpq.trans hqr).ne
  have hqrc := (Nat.coprime_primes hqp hrp).mpr hqr.ne
  have hc : Nat.Coprime 3 (p*(q*r)) := Nat.coprime_mul_iff_right.mpr
    ⟨hpc,Nat.coprime_mul_iff_right.mpr ⟨hqc,hrc⟩⟩
  have hd' : 3 * (p*(q*r)) ∣ n := hc.mul_dvd_of_dvd_of_dvd hd
    ((Nat.coprime_mul_iff_right.mpr ⟨hpqc,hprc⟩).mul_dvd_of_dvd_of_dvd hpn
      (hqrc.mul_dvd_of_dvd_of_dvd hqn hrn))
  obtain ⟨k,hk⟩ := hd'
  have hp₀ := hpp.pos
  have hq₀ := hqp.pos
  have hr₀ := hrp.pos
  have d₁ : n / (3*(p*q)) = r*k := by
    rw [show n = 3*(p*q)*(r*k) by rw [hk]; ring,Nat.mul_div_cancel_left _ (by positivity)]
  have d₂ : n / (3*(p*r)) = q*k := by
    rw [show n = 3*(p*r)*(q*k) by rw [hk]; ring,Nat.mul_div_cancel_left _ (by positivity)]
  have d₃ : n / (3*(q*r)) = p*k := by
    rw [show n = 3*(q*r)*(p*k) by rw [hk]; ring,Nat.mul_div_cancel_left _ (by positivity)]
  have d₄ : n / (3*p) = (q*r)*k := by
    rw [show n = 3*p*((q*r)*k) by rw [hk]; ring,Nat.mul_div_cancel_left _ (by positivity)]
  rw [pair_budget_eval ho hpq hqr,d₁,d₂,d₃,d₄,← Nat.add_mul,← Nat.add_mul,← Nat.mul_assoc]
  exact Nat.mul_le_mul_right _ hs

theorem thirds_three_upper [NeZero n] (hd : 3 ∣ n) (h9 : ¬9 ∣ n)
    (hc : (n.primeFactors.erase 3).card ≤ 3)
    {A : Finset (ZMod n)} (hs : Symmetric A) (hf : Free A) : A.card ≤ bound n := by
  by_cases he : 2 ∣ n
  · exact even_upper he hf
  rcases lt_or_eq_of_le hc with h|h
  · exact thirds_two_upper hd (by omega) hs hf
  have ho : Odd n := by rw [Nat.odd_iff]; omega
  let p := (n/3).minFac
  have hm : n/3 ≠ 1 := by
    intro hh
    have : n = 3 := by omega
    subst n
    simp [Nat.prime_three.primeFactors] at h
  have hp : p ∈ other n := by
    have hpn : p ∣ n/3 := Nat.minFac_dvd _
    have h3 : p ≠ 3 := by intro h; rw [h] at hpn; omega
    exact mem_erase.mpr ⟨h3,(Nat.minFac_prime hm).mem_primeFactors
      (hpn.trans (Nat.div_dvd_of_dvd hd)) (NeZero.ne _)⟩
  have hcard : #((other n).erase p) = 2 := by
    rw [card_erase_of_mem hp]
    unfold other
    omega
  have sorted : ∃ q r : ℕ, q < r ∧ (other n).erase p = {q,r} := by
    obtain ⟨q,r,hne,heq⟩ := card_eq_two.mp hcard
    rcases lt_or_gt_of_ne hne with h|h
    · exact ⟨q,r,h,heq⟩
    · exact ⟨r,q,h,by rw [heq,Finset.pair_comm]⟩
  obtain ⟨q,r,hqr,heq⟩ := sorted
  have hmem : q ∈ (other n).erase p := by simp [heq]
  obtain ⟨hne,hq⟩ := mem_erase.mp hmem
  obtain ⟨hqp,hqn,hqc⟩ := other_info hq
  have hpq : p < q := lt_of_le_of_ne (Nat.minFac_le_of_dvd hqp.two_le
    ((Nat.dvd_div_iff_mul_dvd hd).mpr (hqc.mul_dvd_of_dvd_of_dvd hd hqn))) hne.symm
  have ho' : other n = {p,q,r} := by rw [← heq,insert_erase hp]
  have hlo := pair_budget_le he hd ho' hpq hqr
  refine thirds_pairs_upper hd ?_ hs hf
  change n/3 + (n/3)/p + 3 * pairBudget n ≤ bound n
  refine le_trans ?_ (thirds_parameter ho hd hp)
  rw [← Nat.div_div_eq_div_mul] at hlo ⊢
  omega

end CoprimeOdd
