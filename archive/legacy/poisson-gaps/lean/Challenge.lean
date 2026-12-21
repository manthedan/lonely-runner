module

public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Data.EReal.Basic
public import Mathlib.Data.ZMod.Basic
public import Mathlib.Topology.Order.LiminfLimsup

@[expose] public section

open Finset Filter Topology
namespace PoissonGaps

noncomputable section

def gap (x : ℕ → ℝ) (i : ℕ) := x (i+1) - x i

/-- Zero-based indexing, so that x 0 is the first point. -/
def UnitSpacing (x : ℕ → ℝ) : Prop :=
  (∀ i, 0 < x i) ∧ StrictMono x ∧
  Tendsto (fun n : ℕ ↦ x n / (n + 1 : ℝ)) atTop (𝓝 1)

/-- Both orientations, no diagonal. Half-open intervals fix the endpoint convention. -/
def PoissonPairs (x : ℕ → ℝ) : Prop :=
  ∀ a b : ℝ, a ≤ b →
    Tendsto (fun n : ℕ ↦
      (∑ i ∈ range n, ∑ j ∈ range n,
        if i ≠ j ∧ a < x j - x i ∧ x j - x i ≤ b then (1 : ℝ) else 0) / n)
      atTop (𝓝 (b - a))

/-- Number of ordered off-diagonal differences in a set, divided by the prefix length. -/
def pairRate (x : ℕ → ℝ) (s : Set ℝ) (n : ℕ) :=
  (∑ i ∈ range n, ∑ j ∈ range n,
    if i ≠ j then s.indicator (fun _u ↦ (1:ℝ)) (x j-x i) else 0) / n

/-- Centered mass above G in the first n gaps, per point. -/
def longMass (x : ℕ → ℝ) (G : ℝ) (n : ℕ) :=
  (∑ i ∈ range n, if G < gap x i then gap x i - 1/2 else 0) / (n + 1 : ℝ)

/-- Total excess over T in the first n gaps, per point. -/
def tail (x : ℕ → ℝ) (T : ℝ) (n : ℕ) :=
  (∑ i ∈ range n, max (gap x i - T) 0) / (n + 1 : ℝ)

/-- Number of the first n gaps strictly exceeding G, per point. -/
def frequency (x : ℕ → ℝ) (G : ℝ) (n : ℕ) :=
  (∑ i ∈ range n, if G < gap x i then (1 : ℝ) else 0) / (n + 1 : ℝ)

/-- Width of a mesh cell for the sequence bound. -/
def meshWidth : ℝ := 30403247 / 2500000000

/-- Negative integral of the inner kernel in mesh units. -/
def gain : ℝ :=
  4896826549288930661258554473371211114091453407 /
  33709591772181140349752654465382941414391808

def threshold : ℝ :=
  47*meshWidth + Real.sqrt (2*(1-47*meshWidth + gain*meshWidth^2))

/-- Infimum of the gap limsup over all admissible sequences, in the extended reals. -/
def nu : EReal :=
  sInf {L | ∃ x : ℕ → ℝ, UnitSpacing x ∧ PoissonPairs x ∧
    L = limsup (fun i ↦ (gap x i : EReal)) atTop}

/-- Every nonzero residue has a unique ordered representation. -/
def PerfectDifferences {v : ℕ} (A : Finset (ZMod v)) : Prop :=
  ∀ d : ZMod v, d ≠ 0 →
    ∃! p : ZMod v × ZMod v, p.1 ∈ A ∧ p.2 ∈ A ∧ p.2 - p.1 = d

/-- A forward step between consecutive points, allowing wraparound. -/
def CyclicGap {v : ℕ} (A : Finset (ZMod v)) (a : ZMod v) (d : ℕ) : Prop :=
  a ∈ A ∧ 0 < d ∧ d ≤ v ∧ a + d ∈ A ∧
    ∀ e : ℕ, 0 < e → e < d → a + e ∉ A

theorem poisson_gap {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x) :
    (threshold : EReal) ≤ limsup (fun i ↦ (gap x i : EReal)) atTop := by
  sorry

theorem threshold_numeric : 30403247/20000000 < threshold := by
  sorry

theorem poisson_gap_numeric {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x) :
    ((30403247/20000000 : ℝ) : EReal) < limsup (fun i ↦ (gap x i : EReal)) atTop := by
  sorry

theorem nu_numeric : ((30403247/20000000 : ℝ) : EReal) < nu := by
  sorry

theorem arbitrarily_late {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x)
    {G : ℝ} (hu : G < threshold) (N : ℕ) : ∃ i ≥ N, G < gap x i := by
  sorry

theorem long_gap_mass {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x)
    {w G : ℝ} (hw : 1/2 ≤ 47*w) (hg : 125*w ≤ G) :
    1-47*w - (G-47*w)^2/2 + gain*w^2 ≤ liminf (longMass x G) atTop := by
  sorry

theorem mass_at_151 {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x) :
    95/10000 < liminf (longMass x (151/100)) atTop := by
  sorry

theorem mass_at_152016235 {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x) :
    59/10^10 < liminf (longMass x (30403247/20000000)) atTop := by
  sorry

theorem cs_tail {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x)
    {T : ℝ} (ht : 0 < T) : limsup (tail x T) atTop ≤ 1/(1+T) := by
  sorry

theorem frequency_bound {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x)
    {w G T : ℝ} (hw : 1/2 ≤ 47*w) (hg : 125*w ≤ G) (ht : 1/2 < T) :
    (1-47*w - (G-47*w)^2/2 + gain*w^2 - 1/(1+T))/(T-1/2) ≤
      liminf (frequency x G) atTop := by
  sorry

theorem frequency_at_151 {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x) :
    1/45000 < liminf (frequency x (151/100)) atTop := by
  sorry

theorem positive_frequency {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x) :
    87/10^19 < liminf (frequency x (30403247/20000000)) atTop := by
  sorry

theorem perfect_difference_gap {k : ℕ} {A : Finset (ZMod (k*k-k+1))}
    (hk : 100000 ≤ k) (ha : A.card = k) (hp : PerfectDifferences A) :
    ∃ a d, CyclicGap A a d ∧ 380037*k < 250000*d := by
  sorry

theorem interval_conventions (x : ℕ → ℝ) : PoissonPairs x ↔
    ∀ (a b : ℝ), a ≤ b → ∀ s : Set ℝ, Set.Ioo a b ⊆ s → s ⊆ Set.Icc a b →
      Tendsto (pairRate x s) atTop (𝓝 (b-a)) := by
  sorry

end
end PoissonGaps
