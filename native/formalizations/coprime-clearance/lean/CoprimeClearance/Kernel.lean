module

public import CoprimeClearance.Discrepancy
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Pass from integer displacements to the continuum kernel, uniformly in the speed ratio. -/

@[expose] public section
noncomputable section
namespace CoprimeClearance
open MeasureTheory Set Finset Filter Topology

theorem uniform_error {w s y : ℝ} (hw : 0 < w) (hs : 0 < s) (hy : 0 < y) :
    |gridKernel w s y - kernel w s| ≤ (1 + 2 / w) / (2 * y) := by
  have hp : 0 < w / 2 := by positivity
  have ha := (grid_error hp zero_lt_one hs hy).trans (min_le_right ..)
  have hb := (grid_error hp hs zero_lt_one hy).trans (min_le_left ..)
  let A := area (1 + w / 2) 1 s
  let B := area (1 + w / 2) s 1
  have he : gridKernel w s y - kernel w s =
      ((gridSum (w / 2) 1 s y - A * y) + (gridSum (w / 2) s 1 y - B * y)) / (2 * s * y) := by
    change _ / (2 * s * y) - (A + B) / (2 * s) = _
    field_simp
    ring
  rw [he, abs_div, abs_of_pos (by positivity : 0 < 2 * s * y)]
  refine (div_le_div_of_nonneg_right ((abs_add_le ..).trans (add_le_add ha hb))
    (by positivity : 0 ≤ 2 * s * y)).trans ?_
  exact le_of_eq (by field_simp; ring)

theorem grid_limit {w s : ℝ} (hw : 0 < w) (hs : 0 < s) :
    Tendsto (gridKernel w s) atTop (𝓝 (kernel w s)) := by
  apply tendsto_iff_dist_tendsto_zero.mpr
  refine squeeze_zero' (Eventually.of_forall fun _ => dist_nonneg) ?_
    ((tendsto_const_nhds (x := 1 + 2 / w)).div_atTop
      (tendsto_id.const_mul_atTop (by norm_num : (0 : ℝ) < 2)))
  filter_upwards [eventually_gt_atTop (0 : ℝ)] with y hy
  rw [Real.dist_eq]
  exact uniform_error hw hs hy

theorem grid_empty {p a b y : ℝ} (h : ((a + b) / 2 + p * a) * y < 1) :
    gridSum p a b y = 0 := by
  have hl : ⌊((a + b) / 2 + p * a) * y⌋ < (1:ℤ) := Int.floor_lt.mpr (by simpa using h)
  unfold gridSum
  rw [Finset.Icc_eq_empty_of_lt hl, sum_empty]

theorem global_kernel {w s y : ℝ} (hw : 0 < w) (hw' : w ≤ 2)
    (hs : 0 < s) (hs' : s ≤ 1) (hy : 0 < y) :
    gridKernel w s y ≤ 3 + 2 / w := by
  by_cases h : (1 + w / 2) * y < 1
  · have h₁ : ((1 + s) / 2 + w / 2 * 1) * y < 1 := by nlinarith
    have h₂ : ((s + 1) / 2 + w / 2 * s) * y < 1 :=
      lt_of_le_of_lt (mul_le_mul_of_nonneg_right (by nlinarith) hy.le) h
    rw [gridKernel, grid_empty h₁, grid_empty h₂, add_zero, zero_div]
    positivity
  have h₁ : kernel w s ≤ (1 + w) / (2 + w) := (kernel_max w hw).2 ⟨s, ⟨hs, hs'⟩, rfl⟩
  have h₂ : (1 + w) / (2 + w) ≤ 1 := by rw [div_le_iff₀ (by positivity)]; linarith
  have h₃ : (1 + 2 / w) / (2 * y) ≤ 1 + 2 / w := by
    rw [div_le_iff₀ (by positivity)]
    exact le_mul_of_one_le_right (by positivity) (by nlinarith)
  linarith [(abs_le.mp (uniform_error hw hs hy)).2]

end CoprimeClearance
