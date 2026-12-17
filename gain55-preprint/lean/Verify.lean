import Gain55

open MeasureTheory LonelyRunner.Gain55

-- Check the scope on n and the actual measure inequality for the small cases.
example {V : Finset ℕ} (h2 : 2 ≤ V.card) (h8 : V.card ≤ 8) (hp : ∀ v ∈ V, 0 < v) :
    1/100000000000000 <
      volume.real {t ∈ Set.Icc (0:ℝ) 1 | ∀ v ∈ V,
        211/(400*V.card) < |(v:ℝ)*t - (round ((v:ℝ)*t) : ℝ)|} :=
  up_to_eight h2 h8 hp

-- No external decision procedure or additional axiom is used.
/-- info: 'LonelyRunner.Gain55.up_to_eight' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.up_to_eight

/-- info: 'LonelyRunner.Gain55.necessary' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.necessary

/-- info: 'LonelyRunner.Gain55.exists_selection' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.exists_selection

/-- info: 'LonelyRunner.Gain55.selection_cost_profile' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.selection_cost_profile

/-- info: 'LonelyRunner.Gain55.graph_selection' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.graph_selection

/-- info: 'LonelyRunner.Gain55.pair_cost' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.pair_cost

/-- info: 'LonelyRunner.Gain55.small_prime' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.small_prime

/-- info: 'LonelyRunner.Gain55.log_comparison' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.log_comparison

/-- info: 'LonelyRunner.Gain55.selected_bounds' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.selected_bounds

/-- info: 'LonelyRunner.Gain55.weighted_divisibility' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.weighted_divisibility

/-- info: 'LonelyRunner.Gain55.weighted_cap_transfer' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.weighted_cap_transfer

/-- info: 'LonelyRunner.Gain55.Almost.coarse_weighted_cap' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.Almost.coarse_weighted_cap

/-- info: 'LonelyRunner.Gain55.Almost.high_weights' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.Almost.high_weights

/-- info: 'LonelyRunner.Gain55.priceIncrement_bounds' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.priceIncrement_bounds

/-- info: 'LonelyRunner.Gain55.priceFactor_le_expansion' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.priceFactor_le_expansion

/-- info: 'LonelyRunner.Gain55.log_comparison_of_divisors' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.log_comparison_of_divisors

/-- info: 'LonelyRunner.Gain55.boxes_cover' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.boxes_cover

/-- info: 'LonelyRunner.Gain55.small_prime_total' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.small_prime_total

/-- info: 'LonelyRunner.Gain55.PairingProfile.inverse' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.PairingProfile.inverse

/-- info: 'LonelyRunner.Gain55.interval_pairing' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.interval_pairing

/-- info: 'LonelyRunner.Gain55.interval_pairing_slower' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.interval_pairing_slower

/-- info: 'LonelyRunner.Gain55.interval_pairing_later' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.interval_pairing_later

/-- info: 'LonelyRunner.Gain55.pairingCharge_eq_row' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.pairingCharge_eq_row

/-- info: 'LonelyRunner.Gain55.Almost.pairing_row_bound' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.Almost.pairing_row_bound

/-- info: 'LonelyRunner.Gain55.quad_variation' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.quad_variation

/-- info: 'LonelyRunner.Gain55.quad_trapezoid_error' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.quad_trapezoid_error

/-- info: 'LonelyRunner.Gain55.quad_error_row' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.quad_error_row

/-- info: 'LonelyRunner.Gain55.quad_error_plus' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.quad_error_plus

/-- info: 'LonelyRunner.Gain55.pairingR_error' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.pairingR_error

/-- info: 'LonelyRunner.Gain55.pairingRPlus_error' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.pairingRPlus_error

/-- info: 'LonelyRunner.Gain55.Almost.pairing_integral_bound' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.Almost.pairing_integral_bound

/-- info: 'LonelyRunner.Gain55.tableProfile_quad' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.tableProfile_quad

/-- info: 'LonelyRunner.Gain55.tableProfile_lipschitz' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.tableProfile_lipschitz

/-- info: 'LonelyRunner.Gain55.tableProfile_var' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.tableProfile_var

/-- info: 'LonelyRunner.Gain55.transport_error_one' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.transport_error_one

/-- info: 'LonelyRunner.Gain55.transport_error_two' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.transport_error_two

/-- info: 'LonelyRunner.Gain55.Almost.pairing_error_paid' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.Almost.pairing_error_paid

/-- info: 'LonelyRunner.Gain55.Almost.pairing_error_slower' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.Almost.pairing_error_slower

/-- info: 'LonelyRunner.Gain55.Almost.pairing_error_later' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.Almost.pairing_error_later

/-- info: 'LonelyRunner.Gain55.shift_exact' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.shift_exact

/-- info: 'LonelyRunner.Gain55.Almost.shift_regular' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.Almost.shift_regular

/-- info: 'LonelyRunner.Gain55.Almost.cap_far' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.Almost.cap_far

/-- info: 'LonelyRunner.Gain55.Almost.large_prime_cap' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.Gain55.Almost.large_prime_cap
