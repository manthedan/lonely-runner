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
