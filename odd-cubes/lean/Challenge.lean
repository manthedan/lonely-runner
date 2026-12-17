module

public import Mathlib

open Filter Equiv

@[expose] public section

namespace OddCubes

/-- Positive representatives strictly below n, closed under reflection. -/
def Symmetric (n : ℕ) (A : Finset ℕ) : Prop :=
  ∀ x ∈ A, 0 < x ∧ x < n ∧ n - x ∈ A

/-- Ordered triples, with repetitions allowed. All sums are in ℕ. -/
def cubes (n : ℕ) (A : Finset ℕ) : Finset (ℕ × ℕ × ℕ) :=
  (A ×ˢ A ×ˢ A).filter fun (x, y, z) =>
    x + y ∈ A ∧ x + z ∈ A ∧ y + z ∈ A ∧ x + y + z ∈ A ∧
    Nat.Coprime (Nat.gcd (Nat.gcd x y) z) n

/-- Uniform positive-density form of the additive theorem. -/
theorem odd_cube_density (ε : ℝ) (hε : 0 < ε) :
    ∃ δ : ℝ, 0 < δ ∧ ∃ N : ℕ, ∀ n : ℕ, N ≤ n → Odd n →
      ∀ A : Finset ℕ, Symmetric n A → (2 / 3 + ε) * (n : ℝ) ≤ A.card →
        δ * (n : ℝ)^3 ≤ (cubes n A).card := by sorry

/-- Equality examples at every positive multiple of three. -/
theorem sharp (n : ℕ) (hn : 0 < n) (h3 : 3 ∣ n) :
    ∃ A : Finset ℕ, Symmetric n A ∧ 3 * A.card = 2 * n ∧ cubes n A = ∅ := by sorry

/-- A family of proper subgroups whose conjugates cover the whole group. -/
def NormalCover {G : Type*} [Group G] (C : Finset (Subgroup G)) : Prop :=
  (∀ H ∈ C, H ≠ ⊤) ∧ ∀ x : G, ∃ H ∈ C, ∃ g : G, g * x * g⁻¹ ∈ H

/-- The minimum is zero by convention when no cover exists. -/
noncomputable def gamma (G : Type*) [Group G] : ℕ :=
  sInf {k : ℕ | ∃ C : Finset (Subgroup G), NormalCover C ∧ C.card = k}

/-- Two-sided ε formulation of the lower limit along odd degrees. -/
theorem odd_symmetric_liminf :
    (∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, Odd n →
      (1 / 6 - ε) * (n : ℝ) ≤ gamma (Perm (Fin n))) ∧
    (∀ ε : ℝ, 0 < ε → ∃ᶠ n : ℕ in atTop, Odd n ∧
      (gamma (Perm (Fin n)) : ℝ) ≤ (1 / 6 + ε) * n) := by sorry

end OddCubes
