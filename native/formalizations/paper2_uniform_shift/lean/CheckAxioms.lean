module

import Paper2UniformShift
import Lean.Elab.Command
import Lean.Util.CollectAxioms

-- the first unit window
#print axioms Paper2.integral_weight
#print axioms Paper2.tangency
#print axioms Paper2.fibre_sum
#print axioms Paper2.window_lower_bound
#print axioms Paper2.window_exists
#print axioms Paper2.window_attained
#print axioms Paper2.window_sharp_even
#print axioms Paper2.window_odd
#print axioms Paper2.window_odd_tendsto
-- the forest lemma and the window inequality
#print axioms Paper2.forest_card
#print axioms Paper2.forest_lemma
#print axioms Paper2.joins_card_le
#print axioms Paper2.branch_formula
#print axioms Paper2.lintegral_joins_total
#print axioms Paper2.lintegral_win_total
#print axioms Paper2.ae_joins_eq
#print axioms Paper2.persist
#print axioms Paper2.behind
#print axioms Paper2.not_covered
-- the baseline
#print axioms Paper2.one_le_card_mul_Gamma
#print axioms Paper2.one_lt_card_mul_Gamma
#print axioms Paper2.one_le_card_mul_GammaRank
#print axioms Paper2.one_lt_card_mul_GammaRank
#print axioms Paper2.Gamma_singleton
#print axioms Paper2.one_le_aConst
#print axioms Paper2.aConst_two
#print axioms Paper2.aConst_le_rank
#print axioms Paper2.isGLB_rank
-- explicit witnesses
#print axioms Paper2.six_witness
#print axioms Paper2.six_upper
#print axioms Paper2.grid22_upper
#print axioms Paper2.grid23_upper
#print axioms Paper2.grid22
#print axioms Paper2.aConst_six
-- the uniform separation
#print axioms Paper2.window_ineq
#print axioms Paper2.turnover_le
#print axioms Paper2.prob_bad_le
#print axioms Paper2.arrival
#print axioms Paper2.frozen_pair
#print axioms Paper2.prob_far_le
#print axioms Paper2.step
#print axioms Paper2.not_tight
#print axioms Paper2.exists_large_gap
#print axioms Paper2.separation
#print axioms Paper2.uniform_separation
#print axioms Paper2.uniform_separation_paper
#print axioms Paper2.one_lt_iInf_aConst
#print axioms Paper2.uniform_separation_rank
#print axioms Paper2.uniform_separation_real
-- real speeds
#print axioms Paper2.exists_orbit_mem
#print axioms Paper2.sInf_real_eq_sInf_nat
#print axioms Paper2.isGLB_real
#print axioms Paper2.one_lt_card_mul_real
-- the shifted problem, the grid and affinely independent vectors
#print axioms Paper2.shifted_lower_bound
#print axioms Paper2.grid_lower
#print axioms Paper2.grid_lower_sharp
#print axioms Paper2.GammaRank_eq_half
#print axioms Paper2.noncollinear_three
-- non-collinear sets
#print axioms Paper2.noncollinear_four
#print axioms Paper2.noncollinear_five
#print axioms Paper2.noncollinear_six
#print axioms Paper2.isLeast_noncollinear_three
#print axioms Paper2.isLeast_noncollinear_four
#print axioms Paper2.isLeast_noncollinear_five
#print axioms Paper2.isLeast_noncollinear_six
#print axioms Paper2.grid23
-- six runners
#print axioms Paper2.chk_sound
#print axioms Paper2.classify
#print axioms Paper2.Gamma_image
#print axioms Paper2.six_012345
#print axioms Paper2.six_012456
#print axioms Paper2.six_012346
#print axioms Paper2.six_012347
#print axioms Paper2.six_012567
#print axioms Paper2.six_le
#print axioms Paper2.six_eq_iff
#print axioms Paper2.six_lt_iff
#print axioms Paper2.aConst_six_eq
#print axioms Paper2.shifted_six
#print axioms Paper2.six_le_rank
#print axioms Paper2.six_eq_iff_rank
#print axioms Paper2.six_le_real
#print axioms Paper2.six_eq_iff_real

/-! Fail unless every declaration of the library uses only the three standard axioms. -/
open Lean Elab Command in
run_cmd do
  let env ← getEnv
  let mut n : Nat := 0
  for (mod, i) in env.header.moduleNames.zipIdx do
    if (`Paper2UniformShift).isPrefixOf mod then
      for name in env.header.moduleData[i]!.constNames do
        let bad := (← collectAxioms name).filter fun a =>
          !(#[``propext, ``Classical.choice, ``Quot.sound].contains a)
        unless bad.isEmpty do throwError "{name} depends on {bad}"
        n := n + 1
  if n < 100 then throwError "only {n} declarations inspected"
  logInfo m!"{n} declarations, only standard axioms"
