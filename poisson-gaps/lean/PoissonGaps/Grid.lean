module

public import PoissonGaps.Integration

@[expose] public section
open Finset MeasureTheory
namespace PoissonGaps
noncomputable section

variable {F : ℝ → ℝ} {k v : ℕ}

theorem integral_error (hm : Monotone F)
    (hd : ∀ u, 0 ≤ u → u ≤ 151/100 → |F u - k*u| ≤ 1)
    {a b : ℝ} (ha : 0 ≤ a) (hab : a ≤ b) (hb : b ≤ 151/100) :
    |(∫ u in a..b, F u) - k * (∫ u in a..b, u)| ≤ b-a := by
  rw [← intervalIntegral.integral_const_mul, ← intervalIntegral.integral_sub
    hm.intervalIntegrable ((show Continuous (fun u : ℝ ↦ k*u) by fun_prop).intervalIntegrable a b)]
  have he : ‖∫ u in a..b, F u-k*u‖ ≤ 1 * |b-a| := by
    apply intervalIntegral.norm_integral_le_of_norm_le_const
    intro u hu
    rw [Set.uIoc_of_le hab] at hu
    rw [Real.norm_eq_abs]
    exact hd u (ha.trans hu.1.le) (hu.2.trans hb)
  rwa [Real.norm_eq_abs, one_mul, abs_of_nonneg (sub_nonneg.mpr hab)] at he

/-- Each grid count differs from its main term by at most one. On each
knot interval this costs at most the absolute change of the kernel. -/
theorem low_error (hm : Monotone F)
    (hd : ∀ u, 0 ≤ u → u ≤ 151/100 → |F u - k*u| ≤ 1) :
    (∑ j ∈ range 12, 24 * (fall j : ℝ) * ∫ u in edge j..edge (j+1), F u) -
      k * (∑ j ∈ range 12, 24 * (fall j : ℝ) * ∫ u in edge j..edge (j+1), u) ≤ 1521 := by
  rw [mul_sum, ← sum_sub_distrib, ← kernel_variation]
  refine sum_le_sum fun j hj ↦ ?_
  have h : (j : ℝ)+1 ≤ 12 := by exact_mod_cast mem_range.mp hj
  have e := integral_error hm hd (by unfold edge; positivity) (edge_le j)
    (by rw [edge_succ, edge]; linarith)
  rw [show edge (j+1) - edge j = 1/24 by rw [edge_succ]; ring] at e
  rw [mul_left_comm (k : ℝ), ← mul_sub]
  apply le_trans (le_abs_self _)
  rw [abs_mul, abs_mul, abs_of_pos (by norm_num : (0 : ℝ) < 24)]
  linarith [mul_le_mul_of_nonneg_left e (abs_nonneg (fall j : ℝ))]

theorem test_error (hm : Monotone F)
    (hd : ∀ u, 0 ≤ u → u ≤ 151/100 → |F u - k*u| ≤ 1) :
    transform (151/100) F ≤ k * area (151/100) + 5*4176/2 := by
  have h := low_error hm hd
  have e := (abs_le.mp (integral_error hm hd (by norm_num : (0 : ℝ) ≤ 1/2)
    (by norm_num : (1 : ℝ)/2 ≤ 151/100) le_rfl)).1
  have f := (abs_le.mp (hd (151/100) (by norm_num) le_rfl)).2
  rw [← transform_id]
  simp only [transform, id_eq]
  linarith only [h,e,f]

def grid (k : ℕ) (d : ℕ) := (d : ℝ)/k

theorem grid_count (hk : 0 < k) (hv : (k : ℝ)*(151/100) < v)
    (u : ℝ) (hu : 0 ≤ u) (hu' : u ≤ 151/100) :
    |countTo (Ico 1 v) (grid k) u - k*u| ≤ 1 := by
  have hkr : (0:ℝ) < k := by exact_mod_cast hk
  have h0 : 0 ≤ (k:ℝ)*u := by positivity
  have hv' : ⌊(k:ℝ)*u⌋₊ < v := (Nat.floor_lt h0).mpr
    ((mul_le_mul_of_nonneg_left hu' hkr.le).trans_lt hv)
  have he : (Ico 1 v).filter (fun d ↦ grid k d ≤ u) = Ioc 0 ⌊(k:ℝ)*u⌋₊ := by
    ext d
    rw [mem_filter, mem_Ico, mem_Ioc, grid, div_le_iff₀ hkr, mul_comm u,
      ← Nat.le_floor_iff h0]
    omega
  rw [countTo]
  simp only [step, sum_boole, he, Nat.card_Ioc, Nat.sub_zero]
  exact abs_le.mpr ⟨by linarith [Nat.lt_floor_add_one ((k:ℝ)*u)],
    by linarith [Nat.floor_le h0]⟩

theorem grid_bound (hk : 0 < k) (hv : (k : ℝ)*(151/100) < v) :
    ∑ d ∈ Ico 1 v, test (151/100) (grid k d) ≤ k * area (151/100) + 5*4176/2 := by
  rw [test_sum _ _ (by norm_num) (by intros; unfold grid; positivity)]
  exact test_error (count_mono ..) (grid_count hk hv)

end
end PoissonGaps
