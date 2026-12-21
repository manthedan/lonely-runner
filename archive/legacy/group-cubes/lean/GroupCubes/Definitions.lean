module

public import Mathlib.GroupTheory.Index
public import Mathlib.Data.ZMod.Basic
public import Mathlib.Data.Fintype.Card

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

end GroupCubes
