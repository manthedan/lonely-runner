module

public import MediantHybrid.Arcs
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

@[expose] public section
namespace MediantHybrid
open MeasureTheory Set
noncomputable section

def cutoff (N m : ℕ) := min m ((N - m) / 2)
def width (N m : ℕ) (i : Center) := right N m i - left N i
def total (N m : ℕ) := ∑ i ∈ centers (cutoff N m), width N m i

variable {N m Q : ℕ} {i : Center}

lemma limits (hm : 0 < m) (hn : m + 2 ≤ N) :
    0 < cutoff N m ∧ cutoff N m ≤ m ∧ 2 * cutoff N m + m ≤ N ∧
    (cutoff N m = m ∨ N ≤ 2 * (cutoff N m + 1) + m) := by
  unfold cutoff
  omega

lemma base_pos (hm : 0 < m) (hn : m + 2 ≤ N) : 0 < base N m := by
  have h : 0 < (N : ℝ) - m := sub_pos.mpr (by exact_mod_cast (show m < N by omega))
  have hN : 0 < N := by omega
  unfold base
  positivity

lemma widths (hm : 0 < m) (hn : m + 2 ≤ N) (hi : i ∈ centers (cutoff N m)) :
    1 / ((N : ℝ) * m) ≤ width N m i ∧
    ((N : ℝ) - m) / (2 * N * m) / i.1 ≤ width N m i := by
  obtain ⟨hq, hq', _⟩ := center_mem hi
  have hN : 0 < N := by omega
  have h := (limits hm hn).2.2.1
  have eq : 2 * (i.1 : ℝ) + m ≤ N := by exact_mod_cast (show 2 * i.1 + m ≤ N by omega)
  unfold width right left
  constructor <;> field_simp <;> linarith

lemma arc_safe (hm : 0 < m) (hn : m + 2 ≤ N) (hi : i ∈ centers (cutoff N m)) :
    arc N m i ⊆ free N (Finset.Icc 1 m) := by
  obtain ⟨hq, hq', _, hc⟩ := center_mem hi
  have h := (limits hm hn).2.2.1
  exact fun _ ht => arc_clear hm hq (by omega) hc (Ioc_subset_Icc_self ht)

lemma total_lower (hm : 0 < m) (hn : m + 2 ≤ N) : base N m ≤ total N m := by
  obtain ⟨hQ, _, _, he⟩ := limits hm hn
  have hN : 0 < N := by omega
  have h : 0 < (N : ℝ) - m := sub_pos.mpr (by exact_mod_cast (show m < N by omega))
  let C := ((N : ℝ) - m) / (2 * N * m)
  have hc : 0 ≤ C := by unfold C; positivity
  let Q := cutoff N m
  calc
    _ ≤ C * (((Q : ℝ) + 1) / 2) := by
      unfold base C
      rcases he with e|e
      · apply le_trans (min_le_left ..)
        change Q = m at e
        rw [e]
        field_simp
        linarith
      · apply le_trans (min_le_right ..)
        have he' : (N : ℝ) ≤ 2 * ((Q : ℝ) + 1) + m := by exact_mod_cast e
        field_simp
        nlinarith
    _ ≤ C * ∑ q ∈ Finset.Icc 1 Q, (q.totient : ℝ) / q :=
      mul_le_mul_of_nonneg_left (totient_sum hQ) hc
    _ = ∑ i ∈ centers Q, C / i.1 := by
      rw [center_sum Q (fun q => C / q), Finset.mul_sum]
      exact Finset.sum_congr rfl fun _ _ => by ring
    _ ≤ total N m := Finset.sum_le_sum fun _ hi => (widths hm hn hi).2

lemma number_bound (hm : 0 < m) (hn : m + 2 ≤ N) :
    ((centers (cutoff N m)).card : ℝ) ≤ total N m * N * m := by
  have hN : 0 < N := by omega
  have h := Finset.sum_le_sum (s := centers (cutoff N m)) fun _ hi => (widths hm hn hi).1
  rw [Finset.sum_const, nsmul_eq_mul, mul_one_div, div_le_iff₀ (by positivity)] at h
  exact h.trans_eq (mul_assoc ..).symm
