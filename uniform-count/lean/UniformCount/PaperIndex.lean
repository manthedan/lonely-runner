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
public import UniformCount.Horizontal
public import UniformCount.SiteFill
public import UniformCount.FullTransfer
public import UniformCount.PlaneLimits
public import UniformCount.Survival
public import UniformCount.PlaneReduction
public import UniformCount.SelectionReduction
public import UniformCount.NormalizedCase
public import UniformCount.BoundaryGrowth
public import UniformCount.ShortSlices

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

`projectionInput_of_plane` reduces the original input to `PlaneCase`.
`second_projection` finishes dimension one via `Row.upgrade`. In arbitrary
dimension `Columns.projected` factors through the column lattice,
`Columns.incidence` records marks, and `Columns.round_fibre` and
`Columns.realize_site` give the filling argument. `Columns.plane_span`
proves (2) in dimension two. `plane_line`, `plane_zero` and
`Columns.survival` give finite estimates in §§7–8. `Columns.full_transfer`
handles Limits §6 assuming `Columns.Selection`. `horizontal` implements
the final packet step of §8. `third_split` finishes dimension
two. `plane_of_planar` combines its alternatives. `Width.normalize`
establishes the moving-lattice estimate in integer coordinates.
`Columns.planar_width` applies it to the actual classes and quotient.
`planar_of_normalized` leaves only the bounded first moment case.
`Columns.supported_moment` and `Columns.parity_compression` are inputs
to selection. `translated_plane_short` counts
partial runs, and `Levels.pointed`, `Levels.shortening` and
`Levels.packet_gap` give boundary implications. The remaining selection
cases and the planar exclusion are explicit below.
-/

public section
namespace UniformCount

/-- The cutoff for each fixed m may depend on m and ε only. -/
structure ProjectionInput : Prop where
  exclusion : ∀ m : ℕ, 2 ≤ m → m < 2 * 10^114 → ProjectionCase m

theorem projectionInput_of_row (h : ∀ m : ℕ, 2 ≤ m → m < 2 * 10^114 → RowCase m) :
    ProjectionInput := ⟨fun m hm hb => projection_of_row hm (h m hm hb)⟩

theorem projectionInput_of_plane (h : ∀ m : ℕ, 2 ≤ m → m < 2 * 10^114 → PlaneCase m) :
    ProjectionInput := ⟨fun m hm hb => projection_of_plane hm (h m hm hb)⟩

theorem projectionInput_of_critical
    (s : ∀ k : ℕ, 1 ≤ k → k+1 < 2*10^114 → Columns.Critical k)
    (p : ∀ m : ℕ, 2 ≤ m → m < 2*10^114 → NormalizedCase m) : ProjectionInput :=
  projectionInput_of_plane fun m hm hl =>
    plane_of_planar hm (Columns.selection_of_critical (by omega)
      (fun k hk hkm => s k hk (by omega))) (planar_of_normalized hm (p m hm hl))

end UniformCount
