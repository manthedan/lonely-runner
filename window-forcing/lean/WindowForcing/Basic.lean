module

public import Mathlib.Algebra.Order.Round
public import Mathlib.Data.Nat.Totient
public import Mathlib.Data.Nat.Log
public import Mathlib.Data.ZMod.Units
public import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
public import Mathlib.Analysis.Real.Sqrt

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace WindowForcing

def Bounded (V : Finset ℕ) (H : ℕ) := ∀ v ∈ V, 0 < v ∧ v ≤ H
def Clear (N : ℕ) (V : Finset ℕ) (t : ℝ) :=
  ∀ v ∈ V, ∀ k : ℤ, 1 / (N : ℝ) < |v * t - k|
def miss (N : ℕ) (V : Finset ℕ) := volume.real {t ∈ Set.Ioo 0 1 | Clear N V t}
def units (M : ℕ) := (range M).filter (fun b => b.Coprime M)
def nums (N : ℕ) (V : Finset ℕ) (M : ℕ) :=
  (units M).filter (fun b : ℕ => Clear N V (b / (M : ℝ)))
def K (N : ℕ) (V : Finset ℕ) (M : ℕ) := (nums N V M).card
def weight (N H D M : ℕ) : ℝ :=
  min ((((M / N : ℕ) + 1 : ℝ) * N - M) / (M * (N : ℝ) * H)) (1 / (2 * (D : ℝ) ^ 2))
def Avoid (N : ℕ) (V : Finset ℕ) (M s : ℕ) :=
  ∀ v ∈ V, ∀ j : ℤ, j.natAbs ≤ M / N → (v : ZMod M) ≠ j * (s : ZMod M)
def Free (V : Finset ℕ) (M : ℕ) := ∀ v ∈ V, ¬ M ∣ v
def eligible (V : Finset ℕ) (M : ℕ) := V.filter (fun v => v.Coprime M)
def fold (M v : ℕ) := min (v % M) (M - v % M)
def occupied (V : Finset ℕ) (M : ℕ) := (eligible V M).image (fold M)
def coll (V : Finset ℕ) (M : ℕ) := (eligible V M).card - (occupied V M).card
def halves (M : ℕ) := (units M).filter fun v => 2 * v < M
def mult (V : Finset ℕ) (M a : ℕ) := (V.filter fun v => fold M v = a).card
def factor (U : ℕ) : ℝ :=
  ∏ p ∈ (Ioc 1 U).filter Nat.Prime, (1 + 1 / ((p : ℝ) - 1) / p)

def strip (N H M : ℕ) := H < M ∧ 2 * N ≤ M ∧ M < 3 * N
def gap (V : Finset ℕ) (a : ℕ) := a ∉ V ∧ 2 * a ∉ V
def holes (V : Finset ℕ) (Y : ℕ) := (Ioc 0 Y).filter (gap V)
def oddVal (n : ℕ) := (Ioc 0 n).filter fun a => a.factorization 2 % 2 = 1
def T (n : ℕ) := (oddVal n).card
def Covers (V : Finset ℕ) (n : ℕ) := ∀ a ∈ Ioc 0 (n / 2), ¬ gap V a
def low (V : Finset ℕ) (n : ℕ) := (V ∩ Ioc 0 n).card
def tests (N H b : ℕ) (η : ℝ) := (range (3 * N)).filter fun a =>
  H < 2 * a ∧ a.Coprime b ∧ strip N H (2 * a + b) ∧ (↑(2 * a + b) : ℝ) ≤ (3 - η) * N
def deficit (V A : Finset ℕ) (b : ℕ) :=
  A.card - (V ∩ A).card - (V ∩ A.image (fun a => a + b)).card
def u (m X : ℕ) := ((halves m).filter (fun v => v < X)).card
def windows (V : Finset ℕ) (m X : ℕ) :=
  (V ∩ Ico 1 X).card + (V ∩ Ioo (m - X) m).card +
  (V ∩ Ioo m (m + X)).card + (V ∩ Ioo (2 * m - X) (2 * m)).card
def pairs (V : Finset ℕ) (m : ℕ) := ((V ×ˢ V).filter fun p =>
  p.1 < p.2 ∧ p.1.Coprime m ∧ (p.2 = p.1 + m ∨ p.1 + p.2 ∈ ({m, 2 * m, 3 * m} : Finset ℕ))).card
def J (m n : ℕ) := (range m).filter fun a => m - n ≤ 2 * a ∧ 2 * a < m

def invRep (M b : ℕ) := ((b : ZMod M)⁻¹).val

def bandSet (N H : ℕ) (η : ℝ) :=
  (Icc 1 (3 * N)).filter fun M => strip N H M ∧ (M : ℝ) ≤ (3 - η) * N

def pool (N H a : ℕ) (η : ℝ) :=
  (bandSet N H η).filter fun M => H + 2 * a < M ∧ a.Coprime M
