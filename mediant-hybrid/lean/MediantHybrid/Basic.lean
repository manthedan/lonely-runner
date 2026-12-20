module

public import Mathlib.Algebra.Order.Round
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
public import Mathlib.Data.Nat.Totient
public import Mathlib.Basic.Real.Sign
public import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
public import Mathlib.Topology.MetricSpace.HausdorffDistance

@[expose] public section
namespace MediantHybrid
open MeasureTheory Set
noncomputable section

def distToInt (x : ℝ) : ℝ := |x - round x|
def free (N : ℕ) (V : Finset ℕ) : Set ℝ := {t | ∀ v ∈ V, 1 / (N : ℝ) ≤ distToInt (v * t)}
def mass (E : Set ℝ) : ℝ := volume.real (Ioc 0 1 ∩ E)
def miss (N : ℕ) (V : Finset ℕ) : ℝ := mass (free N V)

def top (N : ℕ) (V : Finset ℕ) (q r : ℕ) : Prop :=
  0 < q ∧ 0 < r ∧ q < N ∧ r < N ∧ N ≤ q + r ∧ q.Coprime r ∧
  q ∉ V ∧ r ∉ V ∧ q + r ∉ V ∧ ∀ v ∈ V, 0 < v ∧ v < 3 * q ∧ v < 3 * r
def gap (N : ℕ) (V : Finset ℕ) (a q b r : ℕ) : ℝ :=
  volume.real (Ioo ((a : ℝ) / q) ((b : ℝ) / r) ∩ free N V)
def cost (N q r : ℕ) : ℝ := (2 * (N : ℝ) - q - r) / (2 * N * q * r)

def coeff (N m : ℝ) : ℝ := Real.sin (2 * Real.pi * m / N) / (Real.pi * m)
def cubic (x : ℝ) : ℝ := x ^ 3 - 3 * x ^ 2 / 2 + x / 2
def B (x : ℝ) : ℝ := cubic (Int.fract x)
def numerator (x y z : ℝ) : ℝ := B (x + y - z) + B (x - y + z) + B (-x + y + z) - B (x + y + z)
def K₃ (N a b c : ℝ) : ℝ := numerator (a / N) (b / N) (c / N) / (3 * a * b * c)
def orientation (x : ℝ) : ℝ :=
  if Int.fract x = 0 then 0 else Real.sign (1 - 2 * Int.fract x)

def hit (N r : ℕ) (t : ℝ) : ℝ := (free N {r})ᶜ.indicator 1 t
def fibre (N g r : ℕ) (t : ℝ) : ℝ := (∑ j ∈ Finset.range g, hit N r (t + j / g)) / g
def window (N L : ℕ) (y : ℝ) : Finset ℤ :=
  Finset.Ioo ⌊y - L / (N : ℝ)⌋ ⌈y + L / (N : ℝ)⌉
def grid (g m : ℕ) : Finset ℕ := (Finset.Icc 1 m).image (fun v => g * v)
def base (N m : ℕ) : ℝ := min (((N : ℝ) - m) / (4 * N)) (((N : ℝ) - m) ^ 2 / (8 * N * m))
def eta (N m g r : ℕ) : ℝ :=
  min ((N : ℝ) * g.gcd r / (2 * g)) ((N : ℝ) * m * g.gcd r / r)
