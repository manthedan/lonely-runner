module

public import PoissonGaps.Ramps

@[expose] public section
open Finset MeasureTheory Filter Topology
namespace PoissonGaps
noncomputable section

theorem tent_area {a : ℝ} (ha : 0 ≤ a) (hb : a ≤ 1/2) :
    (∫ t in (0 : ℝ)..(1/2), max (a-t) 0) = a^2/2 := by
  have hc : Continuous (fun t : ℝ ↦ max (a-t) 0) := by fun_prop
  rw [← intervalIntegral.integral_add_adjacent_intervals
    (hc.intervalIntegrable 0 a) (hc.intervalIntegrable a (1/2))]
  have e : (∫ t in (0 : ℝ)..a, max (a-t) 0) = ∫ t in (0 : ℝ)..a, a-t := by
    apply intervalIntegral.integral_congr
    rw [Set.uIcc_of_le ha]
    exact fun t ht ↦ max_eq_left (sub_nonneg.mpr ht.2)
  have f : (∫ t in a..(1/2), max (a-t) 0) = ∫ _ in a..(1/2), (0 : ℝ) := by
    apply intervalIntegral.integral_congr
    rw [Set.uIcc_of_le hb]
    exact fun t ht ↦ max_eq_right (sub_nonpos.mpr ht.1)
  rw [e, f, intervalIntegral.integral_sub (g := fun t ↦ t) intervalIntegrable_const
    (continuous_id.intervalIntegrable ..), integral_id, intervalIntegral.integral_const,
    intervalIntegral.integral_const, smul_eq_mul, smul_eq_mul]
  ring

theorem kernel_integral : (∫ t in (0 : ℝ)..(1/2), kernel t) = -2023/48 := by
  have e : Set.EqOn kernel (low 12) (Set.uIcc 0 (1/2)) := by
    rw [Set.uIcc_of_le (by norm_num : (0 : ℝ) ≤ 1/2)]
    intro t ht
    rw [low_eval ht.1 12 le_rfl (by norm_num [edge]; exact ht.2), show knot 12 = 0 by decide]
    simp
  have hc (a : ℝ) : Continuous (fun t : ℝ ↦ max (a-t) 0) := by fun_prop
  have hr (j : ℕ) : Continuous (fun t ↦ 24 * (fall j : ℝ) * ramp (edge j) (edge (j+1)) t) :=
    continuous_const.mul ((hc _).sub (hc _))
  rw [intervalIntegral.integral_congr e]
  unfold low
  rw [intervalIntegral.integral_finsetSum (fun j _ ↦ (hr j).intervalIntegrable ..),
    ← kernel_area, sum_div]
  refine sum_congr rfl fun j hj ↦ ?_
  have h : (j : ℝ)+1 ≤ 12 := by exact_mod_cast mem_range.mp hj
  rw [intervalIntegral.integral_const_mul]
  unfold ramp
  rw [intervalIntegral.integral_sub ((hc _).intervalIntegrable ..)
    ((hc _).intervalIntegrable ..), edge_succ]
  unfold edge
  rw [tent_area (by positivity) (by linarith), tent_area (by positivity) (by linarith)]
  ring

variable {ι : Type} (S : Finset ι) (d : ι → ℝ)

def countTo (u : ℝ) := ∑ i ∈ S, step (d i) u

theorem count_mono : Monotone (countTo S d) :=
  fun _ _ h ↦ sum_le_sum fun i _ ↦ step_mono (d i) h

theorem count_nonneg (u : ℝ) : 0 ≤ countTo S d u := by
  exact sum_nonneg fun _ _ ↦ by unfold step; split <;> norm_num

theorem count_integral (a b : ℝ) :
    (∫ u in a..b, countTo S d u) = ∑ i ∈ S, ∫ u in a..b, step (d i) u :=
  intervalIntegral.integral_finsetSum fun i _ ↦ (step_mono (d i)).intervalIntegrable

theorem test_sum {G : ℝ} (hG : 3/2 ≤ G) (hd : ∀ i ∈ S, 0 ≤ d i) :
    (∑ i ∈ S, test G (d i)) = transform G (countTo S d) := by
  rw [sum_congr rfl (fun i hi ↦ test_eq hG (hd i hi))]
  unfold transform
  rw [sum_add_distrib, sum_comm, ← mul_sum, sum_sub_distrib, ← mul_sum]
  simp_rw [count_integral, mul_sum]
  rw [countTo, mul_sum]

theorem transform_scale (G c : ℝ) (F : ℝ → ℝ) :
    transform G (fun u ↦ F u / c) = transform G F / c := by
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
    {G : ℝ} (hG : 3/2 ≤ G) :
    Tendsto (fun n ↦ transform G (F n)) atTop (𝓝 (area G)) := by
  rw [← transform_id]
  unfold transform
  apply Tendsto.add
  · exact tendsto_finsetSum _ fun j _ ↦ (integral_limit F hm hp hl
      (by unfold edge; positivity) (edge_le j)).const_mul _
  · exact (((hl G (by linarith)).const_mul _).sub
      (integral_limit F hm hp hl (by norm_num) (by linarith))).const_mul _

end
end PoissonGaps
