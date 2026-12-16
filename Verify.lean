import IntegerRace

open MeasureTheory

-- Repeat the quantifiers and the distance in terms of nearest integers.
-- This checks that the definitions really give the stated inequalities.
example {V : Finset ℕ} (hV : 2 ≤ V.card) (hp : ∀ v ∈ V, 0 < v) :
    1/1000000 <
      volume.real {t ∈ Set.Icc (0:ℝ) 1 | ∀ v ∈ V,
        51/(100*V.card) < |(v:ℝ)*t - (round ((v:ℝ)*t) : ℝ)|} :=
  LonelyRunner.uncovered_gap_double hV hp

example {V : Finset ℕ} (hV : 2 ≤ V.card) (hp : ∀ v ∈ V, 0 < v) :
    ∃ t ∈ Set.Icc (0:ℝ) 1, ∀ v ∈ V,
      51/(100*V.card) < |(v:ℝ)*t - (round ((v:ℝ)*t) : ℝ)| :=
  LonelyRunner.universal_gap_double hV hp

-- Check the moving-observer conclusion without using a project distance definition.
example (V : Finset ℤ) (w : ℤ) (hw : w ∉ V) (hn : 2 ≤ V.card) :
    (1 : ℝ) / 1000000 <
      volume.real {t ∈ Set.Icc (0 : ℝ) 1 | ∀ v ∈ V, ∀ k : ℤ,
        (51 : ℝ) / (100 * (V.card : ℝ)) < |((v : ℝ) - (w : ℝ)) * t - (k : ℝ)|} :=
  IntegerRace.goodTimes V w hw hn

example (R : Finset ℤ) (hn : 3 ≤ R.card) :
    ∃ t ∈ Set.Icc (0 : ℝ) 1, ∃ S : Finset ℤ, S ⊆ R ∧ R.card < 1000000 * S.card ∧
      ∀ w ∈ S, ∀ v ∈ R, v ≠ w → ∀ k : ℤ,
        (51 : ℝ) / (100 * ((R.card - 1 : ℕ) : ℝ)) <
          |((v : ℝ) - (w : ℝ)) * t - (k : ℝ)| :=
  IntegerRace.simultaneous R hn

-- Fail if the transitive axiom sets change.
/-- info: 'LonelyRunner.uncovered_gap_double' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.uncovered_gap_double

/-- info: 'LonelyRunner.universal_gap_double' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms LonelyRunner.universal_gap_double

/-- info: 'IntegerRace.goodTimes' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms IntegerRace.goodTimes

/-- info: 'IntegerRace.simultaneous' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms IntegerRace.simultaneous
