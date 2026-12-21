module

public import CoprimeOdd.PrimePower
public import CoprimeOdd.Multiples
public import CoprimeOdd.Thirds
public import CoprimeOdd.Even

/-! Assemble the unconditional cases of the cyclic maximum. -/

@[expose] public section
namespace CoprimeOdd
open Finset

theorem attain (n : ℕ) [NeZero n] :
    ∃ A : Finset (ZMod n), Symmetric A ∧ Free A ∧ A.card = bound n := by
  by_cases hd : 2 ∣ n ∨ 3 ∣ n
  · exact multiples_lower n hd
  have hc : n.Coprime 6 := by
    rw [show 6 = 2*3 by decide, Nat.coprime_mul_iff_right]
    exact ⟨(Nat.prime_two.coprime_iff_not_dvd.mpr (fun h => hd (.inl h))).symm,
      (Nat.prime_three.coprime_iff_not_dvd.mpr (fun h => hd (.inr h))).symm⟩
  obtain ⟨A,hs,hf,he⟩ := ordinary_lower hc
  exact ⟨A,hs,fun x hx y hy hz => False.elim (hf x hx y hy hz),he⟩

theorem special_upper {n : ℕ} [NeZero n]
    (hn : n = 1 ∨ n.Prime ∨ 2 ∣ n ∨ (3 ∣ n ∧ (n.primeFactors.erase 3).card ≤ 1) ∨
      (∃ p k : ℕ, p.Prime ∧ p % 3 = 2 ∧ n = p^k))
    {A : Finset (ZMod n)} (hs : Symmetric A) (hf : Free A) : A.card ≤ bound n := by
  by_cases hn1 : n = 1
  · subst n
    have h : A = ∅ := by
      apply eq_empty_of_forall_notMem
      intro x hx
      exact hf x hx x hx ((Subsingleton.elim x (x+x)) ▸ hx) (Nat.coprime_one_right _)
    simp [h]
  rcases hn with h | hp | he | ⟨hd,hc⟩ | ⟨p,k,hp,hr,he⟩
  · contradiction
  · exact prime_upper hp hf
  · exact even_upper he hf
  · by_cases he : 2 ∣ n
    · exact even_upper he hf
    by_cases h3 : n = 3
    · exact prime_upper (h3.symm ▸ Nat.prime_three) hf
    exact (third_bound hd hs hf).trans
      (third_arithmetic (by rw [Nat.odd_iff]; omega) hd hc h3)
  · by_cases h2 : 2 ∣ n
    · exact even_upper h2 hf
    have h3 : ¬ 3 ∣ n := by
      intro hd
      have h := Nat.prime_eq_prime_of_dvd_pow Nat.prime_three hp (he ▸ hd : 3 ∣ p^k)
      omega
    have hc : n.Coprime 6 := by
      rw [show 6 = 2*3 by decide, Nat.coprime_mul_iff_right]
      exact ⟨(Nat.prime_two.coprime_iff_not_dvd.mpr h2).symm,
        (Nat.prime_three.coprime_iff_not_dvd.mpr h3).symm⟩
    have hd : p ∣ n := by
      rw [he]
      apply dvd_pow_self
      intro hk
      simp [hk] at he
      contradiction
    have hm : p ∈ secondPrimes n :=
      mem_filter.mpr ⟨hp.mem_primeFactors hd (NeZero.ne _),hr⟩
    have ht := third_identity (show (secondPrimes n).Nonempty from ⟨p,hm⟩)
    have hq := Nat.dvd_of_mem_primeFactors
      (mem_filter.mp ((secondPrimes n).min'_mem ⟨p,hm⟩)).1
    have heq := Nat.prime_eq_prime_of_dvd_pow (Nat.prime_of_mem_primeFactors
      (mem_filter.mp ((secondPrimes n).min'_mem ⟨p,hm⟩)).1) hp (hq.trans (dvd_of_eq he))
    rw [heq] at ht
    rw [bound_of_coprime hc]
    have := prime_power_bound hp hd he hf
    omega

end CoprimeOdd
