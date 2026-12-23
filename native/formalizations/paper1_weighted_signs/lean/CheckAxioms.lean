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
