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
