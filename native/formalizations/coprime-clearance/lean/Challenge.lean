module

public import Mathlib.Data.Int.Interval
public import Mathlib.Algebra.Order.Round
public import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
public import Mathlib.Topology.MetricSpace.HausdorffDistance

@[expose] public section

noncomputable section
namespace CoprimeClearance
open MeasureTheory Set Filter Topology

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

/-- Uniform clearance under the off-diagonal density hypothesis, for at least two speeds. -/
theorem low_ratio_clearance (c : ℝ) (hc : c < 3 / 4) :
    ∃ T ε δ : ℝ, 0 < T ∧ 0 < ε ∧ 0 < δ ∧
      ∀ V : Finset ℕ, 2 ≤ V.card → (∀ v ∈ V, 0 < v) → smallRatioDensity V c T ≤ ε →
        δ ≤ volume.real (uncovered V c) ∧
        ∃ t ∈ Icc (0 : ℝ) 1, ∀ v ∈ V, c / V.card < distToInt (v * t) := by
  sorry

/-- The full nonempty version with the necessary singleton exception. -/
theorem low_ratio_nonempty (c : ℝ) (hc : c < 3 / 4) :
    ∃ T ε δ : ℝ, 0 < T ∧ 0 < ε ∧ 0 < δ ∧
      ∀ V : Finset ℕ, V.Nonempty → (V.card = 1 → c < 1 / 2) →
        (∀ v ∈ V, 0 < v) → smallRatioDensity V c T ≤ ε →
        δ ≤ volume.real (uncovered V c) ∧
        ∃ t ∈ Icc (0 : ℝ) 1, ∀ v ∈ V, c / V.card < distToInt (v * t) := by
  sorry

/-- At c ≥ 1/2 every singleton has zero density and no strictly clear time. -/
theorem singleton_obstruction (v : ℕ) (c T : ℝ) (hc : 1 / 2 ≤ c) :
    smallRatioDensity {v} c T = 0 ∧ uncovered {v} c = ∅ := by
  sorry

/-- Uniform measure and strict clearance for large pairwise-coprime sets. -/
theorem pairwise_coprime_clearance (c : ℝ) (hc : c < 3 / 4) :
    ∃ N : ℕ, ∃ δ : ℝ, 2 ≤ N ∧ 0 < δ ∧
      ∀ V : Finset ℕ, N ≤ V.card → (∀ v ∈ V, 0 < v) →
        (∀ u ∈ V, ∀ v ∈ V, u ≠ v → Nat.Coprime u v) →
        δ ≤ volume.real (uncovered V c) ∧
        ∃ t ∈ Icc (0 : ℝ) 1, ∀ v ∈ V, c / V.card < distToInt (v * t) := by
  sorry

/-- Specialization to prime speeds. -/
theorem prime_speeds_clearance (c : ℝ) (hc : c < 3 / 4) :
    ∃ N : ℕ, ∃ δ : ℝ, 2 ≤ N ∧ 0 < δ ∧
      ∀ V : Finset ℕ, N ≤ V.card → (∀ v ∈ V, Nat.Prime v) →
        δ ≤ volume.real (uncovered V c) ∧
        ∃ t ∈ Icc (0 : ℝ) 1, ∀ v ∈ V, c / V.card < distToInt (v * t) := by
  sorry

/-- A fixed positive measure at the threshold 0.70 / n. -/
theorem concrete_070_clearance :
    ∃ N : ℕ, 2 ≤ N ∧
      ∀ V : Finset ℕ, N ≤ V.card → (∀ v ∈ V, 0 < v) →
        (∀ u ∈ V, ∀ v ∈ V, u ≠ v → Nat.Coprime u v) →
        (1 : ℝ) / 20000000 ≤ volume.real (uncovered V (7 / 10)) ∧
        ∃ t ∈ Icc (0 : ℝ) 1, ∀ v ∈ V, (7 / 10 : ℝ) / V.card < distToInt (v * t) := by
  sorry

