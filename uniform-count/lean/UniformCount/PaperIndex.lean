module

public import UniformCount.Divisor
public import UniformCount.Sharp
public import UniformCount.Shift
public import UniformCount.Sections
public import UniformCount.PoolBound
public import UniformCount.RowReduction
public import UniformCount.PlanarSlices
public import UniformCount.FullRank
public import UniformCount.LiftConcentration

/-!
# Proof map and remaining input

* Sharpness and the lower bound follow from `sharp`, `lower_bound`, `real_lower`.
* Groups §1 uses `delete_step`, `aperiodic`, `residual_marks`, `power_step`.
* Groups (1) is `plane_packs` and `box_packs`. For prime-power cubes use
  `cube_factors`, `subgroup_packing_data`, `subgroup_density` and `Packs.marks`.
* Projection §3 is `Switch.pool_bound` given labeled covering pools and a
  fillable site. §§4–5 use `digit_growth`, `pool_test`, `row_or_descent` and
  `first_projection`. The latter completes the dimension-zero stage.
* Limits §6 uses `lift_concentration` and `full_rank_round`. For §7 use
  `interval_cosets` and `planar_slices`. The lattice results proved here
  include `supported_line` and `translated_plane_long`.
* Limits §9 uses `composite_zero_strong`, `advance`, `uniform_powers`.
* Theorem 2 reduces to `ProjectionInput` by `count_asymptotic`. Theorem 1
  follows by `davenport_of_count` and `uniform_davenport`.

The divisor argument (`large_divisor`, `block_descent`, `count_transfer`)
allows the remaining projection proof to work at prime powers alone.
`carry_polynomial` and `prime_count` dispose of q = p even for nonsplit
extensions.

`projectionInput_of_row` reduces the original input to `RowCase`. Open:
assemble higher stages from class exchanges, including lattice incidence
and filling, prove the general supported selection and planar counts, and
complete the full-rank and moving-lattice limit arguments.
-/

public section
namespace UniformCount

/-- The cutoff for each fixed m may depend on m and ε only. -/
structure ProjectionInput : Prop where
  exclusion : ∀ m : ℕ, 2 ≤ m → m < 2 * 10^114 → ProjectionCase m

theorem projectionInput_of_row (h : ∀ m : ℕ, 2 ≤ m → m < 2 * 10^114 → RowCase m) :
    ProjectionInput := ⟨fun m hm hb => projection_of_row hm (h m hm hb)⟩

end UniformCount
