module

public import CoprimeClearance.Layers
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

/-! The integral of the translated section widths is the original area.
Evaluate the cut at b = pa and b = (1+p)a explicitly. -/

@[expose] public section
noncomputable section
namespace CoprimeClearance
open MeasureTheory Set

theorem breadth_formula {p t : ℝ} (hp : 0 < p) (ht : 0 ≤ t) (a b : ℝ) :
    breadth p a b t = (1 + p) * (a - t) -
      (max ((1 + p) * a - b) 0 - min (1 * t) (max ((1 + p) * a - b) 0)) / (1 + p) := by
  have hk : 0 < 1 + p := by positivity
  unfold breadth rightEnd leftEnd
  rw [one_mul]
  have h : (p * t - b) / (1 + p) ≤ t - a ↔ (1 + p) * a - b ≤ t := by
    rw [div_le_iff₀ hk]; constructor <;> intro h <;> linarith
  rcases le_total ((1 + p) * a - b) t with he | he
  · rw [max_eq_left (h.mpr he), min_eq_right (max_le he ht)]
    ring
  · have hf : t - a ≤ (p * t - b) / (1 + p) := (le_div_iff₀ hk).mpr (by linarith)
    rw [max_eq_right hf, max_eq_left (ht.trans he), min_eq_left he]
    field_simp
    ring

theorem breadth_eval {p a b M : ℝ} (hp : 0 < p) (hM : 0 ≤ M) :
    (∫ t in (0 : ℝ)..M, breadth p a b t) =
      (1 + p) * (M * a - M ^ 2 / 2) -
      (M * max ((1 + p) * a - b) 0 - area 1 M (max ((1 + p) * a - b) 0)) / (1 + p) := by
  let H := max ((1 + p) * a - b) 0
  let f (t : ℝ) := (1 + p) * (a - t)
  let g (t : ℝ) := (H - min (1 * t) H) / (1 + p)
  have h : EqOn (breadth p a b) (fun t => f t - g t) (uIcc 0 M) := by
    rw [uIcc_of_le hM]
    exact fun _ ht => breadth_formula hp ht.1 a b
  have hf : Continuous f := by unfold f; fun_prop
  have hg : Continuous g := by unfold g; fun_prop
  rw [intervalIntegral.integral_congr h, intervalIntegral.integral_sub
    (hf.intervalIntegrable ..) (hg.intervalIntegrable ..)]
  unfold f g
  have hm : Continuous (fun t : ℝ => min (1 * t) H) := by fun_prop
  rw [intervalIntegral.integral_const_mul, intervalIntegral.integral_sub
    (continuous_const.intervalIntegrable ..) (continuous_id'.intervalIntegrable ..),
    intervalIntegral.integral_div, intervalIntegral.integral_sub
    (continuous_const.intervalIntegrable ..) (hm.intervalIntegrable ..)]
  change (1 + p) * ((∫ _ in (0 : ℝ)..M, a) - (∫ x in (0 : ℝ)..M, x)) -
    ((∫ _ in (0 : ℝ)..M, H) - area 1 M H) / (1 + p) = _
  rw [intervalIntegral.integral_const, intervalIntegral.integral_const, integral_id]
  simp [H]

theorem breadth_integral {p a b : ℝ} (hp : 0 < p) (ha : 0 < a) (hb : 0 < b) :
    (∫ t in (0 : ℝ)..depth p a b, breadth p a b t) = area (1 + p) a b := by
  have hk : 0 < 1 + p := by positivity
  rw [breadth_eval hp (depth_pos hp ha hb).le]
  unfold depth
  rcases le_total b (p * a) with h | h
  · have h₁ := (div_le_iff₀' hp).mpr h
    rw [min_eq_right h₁, max_eq_left (by linarith : 0 ≤ (1 + p) * a - b),
      area_linear zero_lt_one (by positivity) (by linarith), area_flat hk hb.le (by linarith)]
    field_simp
    ring
  · rw [min_eq_left ((le_div_iff₀' hp).mpr h)]
    rcases le_total b ((1 + p) * a) with he | he
    · rw [max_eq_left (by linarith : 0 ≤ (1 + p) * a - b),
        area_flat zero_lt_one (by linarith) (by linarith), area_flat hk hb.le he]
      field_simp
      ring
    · rw [max_eq_right (by linarith : (1 + p) * a - b ≤ 0),
        area_flat zero_lt_one le_rfl (by linarith), area_linear hk ha.le he]
      ring

end CoprimeClearance
