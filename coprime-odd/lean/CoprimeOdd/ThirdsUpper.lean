module

public import CoprimeOdd.ThirdsTail
public import CoprimeOdd.Maximum

/-! # Maximum bounds for multiples of three with a dominant exceptional prime -/

@[expose] public section
namespace CoprimeOdd
open Finset ThirdsSplit

variable {n p : ℕ} [NeZero n] {A : Finset (ZMod n)}

lemma thirds_parameter (ho : Odd n) (hd : 3 ∣ n) (hp : p ∈ other n) :
    n / 3 + max (2 * (n / (3*p))) ((n/3) / (n/3).minFac) ≤ bound n := by
  obtain ⟨hpp,hpn,hcp⟩ := other_info hp
  have hpm : p ∣ n/3 := (Nat.dvd_div_iff_mul_dvd hd).mpr (hcp.mul_dvd_of_dvd_of_dvd hd hpn)
  have h₁ : 1 < n/3 := hpp.one_lt.trans_le
    (Nat.le_of_dvd (Nat.div_pos (Nat.le_of_dvd (NeZero.pos _) hd) (by decide)) hpm)
  have h3 : n ≠ 3 := by omega
  have h2 : ¬ 2 ∣ n := by rw [Nat.odd_iff] at ho; omega
  have hp5 : 5 ≤ p := by
    have hne := (mem_erase.mp hp).1
    have hodd := hpp.odd_of_ne_two (by rintro rfl; contradiction)
    rw [Nat.odd_iff] at hodd
    have := hpp.two_le
    omega
  have hmin : 3 ≤ (n/3).minFac := by
    have := (Nat.minFac_prime h₁.ne').two_le
    have := Nat.minFac_eq_two_iff (n/3)
    omega
  have hu := Nat.div_le_div_left (a := n/3) hmin (by decide)
  simp only [bound, h2, hd, h3, ↓reduceIte]
  split
  · have := Nat.div_le_div_left (a := n) (show 15 ≤ 3*p by omega) (by decide)
    omega
  rename_i h15
  split
  · have hp7 : 7 ≤ p := by
      have hne : p ≠ 5 := by rintro rfl; omega
      have hodd := hpp.odd_of_ne_two (by omega)
      rw [Nat.odd_iff] at hodd
      omega
    have := Nat.div_le_div_left (a := n) (show 21 ≤ 3*p by omega) (by decide)
    omega
  · have h := Nat.div_le_div_left (a := n/3) (Nat.minFac_le_of_dvd hpp.two_le hpm)
      (Nat.minFac_pos _)
    rw [← Nat.div_div_eq_div_mul,← Nat.div_div_eq_div_mul]
    omega

/-- The size bound holds whenever the total contribution from all but
one of the exceptional primes, inflated by the cost of two endpoints,
fits in the contribution of the remaining prime. -/
theorem thirds_tail_upper (hd : 3 ∣ n) (hp : p ∈ n.primeFactors.erase 3)
    (ht : (p+2) * (∑ r ∈ (n.primeFactors.erase 3).erase p, n / (3*r)) ≤
      p * (n / (3*p))) (hs : Symmetric A) (hf : Free A) : A.card ≤ bound n := by
  by_cases he : 2 ∣ n
  · exact even_upper he hf
  have ho : Odd n := by rw [Nat.odd_iff]; omega
  have hpos := (other_info hp).1.pos
  change (p+2) * tail n p ≤ p * (n / (3*p)) at ht
  have ht' : tail n p + 2*(tail n p/p) ≤ n / (3*p) := by
    apply Nat.le_of_mul_le_mul_left _ hpos
    calc
      _ = p * tail n p + 2 * (tail n p / p * p) := by ring
      _ ≤ p * tail n p + 2 * tail n p :=
        Nat.add_le_add_left (Nat.mul_le_mul_left 2 (Nat.div_mul_le_self ..)) _
      _ = (p+2) * tail n p := (Nat.add_mul ..).symm
      _ ≤ _ := ht
  refine (tail_bound hd hp hs hf).trans (le_trans ?_ (thirds_parameter ho hd hp))
  omega

/-- The two-prime case includes arbitrary powers of three and of the
two other distinct primes. The odd primes differ by at least two. -/
theorem thirds_two_upper (hd : 3 ∣ n) (hc : (n.primeFactors.erase 3).card ≤ 2)
    (hs : Symmetric A) (hf : Free A) : A.card ≤ bound n := by
  by_cases he : 2 ∣ n
  · exact even_upper he hf
  rcases lt_or_eq_of_le hc with h|h
  · exact special_upper (.inr (.inr (.inr (.inl ⟨hd,by omega⟩)))) hs hf
  have hne : (other n).Nonempty := card_pos.mp (by unfold other; omega)
  let p := (other n).min' hne
  have hp : p ∈ other n := min'_mem _ _
  have hcard : #((other n).erase p) = 1 := by
    rw [card_erase_of_mem hp]
    unfold other
    omega
  obtain ⟨q,hq⟩ := card_eq_one.mp hcard
  have hmem : q ∈ (other n).erase p := hq ▸ mem_singleton_self _
  obtain ⟨hne',hqm⟩ := mem_erase.mp hmem
  obtain ⟨hpp,hpn,hcp⟩ := other_info hp
  obtain ⟨hqp,hqn,hcq⟩ := other_info hqm
  have hle : p+2 ≤ q := by
    have hpodd := hpp.odd_of_ne_two (fun h => he (h ▸ hpn))
    have hqodd := hqp.odd_of_ne_two (by rintro rfl; contradiction)
    rw [Nat.odd_iff] at hpodd hqodd
    have : p ≤ q := min'_le _ _ hqm
    omega
  refine thirds_tail_upper hd hp ?_ hs hf
  change (p+2) * (∑ r ∈ (other n).erase p, n / (3*r)) ≤ _
  rw [hq,sum_singleton]
  refine (Nat.mul_le_mul_right _ hle).trans ?_
  apply Nat.le_of_mul_le_mul_left _ (show 0 < 3 by decide)
  rw [← Nat.mul_assoc,← Nat.mul_assoc,
    Nat.mul_div_cancel' (hcq.mul_dvd_of_dvd_of_dvd hd hqn),
    Nat.mul_div_cancel' (hcp.mul_dvd_of_dvd_of_dvd hd hpn)]

end CoprimeOdd
