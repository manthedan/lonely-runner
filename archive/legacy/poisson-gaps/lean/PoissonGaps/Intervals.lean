module

public import PoissonGaps.Basic

@[expose] public section
open Finset Filter Topology
namespace PoissonGaps
noncomputable section

theorem rate_mono (x : ℕ → ℝ) {s t : Set ℝ} (hst : s ⊆ t) (n : ℕ) :
    pairRate x s n ≤ pairRate x t n := by
  apply div_le_div_of_nonneg_right _ (by positivity)
  refine sum_le_sum fun i _ ↦ sum_le_sum fun j _ ↦ ?_
  split
  · exact Set.indicator_le_indicator_of_subset hst (fun _ ↦ zero_le_one) _
  · exact le_rfl

theorem rate_Ioc (x : ℕ → ℝ) (a b : ℝ) :
    pairRate x (Set.Ioc a b) = fun n : ℕ ↦
      (∑ i ∈ range n, ∑ j ∈ range n,
        if i ≠ j ∧ a < x j - x i ∧ x j - x i ≤ b then (1:ℝ) else 0) / n := by
  funext n
  simp only [pairRate, Set.indicator, Set.mem_Ioc, ← ite_and]

/-- Equivalence even for intervals with equal endpoints. -/
theorem interval_iff (x : ℕ → ℝ) : PoissonPairs x ↔
    ∀ (a b : ℝ), a ≤ b → ∀ s : Set ℝ, Set.Ioo a b ⊆ s → s ⊆ Set.Icc a b →
      Tendsto (pairRate x s) atTop (𝓝 (b-a)) := by
  constructor
  · intro hp a b hab s hs ht
    have hl (u v : ℝ) (hu : u ≤ v) :
        Tendsto (pairRate x (Set.Ioc u v)) atTop (𝓝 (v-u)) := by
      rw [rate_Ioc]
      exact hp u v hu
    apply tendsto_order.mpr
    constructor
    · intro r hr
      by_cases h : r < 0
      · refine Eventually.of_forall fun n ↦ h.trans_le (div_nonneg ?_ (by positivity))
        refine sum_nonneg fun i _ ↦ sum_nonneg fun j _ ↦ ?_
        split
        · exact Set.indicator_nonneg (fun _ _ ↦ zero_le_one) _
        · exact le_rfl
      obtain ⟨c,hc,hc'⟩ := exists_between (show r+a < b by linarith)
      have hsub := (Set.Ioc_subset_Ioo_right (b := a) hc').trans hs
      filter_upwards [(hl a c (by linarith)).eventually_const_lt
        (show r < c-a by linarith)] with n hn
      exact hn.trans_le (rate_mono x hsub n)
    · intro r hr
      obtain ⟨c,hc,hc'⟩ := exists_between (show b-r < a by linarith)
      have hsub := ht.trans (Set.Icc_subset_Ioc_left hc')
      filter_upwards [(hl c b (by linarith)).eventually_lt_const
        (show b-c < r by linarith)] with n hn
      exact (rate_mono x hsub n).trans_lt hn
  · intro h a b hab
    rw [← rate_Ioc]
    exact h a b hab _ Set.Ioo_subset_Ioc_self Set.Ioc_subset_Icc_self

end
end PoissonGaps
