module

public import Mathlib

open Filter Equiv Finset

@[expose] public section

namespace OddNormalCoverings

def triples {n : ℕ} (A : Finset (ZMod n)) : Finset (ZMod n × ZMod n) :=
  (A ×ˢ A).filter fun (x,y) => x+y ∈ A ∧ Nat.Coprime (x.val.gcd y.val) n

def Free {n : ℕ} (A : Finset (ZMod n)) : Prop :=
  ∀ x ∈ A, ∀ y ∈ A, x+y ∈ A → ¬ Nat.Coprime (x.val.gcd y.val) n

def multiples (n p : ℕ) [NeZero n] := univ.filter fun x : ZMod n => p ∣ x.val

def NormalCover {G : Type*} [Group G] (C : Finset (Subgroup G)) : Prop :=
  (∀ H ∈ C, H ≠ ⊤) ∧ ∀ x : G, ∃ H ∈ C, ∃ g : G, g * x * g⁻¹ ∈ H

noncomputable def gamma (n : ℕ) : ℕ :=
  sInf {k : ℕ | ∃ C : Finset (Subgroup (alternatingGroup (Fin n))), NormalCover C ∧ C.card = k}

/-! ## Unconditional results -/

theorem odd_bound (n : ℕ) [NeZero n] (ho : Odd n) (A : Finset (ZMod n)) (hf : Free A) :
    15 * A.card ≤ 7 * n := by sorry

theorem odd_equality (n : ℕ) [NeZero n] (ho : Odd n) (A : Finset (ZMod n)) :
    Free A ∧ 15 * A.card = 7 * n ↔
      15 ∣ n ∧ A = multiples n 3 ∪ multiples n 5 := by sorry

theorem odd_sparse (ε : ℝ) (hε : 0 < ε) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ (n : ℕ) [NeZero n], Odd n → ∀ A : Finset (ZMod n),
      ((triples A).card : ℝ) ≤ δ * n^2 →
      (A.card : ℝ) ≤ (7 / 15 + ε) * n := by sorry

theorem alternating_upper (n : ℕ) (ho : Odd n) (hd : 15 ∣ n) :
    15 * gamma n ≤ 4 * n + 30 := by sorry

theorem alternating_upper_frequently (ε : ℝ) (hε : 0 < ε) :
    ∃ᶠ n : ℕ in atTop, Odd n ∧ (gamma n : ℝ) ≤ (4 / 15 + ε) * n := by sorry

/-! ## Conditional result -/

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

theorem alternating_liminf (classification : PrimitiveTypes) :
    liminf (fun n : ℕ => (gamma n : ℝ) / n) (atTop ⊓ 𝓟 {n : ℕ | Odd n}) = 4 / 15 := by sorry

end OddNormalCoverings
