module

public import Mathlib.Algebra.Order.Round
public import Mathlib.Data.Nat.Totient
public import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
public import Mathlib.Topology.MetricSpace.HausdorffDistance

@[expose] public section

namespace MissingReplacements
open MeasureTheory

/-- Distance to the nearest integer. -/
noncomputable def distToInt (x : ℝ) : ℝ := |x - round x|

/-- Speeds outside the initial segment, for a set of positive speeds. -/
def extras (N : ℕ) (V : Finset ℕ) : Finset ℕ := V.filter (fun v => N < v)

/-- Strict clearance at the external scale N. -/
def Clear (N : ℕ) (V : Finset ℕ) (t : ℝ) : Prop :=
  ∀ v ∈ V, 1 / ((N : ℝ) + 1) < distToInt (v * t)

/-- Rational time with unit residue p and mesh offset i/D. -/
def meshTime (N d D p i : ℕ) : ℚ :=
  ((p : ℚ) + i / ((D : ℚ) * (N + 1))) / d

end MissingReplacements
