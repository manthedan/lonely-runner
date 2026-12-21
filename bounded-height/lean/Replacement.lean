module

public import Replacement.Contradiction
public import Replacement.Matching

public section
open Finset
namespace Replacement

theorem uniform_conclusion :
    ∃ α : ℝ, 0 < α ∧ ∀ (n g : ℕ) (V : Finset ℕ), Near α n g V →
      Strict n V ∨ (Matched n g V ∧ (∀ v ∈ V, g ∣ v) ∧
        Clear n V (1 / ((g : ℝ) * n))) := by
  obtain ⟨α,hα,h⟩ := rigidity
  refine ⟨α,hα,?_⟩
  intro n g V hV
  obtain ⟨hn,hg,hc,hp,hr⟩ := hV
  by_cases hs : Strict n V
  · exact Or.inl hs
  · have hm := h ⟨n,g,V,hn,hg,hc,hp,hs⟩ hr
    exact Or.inr ⟨hm,matched_conclusion hn hg hc hm⟩
