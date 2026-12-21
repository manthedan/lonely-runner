module

import Challenge

/-! Interface audit. The only import is the isolated challenge. -/
open Replacement Finset
namespace StatementAudit

#check (lonely : ∃ α : ℝ, 0 < α ∧ ∀ n g V, Near α n g V →
    ∃ t : ℝ, ∀ v ∈ V, 1 / (n : ℝ) ≤ |v * t - round (v * t)|)

#check (strict_off_lattice : ∃ α : ℝ, 0 < α ∧ ∀ n g V, Near α n g V →
    (∃ v ∈ V, ¬ g ∣ v) → ∃ t : ℝ, ∀ v ∈ V, 1 / (n : ℝ) < |v * t - round (v * t)|)

#check (replacement : ∃ α : ℝ, 0 < α ∧ ∀ n g V, Near α n g V →
    Strict n V ∨ (Matched n g V ∧ (∀ v ∈ V, g ∣ v) ∧ Clear n V (1 / ((g : ℝ) * n))))

#check (matching_time : ∀ (n g : ℕ) (V : Finset ℕ), 2 ≤ n → 0 < g →
    V.card = n - 1 → Matched n g V → Clear n V (1 / ((g : ℝ) * n)))

#check (matching_bijection : ∀ (n g : ℕ) (V : Finset ℕ), 0 < g →
    V.card = n - 1 → Matched n g V →
    let H := (Ico 1 n).filter fun q ↦ g * q ∉ V
    ∃ k : ℕ → ℕ, (∀ q ∈ H, 2 ≤ k q ∧ 2 * k q * (n - q) < n) ∧
      Set.InjOn (fun q ↦ g * (k q * q)) (H : Set ℕ) ∧
      H.image (fun q ↦ g * (k q * q)) = V \ template n g)

variable (n g : ℕ) (V : Finset ℕ) (α t : ℝ)

example : Near α n g V ↔ 2 ≤ n ∧ 0 < g ∧ V.card = n - 1 ∧
    (∀ v ∈ V, 0 < v) ∧
    ((V \ (Ico 1 n).image (fun q ↦ g * q)).card : ℝ) ≤ α * n := Iff.rfl

example : Clear n V t ↔ ∀ v ∈ V, 1 / (n : ℝ) ≤ |v * t - round (v * t)| := Iff.rfl

example : Strict n V ↔ ∃ t : ℝ, ∀ v ∈ V, 1 / (n : ℝ) < |v * t - round (v * t)| := Iff.rfl

example : Matched n g V ↔ ∀ q, 1 ≤ q → q < n → g * q ∉ V →
    ∃ k, 2 ≤ k ∧ 2 * k * (n - q) < n ∧ g * (k * q) ∈ V \ template n g := Iff.rfl

-- Logical direction used in the manuscript, without an extremum assumption.
example (h : ¬ Strict n V) (hN : Near α n g V)
    (hα : ∀ n g V, Near α n g V → Strict n V ∨
      (Matched n g V ∧ (∀ v ∈ V, g ∣ v) ∧ Clear n V (1 / ((g : ℝ) * n)))) :
    Matched n g V ∧ Clear n V (1 / ((g : ℝ) * n)) := by
  obtain ⟨hm,_,ht⟩ := (hα n g V hN).resolve_left h
  exact ⟨hm,ht⟩

-- Observer included, an off-lattice outlier, and a valid replacement.
example : template 2 17 = {17} := by decide
example : ({3,6,9,1000000} : Finset ℕ) \ template 5 3 = {1000000} := by decide
example : Matched 5 3 {3,6,9,24} := by
  intro q hq hq' h
  have he : q = 1 ∨ q = 2 ∨ q = 3 ∨ q = 4 := by omega
  rcases he with rfl | rfl | rfl | rfl
  · exact False.elim (h (by decide))
  · exact False.elim (h (by decide))
  · exact False.elim (h (by decide))
  · exact ⟨2,by decide⟩

-- The same multiplier at the equality endpoint is excluded.
example : ¬ Matched 4 3 {3,6,18} := by
  intro h
  obtain ⟨k,hk,hl,_⟩ := h 3 (by decide) (by decide) (by decide)
  omega

-- Neither a second stationary observer nor an undersized set is permitted.
example : ¬ Near α 2 17 {0} := fun h ↦ (lt_irrefl 0) (h.2.2.2.1 0 (by decide))
example : ¬ Near α 4 17 {17,34} := by
  intro h
  exact (by decide : ({17,34} : Finset ℕ).card ≠ 4 - 1) h.2.2.1

-- Very large insertions are counted exactly once and the cutoff is inclusive.
example (h : (1 : ℝ) = α * 5) : Near α 5 3 {3,6,9,1000000} := by
  refine ⟨by decide, by decide, by decide, ?_, ?_⟩
  · intro v hv
    simp only [mem_insert, mem_singleton] at hv
    omega
  · rw [show (({3,6,9,1000000} : Finset ℕ) \ template 5 3).card = 1 by decide,
      Nat.cast_one, h, Nat.cast_ofNat]
