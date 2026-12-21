module

public import Replacement

public section
open Finset
namespace Replacement

/-- Exact clearance near dilates of consecutive speeds. -/
theorem lonely :
    ∃ α : ℝ, 0 < α ∧ ∀ (n g : ℕ) (V : Finset ℕ), Near α n g V →
      ∃ t : ℝ, Clear n V t := by
  obtain ⟨α,hα,h⟩ := uniform_conclusion
  refine ⟨α,hα,fun n g V hv ↦ ?_⟩
  rcases h n g V hv with ⟨t,ht⟩ | ⟨_,_,ht⟩
  · exact ⟨t,fun v h' ↦ (ht v h').le⟩
  · exact ⟨_,ht⟩

/-- A speed outside the dilation lattice forces strict clearance. -/
theorem strict_off_lattice :
    ∃ α : ℝ, 0 < α ∧ ∀ (n g : ℕ) (V : Finset ℕ), Near α n g V →
      (∃ v ∈ V, ¬ g ∣ v) → Strict n V := by
  obtain ⟨α,hα,h⟩ := uniform_conclusion
  refine ⟨α,hα,fun n g V hv ⟨v,hv',hn⟩ ↦ ?_⟩
  exact (h n g V hv).resolve_right fun he ↦ hn (he.2.1 v hv')

/-- A single constant works for all conclusions, uniformly in the dilation. -/
theorem replacement :
    ∃ α : ℝ, 0 < α ∧ ∀ (n g : ℕ) (V : Finset ℕ), Near α n g V →
      Strict n V ∨ (Matched n g V ∧ (∀ v ∈ V, g ∣ v) ∧
        Clear n V (1 / ((g : ℝ) * n))) := by
  exact uniform_conclusion

/-- Matching suffices for the indicated time, without any smallness condition. -/
theorem matching_time (n g : ℕ) (V : Finset ℕ) (hn : 2 ≤ n) (hg : 0 < g)
    (hc : V.card = n - 1) (hm : Matched n g V) :
    Clear n V (1 / ((g : ℝ) * n)) := by
  exact (matched_conclusion hn hg hc hm).2

/-- The pointwise matching condition uses each insertion exactly once. -/
theorem matching_bijection (n g : ℕ) (V : Finset ℕ) (hg : 0 < g)
    (hc : V.card = n - 1) (hm : Matched n g V) :
    let H := (Ico 1 n).filter fun q ↦ g * q ∉ V
    ∃ k : ℕ → ℕ, (∀ q ∈ H, 2 ≤ k q ∧ 2 * k q * (n - q) < n) ∧
      Set.InjOn (fun q ↦ g * (k q * q)) (H : Set ℕ) ∧
      H.image (fun q ↦ g * (k q * q)) = V \ template n g := by
  exact matched_image hg hc hm
