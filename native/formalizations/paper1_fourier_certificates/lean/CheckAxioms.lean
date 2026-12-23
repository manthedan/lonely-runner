module

import Paper1FourierCertificates
import Lean.Elab.Command
import Lean.Util.CollectAxioms

#print axioms Paper1.gamma_recurrence
#print axioms Paper1.gamma_unique
#print axioms Paper1.averaging
#print axioms Paper1.dStar_le_of_certificate
#print axioms Paper1.dStar_gt_of_cubature
#print axioms Paper1.dStar_mono
#print axioms Paper1.f7_supportSum
#print axioms Paper1.f7_integral
#print axioms Paper1.f7_Lam
#print axioms Paper1.f5_supportSum
#print axioms Paper1.f5_integral
#print axioms Paper1.f5_Lam
#print axioms Paper1.P3_integral
#print axioms Paper1.P3_isTest
#print axioms Paper1.moment_check
#print axioms Paper1.four_le_dStar_six
#print axioms Paper1.dStar_seven_le
#print axioms Paper1.dStar_five_le
#print axioms Paper1.dStar_two
#print axioms Paper1.dStar_three
#print axioms Paper1.dStar_six
#print axioms Paper1.dStar_seven
#print axioms Paper1.dStar_four_five
#print axioms Paper1.Taper.admissible_226
#print axioms Paper1.Taper.lhs_bounds
#print axioms Paper1.Taper.rhs_bounds
#print axioms Paper1.Taper.cost_226
#print axioms Paper1.IsSqm.isTest
#print axioms Paper1.dStar_le_sqm
#print axioms Paper1.Taper.trigSum_integral_sq
#print axioms Paper1.Taper.integral_T_sq
#print axioms Paper1.Taper.integral_U_sq
#print axioms Paper1.Taper.integral_V_sq
#print axioms Paper1.Taper.T_sq_le_R
#print axioms Paper1.Taper.integral_R
#print axioms Paper1.Taper.slabMinR_le_W
#print axioms Paper1.Taper.integral_W_mul_R
#print axioms Paper1.Taper.test_isTest
#print axioms Paper1.Taper.isSqm
#print axioms Paper1.Taper.sqm_le_cost
#print axioms Paper1.Taper.sqm_226_le_111
#print axioms Paper1.dStar_226_le_111
#print axioms Paper1.Taper.Large.criterion
#print axioms Paper1.Taper.Large.sqm_le
#print axioms Paper1.Taper.eventually_large
#print axioms Paper1.sqm_upper_nat
#print axioms Paper1.sqm_upper_asymptotic
#print axioms Paper1.dStar_upper_asymptotic
#print axioms Paper1.integral_norm_sq_charSum
#print axioms Paper1.integral_pin_le
#print axioms Paper1.IsSqm.sum_pin_le
#print axioms Paper1.IsSqm.sqrt_le
#print axioms Paper1.isSqm_cost_ge
#print axioms Paper1.sqm_lower_asymptotic
#print axioms Paper1.sqm_zero_lower_asymptotic
#print axioms Paper1.tendsto_orbit_mean
#print axioms Paper1.IsTest.exists_clear
#print axioms Paper1.IsTest.exists_clear_sub
#print axioms Paper1.exists_clear_of_dStar
#print axioms Paper1.exists_clear_of_dStar_lt
#print axioms Paper1.lt_lambda1_real_iff
#print axioms Paper1.orbit_mean
#print axioms Paper1.exists_clear_asymptotic
#print axioms Paper1.exists_pivots
#print axioms Paper1.exists_independent
#print axioms Paper1.separated_le
#print axioms Paper1.Taper.pair_sum_le
#print axioms Paper1.Taper.norm_orb_coef_le
#print axioms Paper1.Taper.norm_orb_coef_zero_le
#print axioms Paper1.Taper.one_le_slabMaj
#print axioms Paper1.Taper.integral_slabMaj_mul_le
#print axioms Paper1.Taper.symb_le
#print axioms Paper1.Taper.Core.integral_trigSum_le
#print axioms Paper1.Taper.Core.integral_T_sq_le
#print axioms Paper1.Taper.Core.exists_clear
#print axioms Paper1.Taper.ExtLarge.exists_clear
#print axioms Paper1.Taper.eventually_extLarge
#print axioms Paper1.exists_clear_extension
#print axioms Paper1.relation_length_le
#print axioms Paper1.lonely_of_lambda1
#print axioms Paper1.short_relations_of_not_lonely
#print axioms Paper1.shifted_lonely_runners
#print axioms Paper1.shifted_five_counterexample
#print axioms Paper1.shifted_five_attained
#print axioms Paper1.shifted_five_max
#print axioms Paper1.shifted_five_not_lonely

/-! Fail unless every exported declaration of the library uses only the three standard axioms. -/
open Lean Elab Command in
run_cmd do
  let env ← getEnv
  let mut n : Nat := 0
  for (mod, i) in env.header.moduleNames.zipIdx do
    if (`Paper1FourierCertificates).isPrefixOf mod then
      for name in env.header.moduleData[i]!.constNames do
        let bad := (← collectAxioms name).filter fun a =>
          !(#[``propext, ``Classical.choice, ``Quot.sound].contains a)
        unless bad.isEmpty do throwError "{name} depends on {bad}"
        n := n + 1
  if n < 100 then throwError "only {n} declarations inspected"
  logInfo m!"{n} declarations, only standard axioms"
