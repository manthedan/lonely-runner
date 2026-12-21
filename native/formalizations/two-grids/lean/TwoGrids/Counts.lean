module

public import TwoGrids.Short
public import Mathlib.Analysis.Real.Sqrt

/-! Elementary finite sums for the positive-measure estimate. -/
@[expose] public section

open Finset
namespace TwoGrids.Mass

noncomputable section

theorem reciprocal_tail (k N : ℕ) (hk : 0 < k) :
    ∑ d ∈ Ioc k N, 1 / (d : ℝ)^2 ≤ 1 / (k : ℝ) := by
  rcases le_total k N with h | h
  · suffices ∑ d ∈ Ioc k N, 1 / (d : ℝ)^2 ≤ 1 / (k : ℝ) - 1 / (N : ℝ) by
      exact this.trans (sub_le_self _ (by positivity))
    induction N, h using Nat.le_induction with
    | base => simp
    | succ n hn ih =>
      have hn' : (0 : ℝ) < n := by exact_mod_cast hk.trans_le hn
      rw [sum_Ioc_succ_top hn, Nat.cast_succ]
      have he : 1 / (n+1 : ℝ)^2 ≤ 1 / (n : ℝ) - 1 / (n+1 : ℝ) := by
        field_simp
        linarith
      linarith
  · rw [Ioc_eq_empty_of_le h, sum_empty]
    positivity

theorem harmonic (N : ℕ) :
    ∑ d ∈ Ioc 0 N, 1 / (d : ℝ) ≤ 2 * √(N : ℝ) := by
  induction N with
  | zero => simp
  | succ n ih =>
    rw [sum_Ioc_succ_top (Nat.zero_le _), Nat.cast_succ]
    have h : √(n : ℝ) ≤ √(n + 1 : ℝ) := Real.sqrt_le_sqrt (by linarith)
    have e : (1 : ℝ) = (√(n + 1 : ℝ) - √(n : ℝ)) * (√(n + 1 : ℝ) + √(n : ℝ)) := by
      nlinarith [Real.sq_sqrt (Nat.cast_nonneg (α := ℝ) n),
        Real.sq_sqrt (show 0 ≤ (n : ℝ)+1 by positivity)]
    have g : √(n + 1 : ℝ) ≤ n + 1 := by
      apply Real.sqrt_le_iff.mpr
      constructor
      · positivity
      · nlinarith [Nat.cast_nonneg (α := ℝ) n]
    have t : 1 / (n+1 : ℝ) ≤ 2 * (√(n+1 : ℝ) - √(n : ℝ)) := by
      rw [div_le_iff₀ (by positivity)]
      linarith only [e, mul_le_mul_of_nonneg_left (show √(n+1 : ℝ) + √(n : ℝ) ≤ 2 * (n+1 : ℝ)
        by linarith) (sub_nonneg.mpr h)]
    linarith

theorem cover_bound {α β : Type} [DecidableEq α] {s : Finset α} {t : Finset β}
    (F : β → Finset α) (cost : β → ℝ) (h : ∀ x ∈ s, ∃ y ∈ t, x ∈ F y)
    (hc : ∀ y ∈ t, (#(F y) : ℝ) ≤ cost y) : (#s : ℝ) ≤ ∑ y ∈ t, cost y := by
  have sub : s ⊆ t.biUnion F := fun _ hx => mem_biUnion.mpr (h _ hx)
  have le := (card_le_card sub).trans card_biUnion_le
  exact le_trans (by exact_mod_cast le : (#s : ℝ) ≤ ∑ y ∈ t, (#(F y) : ℝ)) (sum_le_sum hc)

theorem filter_bound {α : Type} (s : Finset α) (P : α → Prop) [DecidablePred P]
    (v : ℝ) (h : (#{x ∈ s | ¬P x} : ℝ) ≤ v) :
    (#s : ℝ) - v ≤ #(s.filter P) := by
  have e : (#(s.filter P) : ℝ) + #{x ∈ s | ¬P x} = #s := by
    exact_mod_cast card_filter_add_card_filter_not P
  linarith

theorem multiple_count {N d : ℕ} (hd : 0 < d) :
    (#{q ∈ Ioc 0 N | d ∣ q} : ℝ) ≤ N / (d : ℝ) := by
  have h : #{q ∈ Ioc 0 N | d ∣ q} ≤ #(Ioc 0 (N/d)) := by
    apply card_le_card_of_injOn (fun q => q / d)
    · intro q hq
      obtain ⟨hq,h⟩ := mem_filter.mp hq
      obtain ⟨hl,hu⟩ := mem_Ioc.mp hq
      exact mem_Ioc.mpr ⟨Nat.div_pos (Nat.le_of_dvd hl h) hd, Nat.div_le_div_right hu⟩
    · intro i hi j hj eq
      have e := congrArg (· * d) eq
      rwa [Nat.div_mul_cancel (mem_filter.mp hi).2, Nat.div_mul_cancel (mem_filter.mp hj).2] at e
  rw [Nat.card_Ioc, Nat.sub_zero] at h
  rw [le_div_iff₀ (by positivity : (0 : ℝ) < d)]
  exact_mod_cast (Nat.le_div_iff_mul_le hd).mp h

/-- Reciprocal sum over the distinct prime divisors of q. -/
def load (q : ℕ) : ℝ := ∑ p ∈ q.primeFactors, 1 / (p : ℝ)

theorem primitive_count {q g : ℕ} (hq : 0 < q) (h : load q ≤ 3/8) :
    (g : ℝ) * q / 2 ≤ #{i ∈ Ioc 0 (g*q) | i.Coprime q} := by
  have he : (#{i ∈ Ioc 0 (g*q) | ¬i.Coprime q} : ℝ) ≤ (g : ℝ)*q * load q := by
    unfold load
    rw [mul_sum]
    apply cover_bound (fun p => (Ioc 0 (g*q)).filter fun i => p ∣ i)
    · intro i hi
      obtain ⟨hi,hn⟩ := mem_filter.mp hi
      by_contra! e
      exact hn (Sieve.coprime_of_free hq fun p hp hpi => e p hp (mem_filter.mpr ⟨hi,hpi⟩))
    · intro p hp
      simpa [div_eq_mul_inv] using (multiple_count (N := g*q) (Sieve.factor_primes q p hp).pos)
  apply le_trans _ (filter_bound _ _ _ he)
  rw [Nat.card_Ioc, Nat.sub_zero, Nat.cast_mul]
  linarith [mul_le_mul_of_nonneg_left h (by positivity : (0 : ℝ) ≤ g * (q : ℝ)),
    show (0 : ℝ) ≤ g * (q : ℝ) by positivity]

end
end TwoGrids.Mass
