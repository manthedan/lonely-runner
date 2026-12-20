module

import Challenge

/-! Statement audit. Only the interface and its Mathlib imports are available. -/
open PoissonGaps Finset Filter Topology
namespace StatementAudit

-- Reconstruct the radical using the integer autocorrelation moment.
noncomputable def w : ℝ := 30403247 / 2500000000
noncomputable def c : ℝ :=
  4896826549288930661258554473371211114091453407 /
  33709591772181140349752654465382941414391808

#check (poisson_gap : ∀ {x : ℕ → ℝ}, UnitSpacing x → PoissonPairs x →
  ((47*w + Real.sqrt (2*(1-47*w + c*w^2)) : ℝ) : EReal) ≤
    limsup (fun i ↦ ((x (i+1) - x i : ℝ) : EReal)) atTop)

#check (threshold_numeric : 30403247/20000000 < 47*w + Real.sqrt (2*(1-47*w + c*w^2)))

#check (poisson_gap_numeric : ∀ {x : ℕ → ℝ}, UnitSpacing x → PoissonPairs x →
  ((30403247/20000000 : ℝ) : EReal) <
    limsup (fun i ↦ ((x (i+1) - x i : ℝ) : EReal)) atTop)

#check (nu_numeric : ((30403247/20000000 : ℝ) : EReal) <
  sInf {L | ∃ x : ℕ → ℝ, UnitSpacing x ∧ PoissonPairs x ∧
    L = limsup (fun i ↦ ((x (i+1)-x i : ℝ) : EReal)) atTop})

#check (arbitrarily_late : ∀ {x : ℕ → ℝ}, UnitSpacing x → PoissonPairs x →
  ∀ {G : ℝ}, G < threshold → ∀ N : ℕ, ∃ i ≥ N, G < x (i+1) - x i)

#check (long_gap_mass : ∀ {x : ℕ → ℝ}, UnitSpacing x → PoissonPairs x →
  ∀ {h G : ℝ}, 1/2 ≤ 47*h → 125*h ≤ G →
    1-47*h - (G-47*h)^2/2 + c*h^2 ≤ liminf (longMass x G) atTop)

#check (mass_at_151 : ∀ {x : ℕ → ℝ}, UnitSpacing x → PoissonPairs x →
  95/10000 < liminf (longMass x (151/100)) atTop)

#check (mass_at_152016235 : ∀ {x : ℕ → ℝ}, UnitSpacing x → PoissonPairs x →
  59/10^10 < liminf (longMass x (30403247/20000000)) atTop)

#check (cs_tail : ∀ {x : ℕ → ℝ}, UnitSpacing x → PoissonPairs x →
  ∀ {T : ℝ}, 0 < T → limsup (tail x T) atTop ≤ 1/(1+T))

#check (frequency_bound : ∀ {x : ℕ → ℝ}, UnitSpacing x → PoissonPairs x →
  ∀ {h G T : ℝ}, 1/2 ≤ 47*h → 125*h ≤ G → 1/2 < T →
    (1-47*h - (G-47*h)^2/2 + c*h^2 - 1/(1+T))/(T-1/2) ≤ liminf (frequency x G) atTop)

#check (frequency_at_151 : ∀ {x : ℕ → ℝ}, UnitSpacing x → PoissonPairs x →
  1/45000 < liminf (frequency x (151/100)) atTop)

#check (positive_frequency : ∀ {x : ℕ → ℝ}, UnitSpacing x → PoissonPairs x →
  87/10^19 < liminf (frequency x (30403247/20000000)) atTop)

#check (perfect_difference_gap : ∀ {k : ℕ} {A : Finset (ZMod (k*k-k+1))},
  100000 ≤ k → A.card = k → PerfectDifferences A →
  ∃ a d, CyclicGap A a d ∧ 380037*k < 250000*d)

#check (interval_conventions : ∀ x : ℕ → ℝ, PoissonPairs x ↔
  ∀ a b : ℝ, a ≤ b → ∀ s : Set ℝ, Set.Ioo a b ⊆ s → s ⊆ Set.Icc a b →
    Tendsto (pairRate x s) atTop (𝓝 (b-a)))

example (x : ℕ → ℝ) : UnitSpacing x ↔
    (∀ i, 0 < x i) ∧ StrictMono x ∧
      Tendsto (fun i ↦ x i / ((i:ℝ)+1)) atTop (𝓝 1) := Iff.rfl

-- The definition quantifies over signed intervals, including ones touching zero.
example (x : ℕ → ℝ) (h : PoissonPairs x) (a b : ℝ) (hab : a ≤ b) :
    Tendsto (fun n : ℕ ↦
      (∑ i ∈ range n, ∑ j ∈ range n,
        if i ≠ j ∧ a < x j - x i ∧ x j - x i ≤ b then (1:ℝ) else 0) / n)
      atTop (𝓝 (b-a)) := h a b hab

-- Two consecutive gaps, one exactly at the cutoff.
example : frequency (fun i ↦ (i:ℝ)^2) 1 2 = 1/3 := by
  unfold frequency
  rw [sum_range_succ, sum_range_succ]
  norm_num [gap]

example : longMass (fun i ↦ (i:ℝ)^2) 1 2 = 5/6 := by
  norm_num [longMass, gap, sum_range_succ]

example : tail (fun i ↦ (i:ℝ)^2) 2 2 = 1/3 := by
  norm_num [tail, gap, sum_range_succ]

example {v : ℕ} (A : Finset (ZMod v)) (h : PerfectDifferences A)
    (d : ZMod v) (hd : d ≠ 0) :
    ∃! p : ZMod v × ZMod v, p.1 ∈ A ∧ p.2 ∈ A ∧ p.2 - p.1 = d := h d hd

-- Wraparound in the three-point difference set modulo seven.
example : CyclicGap ({0,1,3} : Finset (ZMod 7)) 3 4 := by
  refine ⟨by decide,by decide,by decide,by decide,?_⟩
  intro e he he'
  have : e = 1 ∨ e = 2 ∨ e = 3 := by omega
  rcases this with rfl|rfl|rfl <;> decide

-- Both orientations at extremely small distance, still excluding the diagonal.
example : pairRate (fun i ↦ (i:ℝ)/10^12) (Set.Ioc 0 (1/10^12)) 2 = 1/2 := by
  norm_num [pairRate, sum_range_succ, Set.indicator, Set.mem_Ioc]

example : pairRate (fun i ↦ (i:ℝ)/10^12) (Set.Icc (-1/10^12) (1/10^12)) 2 = 1 := by
  norm_num [pairRate, sum_range_succ, Set.indicator, Set.mem_Icc]

example : PerfectDifferences ({0,1} : Finset (ZMod 3)) := by
  unfold PerfectDifferences ExistsUnique
  decide

end StatementAudit
