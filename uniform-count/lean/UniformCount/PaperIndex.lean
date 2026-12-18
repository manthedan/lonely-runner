module

public import UniformCount.Divisor
public import UniformCount.Sharp
public import UniformCount.Shift
public import UniformCount.Sections

/-!
# Proof map and remaining input

* Sharpness and the lower bound follow from `sharp`, `lower_bound`, `real_lower`.
* Groups §1 uses `delete_step`, `aperiodic`, `residual_marks`, `power_step`.
* Projection §3 uses `shift_growth` and `section_exponent` once the
  disjoint configurations and lifts exist.
* Limits §9 uses `composite_zero_strong`, `advance`, `uniform_powers`.
* Theorem 2 reduces to `ProjectionInput` by `count_asymptotic`. Theorem 1
  follows by `davenport_of_count` and `uniform_davenport`.

The divisor argument (`large_divisor`, `block_descent`, `count_transfer`)
allows the remaining projection proof to work at prime powers alone.
`carry_polynomial` and `prime_count` dispose of q = p even for nonsplit
extensions.

Wave 2 still needs the small-subgroup bounds, projection and exchange
construction, the supported selection theorem and translated planar count,
and the full-rank and planar limit arguments.
-/

public section
namespace UniformCount

/-- The cutoff for each fixed m may depend on m and ε only. -/
structure ProjectionInput : Prop where
  exclusion : ∀ m : ℕ, 2 ≤ m → m < 2 * 10^114 → ProjectionCase m

end UniformCount
