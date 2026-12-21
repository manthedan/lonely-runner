module

public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Algebra.Order.Round
public import Mathlib.Data.Nat.PrimeFin
public import Mathlib.Data.Nat.ModEq
public import Mathlib.Order.Interval.Finset.Nat
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.IntervalCases
public import Mathlib.Tactic.NormNum.Prime

@[expose] public section

namespace TwoGrids

/-- Distance from a real number to the nearest integer. -/
noncomputable def distToInt (x : ℝ) : ℝ := |x - round x|

/-- The first m positive multiples of g when g is positive. -/
def grid (g m : ℕ) : Finset ℕ := (Finset.Icc 1 m).image (fun j => g * j)

end TwoGrids
