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
public import UniformCount.SelectionPlane
public import UniformCount.SecondCount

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
`normalized_case` and `planar_case` close the terminal planar branch
using a finite mesh, the first positive level and the packet bound.
`Columns.supported_plane` proves the rank-two selection theorem.
`Columns.critical_five` uses the eight-direction bound. Its low-cost
site also gives `Columns.short_transfer` and `plane_large` directly.
`Columns.eight_failure` preserves integer support while reducing
the remaining problem to at most eight columns of rational weight.
`Columns.critical_four` reduces the four-mark step to smaller cases.
`Columns.critical_one` combines uniqueness of supported sites on a
proper face with four-point reflection and determinant descent.
`two_asymptotic` and `double_asymptotic` give the count at m = 2
and the Davenport asymptotic at q = 2. The remaining cases have
lattice characters by `Columns.Tight.descends_two` and
`Columns.Tight.descends_three`. At m = 3, `Columns.Tight.reduce_three`
reduces the cyclic order to three. At prime order,
`Columns.Tight.prime_pair` produces a dependent pair.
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

theorem projectionInput_of_small_critical
    (s : ∀ k : ℕ, 2 ≤ k → k ≤ 3 → Columns.Critical k) : ProjectionInput :=
  projectionInput_of_plane fun _ hm _ =>
    plane_of_selection hm (Columns.selection_of_three (by omega) fun k hk hl => by
      rcases eq_or_lt_of_le hk with he|he
      · rw [← he]; exact Columns.critical_one
      exact s k he hl)

theorem projectionInput_of_bounded
    (s : ∀ m : ℕ, 3 ≤ m → m ≤ 4 → Columns.BoundedSelection m) : ProjectionInput :=
  projectionInput_of_small_critical fun k hk _ => Columns.critical_of_bounded s k (by omega)

theorem projectionInput_of_small_planes
    (h : ∀ m : ℕ, 3 ≤ m → m ≤ 5 → PlaneCase m) : ProjectionInput :=
  projectionInput_of_plane fun m hm _ => by
    by_cases he : m = 2
    · subst m; exact plane_two
    rcases le_or_gt m 5 with hl|hl
    · exact h m (by omega) hl
    exact plane_large hl

theorem kernel_sums_exact_sequence_of_projection
    (h : ∀ m : ℕ, 2 ≤ m → m < 2 * 10^114 → PlaneCase m)
    (ε : ℝ) (hε : 0 < ε) :
    ∃ N : ℕ, ∀ n ≥ N, ∀ m : ℕ, 1 ≤ m → CountAt n m ε :=
  count_asymptotic (projectionInput_of_plane h).exclusion ε hε

theorem davenport_uniform_asymptotic_of_projection
    (h : ∀ m : ℕ, 2 ≤ m → m < 2 * 10^114 → PlaneCase m)
    (ε : ℝ) (hε : 0 < ε) :
    ∃ N : ℕ, ∀ n ≥ N, ∀ q : ℕ, 1 ≤ q →
      (n : ℝ) * q + 2 * n - 2 ≤ (davenport (ZMod n × ZMod n × ZMod (n*q)) : ℝ) ∧
      (davenport (ZMod n × ZMod n × ZMod (n*q)) : ℝ) ≤ (n : ℝ) * q + 2*n - 2 + ε*n :=
  uniform_davenport (projectionInput_of_plane h).exclusion ε hε

end UniformCount
