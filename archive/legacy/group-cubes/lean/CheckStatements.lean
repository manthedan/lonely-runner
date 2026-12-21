module

import Challenge

/-! A statement-only audit. Check all quantified types and independently test the
definitions, with only the challenge and its Mathlib dependencies available. -/
namespace StatementAudit
open Finset GroupCubes
universe u

#check (five_eighths_containment : ∀ {G : Type u} [AddCommGroup G] [Fintype G],
  CyclicSylowTwo G → ¬3 ∣ Fintype.card G → ∀ A : Finset G, CubeFree A →
  1000 * A.card ≥ 624 * Fintype.card G → 8 ∣ Fintype.card G ∧ A ⊆ extremal G)

#check (density_gap : ∀ {G : Type u} [AddCommGroup G] [Fintype G],
  CyclicSylowTwo G → ¬3 ∣ Fintype.card G → ¬8 ∣ Fintype.card G → ∀ A : Finset G,
  CubeFree A → 1000 * A.card < 624 * Fintype.card G)

#check (five_eighths_sharp : ∀ {G : Type u} [AddCommGroup G] [Fintype G],
  CyclicSylowTwo G → 8 ∣ Fintype.card G →
  CubeFree (extremal G) ∧ 8 * (extremal G).card = 5 * Fintype.card G)

#check (five_eighths_bound : ∀ {G : Type u} [AddCommGroup G] [Fintype G],
  CyclicSylowTwo G → ¬3 ∣ Fintype.card G → ∀ A : Finset G, CubeFree A →
  8 * A.card ≤ 5 * Fintype.card G)

#check (five_eighths_maximum : ∀ {G : Type u} [AddCommGroup G] [Fintype G],
  CyclicSylowTwo G → ¬3 ∣ Fintype.card G → 8 ∣ Fintype.card G →
  IsGreatest {n : ℕ | ∃ A : Finset G, CubeFree A ∧ A.card = n} (5 * Fintype.card G / 8))

#check (five_eighths_unique : ∀ {G : Type u} [AddCommGroup G] [Fintype G],
  CyclicSylowTwo G → ¬3 ∣ Fintype.card G → 8 ∣ Fintype.card G → ∀ A : Finset G,
  (CubeFree A ∧ 8 * A.card = 5 * Fintype.card G) ↔ A = extremal G)

#check (two_thirds_bound : ∀ {G : Type u} [AddCommGroup G] [Fintype G],
  CyclicSylowTwo G → ∀ A : Finset G, CubeFree A → 3 * A.card ≤ 2 * Fintype.card G)

#check (two_thirds_sharp : ∀ {G : Type u} [AddCommGroup G] [Fintype G],
  3 ∣ Fintype.card G → ∃ f : G →+ ZMod 3, Function.Surjective f ∧
  CubeFree (nonzero f) ∧ 3 * (nonzero f).card = 2 * Fintype.card G)

#check (two_thirds_containment : ∀ {G : Type u} [AddCommGroup G] [Fintype G],
  CyclicSylowTwo G → ∀ A : Finset G, CubeFree A → 3000 * A.card ≥ 1997 * Fintype.card G →
  ∃ f : G →+ ZMod 3, Function.Surjective f ∧ A ⊆ nonzero f)

#check (two_thirds_equality : ∀ {G : Type u} [AddCommGroup G] [Fintype G],
  CyclicSylowTwo G → ∀ A : Finset G,
  (CubeFree A ∧ 3 * A.card = 2 * Fintype.card G) ↔
    ∃ f : G →+ ZMod 3, Function.Surjective f ∧ A = nonzero f)

#check (three_quarters_bound : ∀ {G : Type u} [AddCommGroup G] [Fintype G],
  ∀ A : Finset G, CubeFree A → 4 * A.card ≤ 3 * Fintype.card G)

#check (three_quarters_sharp : ∀ {G : Type u} [AddCommGroup G] [Fintype G],
  ¬CyclicSylowTwo G → ∃ f : G →+ ZMod 2 × ZMod 2, Function.Surjective f ∧
  CubeFree (nonzero f) ∧ 4 * (nonzero f).card = 3 * Fintype.card G)

#check (three_quarters_containment : ∀ {G : Type u} [AddCommGroup G] [Fintype G],
  ∀ A : Finset G, CubeFree A → 1000 * A.card ≥ 749 * Fintype.card G →
  ∃ f : G →+ ZMod 2 × ZMod 2, Function.Surjective f ∧ A ⊆ nonzero f)

#check (three_quarters_equality : ∀ {G : Type u} [AddCommGroup G] [Fintype G],
  ∀ A : Finset G, (CubeFree A ∧ 4 * A.card = 3 * Fintype.card G) ↔
    ∃ f : G →+ ZMod 2 × ZMod 2, Function.Surjective f ∧ A = nonzero f)

variable {G : Type*} [AddCommGroup G] [Fintype G]

example (A : Finset G) : CubeFree A ↔ ¬ ∃ x y z : G,
    x ∈ A ∧ y ∈ A ∧ z ∈ A ∧ x+y ∈ A ∧ x+z ∈ A ∧ y+z ∈ A ∧ x+y+z ∈ A := by
  simp only [CubeFree, not_exists, not_and]

example (x : G) (n : ℕ) : x ∈ multiples G n ↔ ∃ y : G, n • y = x := Iff.rfl

example {Q : Type*} [AddCommGroup Q] (f : G →+ Q) (x : G) :
    x ∈ nonzero f ↔ x ∉ f.ker := by simp [nonzero]

-- Check the additive order-and-index formulation against Mathlib’s Sylow type.
example : CyclicSylowTwo G ↔ ∀ P : Sylow 2 (Multiplicative G), IsCyclic P := by
  constructor
  · intro h P
    apply isAddCyclic_additive_iff.mp
    have hc := IsPGroup.iff_card.mp P.isPGroup
    exact h (AddSubgroup.toSubgroup.symm P) hc P.not_dvd_index
  · intro h P hc hi
    have hp : IsPGroup 2 (AddSubgroup.toSubgroup P) := IsPGroup.iff_card.mpr hc
    exact isAddCyclic_additive_iff.mpr (h (hp.toSylow hi))

example (n : ℕ) [NeZero n] : CyclicSylowTwo (ZMod n) := by
  intro _ _ _
  infer_instance

-- All three generators can coincide. The triple sum of 3 in Z/8 wraps to 1.
example : ¬CubeFree ({1, 3, 6} : Finset (ZMod 8)) :=
  fun h => h 3 3 3 (by decide) (by decide) (by decide) (by decide) (by decide)
    (by decide) (by decide)

-- A proper subgroup can contain all seven sums.
example : ¬CubeFree ({2, 4, 6} : Finset (ZMod 8)) :=
  fun h => h 2 2 2 (by decide) (by decide) (by decide) (by decide) (by decide)
    (by decide) (by decide)

example : extremal (ZMod 8) = {1, 3, 4, 5, 7} := by
  ext x
  simp only [extremal, mem_filter, mem_univ, true_and, multiples, AddMonoidHom.mem_range,
    nsmulAddMonoidHom_apply]
  revert x
  decide +kernel

example : CubeFree ({1, 3, 4, 5, 7} : Finset (ZMod 8)) := by
  unfold CubeFree
  decide +kernel

end StatementAudit
