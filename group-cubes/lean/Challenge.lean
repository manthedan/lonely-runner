module

public import Mathlib.GroupTheory.Index
public import Mathlib.Data.ZMod.Basic
public import Mathlib.Data.Fintype.Card
public import Mathlib.GroupTheory.Nilpotent
public import Mathlib.GroupTheory.SpecificGroups.Cyclic
public import Mathlib.Tactic

/-! Public definitions for projective three-cubes. -/

@[expose] public section
namespace GroupCubes

variable (G : Type*) [groupG : AddCommGroup G]

/-- Every Sylow 2-subgroup (a subgroup of 2-power order and odd index) is cyclic. -/
def CyclicSylowTwo : Prop :=
  ∀ P : AddSubgroup G, (∃ k : ℕ, Nat.card P = 2 ^ k) → ¬ 2 ∣ P.index → IsAddCyclic P

/-- The image of multiplication by n. -/
def multiples (n : ℕ) : AddSubgroup G := (nsmulAddMonoidHom n).range

/-- The two allowed layers, the odd elements and the quadruples that are not octuples. -/
noncomputable def extremal [finiteG : Fintype G] : Finset G := by
  classical
  exact Finset.univ.filter fun x =>
    x ∉ multiples G 2 ∨ (x ∈ multiples G 4 ∧ x ∉ multiples G 8)

variable {G}

/-- The generators and their seven nonempty subset sums may repeat. -/
def CubeFree (A : Finset G) : Prop :=
  ∀ x y z : G, x ∈ A → y ∈ A → z ∈ A → x + y ∈ A → x + z ∈ A →
    y + z ∈ A → x + y + z ∈ A → False

/-- The complement of the kernel of a homomorphism. -/
noncomputable def nonzero {Q : Type*} [groupQ : AddCommGroup Q] [finiteG : Fintype G]
    (φ : G →+ Q) : Finset G := by
  classical
  exact Finset.univ.filter fun x => φ x ≠ 0

open Finset
variable [finiteG : Fintype G]

/-- Rigidity within one thousandth of five eighths. -/
theorem five_eighths_containment (h₂ : CyclicSylowTwo G) (h₃ : ¬ 3 ∣ Fintype.card G)
    (A : Finset G) (h : CubeFree A) (hd : 624 * Fintype.card G ≤ 1000 * #A) :
    8 ∣ Fintype.card G ∧ A ⊆ extremal G := by
  sorry

/-- Strict gap when the displayed construction is unavailable. -/
theorem density_gap (h₂ : CyclicSylowTwo G) (h₃ : ¬ 3 ∣ Fintype.card G)
    (h₈ : ¬ 8 ∣ Fintype.card G) (A : Finset G) (h : CubeFree A) :
    1000 * #A < 624 * Fintype.card G := by
  sorry

/-- The construction itself does not need the restriction on three. -/
theorem five_eighths_sharp (h₂ : CyclicSylowTwo G) (h₈ : 8 ∣ Fintype.card G) :
    CubeFree (extremal G) ∧ 8 * #(extremal G) = 5 * Fintype.card G := by
  sorry

theorem five_eighths_bound (h₂ : CyclicSylowTwo G) (h₃ : ¬ 3 ∣ Fintype.card G)
    (A : Finset G) (h : CubeFree A) : 8 * #A ≤ 5 * Fintype.card G := by
  sorry

/-- The greatest possible cardinality when the order is divisible by eight. -/
theorem five_eighths_maximum (h₂ : CyclicSylowTwo G) (h₃ : ¬ 3 ∣ Fintype.card G)
    (h₈ : 8 ∣ Fintype.card G) :
    IsGreatest {n : ℕ | ∃ A : Finset G, CubeFree A ∧ #A = n} (5 * Fintype.card G / 8) := by
  sorry

theorem five_eighths_unique (h₂ : CyclicSylowTwo G) (h₃ : ¬ 3 ∣ Fintype.card G)
    (h₈ : 8 ∣ Fintype.card G) (A : Finset G) :
    (CubeFree A ∧ 8 * #A = 5 * Fintype.card G) ↔ A = extremal G := by
  sorry

theorem two_thirds_bound (h₂ : CyclicSylowTwo G) (A : Finset G) (h : CubeFree A) :
    3 * #A ≤ 2 * Fintype.card G := by
  sorry

theorem two_thirds_sharp (h₃ : 3 ∣ Fintype.card G) :
    ∃ φ : G →+ ZMod 3, Function.Surjective φ ∧ CubeFree (nonzero φ) ∧
      3 * #(nonzero φ) = 2 * Fintype.card G := by
  sorry

/-- The threshold 1997/3000 equals two thirds minus one thousandth. -/
theorem two_thirds_containment (h₂ : CyclicSylowTwo G) (A : Finset G) (h : CubeFree A)
    (hd : 1997 * Fintype.card G ≤ 3000 * #A) :
    ∃ φ : G →+ ZMod 3, Function.Surjective φ ∧ A ⊆ nonzero φ := by
  sorry

theorem two_thirds_equality (h₂ : CyclicSylowTwo G) (A : Finset G) :
    (CubeFree A ∧ 3 * #A = 2 * Fintype.card G) ↔
      ∃ φ : G →+ ZMod 3, Function.Surjective φ ∧ A = nonzero φ := by
  sorry

theorem three_quarters_bound (A : Finset G) (h : CubeFree A) :
    4 * #A ≤ 3 * Fintype.card G := by
  sorry

theorem three_quarters_sharp (h₂ : ¬ CyclicSylowTwo G) :
    ∃ φ : G →+ ZMod 2 × ZMod 2, Function.Surjective φ ∧ CubeFree (nonzero φ) ∧
      4 * #(nonzero φ) = 3 * Fintype.card G := by
  sorry

theorem three_quarters_containment (A : Finset G) (h : CubeFree A)
    (hd : 749 * Fintype.card G ≤ 1000 * #A) :
    ∃ φ : G →+ ZMod 2 × ZMod 2, Function.Surjective φ ∧ A ⊆ nonzero φ := by
  sorry

theorem three_quarters_equality (A : Finset G) :
    (CubeFree A ∧ 4 * #A = 3 * Fintype.card G) ↔
      ∃ φ : G →+ ZMod 2 × ZMod 2, Function.Surjective φ ∧ A = nonzero φ := by
  sorry

end GroupCubes
