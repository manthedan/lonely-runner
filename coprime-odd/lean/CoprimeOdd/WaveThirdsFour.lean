module

public import CoprimeOdd.WaveThirdsFourBounds

/-! # Four further primes when five is absent -/

@[expose] public section
namespace CoprimeOdd
open Finset ThirdsSplit

variable {n : ℕ}

lemma sorted_four (h : #(other n) = 4) :
    ∃ p q r s : ℕ, p < q ∧ q < r ∧ r < s ∧ other n = {p,q,r,s} := by
  have hne : (other n).Nonempty := card_pos.mp (by omega)
  let p := (other n).min' hne
  have hp : p ∈ other n := min'_mem _ _
  let P := (other n).erase p
  have hP : #P = 3 := by unfold P; rw [card_erase_of_mem hp,h]
  have hne' : P.Nonempty := card_pos.mp (by omega)
  let q := P.min' hne'
  have hq : q ∈ P := min'_mem _ _
  have hpq : p < q := lt_of_le_of_ne (min'_le _ _ (mem_erase.mp hq).2) (mem_erase.mp hq).1.symm
  have hcard : #(P.erase q) = 2 := by rw [card_erase_of_mem hq,hP]
  obtain ⟨r,s,hne'',heq⟩ := card_eq_two.mp hcard
  have hlt (x : ℕ) (hx : x ∈ P.erase q) : q < x :=
    lt_of_le_of_ne (min'_le _ _ (mem_erase.mp hx).2) (mem_erase.mp hx).1.symm
  have hfull : other n = {p,q,r,s} := by rw [← heq,insert_erase hq,insert_erase hp]
  rcases lt_or_gt_of_ne hne'' with h|h
  · exact ⟨p,q,r,s,hpq,hlt r (by simp [heq]),h,hfull⟩
  exact ⟨p,q,s,r,hpq,hlt s (by simp [heq]),h,by rw [Finset.pair_comm s r]; exact hfull⟩

theorem thirds_four_upper [NeZero n] (hd : 3 ∣ n) (h5 : ¬5 ∣ n)
    (hc : (n.primeFactors.erase 3).card ≤ 4)
    {A : Finset (ZMod n)} (hs : Symmetric A) (hf : Free A) : A.card ≤ bound n := by
  by_cases he : 2 ∣ n
  · exact even_upper he hf
  rcases lt_or_eq_of_le hc with hc|hc
  · exact thirds_all_three_upper hd (by omega) hs hf
  obtain ⟨p,q,r,s,hp,hq,hr,ho⟩ := sorted_four hc
  obtain ⟨hp7,ha,hb⟩ := four_bound ho hp hq hr he h5
  apply thirds_distinct_upper hd _ hs hf
  by_cases h9 : 9 ∣ n
  · have hb' : budget n ≤ 4 * (n/21) := by
      change #(other n) = 4 at hc
      rw [← hc,← smul_eq_mul]
      apply sum_le_card_nsmul
      intro x hx
      rw [ho] at hx
      simp only [mem_insert,mem_singleton] at hx
      exact Nat.div_le_div_left (by omega) (by decide)
    rw [ite_eq_left h9,bound,ite_eq_right he,ite_eq_right (show ¬15 ∣ n by omega),ite_eq_left h9]
    omega
  rw [ite_eq_right h9]
  have hmin : (n/3).minFac ≤ p := by
    obtain ⟨hpp,hpn,hpc⟩ := other_info (show p ∈ other n by simp [ho])
    exact Nat.minFac_le_of_dvd hpp.two_le
      ((Nat.dvd_div_iff_mul_dvd hd).mpr (hpc.mul_dvd_of_dvd_of_dvd hd hpn))
  have hcost : #(doubleHits n) ≤ (n/3)/(n/3).minFac := by
    rw [Nat.div_div_eq_div_mul]
    apply (Nat.le_div_iff_mul_le (by have := Nat.minFac_pos (n/3); positivity)).mpr
    rw [mul_comm]
    exact (Nat.mul_le_mul_right _ (Nat.mul_le_mul_left 3 hmin)).trans hb
  have hn : n ≠ 3 := by
    intro h
    rw [h,Nat.prime_three.primeFactors] at hc
    simp at hc
  rw [bound,ite_eq_right he,ite_eq_right (show ¬15 ∣ n by omega),ite_eq_right h9,
    ite_eq_right hn,ite_eq_left hd,← Nat.div_div_eq_div_mul]
  omega

end CoprimeOdd
