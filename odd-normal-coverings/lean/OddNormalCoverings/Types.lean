module

public import OddNormalCoverings.Definitions

@[expose] public section
open Equiv
namespace OddNormalCoverings

def Grouped (n : ℕ) (s : Multiset ℕ) : Prop :=
  ∃ c u v b : ℕ, s = {c,u,v} ∧ 1 < b ∧ b < n ∧ b ∣ n ∧ b ∣ c ∧
    (n-c)/b ∣ u ∧ (n-c)/b ∣ v

def PrimitiveThree (n : ℕ) (s : Multiset ℕ) : Prop :=
  (IsPrimePow n ∧ Odd n ∧ s = {1,(n-1)/2,(n-1)/2}) ∨
  (∃ p : ℕ, p.Prime ∧ Odd p ∧ n = p^2 ∧ s = {1,p-1,p*(p-1)}) ∨
  (∃ q a b : ℕ, IsPrimePow q ∧ 0 < a ∧ 0 < b ∧ Nat.Coprime a b ∧
    n = (q^(a+b)-1)/(q-1) ∧
    s = {(q^a-1)/(q-1),(q^b-1)/(q-1),(q^a-1)*(q^b-1)/(q-1)})

/-- Eberhard–Mellon Lemma 3.2, cases 1–5. Parts include fixed points. -/
def PrimitiveTypes : Prop :=
  ∀ n : ℕ, 36 < n → ∀ H : Subgroup (Perm (Fin n)),
    MulAction.IsPreprimitive H (Fin n) → ¬ alternatingGroup (Fin n) ≤ H →
    ∀ σ ∈ H,
      (∀ x y : ℕ, σ.partition.parts = {x,y} → x.Coprime y →
        (IsPrimePow n ∨ IsPrimePow (n-1)) ∧ σ.partition.parts = {1,n-1}) ∧
      (∀ x y z : ℕ, σ.partition.parts = {x,y,z} → Nat.Coprime (x.gcd y) n →
        PrimitiveThree n σ.partition.parts)

end OddNormalCoverings
