module

public import CoprimeClearance.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

/-! Apply the pointwise square inequality to a finite sum of interval indicators. -/

@[expose] public section
noncomputable section
namespace CoprimeClearance
open MeasureTheory Set Finset
open scoped Classical

def mark (S : Set ℝ) := S.indicator (1 : ℝ → ℝ)

theorem mark_int {S : Set ℝ} (hm : MeasurableSet S) (hf : volume S ≠ ⊤) :
    Integrable (mark S) := by
  exact (integrable_indicator_iff hm).mpr (integrableOn_const hf)

theorem mark_eq {S : Set ℝ} (hm : MeasurableSet S) :
    ∫ x, mark S x = volume.real S := integral_indicator_one hm

theorem mark_mul (S T : Set ℝ) (x : ℝ) :
    mark (S ∩ T) x = mark S x * mark T x := by
  simp only [mark, Set.indicator, mem_inter_iff, Pi.one_apply]
  split_ifs <;> simp_all

/-- A finite second moment estimate with a free cutoff. -/
theorem moment {ι : Type} (I : Finset ι) (W : ι → Set ℝ) (U : Set ℝ)
    (hm : ∀ i ∈ I, MeasurableSet (W i)) (hf : ∀ i ∈ I, volume (W i) ≠ ⊤)
    (hu : MeasurableSet U) (hU : volume U ≠ ⊤) (L : ℝ) :
    2 * L * (∑ i ∈ I, volume.real (U ∩ W i)) ≤ L ^ 2 * volume.real U +
      ∑ i ∈ I, ∑ j ∈ I, volume.real (W i ∩ W j) := by
  have h₁ (i) (hi : i ∈ I) := mark_int (hu.inter (hm i hi))
    (measure_ne_top_of_subset inter_subset_left hU)
  have h₂ (i) (hi : i ∈ I) (j) (hj : j ∈ I) := mark_int ((hm i hi).inter (hm j hj))
    (measure_ne_top_of_subset inter_subset_left (hf i hi))
  have h₃ (i) (hi : i ∈ I) := integrable_finsetSum I (h₂ i hi)
  have h := integral_mono ((integrable_finsetSum I h₁).const_mul (2 * L))
    (((mark_int hu hU).const_mul (L ^ 2)).add (integrable_finsetSum I h₃))
  have hi : (fun x => 2 * L * ∑ i ∈ I, mark (U ∩ W i) x) ≤
      (fun x => L ^ 2 * mark U x) + (fun x => ∑ i ∈ I, ∑ j ∈ I, mark (W i ∩ W j) x) := by
    intro x
    simp only [Pi.add_apply, mark_mul, ← mul_sum, ← sum_mul]
    by_cases hx : x ∈ U
    · rw [show mark U x = 1 from Set.indicator_of_mem hx _]
      nlinarith [sq_nonneg (L - ∑ i ∈ I, mark (W i) x)]
    · rw [show mark U x = 0 from Set.indicator_of_notMem hx _]
      nlinarith [sq_nonneg (∑ i ∈ I, mark (W i) x)]
  specialize h hi
  simp only [Pi.add_apply] at h
  rw [integral_const_mul, integral_finsetSum _ h₁, integral_add
    ((mark_int hu hU).const_mul (L ^ 2)) (integrable_finsetSum I h₃),
    integral_const_mul, mark_eq hu, integral_finsetSum _ h₃] at h
  convert h using 2
  · apply sum_congr rfl
    exact fun i hi => (mark_eq (hu.inter (hm i hi))).symm
  · apply sum_congr rfl
    intro i hi
    rw [integral_finsetSum _ (h₂ i hi)]
    apply sum_congr rfl
    exact fun j hj => (mark_eq ((hm i hi).inter (hm j hj))).symm

end CoprimeClearance
