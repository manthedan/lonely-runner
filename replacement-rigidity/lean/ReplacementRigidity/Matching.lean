module

public import ReplacementRigidity.Base
import Mathlib.Tactic.Choose

/-! Injectivity and the equal budgets turn pointwise matching into a
bijection. Nonzero template residues give the time 1/(gn). -/

public section
open Finset
namespace ReplacementRigidity

variable {n g : ℕ} {V : Finset ℕ}

/-- Pointwise matching gives an injection into a set of the same size. -/
theorem matched_image (hg : 0 < g) (hc : V.card = n - 1) (hm : Matched n g V) :
    ∃ k : ℕ → ℕ, (∀ q ∈ holes n g V, 2 ≤ k q ∧ 2 * k q * (n - q) < n) ∧
      Set.InjOn (fun q ↦ g * (k q * q)) (holes n g V : Set ℕ) ∧
      (holes n g V).image (fun q ↦ g * (k q * q)) = V \ template n g := by
  have h : ∀ q ∈ holes n g V, ∃ k : ℕ, 2 ≤ k ∧ 2 * k * (n - q) < n ∧
      g * (k * q) ∈ V \ template n g := by
    intro q hq
    obtain ⟨a, b, c⟩ := mem_holes.mp hq
    exact hm q a b c
  choose! k hk using h
  have hi := pair_injective (n := n) (S := holes n g V) (k := k) hg fun q hq ↦
    ⟨(mem_holes.mp hq).2.1, (hk q hq).1, (hk q hq).2.1⟩
  refine ⟨k, fun q hq ↦ ⟨(hk q hq).1, (hk q hq).2.1⟩, hi,
    eq_of_subset_of_card_le (image_subset_iff.mpr fun q hq ↦ (hk q hq).2.2) ?_⟩
  rw [card_image_of_injOn hi, holes_card hg hc]

/-- After canceling g, the numerator differs from every multiple of n by at least one. -/
theorem explicit_clearance (hn : 2 ≤ n) (hg : 0 < g) {m : ℕ}
    (hm : ¬ n ∣ m) :
    1 / (n : ℝ) ≤ distance ((↑(g * m : ℕ) : ℝ) * (1 / ((g : ℝ) * n))) := by
  have ng : (0 : ℝ) < g := by exact_mod_cast hg
  have nn : (0 : ℝ) < n := by exact_mod_cast (by omega : 0 < n)
  rw [Nat.cast_mul, show (g : ℝ) * m * (1 / (g * (n : ℝ))) = m / (n : ℝ) by field_simp]
  unfold distance
  generalize round ((m : ℝ) / n) = z
  have ne : (m : ℤ) - n * z ≠ 0 := by
    intro e
    apply hm
    exact_mod_cast (show (n : ℤ) ∣ m from ⟨z, sub_eq_zero.mp e⟩)
  rw [div_sub' nn.ne', abs_div, abs_of_pos nn]
  exact div_le_div_of_nonneg_right (by
    exact_mod_cast Int.one_le_abs ne) nn.le

theorem matched_conclusion (hn : 2 ≤ n) (hg : 0 < g) (hc : V.card = n - 1)
    (hm : Matched n g V) :
    (∀ v ∈ V, g ∣ v) ∧ Clear n V (1 / ((g : ℝ) * n)) := by
  obtain ⟨k, hk, _, he⟩ := matched_image hg hc hm
  have h : ∀ v ∈ V, ∃ m, v = g * m ∧ ¬ n ∣ m := by
    intro v hv
    by_cases ht : v ∈ template n g
    · obtain ⟨q, hq, rfl⟩ := mem_image.mp ht
      obtain ⟨hp, hlt⟩ := mem_Ico.mp hq
      exact ⟨q, rfl, Nat.not_dvd_of_pos_of_lt hp hlt⟩
    · have hs := mem_sdiff.mpr ⟨hv, ht⟩
      rw [← he] at hs
      obtain ⟨q, hq, rfl⟩ := mem_image.mp hs
      refine ⟨k q * q, rfl, fun hdiv ↦ ?_⟩
      have hd : n ∣ k q * (n - q) := by
        rw [Nat.mul_sub]
        exact Nat.dvd_sub (dvd_mul_left _ _) hdiv
      have hp := Nat.mul_pos (show 0 < k q by have := (hk q hq).1; omega)
        (Nat.sub_pos_of_lt (mem_holes.mp hq).2.1)
      have hl := (hk q hq).2
      rw [mul_assoc] at hl
      have := Nat.le_of_dvd hp hd
      omega
  exact ⟨fun v hv ↦ (h v hv).elim fun m hm' ↦ ⟨m, hm'.1⟩, fun v hv ↦ by
    obtain ⟨m, rfl, hd⟩ := h v hv
    exact explicit_clearance hn hg hd⟩
