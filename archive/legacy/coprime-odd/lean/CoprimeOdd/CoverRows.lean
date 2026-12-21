module

public import CoprimeOdd.AltOrdinary
public import CoprimeOdd.AltUpper
public import CoprimeOdd.Middle

/-! Upper bounds for three rows of the odd alternating table. -/

@[expose] public section
namespace CoprimeOdd
open Finset

def Constructed (n : ℕ) : Prop :=
  15 ∣ n ∨ (3 ∣ n ∧ ¬9 ∣ n ∧ ¬(n/3).Prime) ∨
  (n.Coprime 6 ∧ ¬n.Prime ∧ (secondPrimes n).Nonempty)

theorem constructed_upper {n : ℕ} (hn : 3 < n) (ho : Odd n) (h : Constructed n) :
    gamma n ≤ coverSize n := by
  by_cases h15 : 15 ∣ n
  · have hu := upper_two_primes n 3 5 ho Nat.prime_three Nat.prime_five (by decide)
      (dvd_trans (by decide : 3 ∣ 15) h15) (dvd_trans (by decide : 5 ∣ 15) h15)
    rw [coverSize,ite_eq_left h15]
    omega
  rcases h with hh|⟨h3,h9,hp⟩|⟨hc,hp,hs⟩
  · contradiction
  · let m := n / 3
    let q := m.minFac
    have hq : q.Prime := Nat.minFac_prime (by unfold m; omega)
    have hd : q ∣ m := Nat.minFac_dvd m
    have he : n = 3*m := (Nat.mul_div_cancel' h3).symm
    have hne : 3 ≠ q := by
      intro heq
      have : 3 ∣ m := heq.symm ▸ hd
      omega
    have hqn : q ∣ n := hd.trans (Nat.div_dvd_of_dvd h3)
    have hu := upper_two_primes n 3 q ho Nat.prime_three hq hne h3 hqn
    have hdiv : n / q = 3 * (m / q) := by rw [he,Nat.mul_div_assoc _ hd]
    rw [hdiv,← Nat.div_div_eq_div_mul] at hu
    simp only [coverSize,h15,h9,h3,hp,↓reduceIte]
    change gamma n ≤ m - m/q + 2
    change 2 * gamma n + m + 3 * (m / q) ≤ n + m / q + 4 at hu
    omega
  · have : NeZero n := ⟨by omega⟩
    have h3 := Nat.prime_three.coprime_iff_not_dvd.mp
      (hc.of_dvd_right (show 3 ∣ 6 by decide)).symm
    have h9 : ¬9 ∣ n := by omega
    obtain ⟨A,hA,hf,ha⟩ := ordinary_lower hc
    have hcov := cover_ordinary ho (by omega) hp hA hf
    rw [ha,bound_of_coprime hc] at hcov
    simp only [coverSize,h15,h9,h3,hs,↓reduceIte]
    omega

end CoprimeOdd
