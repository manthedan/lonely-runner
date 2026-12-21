module

public import PoissonGaps.Limits

@[expose] public section
open Finset Filter Topology
namespace PoissonGaps
noncomputable section

theorem threshold_gt : 30403247/20000000 < threshold := by
  rw [threshold, ← sub_lt_iff_lt_add', Real.lt_sqrt (by norm_num [meshWidth])]
  norm_num [meshWidth,gain]

theorem margin_pos {G : ℝ} (hg : 125*meshWidth ≤ G) (hu : G < threshold) :
    0 < margin meshWidth G := by
  rw [threshold, ← sub_lt_iff_lt_add', Real.lt_sqrt (by linarith [show 0 < meshWidth by norm_num [meshWidth]])] at hu
  unfold margin
  linarith

/-- If only finitely many gaps exceed G, their total centered mass is
eventually constant before division by the number of points. -/
theorem gaps_frequently {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x)
    {G : ℝ} (hg : 125*meshWidth ≤ G) (hu : G < threshold) :
    ∃ᶠ i in atTop, G < gap x i := by
  by_contra hn
  rw [not_frequently] at hn
  obtain ⟨N,hN⟩ := eventually_atTop.mp hn
  let f := fun i ↦ if G < gap x i then gap x i - 1/2 else 0
  have hl : Tendsto (longMass x G) atTop (𝓝 0) := by
    apply (const_limit (∑ i ∈ range N, f i)).congr'
    filter_upwards [eventually_ge_atTop N] with n hn
    change _ = (∑ i ∈ range n, f i) / (n + 1 : ℝ)
    rw [← sum_range_add_sum_Ico f hn, sum_eq_zero (s := Ico N n) (f := f)
      (fun i hi ↦ ite_eq_right (hN i (mem_Ico.mp hi).1)), add_zero]
  have hm := mass_bound hx hp (by norm_num [meshWidth]) hg
  rw [hl.liminf_eq] at hm
  exact (margin_pos hg hu).not_ge hm

theorem threshold_bound {x : ℕ → ℝ} (hx : UnitSpacing x) (hp : PoissonPairs x) :
    (threshold : EReal) ≤ limsup (fun i ↦ (gap x i : EReal)) atTop := by
  by_contra! h
  obtain ⟨a,ha,hb⟩ := EReal.exists_between_coe_real h
  have ht : 125*meshWidth < threshold := by norm_num [meshWidth]; exact threshold_gt
  have hu : max a (125*meshWidth) < threshold := max_lt (EReal.coe_lt_coe_iff.mp hb) ht
  have he := (limsup_le_iff (u := fun i ↦ (gap x i : EReal)) (f := atTop)).mp
    le_rfl (max a (125*meshWidth) : ℝ) (ha.trans_le (EReal.coe_le_coe_iff.mpr (le_max_left ..)))
  obtain ⟨i,hi,hj⟩ := ((gaps_frequently hx hp (le_max_right ..) hu).and_eventually he).exists
  exact hi.not_gt (EReal.coe_lt_coe_iff.mp hj)

end
end PoissonGaps
