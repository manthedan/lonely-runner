module

public import OddCubes.AdditiveMain
public import OddCubes.Transitive
public import OddCubes.Upper

/-! The outstanding hypotheses of the lower bound are explicit. In particular
the proof is conditional on removal, profile construction and a structural result. -/

@[expose] public section
open Filter Equiv
namespace OddCubes

/-- Conditional form of the headline result with the three missing inputs. -/
theorem liminf_of_inputs (hr : UniformRemoval) (hp : ProfileConstruction)
    (hc : TransitiveTypes) :
    (∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, Odd n →
      (1 / 6 - ε) * (n : ℝ) ≤ gamma (Perm (Fin n))) ∧
    (∀ ε : ℝ, 0 < ε → ∃ᶠ n : ℕ in atTop, Odd n ∧
      (gamma (Perm (Fin n)) : ℝ) ≤ (1 / 6 + ε) * n) :=
  ⟨odd_symmetric_lower (density_of_profiles hr hp)
    (exceptional_small_of_sdiff_bound hc.count), odd_symmetric_upper⟩

end OddCubes
