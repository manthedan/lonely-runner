module

public import PoissonGaps

public section
open Filter Topology
namespace PoissonGaps

theorem poisson_gap {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x) :
    (threshold : EReal) ≤ limsup (fun i ↦ (gap x i : EReal)) atTop := by
  exact threshold_bound hx hp

theorem threshold_numeric : 30403247/20000000 < threshold := by
  exact threshold_gt

theorem poisson_gap_numeric {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x) :
    ((30403247/20000000 : ℝ) : EReal) < limsup (fun i ↦ (gap x i : EReal)) atTop := by
  exact (EReal.coe_lt_coe_iff.mpr threshold_numeric).trans_le (poisson_gap hx hp)

theorem nu_numeric : ((30403247/20000000 : ℝ) : EReal) < nu := by
  refine (EReal.coe_lt_coe_iff.mpr threshold_numeric).trans_le (le_sInf ?_)
  rintro L ⟨x,hx,hp,rfl⟩
  exact poisson_gap hx hp

theorem arbitrarily_late {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x)
    {G : ℝ} (hu : G < threshold) (N : ℕ) : ∃ i ≥ N, G < gap x i := by
  have ht : 125*meshWidth < threshold := by norm_num [meshWidth]; exact threshold_gt
  obtain ⟨i,hi,hN⟩ := ((gaps_frequently hx hp (le_max_right ..) (max_lt hu ht)).and_eventually
    (eventually_ge_atTop N)).exists
  exact ⟨i,hN,(le_max_left ..).trans_lt hi⟩

theorem long_gap_mass {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x)
    {w G : ℝ} (hw : 1/2 ≤ 47*w) (hg : 125*w ≤ G) :
    1-47*w - (G-47*w)^2/2 + gain*w^2 ≤ liminf (longMass x G) atTop := by
  exact mass_bound hx hp hw hg

theorem mass_at_151 {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x) :
    95/10000 < liminf (longMass x (151/100)) atTop := by
  exact lt_of_lt_of_le (by norm_num [gain])
    (long_gap_mass (w := 151/12500) hx hp (by norm_num) (by norm_num))

theorem mass_at_152016235 {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x) :
    59/10^10 < liminf (longMass x (30403247/20000000)) atTop := by
  exact lt_of_lt_of_le (by norm_num [gain,meshWidth])
    (long_gap_mass (w := meshWidth) hx hp (by norm_num [meshWidth]) (by norm_num [meshWidth]))

theorem cs_tail {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x)
    {T : ℝ} (ht : 0 < T) : limsup (tail x T) atTop ≤ 1/(1+T) := by
  exact tail_bound hx hp ht

theorem frequency_bound {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x)
    {w G T : ℝ} (hw : 1/2 ≤ 47*w) (hg : 125*w ≤ G) (ht : 1/2 < T) :
    (1-47*w - (G-47*w)^2/2 + gain*w^2 - 1/(1+T))/(T-1/2) ≤
      liminf (frequency x G) atTop := by
  exact freq_bound hx hp hw hg ht

theorem frequency_at_151 {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x) :
    1/45000 < liminf (frequency x (151/100)) atTop := by
  exact lt_of_lt_of_le (by norm_num [gain])
    (frequency_bound (w := 151/12500) (T := 210) hx hp (by norm_num) (by norm_num) (by norm_num))

theorem positive_frequency {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x) :
    87/10^19 < liminf (frequency x (30403247/20000000)) atTop := by
  exact lt_of_lt_of_le (by norm_num [gain,meshWidth])
    (frequency_bound (w := meshWidth) (T := 340000000) hx hp
      (by norm_num [meshWidth]) (by norm_num [meshWidth]) (by norm_num))

theorem perfect_difference_gap {k : ℕ} {A : Finset (ZMod (k*k-k+1))}
    (hk : 100000 ≤ k) (ha : A.card = k) (hp : PerfectDifferences A) :
    ∃ a d, CyclicGap A a d ∧ 380037*k < 250000*d := by
  exact residue_gap hk ha hp

theorem interval_conventions (x : ℕ → ℝ) : PoissonPairs x ↔
    ∀ (a b : ℝ), a ≤ b → ∀ s : Set ℝ, Set.Ioo a b ⊆ s → s ⊆ Set.Icc a b →
      Tendsto (pairRate x s) atTop (𝓝 (b-a)) := by
  exact interval_iff x

end PoissonGaps
