module

public import CoprimeClearance.Kernel
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Combine the two directed costs. Very small reduced heights cannot support a nonzero gap. -/

@[expose] public section
noncomputable section
namespace CoprimeClearance
open MeasureTheory Finset

def pairCost (D p : ℝ) (v u : ℕ) := cost v u p (D / v) (D / u)

def coeff (p T : ℝ) := (1 + 2 * p) / (1 + p) + (1 + 1 / p) / T

theorem coeff_pos {p T : ℝ} (hp : 0 < p) (hT : 0 < T) : 0 < coeff p T := by
  unfold coeff; positivity

theorem pair_tail {v u : ℕ} (hv : 0 < v) (hu : 0 < u) (hvu : v ≤ u)
    {p D T : ℝ} (hp : 0 < p) (hD : 0 < D) (hT : 0 < T)
    (ht : T * Nat.gcd v u ≤ (u : ℝ) * D) :
    pairCost D p v u + pairCost D p u v ≤ coeff p T * D ^ 2 := by
  have ha : 0 < D / v := by positivity
  have hb : 0 < D / u := by positivity
  have hle : D / u ≤ D / v := by gcongr
  have hx := cost_sharp hv hu hp ha hb
  have hy := cost_sharp hu hv hp hb ha
  rw [Nat.gcd_comm, mul_comm (u : ℝ) (v : ℝ)] at hy
  have h₁ := area_pair (show 1 ≤ 1 + p by linarith) ha hb hle
  rw [show 2 - 1 / (1 + p) = (1 + 2 * p) / (1 + p) by field_simp; ring] at h₁
  have h₂ := mul_le_mul_of_nonneg_right h₁ (show 0 ≤ v * (u : ℝ) by positivity)
  rw [mul_assoc ((1 + 2 * p) / (1 + p)), show D / v * (D / u) * (v * (u : ℝ)) = D ^ 2 by field_simp] at h₂
  have h₃ : (depth p (D / v) (D / u) + depth p (D / u) (D / v)) * Nat.gcd v u ≤
      (1 + 1 / p) / T * D ^ 2 := by
    have he : depth p (D / v) (D / u) + depth p (D / u) (D / v) ≤ (1 + 1 / p) * (D / u) := by
      refine (add_le_add (min_le_right ..) (min_le_left ..)).trans ?_
      exact le_of_eq (by ring)
    refine (mul_le_mul_of_nonneg_right he (Nat.cast_nonneg _)).trans ?_
    rw [mul_assoc, div_mul_eq_mul_div (1 + 1 / p), mul_div_assoc]
    apply mul_le_mul_of_nonneg_left _ (by positivity)
    field_simp
    linarith [mul_le_mul_of_nonneg_right ht hD.le]
  unfold coeff pairCost
  linarith

theorem pair_far {v u : ℕ} (hv : 0 < v) (hu : 0 < u)
    {p D T : ℝ} (hp : 0 < p) (hD : 0 < D) (hT : 0 < T)
    (ht : T * Nat.gcd v u ≤ (max v u : ℕ) * D) :
    pairCost D p v u + pairCost D p u v ≤ coeff p T * D ^ 2 := by
  rcases le_total v u with hle | hle
  · rw [max_eq_right hle] at ht
    exact pair_tail hv hu hle hp hD hT ht
  · rw [max_eq_left hle, Nat.gcd_comm] at ht
    rw [add_comm]
    exact pair_tail hu hv hle hp hD hT ht

theorem pair_empty {v u : ℕ} (hv : 0 < v) (hu : 0 < u)
    {p D : ℝ} (hp : 0 < p) (hD : 0 < D)
    (ht : (max v u : ℕ) * D < (1 / (1 + p)) * Nat.gcd v u) : pairCost D p v u = 0 := by
  unfold pairCost cost
  apply sum_eq_zero
  intro q _
  have he : slice p (D / v) (D / u) (gap v u q) = ∅ := by
    apply Set.eq_empty_of_forall_notMem
    intro z hz
    have ha : 0 < D / v := by positivity
    have hl := (layer_iff hp ha).mp hz
    obtain ⟨h₁, _, h₂⟩ := layer_bounds hp ha hl.1
    have hgap := h₁.trans_le hl.2.1
    have hupp := hl.2.2.trans h₂
    have hg : 0 < (Nat.gcd v u : ℝ) := by exact_mod_cast Nat.gcd_pos_of_pos_left u hv
    have hP : 0 < v * (u : ℝ) := by positivity
    have hd := det_scale hv hu q
    have hm : 0 < det v u q := by
      have : (0 : ℝ) < det v u q := pos_of_mul_pos_left (hd.symm ▸ mul_pos hgap hP) hg.le
      exact_mod_cast this
    have hm' : (1 : ℝ) ≤ det v u q := by exact_mod_cast (show 1 ≤ det v u q by omega)
    have hs := mul_le_mul_of_nonneg_right hupp hP.le
    rw [← hd, show ((D / v + D / u) / 2 + p * (D / v)) * (v * (u : ℝ)) =
      (u * D + v * D) / 2 + p * (u * D) by field_simp] at hs
    rw [div_mul_eq_mul_div, lt_div_iff₀ (by positivity)] at ht
    have hv' : (v : ℝ) * D ≤ (max v u : ℕ) * D := by gcongr; exact le_max_left ..
    have hu' : (u : ℝ) * D ≤ (max v u : ℕ) * D := by gcongr; exact le_max_right ..
    linarith [mul_le_mul_of_nonneg_left hu' hp.le, mul_le_mul_of_nonneg_right hm' hg.le]
  rw [he, measureReal_empty]

theorem pair_bound {v u : ℕ} (hv : 0 < v) (hu : 0 < u)
    {p D T : ℝ} (hp : 0 < p) (hp' : p ≤ 1 / 2) (hD : 0 < D) (hT : 0 < T) :
    pairCost D p v u + pairCost D p u v ≤ coeff p T * D ^ 2 +
      if (max v u : ℕ) * D ≤ T * Nat.gcd v u then (6 + 2 / p) * D ^ 2 else 0 := by
  split
  · apply le_add_of_nonneg_of_le (mul_nonneg (coeff_pos hp hT).le (sq_nonneg _))
    rcases lt_or_ge ((max v u : ℕ) * D) ((1 / (1 + p)) * Nat.gcd v u) with h | h
    · rw [pair_empty hv hu hp hD h,
        pair_empty hu hv hp hD (by rwa [max_comm, Nat.gcd_comm]), add_zero]
      positivity
    refine (pair_far hv hu hp hD (by positivity) h).trans ?_
    apply mul_le_mul_of_nonneg_right _ (sq_nonneg _)
    unfold coeff
    have h₁ : (1 + 2 * p) / (1 + p) ≤ 2 := by rw [div_le_iff₀ (by positivity)]; linarith
    have h₂ : (1 + 1 / p) / (1 / (1 + p)) ≤ 2 * (1 + 1 / p) := by
      rw [show (1 + 1 / p) / (1 / (1 + p)) = (1 + p) * (1 + 1 / p) by field_simp]
      gcongr
      linarith
    rw [show 2 / p = 2 * (1 / p) by ring]
    linarith
  · rename_i h
    rw [add_zero]
    exact pair_far hv hu hp hD hT (le_of_not_ge h)

end CoprimeClearance
