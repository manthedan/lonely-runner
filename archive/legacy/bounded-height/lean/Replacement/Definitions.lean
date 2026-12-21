module

public import Mathlib.Algebra.Order.Round
public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Order.Interval.Finset.Nat
public import Mathlib.Data.Finset.Image
public import Mathlib.Data.Finset.SDiff

@[expose] public section

open Finset
namespace Replacement

noncomputable section

def distance (x : ℝ) : ℝ := |x - round x|

def template (n g : ℕ) : Finset ℕ :=
  (Ico 1 n).image (fun q ↦ g * q)

def Near (α : ℝ) (n g : ℕ) (V : Finset ℕ) : Prop :=
  2 ≤ n ∧ 0 < g ∧ V.card = n - 1 ∧ (∀ v ∈ V, 0 < v) ∧
    ((V \ template n g).card : ℝ) ≤ α * n

def Clear (n : ℕ) (V : Finset ℕ) (t : ℝ) : Prop :=
  ∀ v ∈ V, 1 / (n : ℝ) ≤ distance (v * t)

def Strict (n : ℕ) (V : Finset ℕ) : Prop :=
  ∃ t : ℝ, ∀ v ∈ V, 1 / (n : ℝ) < distance (v * t)

def Matched (n g : ℕ) (V : Finset ℕ) : Prop :=
  ∀ q : ℕ, 1 ≤ q → q < n → g * q ∉ V →
    ∃ k : ℕ, 2 ≤ k ∧ 2 * k * (n - q) < n ∧ g * (k * q) ∈ V \ template n g
