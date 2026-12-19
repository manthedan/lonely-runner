module

public import PoissonGaps.Bounds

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

def edge (j : ℕ) : ℝ := j/24

theorem edge_succ (j : ℕ) : edge (j+1) = edge j + 1/24 := by
  unfold edge
  push_cast
  ring

theorem edge_le (j : ℕ) : edge j ≤ edge (j+1) := by rw [edge_succ]; linarith

def low (m : ℕ) (t : ℝ) :=
  ∑ j ∈ range m, 24 * (fall j : ℝ) * ramp (edge j) (edge (j+1)) t

theorem low_end {m : ℕ} {t : ℝ} (ht : edge m ≤ t) : low m t = 0 := by
  apply sum_eq_zero
  intro j hj
  have h : edge (j+1) ≤ t := by
    refine le_trans ?_ ht
    unfold edge
    gcongr
    exact mem_range.mp hj
  have h' := (edge_le j).trans h
  simp [ramp, max_eq_right (sub_nonpos.mpr h), max_eq_right (sub_nonpos.mpr h')]

theorem low_eval {t : ℝ} (ht : 0 ≤ t) (m : ℕ) (hm : m ≤ 12) (he : t ≤ edge m) :
    low m t = kernel t - knot m := by
  induction m with
  | zero =>
    have ht' : t = 0 := by simpa [edge] using le_antisymm he (by simpa [edge] using ht)
    rw [ht', kernel_zero, show knot 0 = 573 by decide]
    norm_num [low]
  | succ j ih =>
    rw [low, sum_range_succ]
    change low j t + _ = _
    rw [edge_succ] at he ⊢
    rcases le_total t (edge j) with h|h
    · rw [ih (by omega) h, ramp, max_eq_left (by linarith : 0 ≤ edge j + 1/24 - t),
        max_eq_left (sub_nonneg.mpr h), fall, Int.cast_sub]
      ring
    · rw [low_end h, ramp, max_eq_left (by linarith : 0 ≤ edge j + 1/24 - t),
        max_eq_right (sub_nonpos.mpr h), fall, Int.cast_sub]
      unfold edge at *
      rw [kernel_interp (by omega : j < 36) (by linarith) (by linarith)]
      ring

/-- Summation by parts for the test function. Integrate the cumulative
count against the negative slopes and add the jump at G. -/
def transform (G : ℝ) (F : ℝ → ℝ) :=
  (∑ j ∈ range 12, 24 * (fall j : ℝ) * ∫ u in edge j..edge (j+1), F u) +
    4176 * ((G-1/2)*F G - ∫ u in (1/2)..G, F u)

theorem test_eq {G : ℝ} (hG : 3/2 ≤ G) {t : ℝ} (ht : 0 ≤ t) :
    test G t = transform G (step t) := by
  unfold transform
  simp_rw [step_area (edge_le _) t, step_area (by linarith : 1/2 ≤ G) t]
  change test G t = low 12 t + _
  have e : edge 12 = 1/2 := by norm_num [edge]
  by_cases hb : t ≤ 1/2
  · rw [low_eval ht _ le_rfl (e.symm ▸ hb), show knot 12 = 0 by decide, test,
      ite_eq_left hb, step, ite_eq_left (by linarith : t ≤ G), ramp,
      max_eq_left (by linarith : 0 ≤ G-t), max_eq_left (sub_nonneg.mpr hb)]
    push_cast
    ring
  rw [low_end (by rw [e]; linarith), test, ite_eq_right hb, step, ramp,
    max_eq_right (by linarith : 1/2-t ≤ 0)]
  split
  · rw [max_eq_left (by linarith : 0 ≤ G-t)]
    ring
  · rw [max_eq_right (by linarith : G-t ≤ 0)]
    ring

def area (G : ℝ) := -2023/48 + 4176*(G-1/2)^2/2

theorem transform_id (G : ℝ) : transform G id = area G := by
  have he (j : ℕ) : 24 * (fall j : ℝ) * ((edge (j+1)^2 - edge j^2)/2) =
      (fall j : ℝ) * (2*(j : ℝ)+1) / 48 := by
    rw [edge_succ, edge]
    ring
  simp only [transform, id_eq, integral_id, he, ← sum_div, kernel_area, area]
  ring

end
end PoissonGaps
