module

public import CoprimeClearance.Basic
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Integrate a truncated linear function and maximize the symmetrized continuum kernel. -/

@[expose] public section
noncomputable section
namespace CoprimeClearance
open MeasureTheory Set Filter Topology

def area (k a b : ℝ) := ∫ z in (0 : ℝ)..a, min (k * z) b

theorem area_linear {k a b : ℝ} (hk : 0 < k) (ha : 0 ≤ a) (hs : k * a ≤ b) :
    area k a b = k * a ^ 2 / 2 := by
  unfold area
  have h : EqOn (fun z => min (k * z) b) (fun z => k * z) (uIcc 0 a) := by
    rw [uIcc_of_le ha]
    exact fun z hz => min_eq_left ((mul_le_mul_of_nonneg_left hz.2 hk.le).trans hs)
  rw [intervalIntegral.integral_congr h, intervalIntegral.integral_const_mul, integral_id]
  ring

theorem area_flat {k a b : ℝ} (hk : 0 < k) (hb : 0 ≤ b) (hs : b ≤ k * a) :
    area k a b = a * b - b ^ 2 / (2 * k) := by
  have hc : Continuous (fun z : ℝ => min (k * z) b) := by fun_prop
  have h : EqOn (fun z => min (k * z) b) (fun _ => b) (uIcc (b / k) a) := by
    rw [uIcc_of_le ((div_le_iff₀' hk).mpr hs)]
    exact fun z hz => min_eq_right ((div_le_iff₀' hk).mp hz.1)
  unfold area
  rw [← intervalIntegral.integral_add_adjacent_intervals
    (hc.intervalIntegrable 0 (b / k)) (hc.intervalIntegrable (b / k) a),
    intervalIntegral.integral_congr h, intervalIntegral.integral_const, smul_eq_mul]
  rw [show (∫ z in (0 : ℝ)..b / k, min (k * z) b) = k * (b / k) ^ 2 / 2 from
    area_linear hk (div_nonneg hb hk.le) (by rw [mul_div_cancel₀ _ hk.ne'])]
  field_simp
  ring

theorem area_pair {k a b : ℝ} (hk : 1 ≤ k) (ha : 0 < a) (hb : 0 < b) (hle : b ≤ a) :
    area k a b + area k b a ≤ (2 - 1 / k) * (a * b) := by
  have hk' : 0 < k := by linarith
  rw [area_flat hk' hb.le (by nlinarith)]
  rcases le_total a (k * b) with h | h
  · rw [area_flat hk' ha.le h]
    field_simp
    nlinarith [sq_nonneg (a - b)]
  · rw [area_linear hk' hb.le h]
    field_simp
    nlinarith [mul_nonneg (mul_nonneg (sub_nonneg.mpr hk) (sub_nonneg.mpr h)) hb.le,
      sq_nonneg ((k - 1) * b)]

theorem kernel_max (w : ℝ) (hw : 0 < w) :
    IsGreatest (kernel w '' Ioc (0 : ℝ) 1) ((1 + w) / (2 + w)) := by
  have hk : 1 ≤ 1 + w / 2 := by linarith
  have hp : 0 < 1 + w / 2 := by positivity
  constructor
  · refine ⟨1, ⟨zero_lt_one, le_rfl⟩, ?_⟩
    change (area (1 + w / 2) 1 1 + area (1 + w / 2) 1 1) / (2 * 1) = _
    rw [area_flat hp zero_le_one (by linarith)]
    field_simp
    ring
  · rintro _ ⟨s, hs, rfl⟩
    have h := area_pair hk zero_lt_one hs.1 hs.2
    apply (div_le_iff₀ (mul_pos zero_lt_two hs.1)).mpr
    refine h.trans (le_of_eq ?_)
    field_simp
    ring

theorem kernel_tendsto :
    Tendsto (fun w : ℝ => (1 + w) / (2 + w)) (𝓝[>] 0) (𝓝 (1 / 2)) := by
  have h : ContinuousAt (fun w : ℝ => (1 + w) / (2 + w)) 0 := by fun_prop (disch := norm_num)
  simpa using h.continuousWithinAt (s := Ioi 0) |>.tendsto

end CoprimeClearance
