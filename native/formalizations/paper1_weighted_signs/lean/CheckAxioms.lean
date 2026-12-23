import Paper1WeightedSigns
import Lean.Elab.Command
import Lean.Util.CollectAxioms

#print axioms Paper1Signs.sum_sq_mul_le
#print axioms Paper1Signs.sq_le_influences
#print axioms Paper1Signs.weighted_sq_le
#print axioms Paper1Signs.weighted_sq_le_polynomial
#print axioms Paper1Signs.weighted_sign_inequality_sq
#print axioms Paper1Signs.weighted_sign_inequality_sos
#print axioms Paper1Signs.weighted_sq_le_consecutive
#print axioms Paper1Signs.consecutive_scales_counterexample
#print axioms Paper1Signs.b_eq_fourier
#print axioms Paper1Signs.b_recursion
#print axioms Paper1Signs.b_at_zero
#print axioms Paper1Signs.hasProd_bbar
#print axioms Paper1Signs.b_pos
#print axioms Paper1Signs.b_log_drop'
#print axioms Paper1Signs.b_int
#print axioms Paper1Signs.moment_matching
#print axioms Paper1Signs.moment_matching_signs
#print axioms Paper1Signs.log_drop
#print axioms Paper1Signs.tendsto_divided_poisson
#print axioms Paper1Signs.integral_sin_sq_div
#print axioms Paper1Signs.integral_log_cos_div
#print axioms Paper1Signs.dilation
#print axioms Paper1Signs.dilation_proposition
#print axioms Paper1Signs.abs_b_le_moment
#print axioms Paper1Signs.pattern_conditional
#print axioms Paper1Signs.patternPoly_pos
#print axioms Paper1Signs.patternPoly_tail
#print axioms Paper1Signs.patternPoly_truncated
#print axioms Paper1Signs.weightedTotalDegree_interp_le
#print axioms Paper1Signs.integral_density_interp
#print axioms Paper1Signs.weighted_sign_inequality_explicit
#print axioms Paper1Signs.weighted_sign_inequality
#print axioms Paper1Signs.weighted_sign_inequality_polynomial
#print axioms Paper1Signs.lt_dStar_of_measure
#print axioms Paper1Signs.free_moment
#print axioms Paper1Signs.quarterLaw_support
#print axioms Paper1Signs.quarterLaw_moment
#print axioms Paper1Signs.quarterLaw_integral
#print axioms Paper1Signs.four_le_dStar_six
#print axioms Paper1Signs.four_le_dStar_six_zero
#print axioms Paper1Signs.sum_mul_gker
#print axioms Paper1Signs.sum_abs_gker_le
#print axioms Paper1Signs.sum_ec_mul_dyK
#print axioms Paper1Signs.sum_ec_mul_gker
#print axioms Paper1Signs.sum_abs_gker_grid
#print axioms Paper1Signs.sign_tilt
#print axioms Paper1Signs.randomization
#print axioms Paper1Signs.GridTrig.weight_le
#print axioms Paper1Signs.GridTrig.reproduce
#print axioms Paper1Signs.tilt_bound
#print axioms Paper1Signs.tilt_bound_bootstrap
#print axioms Paper1Signs.growth
#print axioms Paper1Signs.natDegree_genPoly_le
#print axioms Paper1Signs.gen_eq_psi
#print axioms Paper1Signs.gen_bounds
#print axioms Paper1Signs.abs_psi_le
#print axioms Paper1Signs.le_psi
#print axioms Paper1Signs.abs_eval_le_pow
#print axioms Paper1Signs.integral_beta
#print axioms Paper1Signs.two_fifths_le
#print axioms Paper1Signs.gam_averaging
#print axioms Paper1Signs.gam_eq_integral
#print axioms Paper1Signs.supportFunctional_im
#print axioms Paper1Signs.supportFunctional_ge
#print axioms Paper1Signs.integral_nonpos_of_positivity
#print axioms Paper1Signs.exists_cubature
#print axioms Paper1Signs.isCompact_convexHull
#print axioms Paper1Signs.degree_mul_scales_le
#print axioms Paper1Signs.succ_le_dStar
#print axioms Paper1Signs.dStar_lower_bound_floor
#print axioms Paper1Signs.dStar_lower_bound
#print axioms Paper1Signs.degree_gt_of_isTest
#print axioms Paper1Signs.hyperplane_cubature_finite
#print axioms Paper1Signs.hyperplane_cubature
#print axioms Paper1Signs.measure_of_cubature
#print axioms Paper1Signs.lt_dStar_iff
#print axioms Paper1Signs.dStar_mono_radii
#print axioms Paper1Signs.dStar_zero_le_succ
#print axioms Paper1Signs.dStar_zero_le_self
#print axioms Paper1Signs.dStar_lt_top
#print axioms Paper1Signs.exists_isTest_dStar
#print axioms Paper1Signs.supportFunctional_eq_integral
#print axioms Paper1Signs.deleted_char
#print axioms Paper1Signs.factorial_mul_supportFunctional
#print axioms Paper1Signs.positivity_of_measure
#print axioms Paper1Signs.criterion
#print axioms Paper1Signs.criterion_supplement
#print axioms Paper1Signs.gridWeight_nonneg
#print axioms Paper1Signs.sum_gridWeight_mul_choose
#print axioms Paper1Signs.sum_gridWeight
#print axioms Paper1Signs.gridLaw_support
#print axioms Paper1Signs.gridLaw_moment
#print axioms Paper1Signs.gridLaw_cubature
#print axioms Paper1Signs.succ_le_dStar_of_grid
#print axioms Paper1Signs.sqrt_le_dStar

/-! Fail unless every declaration of the library uses only the three standard axioms. This file is
not a `module`, so that the private declarations are inspected too. -/
open Lean Elab Command in
run_cmd do
  let env ← getEnv
  let mut n : Nat := 0
  for (mod, i) in env.header.moduleNames.zipIdx do
    if (`Paper1WeightedSigns).isPrefixOf mod then
      for name in env.header.moduleData[i]!.constNames do
        let bad := (← collectAxioms name).filter fun a =>
          !(#[``propext, ``Classical.choice, ``Quot.sound].contains a)
        unless bad.isEmpty do throwError "{name} depends on {bad}"
        n := n + 1
  if n < 100 then throwError "only {n} declarations inspected"
  logInfo m!"{n} declarations, only standard axioms"
