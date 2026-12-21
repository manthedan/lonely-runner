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

/-- Exact clearance near dilates of consecutive speeds. -/
theorem lonely :
    ∃ α : ℝ, 0 < α ∧ ∀ (n g : ℕ) (V : Finset ℕ), Near α n g V →
      ∃ t : ℝ, Clear n V t := by
  sorry

/-- A speed outside the dilation lattice forces strict clearance. -/
theorem strict_off_lattice :
    ∃ α : ℝ, 0 < α ∧ ∀ (n g : ℕ) (V : Finset ℕ), Near α n g V →
      (∃ v ∈ V, ¬ g ∣ v) → Strict n V := by
  sorry

/-- A single constant works for all conclusions, uniformly in the dilation. -/
theorem replacement :
    ∃ α : ℝ, 0 < α ∧ ∀ (n g : ℕ) (V : Finset ℕ), Near α n g V →
      Strict n V ∨ (Matched n g V ∧ (∀ v ∈ V, g ∣ v) ∧
        Clear n V (1 / ((g : ℝ) * n))) := by
  sorry

/-- Matching suffices for the indicated time, without any smallness condition. -/
theorem matching_time (n g : ℕ) (V : Finset ℕ) (hn : 2 ≤ n) (hg : 0 < g)
    (hc : V.card = n - 1) (hm : Matched n g V) :
    Clear n V (1 / ((g : ℝ) * n)) := by
  sorry

/-- The pointwise matching condition uses each insertion exactly once. -/
theorem matching_bijection (n g : ℕ) (V : Finset ℕ) (hg : 0 < g)
    (hc : V.card = n - 1) (hm : Matched n g V) :
    let H := (Ico 1 n).filter fun q ↦ g * q ∉ V
    ∃ k : ℕ → ℕ, (∀ q ∈ H, 2 ≤ k q ∧ 2 * k q * (n - q) < n) ∧
      Set.InjOn (fun q ↦ g * (k q * q)) (H : Set ℕ) ∧
      H.image (fun q ↦ g * (k q * q)) = V \ template n g := by
  sorry
