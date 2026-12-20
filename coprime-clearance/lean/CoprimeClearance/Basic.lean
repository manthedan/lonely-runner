module

public import Mathlib.Data.Int.Interval
public import Mathlib.Algebra.Order.Round
public import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
public import Mathlib.Topology.MetricSpace.HausdorffDistance

@[expose] public section

noncomputable section
namespace CoprimeClearance
open MeasureTheory Set

/-- Distance to the integer lattice. -/
def distToInt (x : ℝ) : ℝ := Metric.infDist x (Set.range ((↑) : ℤ → ℝ))

/-- Strictly uncovered times in one period. -/
def uncovered (V : Finset ℕ) (c : ℝ) : Set ℝ :=
  {t ∈ Icc (0 : ℝ) 1 | ∀ v ∈ V, c / V.card < distToInt (v * t)}

/-- Ordered off-diagonal pairs of reduced height at most T N, weighted by 1/N²,
where 1/N = 2c / |V|. -/
def smallRatioDensity (V : Finset ℕ) (c T : ℝ) : ℝ :=
  let D := 2 * c / V.card
  D ^ 2 * ((V ×ˢ V).filter fun q => q.1 ≠ q.2 ∧
    (max q.1 q.2 : ℕ) * D ≤ T * Nat.gcd q.1 q.2).card

/-- The two normalized slice integrals for the continuum kernel, with s in (0,1]. -/
def kernel (w s : ℝ) : ℝ :=
  ((∫ z in (0 : ℝ)..1, min ((1 + w / 2) * z) s) +
   (∫ z in (0 : ℝ)..s, min ((1 + w / 2) * z) 1)) / (2 * s)

/-- The left endpoint of the partner relative to the primary right endpoint
is r = d - (a+b)/2. It lies after the inside point and covers the outside point. -/
def slice (p a b d : ℝ) : Set ℝ :=
  Icc 0 a ∩ {z | d ≠ 0 ∧ -z ≤ d - (a + b) / 2 ∧
    p * z - b ≤ d - (a + b) / 2 ∧ d - (a + b) / 2 ≤ p * z}

/-- Sum over all potentially active positive displacements m/y. -/
def gridSum (p a b y : ℝ) : ℝ :=
  ∑ m ∈ Finset.Icc (1 : ℤ) ⌊((a + b) / 2 + p * a) * y⌋,
    volume.real (slice p a b ((m : ℝ) / y))

/-- The finite kernel for scaled speeds s*y and y. -/
def gridKernel (w s y : ℝ) : ℝ :=
  (gridSum (w / 2) 1 s y + gridSum (w / 2) s 1 y) / (2 * s * y)

end CoprimeClearance
