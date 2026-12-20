module

public import Mathlib.Algebra.Order.Round
public import Mathlib.Data.Nat.Totient
public import Mathlib.Data.ZMod.Units
public import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
public import Mathlib.Analysis.Real.Sqrt

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace BandLaws

def Bounded (V : Finset ℕ) (H : ℕ) := ∀ v ∈ V, 0 < v ∧ v ≤ H
def Clear (N : ℕ) (V : Finset ℕ) (t : ℝ) :=
  ∀ v ∈ V, ∀ k : ℤ, 1 / (N : ℝ) < |v * t - k|
def miss (N : ℕ) (V : Finset ℕ) := volume.real {t ∈ Set.Ioo 0 1 | Clear N V t}
def units (M : ℕ) := (range M).filter (fun b => b.Coprime M)
def nums (N : ℕ) (V : Finset ℕ) (M : ℕ) :=
  (units M).filter (fun b : ℕ => Clear N V (b / (M : ℝ)))
def K (N : ℕ) (V : Finset ℕ) (M : ℕ) := (nums N V M).card
def total (N : ℕ) (V : Finset ℕ) (D : ℕ) := ∑ M ∈ Icc 1 D, K N V M
def weight (N H D M : ℕ) : ℝ :=
  min ((((M / N : ℕ) + 1 : ℝ) * N - M) / (M * (N : ℝ) * H)) (1 / (2 * (D : ℝ)^2))
def Avoid (N : ℕ) (V : Finset ℕ) (M s : ℕ) :=
  ∀ v ∈ V, ∀ j : ℤ, j.natAbs ≤ M / N → (v : ZMod M) ≠ j * (s : ZMod M)
def Free (V : Finset ℕ) (M : ℕ) := ∀ v ∈ V, ¬ M ∣ v
def eligible (V : Finset ℕ) (M : ℕ) := V.filter (fun v => v.Coprime M)
def fold (M v : ℕ) := min (v % M) (M - v % M)
def occupied (V : Finset ℕ) (M : ℕ) := (eligible V M).image (fold M)
def coll (V : Finset ℕ) (M : ℕ) := (eligible V M).card - (occupied V M).card
def repeated (V : Finset ℕ) (M : ℕ) := (eligible V M).filter fun v =>
  ∃ w ∈ V, w ≠ v ∧ fold M w = fold M v
def top (N : ℕ) (V : Finset ℕ) := V.filter (fun v => N < v)
def halves (M : ℕ) := (units M).filter fun v => 2 * v < M
def mult (V : Finset ℕ) (M a : ℕ) := (V.filter fun v => fold M v = a).card
def Shift (V : Finset ℕ) (H A B C z : ℕ) :=
  let k := z + C - A
  z ∈ V ∧ H < k + C ∧ 0 < k ∧ k ∉ V ∧ z.Coprime A ∧ z.Coprime B ∧ k.Coprime C
def slots (N W : ℕ) := (range (W + 1)).filter fun j => W < j * (2 * N) ∧ j * N < W
def capacity (N L : ℕ) := (Icc 1 L).sup fun W => (slots N W).card
def unc (N : ℕ) (V S : Finset ℕ) (u : ℕ) := (S.filter fun M => Avoid N V M u).card
def edges (V : Finset ℕ) (S : Finset ℕ) (op : ℕ → ℕ → ℕ) :=
  (V ×ˢ V).filter fun p => p.1 < p.2 ∧ p.1.Coprime p.2 ∧ op p.1 p.2 ∈ S
def multiples (C u : ℕ) := (Icc 1 C).image (fun j => j * u)
def factor (U : ℕ) : ℝ :=
  ∏ p ∈ (Ioc 1 U).filter Nat.Prime, (1 + 1 / ((p : ℝ) - 1) / p)
