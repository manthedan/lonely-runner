module

public import PoissonGaps.Ramps

@[expose] public section
open Finset MeasureTheory Filter Topology
namespace PoissonGaps
noncomputable section

variable {ι : Type} (S : Finset ι) (d : ι → ℝ)

def countTo (u : ℝ) := ∑ i ∈ S, step (d i) u

theorem count_mono : Monotone (countTo S d) :=
  fun _ _ h ↦ sum_le_sum fun i _ ↦ step_mono (d i) h

theorem count_nonneg (u : ℝ) : 0 ≤ countTo S d u := by
  exact sum_nonneg fun _ _ ↦ by unfold step; split <;> norm_num

theorem count_integral (a b : ℝ) :
    (∫ u in a..b, countTo S d u) = ∑ i ∈ S, ∫ u in a..b, step (d i) u :=
  intervalIntegral.integral_finsetSum fun i _ ↦ (step_mono (d i)).intervalIntegrable

theorem test_sum {w G : ℝ} (hw : 0 < w) (hG : 125*w ≤ G) (hd : ∀ i ∈ S, 0 ≤ d i) :
    (∑ i ∈ S, probe w G (d i)) = transform w G (countTo S d) := by
  rw [sum_congr rfl (fun i hi ↦ test_eq hw hG (hd i hi))]
  unfold transform
  rw [sum_add_distrib, sum_comm, sum_sub_distrib, ← mul_sum]
  simp_rw [count_integral, mul_sum]
  rw [countTo, mul_sum]

theorem transform_scale (w G c : ℝ) (F : ℝ → ℝ) :
    transform w G (fun u ↦ F u / c) = transform w G F / c := by
  simp only [transform, intervalIntegral.integral_div, ← mul_div_assoc,
    ← sub_div, ← sum_div, ← add_div]

/-- Integrate finite counts of half-open intervals. Monotonicity supplies
a common bound, including on the very first segment starting at zero. -/
theorem integral_limit (F : ℕ → ℝ → ℝ) (hm : ∀ n, Monotone (F n))
    (hp : ∀ n u, 0 ≤ F n u)
    (hl : ∀ u : ℝ, 0 ≤ u → Tendsto (fun n ↦ F n u) atTop (𝓝 u))
    {a b : ℝ} (ha : 0 ≤ a) (hab : a ≤ b) :
    Tendsto (fun n ↦ ∫ u in a..b, F n u) atTop (𝓝 (∫ u in a..b, id u)) := by
  apply intervalIntegral.tendsto_integral_filter_of_dominated_convergence (fun _ ↦ b+1)
  · exact Eventually.of_forall fun n ↦ (hm n).measurable.aestronglyMeasurable
  · filter_upwards [(hl b (ha.trans hab)).eventually (gt_mem_nhds (by linarith : b < b+1))]
      with n hn
    refine Eventually.of_forall fun u hu ↦ ?_
    rw [Set.uIoc_of_le hab] at hu
    rw [Real.norm_eq_abs, abs_of_nonneg (hp n u)]
    exact ((hm n) hu.2).trans (le_of_lt hn)
  · exact intervalIntegrable_const
  · refine Eventually.of_forall fun u hu ↦ ?_
    rw [Set.uIoc_of_le hab] at hu
    exact hl u (ha.trans hu.1.le)

theorem transform_limit (F : ℕ → ℝ → ℝ) (hm : ∀ n, Monotone (F n))
    (hp : ∀ n u, 0 ≤ F n u)
    (hl : ∀ u : ℝ, 0 ≤ u → Tendsto (fun n ↦ F n u) atTop (𝓝 u))
    {w G : ℝ} (hw : 0 < w) (hG : 125*w ≤ G) :
    Tendsto (fun n ↦ transform w G (F n)) atTop (𝓝 (area w G)) := by
  rw [← transform_id]
  unfold transform
  apply Tendsto.add
  · exact tendsto_finsetSum _ fun j _ ↦ (integral_limit F hm hp hl
      (by unfold edge; positivity) (edge_le hw j)).const_mul _
  · exact (((hl G (by linarith)).const_mul _).sub
      (integral_limit F hm hp hl (by positivity) (by linarith)))

end
end PoissonGaps
