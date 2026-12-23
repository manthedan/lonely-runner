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

/-! Fail unless every declaration of the library uses only the three standard axioms. -/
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
