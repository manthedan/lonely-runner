module

public import OddCubes.Reduction
public import OddCubes.Sharp

/-!
# Four cycles and the lower limit for symmetric groups of odd degree

All names below are relative to `OddCubes`. The three italicized inputs are
propositions whose proofs are missing. The two headline theorems remain open.

* Introduction. `Symmetric`, `cubes`, `NormalCover`, `gamma` and `sharp_example`
  give the definitions and equality example. `density_of_profiles` and
  `liminf_of_inputs` give the two reductions.
* §1, Lemma 1. `Profile.triple` is (1). See `shifts_neg`, `Profile.mem_shifts`,
  `Profile.shifts_sum_free`, `exists_threshold`, `Profile.support_bound`,
  `sum_free_two_fifths`. `Kneser.kneser` is the addition theorem for finite
  abelian groups, with `Kneser.period` the full translation stabilizer.
* §2, Lemma 2. `Tail.tail_bound`, `Tail.mask_bound`, `Tail.fifth_power_bound`
  and `Tail.stopping_margin` cover the numerical checks. `sieve`,
  `Eligible.mask_count`, `Eligible.reciprocal_loss`, `Eligible.power_loss`,
  `Eligible.density`, `eligibleClasses_density` and `eligible_row_bound`
  supply the counting and unit estimates.
* §3. `link_count`, `bad_links_bound`, `UniformRemoval.clean`,
  `eligible_gcd_mul` (2), `stopping`, `unmarked_cost`. The analytic input
  *UniformRemoval* is the common-set special case of primitive-removal.md.
* §4, Lemma 3. `crt_prefix_holes`, `profile_weight_sums`, `linkProfile_mean`
  (3), `row_kneser`, `exists_lift_matching`, `three_row_rounding`,
  `profile_triple_bound`, `assemble_profile`, `Profile.shifts_card` (5).
  The missing-edge estimate (4) is an input to `LiftWeights`.
* §5, Lemma 4. `hole_pair_count`, `double_hole_count`, `earlier_pair_bound`,
  `EarlierWeights.row_bound`, `earlier_mem_shifts`. The construction of the
  rows and refined hole estimates from actual links in §§4–5 remains open
  in *ProfileConstruction*.
* §6. `Marking.periodic_count`, `Marking.LocalTests.extract`,
  `Marking.LocalTests.marked_bound`, `unmarked_bound`, `profiles_unmarked`.
* §7. `gamma_perm_attained`, `NormalCover.exists_symmetric`, `exists_four_cycles`,
  `NormalCover.exists_symmetric_cubes_subset`, `card_cellCandidates`,
  `rectangular_cells`, `card_oneOrRepeated`, `exceptional_small_of_sdiff_bound`,
  `odd_symmetric_lower`. The remaining structural input *TransitiveTypes*
  concerns proper transitive subgroups and corresponds to the use of
  Eberhard–Mellon Lemmas 3.1–3.2. `common_divisor_subgroup`, `partition_cases`,
  `upper_cover`, `sparse_degrees` and `odd_symmetric_upper` prove the upper
  half unconditionally.
-/
