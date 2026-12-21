module

public import PoissonGaps.Scale

@[expose] public section
open Finset MeasureTheory
namespace PoissonGaps
noncomputable section

def step (t u : ℝ) : ℝ := if t ≤ u then 1 else 0

theorem step_mono (t : ℝ) : Monotone (step t) := by
  intro u v h
  unfold step
  split_ifs <;> first | exact le_rfl | linarith

def ramp (a b t : ℝ) := max (b-t) 0 - max (a-t) 0

theorem step_area {a b : ℝ} (hab : a ≤ b) (t : ℝ) :
    (∫ u in a..b, step t u) = ramp a b t := by
  have he : step t = (Set.Ici t).indicator (fun _ ↦ (1 : ℝ)) := rfl
  have hs : Set.Ioc a b ∩ Set.Ici t =ᵐ[volume] Set.Ioc a b ∩ Set.Ioi t := by
    filter_upwards [(Ioi_ae_eq_Ici (a := t) (μ := volume))] with u hu
    simp only [Set.mem_inter_iff, hu]
  rw [he, intervalIntegral.integral_of_le hab, setIntegral_indicator measurableSet_Ici,
    setIntegral_congr_set hs, Set.Ioc_inter_Ioi, setIntegral_const, Real.volume_real_Ioc,
    smul_eq_mul, mul_one, ramp]
  rcases le_total t a with h|h
  · rw [max_eq_left h, max_eq_left (by linarith : 0 ≤ b-a),
      max_eq_left (by linarith : 0 ≤ b-t), max_eq_left (by linarith : 0 ≤ a-t)]
    ring
  · rw [max_eq_right h, max_eq_right (by linarith : a-t ≤ 0), sub_zero]

def edge (w : ℝ) (j : ℕ) : ℝ := j*w

theorem edge_succ (w : ℝ) (j : ℕ) : edge w (j+1) = edge w j + w := by
  unfold edge
  push_cast
  ring

variable {w G t : ℝ}

theorem edge_le (hw : 0 < w) (j : ℕ) : edge w j ≤ edge w (j+1) := by
  rw [edge_succ]; linarith

def low (w : ℝ) (m : ℕ) (t : ℝ) :=
  ∑ j ∈ range m, fall j * ramp (edge w j) (edge w (j+1)) t

theorem low_end (hw : 0 < w) {m : ℕ} (ht : edge w m ≤ t) : low w m t = 0 := by
  apply sum_eq_zero
  intro j hj
  have h : edge w (j+1) ≤ t := by
    refine le_trans ?_ ht
    unfold edge
    gcongr
    exact mem_range.mp hj
  have h' := (edge_le hw j).trans h
  simp [ramp, max_eq_right (sub_nonpos.mpr h), max_eq_right (sub_nonpos.mpr h')]

theorem low_eval (hw : 0 < w) (ht : 0 ≤ t) (m : ℕ) (hm : m ≤ 47) (he : t ≤ edge w m) :
    low w m t = w * (kernel (t/w) - value m) := by
  induction m with
  | zero =>
    have ht' : t = 0 := le_antisymm (by simpa [edge] using he) ht
    simp [ht',kernel_zero,value_zero,low]
  | succ j ih =>
    rw [low,sum_range_succ]
    change low w j t + _ = _
    rw [edge_succ] at he ⊢
    rcases le_total t (edge w j) with h|h
    · rw [ih (by omega) h,ramp,max_eq_left (by linarith : 0 ≤ edge w j + w - t),
        max_eq_left (sub_nonneg.mpr h),fall]
      ring
    · rw [low_end hw h,ramp,max_eq_left (by linarith : 0 ≤ edge w j + w - t),
        max_eq_right (sub_nonpos.mpr h),fall]
      unfold edge at *
      rw [kernel_interp (by omega : j < 189) ((le_div_iff₀ hw).mpr h)
        ((div_le_iff₀ hw).mpr (by linarith))]
      field_simp
      ring

/-- Integrate the cumulative count against negative slopes, with one jump at G. -/
def transform (w G : ℝ) (F : ℝ → ℝ) :=
  (∑ j ∈ range 47, fall j * ∫ u in edge w j..edge w (j+1), F u) +
    ((G-47*w)*F G - ∫ u in (47*w)..G, F u)

theorem test_eq (hw : 0 < w) (hG : 125*w ≤ G) (ht : 0 ≤ t) :
    probe w G t = transform w G (step t) := by
  unfold transform
  simp_rw [step_area (edge_le hw _) t,step_area (by linarith : 47*w ≤ G) t]
  change probe w G t = low w 47 t + _
  have e : edge w 47 = 47*w := by norm_num [edge]
  by_cases hb : t ≤ 47*w
  · rw [low_eval hw ht _ le_rfl (by rw [e]; exact hb),value_break,probe,test,
      ite_eq_left ((div_le_iff₀ hw).mpr hb),step,ite_eq_left (by linarith : t ≤ G),ramp,
      max_eq_left (by linarith : 0 ≤ G-t),max_eq_left (sub_nonneg.mpr hb)]
    ring
  rw [low_end hw (by rw [e]; linarith),probe,test,ite_eq_right (mt (div_le_iff₀ hw).mp hb),
    step,ramp,max_eq_right (by linarith : 47*w-t ≤ 0)]
  by_cases h : t ≤ G
  · rw [ite_eq_left h,ite_eq_left (div_le_div_of_nonneg_right h hw.le),
      max_eq_left (by linarith : 0 ≤ G-t),mul_sub,mul_div_cancel₀ _ hw.ne']
    ring
  · rw [ite_eq_right h,ite_eq_right (mt (div_le_div_iff_of_pos_right hw).mp h),
      max_eq_right (by linarith : G-t ≤ 0)]
    ring

def area (w G : ℝ) := moment*w^2/2 + (G-47*w)^2/2

theorem transform_id (w G : ℝ) : transform w G id = area w G := by
  have he (j : ℕ) : fall j * ((edge w (j+1)^2 - edge w j^2)/2) =
      fall j * (2*(j : ℝ)+1) * w^2 / 2 := by
    rw [edge_succ,edge]
    ring
  simp only [transform,id_eq,integral_id,he,← sum_div,← sum_mul,kernel_area,area]
  ring

end
end PoissonGaps
