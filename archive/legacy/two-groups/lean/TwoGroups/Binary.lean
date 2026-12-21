module

public import TwoGroups.Layers
public import Mathlib.Algebra.Group.PUnit
public import TwoGroups.Split

/-! Adjoin a new most significant bit. For each direction the elements
with zero at its highest nonzero bit are precisely the smaller endpoints.
The pivot property records closure of these endpoints under multiplication. -/
@[expose] public section
open Finset
namespace TwoGroups
variable {E : Type*} [CommGroup E] [DecidableEq E] [Fintype E]

structure Binary (E : Type*) [CommGroup E] [DecidableEq E] [Fintype E] where
  dim : ℕ
  size : Fintype.card E = 2^dim
  rank : E → ℕ
  bound : ∀ x, rank x < Fintype.card E
  inj : Function.Injective rank
  square : ∀ x : E, x*x = 1
  pivot : ∀ z ≠ 1, ∀ x y, rank x < rank (x*z) → rank y < rank (y*z) →
    rank (x*y) < rank (x*y*z)
  sorted : ∀ A, Initial rank A → schur A = maximum A.card

namespace Binary

def empty : Binary PUnit.{1} where
  dim := 0
  size := by decide
  rank := fun _ => 0
  bound := by intro; decide
  inj := fun _ _ _ => Subsingleton.elim _ _
  square := fun _ => rfl
  pivot := fun z h => (h (Subsingleton.elim z 1)).elim
  sorted := fun A _ => trivial_max (by decide) A

variable (v : Binary E)

def nextRank (x : E × Bit) : ℕ :=
  v.rank x.1 + if x.2 = 1 then 0 else Fintype.card E

theorem new_pivot (a : E) (x : E × Bit) :
    v.nextRank x < v.nextRank (x * (a,high)) ↔ x.2 = 1 := by
  obtain ⟨x,i⟩ := x
  have := v.bound x
  have := v.bound (x*a)
  rcases bit_cases i with rfl | rfl <;>
    simp [nextRank, high_ne, high_sq] <;> omega

theorem old_pivot (a : E) (x : E × Bit) :
    v.nextRank x < v.nextRank (x * (a,1)) ↔ v.rank x.1 < v.rank (x.1*a) := by
  simp [nextRank]

def low : E ↪ E × Bit := ⟨fun x => (x,1), fun _ _ h => congrArg Prod.fst h⟩
omit [CommGroup E] [DecidableEq E] [Fintype E] in
theorem low_apply (x : E) : low x = (x, (1 : Bit)) := rfl

omit [CommGroup E] [DecidableEq E] in
theorem mem_low (x : E × Bit) : x ∈ univ.map low ↔ x.2 = 1 := by
  obtain ⟨x,i⟩ := x
  simp [low_apply, eq_comm]

def extend : Binary (E × Bit) where
  dim := v.dim + 1
  size := by rw [Fintype.card_prod, v.size, pow_succ, show Fintype.card Bit = 2 by decide]
  rank := v.nextRank
  bound := by
    rintro ⟨x,i⟩
    have := v.bound x
    rw [Fintype.card_prod, show Fintype.card Bit = 2 by decide]
    change v.rank x + (if i = 1 then 0 else Fintype.card E) < _
    split <;> omega
  inj := by
    rintro ⟨x,i⟩ ⟨y,j⟩ h
    have bx := v.bound x
    have by' := v.bound y
    rcases bit_cases i with rfl | rfl <;> rcases bit_cases j with rfl | rfl <;>
      simp [nextRank, high_ne] at h ⊢
    · exact v.inj h
    · omega
    · omega
    · exact v.inj h
  square := by
    rintro ⟨x,i⟩
    exact Prod.ext (v.square x) (show i*i = 1 by
      rcases bit_cases i with rfl | rfl <;> simp [high_sq])
  pivot := by
    rintro ⟨a,i⟩ ne x y
    rcases bit_cases i with rfl | rfl
    · simp only [old_pivot, Prod.fst_mul]
      exact v.pivot a (fun h => ne (Prod.ext h rfl)) _ _
    · simp only [new_pivot, Prod.snd_mul]
      intro hx hy
      rw [hx,hy,one_mul]
  sorted := by
    apply layer_step (n := v.dim) _ v.size low (by intros; rfl)
    · simp only [mem_low, Prod.snd_mul]
      intro x hx y hy
      rw [(bit_cases x.2).resolve_left hx, (bit_cases y.2).resolve_left hy, high_sq]
    · intro x hx y
      rw [mem_low] at hx
      have := v.bound y
      simp [nextRank, low_apply, hx]
      omega
    · simpa [Function.comp_def, low_apply, nextRank] using v.sorted
    · rw [Fintype.card_prod, v.size, pow_succ, show Fintype.card Bit = 2 by decide]

end Binary
end TwoGroups
