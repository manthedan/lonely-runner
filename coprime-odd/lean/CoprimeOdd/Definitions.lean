module

public import Mathlib

open Filter Equiv Finset

@[expose] public section

namespace CoprimeOdd

def Symmetric {n : ℕ} (A : Finset (ZMod n)) : Prop := ∀ x ∈ A, -x ∈ A

def triples {n : ℕ} (A : Finset (ZMod n)) : Finset (ZMod n × ZMod n) :=
  (A ×ˢ A).filter fun (x,y) => x+y ∈ A ∧ Nat.Coprime (x.val.gcd y.val) n

def Free {n : ℕ} (A : Finset (ZMod n)) : Prop :=
  ∀ x ∈ A, ∀ y ∈ A, x+y ∈ A → ¬ Nat.Coprime (x.val.gcd y.val) n

def oddPrimes (n : ℕ) := n.primeFactors.erase 2

def secondPrimes (n : ℕ) := n.primeFactors.filter (fun p => p % 3 = 2)

/-- For orders coprime to six, the size of a pulled-back open middle third. -/
def thirdSize (n : ℕ) : ℕ :=
  if h : (secondPrimes n).Nonempty then
    let p := (secondPrimes n).min' h
    n / p * (p / 3 + 1)
  else n / 3

def bound (n : ℕ) : ℕ :=
  if 2 ∣ n then
    if h : (oddPrimes n).Nonempty then n / 2 + n / (2 * (oddPrimes n).min' h)
    else n / 2
  else if 15 ∣ n then n / 3 + 2 * (n / 15)
  else if 9 ∣ n then 4 * (n / 9)
  else if n = 3 then 1
  else if 3 ∣ n then n / 3 + 2 * (n / (3 * (n / 3).minFac))
  else thirdSize n

def Close {n : ℕ} [NeZero n] (A : Finset (ZMod n)) (ε : ℝ) (K : ℕ) : Prop :=
  ∃ (m : ℕ) (_ : 1 < m) (ψ : ZMod n →+ ZMod m), Function.Surjective ψ ∧
    (∀ h : (secondPrimes n).Nonempty, (secondPrimes n).min' h ≤ K →
      m = (secondPrimes n).min' h) ∧
    (m > K ∨ ∃ h : (secondPrimes n).Nonempty, m = (secondPrimes n).min' h) ∧
    let S := univ.filter (fun x => m < 3 * (ψ x).val ∧ 3 * (ψ x).val < 2 * m)
    (((A \ S).card : ℝ) + (S \ A).card ≤ ε * n) ∧
      |(A.card : ℝ) - bound n| ≤ ε * n

def Stability (sparse : Bool) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∀ K : ℕ, ∃ δ : ℝ, 0 < δ ∧ ∃ N : ℕ,
    ∀ (n : ℕ) [NeZero n], N ≤ n → n.Coprime 6 → ∀ A : Finset (ZMod n), Symmetric A →
      (if sparse then ((triples A).card : ℝ) < δ * n^2 else Free A) →
      (bound n : ℝ) ≤ A.card + δ * n → Close A ε K

def Imprimitive.Cell (b : ℕ) (s : Multiset ℕ) : Prop :=
  ∃ u : ℕ, 0 < u ∧ s.sum = u * b ∧ ∀ a ∈ s, 0 < a ∧ u ∣ a

def NormalCover {G : Type*} [Group G] (C : Finset (Subgroup G)) : Prop :=
  (∀ H ∈ C, H ≠ ⊤) ∧ ∀ x : G, ∃ H ∈ C, ∃ g : G, g * x * g⁻¹ ∈ H

noncomputable def gamma (n : ℕ) : ℕ :=
  sInf {k : ℕ | ∃ C : Finset (Subgroup (alternatingGroup (Fin n))), NormalCover C ∧ C.card = k}

def coverSize (n : ℕ) : ℕ :=
  if 15 ∣ n then 4 * (n / 15) + 2
  else if 9 ∣ n then (5 * n + 9) / 18
  else if 3 ∣ n then
    let m := n / 3
    if m.Prime then m - 1 else m - m / m.minFac + 2
  else if (secondPrimes n).Nonempty then (n + 1 - thirdSize n) / 2
  else (n - 1) / 3

end CoprimeOdd
