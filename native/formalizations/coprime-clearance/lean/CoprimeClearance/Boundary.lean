module

public import CoprimeClearance.Consequences

/-! The singleton obstruction above the admissible range, including equality. -/

@[expose] public section
noncomputable section
namespace CoprimeClearance
open MeasureTheory Set Finset

theorem singleton_fail (v : ℕ) (c T : ℝ) (hc : 1 / 2 ≤ c) :
    smallRatioDensity {v} c T = 0 ∧ uncovered {v} c = ∅ := by
  constructor
  · simp [smallRatioDensity]
  apply Set.eq_empty_of_forall_notMem
  intro t ht
  have h := ht.2 v (mem_singleton_self v)
  rw [Finset.card_singleton, Nat.cast_one, div_one, distance_round] at h
  exact (h.trans_le (abs_sub_round _)).not_ge hc

end CoprimeClearance
