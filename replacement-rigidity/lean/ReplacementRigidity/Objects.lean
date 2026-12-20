module

public import ReplacementRigidity.Definitions
public import Mathlib.Analysis.SpecialFunctions.Log.Base
public import Mathlib.Data.Nat.Factorial.Basic
public import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
public import Mathlib.MeasureTheory.Measure.Real

/-! Public definitions for the equality families and deletion measures.
The iteration starts at index zero, with tower 0 = 4. -/

@[expose] public section
open Finset MeasureTheory
namespace ReplacementRigidity
noncomputable section

def Exact (n : ℕ) (V : Finset ℕ) : Prop :=
  (∃ t, Clear n V t) ∧ ¬ Strict n V

def grid (n : ℕ) (D : Finset ℕ) := Ico 1 n \ D

def race (n g : ℕ) (D W : Finset ℕ) :=
  (grid n D).image (fun q ↦ g * q) ∪ W

def pairs (g : ℕ) (D : Finset ℕ) (k : ℕ → ℕ) :=
  D.image fun q ↦ g * (k q * q)

def Paired (n : ℕ) (D : Finset ℕ) (k : ℕ → ℕ) : Prop :=
  ∀ q ∈ D, 0 < q ∧ q < n ∧ 2 ≤ k q ∧ 2 * k q * (n - q) ≤ n

def Gap (n q k : ℕ) : Prop :=
  ∀ F ∈ Ico (n - q) (k * (n - q)), ¬ Nat.Coprime F q

def SingleLaw (n g q w : ℕ) : Prop :=
  (∃ k : ℕ, 2 ≤ k ∧ w = g * (k * q) ∧ Gap n q k) ∨
    (n = 5 ∧ q = 2 ∧ w = g * 7) ∨ (n = 6 ∧ q = 2 ∧ w = g * 9)

def step (d : ℕ) := d + Nat.factorial (2 * d)

def tower (i : ℕ) := step^[i] 4

def towerHoles (r : ℕ) := (range r).image fun i ↦ tower r - tower i

def uncovered (n : ℕ) (D : Finset ℕ) : ℝ :=
  volume.real {t ∈ Set.Ioo (0 : ℝ) 1 | Clear n (grid n D) t}

def units (n q : ℕ) := (Ico (n - q) n).filter fun F ↦ Nat.Coprime F q

def cutoff (n q : ℕ) : ℝ := if 2 * q < n then 1 / 2 else 0