/-- A finite sufficient condition for the same measure guarantee. -/
theorem concrete_070_density (V : Finset ℕ) (hn : 2 ≤ V.card) (hv : ∀ v ∈ V, 0 < v)
    (hb : smallRatioDensity V (7 / 10) 25000 ≤ 1 / 100000) :
    (1 : ℝ) / 20000000 ≤ volume.real (uncovered V (7 / 10)) := by
  sorry

/-- A fixed positive measure at the threshold 0.74 / n. -/
theorem concrete_074_clearance :
    ∃ N : ℕ, 2 ≤ N ∧
      ∀ V : Finset ℕ, N ≤ V.card → (∀ v ∈ V, 0 < v) →
        (∀ u ∈ V, ∀ v ∈ V, u ≠ v → Nat.Coprime u v) →
        (1 : ℝ) / 4000000 ≤ volume.real (uncovered V (37 / 50)) ∧
        ∃ t ∈ Icc (0 : ℝ) 1, ∀ v ∈ V, (37 / 50 : ℝ) / V.card < distToInt (v * t) := by
  sorry

/-- A finite sufficient condition for the same measure guarantee. -/
theorem concrete_074_density (V : Finset ℕ) (hn : 2 ≤ V.card) (hv : ∀ v ∈ V, 0 < v)
    (hb : smallRatioDensity V (37 / 50) 100000 ≤ 1 / 100000) :
    (1 : ℝ) / 4000000 ≤ volume.real (uncovered V (37 / 50)) := by
  sorry

/-- A fixed positive measure at the threshold 0.749 / n. -/
theorem concrete_0749_clearance :
    ∃ N : ℕ, 2 ≤ N ∧
      ∀ V : Finset ℕ, N ≤ V.card → (∀ v ∈ V, 0 < v) →
        (∀ u ∈ V, ∀ v ∈ V, u ≠ v → Nat.Coprime u v) →
        (1 : ℝ) / 4000000000 ≤ volume.real (uncovered V (749 / 1000)) ∧
        ∃ t ∈ Icc (0 : ℝ) 1, ∀ v ∈ V, (749 / 1000 : ℝ) / V.card < distToInt (v * t) := by
  sorry

/-- A finite sufficient condition for the same measure guarantee. -/
theorem concrete_0749_density (V : Finset ℕ) (hn : 2 ≤ V.card) (hv : ∀ v ∈ V, 0 < v)
    (hb : smallRatioDensity V (749 / 1000) 10000000 ≤ 1 / 10000000) :
    (1 : ℝ) / 4000000000 ≤ volume.real (uncovered V (749 / 1000)) := by
  sorry

/-- The metric definition agrees with nearest-integer rounding. -/
theorem distToInt_eq_round (x : ℝ) : distToInt x = |x - round x| := by
  sorry

/-- The grid error is uniform in the speed ratio. -/
theorem kernel_uniform_error {w s y : ℝ} (hw : 0 < w) (hs : 0 < s) (hy : 0 < y) :
    |gridKernel w s y - kernel w s| ≤ (1 + 2 / w) / (2 * y) := by
  sorry

/-- A bound valid even for very small reduced speeds. -/
theorem kernel_global_bound {w s y : ℝ} (hw : 0 < w) (hw' : w ≤ 2)
    (hs : 0 < s) (hs' : s ≤ 1) (hy : 0 < y) :
    gridKernel w s y ≤ 3 + 2 / w := by
  sorry

/-- The discrete kernel converges to the two slice integrals. -/
theorem master_fubini_limit {w s : ℝ} (hw : 0 < w) (hs : 0 < s) :
    Tendsto (gridKernel w s) atTop (𝓝 (kernel w s)) := by
  sorry

/-- The limiting kernel attains its maximum at ratio one. -/
theorem kernel_maximum (w : ℝ) (hw : 0 < w) :
    IsGreatest (kernel w '' Ioc (0 : ℝ) 1) ((1 + w) / (2 + w)) := by
  sorry

/-- As the width decreases to zero the maximum approaches one half. -/
theorem kernel_maximum_limit :
    Tendsto (fun w : ℝ => (1 + w) / (2 + w)) (𝓝[>] 0) (𝓝 (1 / 2)) := by
  sorry

end CoprimeClearance
