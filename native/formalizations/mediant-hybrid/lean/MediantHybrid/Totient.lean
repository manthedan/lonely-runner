module

public import MediantHybrid.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

@[expose] public section
namespace MediantHybrid
open Finset

lemma triangle_sum (Q : ℕ) :
    ∑ n ∈ range Q, ((n : ℝ) + 1) = Q * ((Q : ℝ) + 1) / 2 := by
  induction Q with
  | zero => simp
  | succ Q ih =>
    rw [sum_range_succ, ih]
    push_cast
    ring

lemma totient_sum {Q : ℕ} (hq : 0 < Q) :
    ((Q : ℝ) + 1) / 2 ≤ ∑ q ∈ Icc 1 Q, (q.totient : ℝ) / q := by
  have e (n) (hn : n ∈ range Q) :
      (n : ℝ) + 1 = ∑ q ∈ Icc 1 Q, if q ∣ n + 1 then (q.totient : ℝ) else 0 := by
    have he : (Icc 1 Q).filter (· ∣ n + 1) = (n + 1).divisors := by
      ext d
      simp only [mem_filter, mem_Icc, Nat.mem_divisors]
      refine ⟨fun h => ⟨h.2, by omega⟩, fun h => ⟨⟨?_,?_⟩, h.1⟩⟩
      · exact Nat.pos_of_dvd_of_pos h.1 (by omega)
      · exact (Nat.le_of_dvd (by omega) h.1).trans (mem_range.mp hn)
    rw [← sum_filter, he, ← Nat.cast_sum, Nat.sum_totient]
    simp
  apply le_of_mul_le_mul_left _ (show (0 : ℝ) < Q by positivity)
  rw [← mul_div_assoc, ← triangle_sum, sum_congr rfl e, sum_comm, mul_sum]
  apply sum_le_sum
  intro q h
  have hp := (mem_Icc.mp h).1
  rw [← sum_filter, sum_const, nsmul_eq_mul, Nat.card_multiples, ← mul_div_assoc,
    le_div_iff₀ (by positivity)]
  have hu : ((Q / q : ℕ) : ℝ) * q ≤ Q := by exact_mod_cast Nat.div_mul_le_self Q q
  nlinarith [mul_le_mul_of_nonneg_right hu (show (0 : ℝ) ≤ q.totient by positivity)]

def centers (Q : ℕ) : Finset (Σ _ : ℕ, ℕ) :=
  (Icc 1 Q).sigma (fun q => (range q).filter (q.Coprime ·))

lemma center_mem {Q : ℕ} {i : Σ _ : ℕ, ℕ} (h : i ∈ centers Q) :
    1 ≤ i.1 ∧ i.1 ≤ Q ∧ i.2 < i.1 ∧ i.1.Coprime i.2 := by
  simpa [centers, and_assoc] using h

lemma center_sum (Q : ℕ) (f : ℕ → ℝ) :
    ∑ i ∈ centers Q, f i.1 = ∑ q ∈ Icc 1 Q, (q.totient : ℝ) * f q := by
  unfold centers
  rw [sum_sigma]
  simp [Nat.totient_eq_card_coprime]
