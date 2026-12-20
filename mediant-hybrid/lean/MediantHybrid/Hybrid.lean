module

public import MediantHybrid.Grid
public import MediantHybrid.Lift
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

@[expose] public section
namespace MediantHybrid
open MeasureTheory Set

variable {N g m r : ℕ} {G R : Finset ℕ} {κ : ℝ}

lemma hybrid (hm : 0 < m) (hn : m + 2 ≤ N) (hg : 0 < g)
    (hG : G ⊆ grid g m) (hr : ∀ r ∈ R, 0 < r) :
    base N m * (1 - 2 / (N : ℝ) * ∑ r ∈ R, (1 + eta N m g r)) ≤ miss N (G ∪ R) := by
  have hp := (base_pos hm hn).trans_le (total_lower hm hn)
  have hN : 0 < N := by omega
  have hQ := (limits hm hn).2.1
  rcases le_total (1 - 2 / (N : ℝ) * ∑ r ∈ R, (1 + eta N m g r)) 0 with h|h
  · exact (mul_nonpos_of_nonneg_of_nonpos (base_pos hm hn).le h).trans measureReal_nonneg
  apply le_trans (mul_le_mul_of_nonneg_right (total_lower hm hn) h)
  apply lift_bound (a := left N) (b := right N m) (S := centers (cutoff N m))
    (p := total N m) (W := Finset.Icc 1 m) (by omega) hg hG hr _ rfl hp (arcs_disjoint hm hN hQ) _
    (eta N m g)
  · intro r h
    have hr' := hr r h
    apply min_le_min le_rfl
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    have e := mul_le_mul_of_nonneg_right (number_bound hm hn)
      (show (0 : ℝ) ≤ (g.gcd r : ℝ) * r by positivity)
    nlinarith
  · intro i hi
    exact sub_nonneg.mp (le_trans (by positivity) (widths hm hn hi).1)
  · intro i hi x hx
    exact ⟨arc_subset hm hN hi hx, arc_safe hm hn hi hx⟩

lemma eta_le (hg : 0 < g) (hr : 0 < r) (hk : 0 < κ)
    (h : (N : ℝ) / (2 * κ) ≤ (g : ℝ) / g.gcd r ∨ (N : ℝ) * m / κ ≤ (r : ℝ) / g.gcd r) :
    eta N m g r ≤ κ := by
  have hd := Nat.gcd_pos_of_pos_left r hg
  unfold eta
  rcases h with h|h
  · apply min_le_of_left_le
    field_simp at h ⊢
    linarith
  · apply min_le_of_right_le
    field_simp at h ⊢
    linarith

lemma majority (hm : 0 < m) (hn : m + 2 ≤ N) (hg : 0 < g)
    (hG : G ⊆ grid g m) (hr : ∀ r ∈ R, 0 < r)
    (hk : 0 < κ) (hR : (R.card : ℝ) ≤ (1 / 2 - κ) * N)
    (h : ∀ r ∈ R, (N : ℝ) / (2 * κ) ≤ (g : ℝ) / g.gcd r ∨ (N : ℝ) * m / κ ≤ (r : ℝ) / g.gcd r) :
    0 < κ * (1 + 2 * κ) * base N m ∧ κ * (1 + 2 * κ) * base N m ≤ miss N (G ∪ R) := by
  have hp := base_pos hm hn
  have hN : 0 < N := by omega
  refine ⟨by positivity, le_trans ?_ (hybrid hm hn hg hG hr)⟩
  rw [mul_comm _ (base N m)]
  apply mul_le_mul_of_nonneg_left _ hp.le
  have e := Finset.sum_le_sum (s := R) fun r h' =>
    add_le_add_right (eta_le hg (hr r h') hk (h r h')) 1
  rw [Finset.sum_const, nsmul_eq_mul] at e
  have e' := e.trans (mul_le_mul_of_nonneg_right hR (by positivity))
  field_simp
  nlinarith
