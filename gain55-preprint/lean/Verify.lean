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
