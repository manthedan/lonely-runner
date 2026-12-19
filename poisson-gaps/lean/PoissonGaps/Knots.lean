module

public import PoissonGaps.Basic

@[expose] public section
open Finset
namespace PoissonGaps

def heights : List ℤ :=
  [3,4,4,3,1,0,-1,-3,-5,-6,-6,-6,
   -4,0,3,5,6,5,6,6,5,1,-2,-4,
   -6,-6,-5,-3,-2,-1,0,2,3,4,3,1]

def height (i : ℕ) : ℤ := heights[i]?.getD 0

def knots : List ℤ :=
  [573,515,375,190,-6,-189,-340,-440,-474,
   -433,-325,-171,0,151,249,293,293,261,
   200,111,13,-74,-130,-151,-142,-112,-74,
   -37,-7,17,35,44,40,28,13,3,0]

def knot (j : ℕ) : ℤ := knots[j]?.getD 0

set_option maxHeartbeats 2000000 in
theorem knot_calc (j : ℕ) (hj : j ≤ 36) :
    knot j = ∑ i ∈ range 36, height (i+j) * height i := by
  have h : ∀ j : Fin 37, knot j =
      ((List.range 36).map fun i ↦ height (i+j.val) * height i).sum := by
    decide +kernel
  rw [← List.toFinset_range, List.sum_toFinset _ List.nodup_range]
  exact h ⟨j, by omega⟩

theorem height_zero (i : ℕ) (hi : 36 ≤ i) : height i = 0 := by
  simp [height, List.getElem?_eq_none (show heights.length ≤ i from hi)]

theorem knot_bounds (j : ℕ) (hj : j ≤ 36) :
    (7 ≤ j → j ≤ 12 →
      174 * ((j : ℝ) - 12) ≤ knot j ∧ 866 - 2 * (knot j : ℝ) ≤ 174 * (19 - (j : ℝ))) ∧
    (12 ≤ j → (knot j : ℝ) ≤ 293 ∧ (knot j : ℝ) ≤ 174 * (j - 12 : ℝ)) := by
  have h : ∀ j : Fin 37,
      (7 ≤ j.val → j.val ≤ 12 →
        174 * ((j.val : ℤ) - 12) ≤ knot j ∧ 866 - 2 * knot j ≤ 174 * (19 - (j.val : ℤ))) ∧
      (12 ≤ j.val → knot j ≤ 293 ∧ knot j ≤ 174 * (j.val - 12 : ℤ)) := by
    decide +kernel
  exact_mod_cast h ⟨j, by omega⟩

def fall (j : ℕ) := knot j - knot (j+1)

theorem kernel_area :
    ∑ j ∈ range 12, (fall j : ℝ) * (2 * (j : ℝ) + 1) = -2023 := by
  have h : ∑ j ∈ range 12, fall j * (2 * (j : ℤ) + 1) = -2023 := by
    rw [← List.toFinset_range, List.sum_toFinset _ List.nodup_range]
    decide +kernel
  exact_mod_cast h

theorem kernel_variation : ∑ j ∈ range 12, |(fall j : ℝ)| = 1521 := by
  have h : ∑ j ∈ range 12, |fall j| = 1521 := by
    rw [← List.toFinset_range, List.sum_toFinset _ List.nodup_range]
    decide +kernel
  exact_mod_cast h

end PoissonGaps
