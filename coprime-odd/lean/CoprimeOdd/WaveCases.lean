module

public import CoprimeOdd.ThirdsThree
public import CoprimeOdd.Comparison

/-! Families discharged by the refined exceptional-set counts. -/

@[expose] public section
namespace CoprimeOdd
open Finset

def ThirdsCases (n : ℕ) : Prop :=
  (n.primeFactors.erase 3).card ≤ 2 ∨
  (¬9 ∣ n ∧ (n.primeFactors.erase 3).card ≤ 3) ∨
  (∃ p ∈ n.primeFactors.erase 3,
    (p+2) * (∑ r ∈ (n.primeFactors.erase 3).erase p, n / (3*r)) ≤ p * (n / (3*p))) ∨
  n / 3 + (n / 3) / (n / 3).minFac + 3 *
    (∑ p ∈ n.primeFactors.erase 3, ∑ r ∈ (n.primeFactors.erase 3).filter (p < ·),
      n / (3 * (p*r))) ≤ bound n

def ComparisonCases (n : ℕ) : Prop :=
  (5 ∣ n ∧ n.primeFactors.erase 5 = {7}) ∨
    ∃ p ∈ secondPrimes n, 2 * (∑ q ∈ n.primeFactors.erase p, n/q) ≤ n/p

variable {n : ℕ} [NeZero n] {A : Finset (ZMod n)}

theorem thirds_cases_upper (hd : 3 ∣ n) (hc : ThirdsCases n)
    (hs : Symmetric A) (hf : Free A) : A.card ≤ bound n := by
  rcases hc with h|⟨h9,h⟩|⟨p,hp,h⟩|h
  · exact thirds_two_upper hd h hs hf
  · exact thirds_three_upper hd h9 h hs hf
  · exact thirds_tail_upper hd hp h hs hf
  · exact thirds_pairs_upper hd h hs hf

theorem comparison_cases_upper (hn : n.Coprime 6) (hc : ComparisonCases n)
    (hs : Symmetric A) (hf : Free A) : A.card ≤ bound n := by
  rcases hc with ⟨hd,h⟩|⟨p,hp,h⟩
  · exact five_seven_upper hn hd h hs hf
  · exact comparison_upper hn hp h hs hf

end CoprimeOdd
