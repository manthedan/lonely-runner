module

import Paper3RiffordArrival
import Lean.Elab.Command
import Lean.Util.CollectAxioms

#print axioms Paper3.tau_eq_sInf
#print axioms Paper3.tau_eq_mul_sInf
#print axioms Paper3.isLeast_arrivals
#print axioms Paper3.SInt_le_S
#print axioms Paper3.chain_le
#print axioms Paper3.isLeast_of_chain
#print axioms Paper3.AffineJump.jump
#print axioms Paper3.isLeast_fam
#print axioms Paper3.le_SInt_of_fam
#print axioms Paper3.isLeast_fam5
#print axioms Paper3.tau_fam5
#print axioms Paper3.five_le_SInt
#print axioms Paper3.S_five_ge
#print axioms Paper3.isLeast_fam6
#print axioms Paper3.tau_fam6
#print axioms Paper3.six_le_SInt
#print axioms Paper3.S_six_ge
#print axioms Paper3.isLeast_fam7
#print axioms Paper3.tau_fam7
#print axioms Paper3.seven_le_SInt
#print axioms Paper3.S_seven_ge
#print axioms Paper3.tau_exceptional5
#print axioms Paper3.isLeast_witness9
#print axioms Paper3.tau_witness9
#print axioms Paper3.nine_le_SInt
#print axioms Paper3.S_nine_ge
#print axioms Paper3.slow7_first_lap
#print axioms Paper3.bonfioli_late
#print axioms Paper3.isLeast_bonfioli
#print axioms Paper3.tau_bonfioli
#print axioms Paper3.tau_bonfioli_one
#print axioms Paper3.bonfioliTime_bounds
#print axioms Paper3.tendsto_bonfioli_ratio
#print axioms Paper3.no_ratio_cutoff_eight
#print axioms Paper3.defect1_eq
#print axioms Paper3.defect2_eq
#print axioms Paper3.cert1A
#print axioms Paper3.cert1B
#print axioms Paper3.cert1C
#print axioms Paper3.cert2A
#print axioms Paper3.cert2B
#print axioms Paper3.cert2C
#print axioms Paper3.quadrature_upper
#print axioms Paper3.quadrature_lower
#print axioms Paper3.integral_phi
#print axioms Paper3.integral_sq_psi
#print axioms Paper3.setIntegral_hits_eq
#print axioms Paper3.barrier_attained
#print axioms Paper3.barrier_zbound
#print axioms Paper3.barrier_converse
#print axioms Paper3.barrier
#print axioms Paper3.isGreatest_phi
#print axioms Paper3.loss_pair
#print axioms Paper3.side_P
#print axioms Paper3.side_Y
#print axioms Paper3.cut_bound
#print axioms Paper3.loss_bound
#print axioms Paper3.dispersion_mass
#print axioms Paper3.dispersion
#print axioms Paper3.late_majority
#print axioms Paper3.early_of_dispersed
#print axioms Paper3.log_length_le
#print axioms Paper3.tau_lt_of_outliers
#print axioms Paper3.exists_outliers
#print axioms Paper3.iSup_tau_outliers
#print axioms Paper3.iSup_tau_outliers_nat
#print axioms Paper3.clear_grid
#print axioms Paper3.ap_barrier
#print axioms Paper3.P_le
#print axioms Paper3.lt_tau_apSpeeds
#print axioms Paper3.lt_PInt
#print axioms Paper3.lt_P
#print axioms Paper3.tendsto_P
#print axioms Paper3.tendsto_PInt
#print axioms Paper3.four_budget
#print axioms Paper3.mass_pos
#print axioms Paper3.volume_near_le
#print axioms Paper3.volume_hits_le
#print axioms Paper3.exists_survivor
#print axioms Paper3.shifted_dispersion
#print axioms Paper3.half_lap_majority
#print axioms Paper3.half_sharp
#print axioms Paper3.tendsto_half_sharp
#print axioms Paper3.exists_overrun
#print axioms Paper3.lt_iSup_tau_overrun
#print axioms Paper3.lt_iSup_tau_overrun_nat
#print axioms Paper3.exists_overrun_pair
#print axioms Paper3.first_violation
#print axioms Paper3.infinite_overruns
#print axioms Paper3.exists_merged
#print axioms Paper3.merging
#print axioms Paper3.norm_lt_iff_mem_train
#print axioms Paper3.clear_iff
#print axioms Paper3.lt_tau_iff_cover
#print axioms Paper3.le_tau_iff_cover
#print axioms Paper3.late_iff_cover
#print axioms Paper3.component_two
#print axioms Paper3.component_three
#print axioms Paper3.of_cover_three
#print axioms Paper3.chainEnd_value_le
#print axioms Paper3.exists_jump
#print axioms Paper3.exists_chain_isLeast
#print axioms Paper3.exists_chain_tau_eq
#print axioms Paper3.exists_shortest_chain
#print axioms Paper3.lt_tau_iff_chain
#print axioms Paper3.extension_iff
#print axioms Paper3.extension_nonempty
#print axioms Paper3.exists_extension
#print axioms Paper3.exists_ratioBounds
#print axioms Paper3.update_unsolvable
#print axioms Paper3.ratioBounds_update_iff
#print axioms Paper3.IsClosedBounds.update
#print axioms Paper3.searchPath_spec
#print axioms Paper3.exists_searchPath
#print axioms Paper3.searchPath_realized
#print axioms Paper3.tau_eq_of_finite_search
#print axioms Paper3.exists_free_of_chainSearch
#print axioms Paper3.Cover.not_covered_of_check
#print axioms Paper3.isLeast_one
#print axioms Paper3.tau_one
#print axioms Paper3.S_one
#print axioms Paper3.SInt_one
#print axioms Paper3.isLeast_fam2
#print axioms Paper3.two_le_SInt
#print axioms Paper3.tau_two_lt
#print axioms Paper3.S_two
#print axioms Paper3.SInt_two
#print axioms Paper3.isLeast_fam3
#print axioms Paper3.three_le_SInt
#print axioms Paper3.tau_three_lt
#print axioms Paper3.S_three
#print axioms Paper3.SInt_three
#print axioms Paper3.isLeast_fam4
#print axioms Paper3.four_le_SInt
#print axioms Paper3.check_cert4
#print axioms Paper3.not_cover_four
#print axioms Paper3.tau_four_lt
#print axioms Paper3.S_four
#print axioms Paper3.SInt_four
#print axioms Paper3.check_certGap1
#print axioms Paper3.check_certGap2
#print axioms Paper3.check_certRange1
#print axioms Paper3.check_certRange2
#print axioms Paper3.check_certProfile1
#print axioms Paper3.check_certProfile2
#print axioms Paper3.check_certProfile3
#print axioms Paper3.check_certProfile4
#print axioms Paper3.check_certProfile5
#print axioms Paper3.check_certProfile6
#print axioms Paper3.not_cover_five_fast
#print axioms Paper3.ratio_lt_of_cover
#print axioms Paper3.exists_not_mem_le_profile
#print axioms Paper3.ratio_of_late
#print axioms Paper3.tau_le_profile
#print axioms Paper3.tau_lt_profile
#print axioms Paper3.tau_five_lt
#print axioms Paper3.S_five
#print axioms Paper3.SInt_five
#print axioms Paper3.exists_late_iff
#print axioms Paper3.iSup_tau_eq_profile
#print axioms Paper3.profile_attained_iff
#print axioms Paper3.isLeast_witness8
#print axioms Paper3.eight_le_SInt
#print axioms Paper3.S_eight_ge
#print axioms Paper3.isLeast_witness10
#print axioms Paper3.ten_le_SInt
#print axioms Paper3.S_ten_ge
#print axioms Paper3.isLeast_witness11
#print axioms Paper3.eleven_le_SInt
#print axioms Paper3.S_eleven_ge
#print axioms Paper3.isLeast_witness12
#print axioms Paper3.twelve_le_SInt
#print axioms Paper3.S_twelve_ge
#print axioms Paper3.isLeast_witness14
#print axioms Paper3.fourteen_le_SInt
#print axioms Paper3.S_fourteen_ge
#print axioms Paper3.isLeast_witness16
#print axioms Paper3.sixteen_le_SInt
#print axioms Paper3.S_sixteen_ge
#print axioms Paper3.isLeast_of_ratio_le
#print axioms Paper3.not_late_of_le_four
#print axioms Paper3.exists_isGood_of_le_four
#print axioms Paper3.S_four_lt_S_three
#print axioms Paper3.S_four_lt_S_five
#print axioms Paper3.shifted_progression
#print axioms Paper3.first_intervals
#print axioms Paper3.three_budgets_fail
#print axioms Paper3.geometric_growth

/-! Fail unless every declaration of the library uses only the three standard axioms. -/
open Lean Elab Command in
run_cmd do
  let env ← getEnv
  let mut n : Nat := 0
  for (mod, i) in env.header.moduleNames.zipIdx do
    if (`Paper3RiffordArrival).isPrefixOf mod then
      for name in env.header.moduleData[i]!.constNames do
        let bad := (← collectAxioms name).filter fun a =>
          !(#[``propext, ``Classical.choice, ``Quot.sound].contains a)
        unless bad.isEmpty do throwError "{name} depends on {bad}"
        n := n + 1
  if n < 100 then throwError "only {n} declarations inspected"
  logInfo m!"{n} declarations, only standard axioms"
