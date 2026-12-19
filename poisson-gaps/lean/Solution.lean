module

public import PoissonGaps

public section
open Filter Topology
namespace PoissonGaps

theorem poisson_gap {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x) :
    (threshold : EReal) ≤ limsup (fun i ↦ (gap x i : EReal)) atTop := by
  exact threshold_bound hx hp

theorem threshold_numeric : 151004/100000 < threshold := by
  exact threshold_gt

theorem arbitrarily_late {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x)
    {G : ℝ} (hu : G < threshold) (N : ℕ) : ∃ i ≥ N, G < gap x i := by
  have ht : (3:ℝ)/2 < threshold := by linarith [threshold_gt]
  obtain ⟨i,hi,hN⟩ := ((gaps_frequently hx hp (le_max_right ..) (max_lt hu ht)).and_eventually
    (eventually_ge_atTop N)).exists
  exact ⟨i,hN,(le_max_left ..).trans_lt hi⟩

theorem long_gap_mass {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x)
    {G : ℝ} (hg : 3/2 ≤ G) :
    1/2 - (G-1/2)^2/2 + 2023/(48*4176) ≤ liminf (longMass x G) atTop := by
  exact mass_bound hx hp hg

theorem mass_at_151 {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x) :
    1/25000 < liminf (longMass x (151/100)) atTop := by
  exact lt_of_lt_of_le (by norm_num [margin]) (mass_bound hx hp (by norm_num))

theorem cs_tail {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x)
    {T : ℝ} (ht : 0 < T) : limsup (tail x T) atTop ≤ 1/(1+T) := by
  exact tail_bound hx hp ht

theorem positive_frequency {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x) :
    4/10^10 < (1/25000 - 1/50001)/(50000-1/2 : ℝ) ∧
      (1/25000 - 1/50001)/(50000-1/2) < liminf (frequency x (151/100)) atTop := by
  exact ⟨by norm_num, freq_bound hx hp⟩

theorem perfect_difference_gap {k : ℕ} {A : Finset (ZMod (k*k-k+1))}
    (hk : 100000 ≤ k) (ha : A.card = k) (hp : PerfectDifferences A) :
    ∃ a d, CyclicGap A a d ∧ 151*k < 100*d := by
  exact residue_gap hk ha hp

theorem interval_conventions (x : ℕ → ℝ) : PoissonPairs x ↔
    ∀ (a b : ℝ), a ≤ b → ∀ s : Set ℝ, Set.Ioo a b ⊆ s → s ⊆ Set.Icc a b →
      Tendsto (pairRate x s) atTop (𝓝 (b-a)) := by
  exact interval_iff x

end PoissonGaps
