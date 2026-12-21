module

public import CoprimeOdd.TypeThree
public import CoprimeOdd.ExtraCoverBlocks
public import CoprimeOdd.ExtraCoverPrime
public import CoprimeOdd.ThirdsPrime

/-! The upper bound in all six rows holds already at every odd degree
at least five. The three-times-prime row uses one block subgroup for
three different kinds of cycle partition. -/

@[expose] public section
namespace CoprimeOdd
open Finset

private lemma three_prime_row {q : ℕ} (hq : q.Prime) (hl : 7 ≤ q) :
    gamma (3*q) ≤ q-1 := by
  apply three_prime_upper hq hl
  have h := alt_blocks hq.two_le (dvd_mul_left q 3) (by omega)
  rwa [Nat.mul_div_cancel _ hq.pos] at h

theorem cover_table {n : ℕ} (hn : 5 ≤ n) (ho : Odd n) : gamma n ≤ coverSize n := by
  by_cases h15 : 15 ∣ n
  · exact constructed_upper (by omega) ho (.inl h15)
  by_cases h9 : 9 ∣ n
  · rw [coverSize,ite_eq_right h15,ite_eq_left h9]
    exact nine_upper ho h9
  by_cases h3 : 3 ∣ n
  · by_cases hq : (n/3).Prime
    · have h7 : 7 ≤ n/3 := by
        have := hq.two_le
        have hodd := Odd.of_dvd_nat ho (Nat.div_dvd_of_dvd h3)
        rw [Nat.odd_iff] at hodd
        have hmul := Nat.mul_div_cancel' h3
        have h03 : n/3 ≠ 3 := by intro e; rw [e] at hmul; omega
        have h05 : n/3 ≠ 5 := by intro e; rw [e] at hmul; omega
        omega
      simp only [coverSize,h15,h9,h3,hq,↓reduceIte]
      have h := three_prime_row hq h7
      rwa [Nat.mul_div_cancel' h3] at h
    exact constructed_upper (by omega) ho (.inr (.inl ⟨h3,h9,hq⟩))
  by_cases hpr : n.Prime
  · exact prime_cover_upper hn ho hpr
  have h2 : ¬ 2 ∣ n := by rw [Nat.odd_iff] at ho; omega
  have hc : n.Coprime 6 := by
    rw [show 6 = 2*3 by decide,Nat.coprime_mul_iff_right]
    exact ⟨(Nat.prime_two.coprime_iff_not_dvd.mpr h2).symm,
      (Nat.prime_three.coprime_iff_not_dvd.mpr h3).symm⟩
  by_cases h : (secondPrimes n).Nonempty
  · exact constructed_upper (by omega) ho (.inr (.inr ⟨hc,hpr,h⟩))
  simp only [coverSize,h15,h9,h3,h,↓reduceIte]
  let p := n.minFac
  have hp : p.Prime := Nat.minFac_prime (by omega)
  have hd : p ∣ n := Nat.minFac_dvd _
  have hlt : p < n := lt_of_le_of_ne (Nat.minFac_le ho.pos) (fun e => hpr (e ▸ hp))
  have hl : 2*p < n := by
    obtain ⟨k,hk⟩ := hd
    have hle : 2 ≤ k := by
      by_contra! ha
      have := Nat.mul_le_mul_left p (show k ≤ 1 by omega)
      omega
    have := Nat.mul_le_mul_right p hle
    rw [mul_comm k,← hk] at this
    omega
  have hnr : n % 3 = 1 := by
    have hne : n % 3 ≠ 2 := by
      intro e
      obtain ⟨q,hq,hqn,hr⟩ := prime_two_mod_three e
      exact h ⟨q,mem_filter.mpr ⟨hq.mem_primeFactors hqn ho.pos.ne',hr⟩⟩
    omega
  have hpm : p % 3 = 1 := by
    have hne : p % 3 ≠ 2 := fun e => h ⟨p,mem_filter.mpr ⟨hp.mem_primeFactors hd ho.pos.ne',e⟩⟩
    have : ¬3 ∣ p := fun h => h3 (h.trans hd)
    omega
  exact type_three_upper hnr ho hpm hd hl (alt_blocks hp.two_le hd hlt)

end CoprimeOdd
