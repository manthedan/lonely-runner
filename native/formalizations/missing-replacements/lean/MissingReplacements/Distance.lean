module

public import MissingReplacements.Basic
import Mathlib.Tactic.FieldSimp

@[expose] public section

namespace MissingReplacements
open MeasureTheory

theorem distance_formula (x : ℝ) :
    distToInt x = Metric.infDist x (Set.range ((↑) : ℤ → ℝ)) := by
  apply le_antisymm
  · rw [Metric.le_infDist (Set.range_nonempty _)]
    rintro _ ⟨z, rfl⟩
    rw [Real.dist_eq]
    exact round_le x z
  · simpa only [Real.dist_eq, distToInt] using
      (Metric.infDist_le_dist_of_mem (x := x)
        (Set.mem_range_self (f := ((↑) : ℤ → ℝ)) (round x)))

theorem clear_open (N : ℕ) (V : Finset ℕ) : IsOpen {t | Clear N V t} := by
  have hc : Continuous distToInt := by
    simp_rw [funext distance_formula]
    exact Metric.continuous_infDist_pt _
  have he : {t | Clear N V t} =
      ⋂ v ∈ V, {t : ℝ | 1 / ((N : ℝ) + 1) < distToInt (v * t)} := by
    ext t
    simp [Clear]
  rw [he]
  exact isOpen_biInter_finset fun v _ =>
    isOpen_lt continuous_const (hc.comp (continuous_const.mul continuous_id))

theorem positive_volume {N : ℕ} {V : Finset ℕ} {t : ℝ}
    (ht : t ∈ Set.Ioo (0 : ℝ) 1) (hc : Clear N V t) :
    0 < volume {s ∈ Set.Ioo (0 : ℝ) 1 | Clear N V s} :=
  (isOpen_Ioo.inter (clear_open N V)).measure_pos volume ⟨t, ht, hc⟩

theorem rescale {g : ℕ} (hg : 0 < g) (N : ℕ) (V : Finset ℕ) (t : ℝ) :
    Clear N (V.image (g * ·)) (t / g) ↔ Clear N V t := by
  have he (v : ℕ) : ((g * v : ℕ) : ℝ) * (t / g) = (v : ℝ) * t := by
    push_cast
    field_simp
  simp only [Clear, Finset.forall_mem_image, he]

end MissingReplacements
