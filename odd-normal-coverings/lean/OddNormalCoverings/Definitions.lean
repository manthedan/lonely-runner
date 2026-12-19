module

public import Mathlib

open Filter Equiv Finset

@[expose] public section

namespace OddNormalCoverings

def Symmetric {n : ℕ} (A : Finset (ZMod n)) : Prop := ∀ x ∈ A, -x ∈ A

def triples {n : ℕ} (A : Finset (ZMod n)) : Finset (ZMod n × ZMod n) :=
  (A ×ˢ A).filter fun (x,y) => x+y ∈ A ∧ Nat.Coprime (x.val.gcd y.val) n

def Free {n : ℕ} (A : Finset (ZMod n)) : Prop :=
  ∀ x ∈ A, ∀ y ∈ A, x+y ∈ A → ¬ Nat.Coprime (x.val.gcd y.val) n

def multiples (n p : ℕ) [NeZero n] := univ.filter fun x : ZMod n => p ∣ x.val

def Imprimitive.Cell (b : ℕ) (s : Multiset ℕ) : Prop :=
  ∃ u : ℕ, 0 < u ∧ s.sum = u * b ∧ ∀ a ∈ s, 0 < a ∧ u ∣ a

def NormalCover {G : Type*} [Group G] (C : Finset (Subgroup G)) : Prop :=
  (∀ H ∈ C, H ≠ ⊤) ∧ ∀ x : G, ∃ H ∈ C, ∃ g : G, g * x * g⁻¹ ∈ H

noncomputable def gamma (n : ℕ) : ℕ :=
  sInf {k : ℕ | ∃ C : Finset (Subgroup (alternatingGroup (Fin n))), NormalCover C ∧ C.card = k}

end OddNormalCoverings
