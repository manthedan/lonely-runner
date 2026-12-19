module

public import PoissonGaps.Charges

@[expose] public section
open Finset
namespace PoissonGaps
noncomputable section

variable {x : ℕ → ℝ} {n i j : ℕ} {G : ℝ}

def debit (G g : ℝ) : ℝ := if g ≤ G then 4176*(g-1/2) else 0

def reserve (x : ℕ → ℝ) (n i : ℕ) := budget x n (fun g ↦ 4176*(1/2-g)) i

theorem short_marks (hs : short x n i) : marked x n i ∧ marked x n (i+1) :=
  ⟨Or.inl hs, Or.inr ⟨by omega, by simpa using hs⟩⟩

theorem adjacent (hG : 3/2 ≤ G) (hi : i < n) :
    (if marked x n i ∧ marked x n (i+1) then kernel (gap x i) else 0) +
      (debit G (gap x i) + reserve x n i) ≤
      test G (gap x i) + (if largeAdj x n (i,i+1) then 293 else 0) := by
  by_cases hs : short x n i
  · have a := hs.2
    rw [ite_eq_left (short_marks hs), reserve, budget, ite_eq_left hs, debit,
      ite_eq_left (by linarith : gap x i ≤ G), test,
      ite_eq_left (by linarith : gap x i ≤ 1/2)]
    split <;> linarith
  rw [reserve, budget, ite_eq_right hs, add_zero]
  have hr : 7/24 < gap x i := lt_of_not_ge fun he ↦ hs ⟨hi,he⟩
  by_cases hb : gap x i ≤ 1/2
  · rw [test, ite_eq_left hb, debit, ite_eq_left (by linarith : gap x i ≤ G)]
    have ha := (lower_segment hr.le hb).1
    split_ifs <;> linarith
  rw [test, ite_eq_right hb, debit]
  by_cases hm : marked x n i ∧ marked x n (i+1)
  · have hl : largeAdj x n (i,i+1) := ⟨rfl,lt_of_not_ge hb,hm.1⟩
    rw [ite_eq_left hm, ite_eq_left hl, add_comm]
    exact add_le_add le_rfl (upper_segment (le_of_not_ge hb)).1
  · rw [ite_eq_right hm, zero_add]
    split_ifs <;> linarith

theorem nonadjacent (h : StrictMono x) (hG : 3/2 ≤ G) (hij : i+1 < j) (hj : j ≤ n) :
    (if marked x n i ∧ marked x n j then kernel (x j-x i) else 0) ≤
      test G (x j-x i) +
      (if leftMiss x (i,j) then charge (gap x (j-1)) else 0) +
      (if rightMiss x (i,j) then charge (gap x i) else 0) := by
  have a : 0 ≤ (if leftMiss x (i,j) then charge (gap x (j-1)) else 0) := by
    split
    · next hm =>
      apply charge_nonneg
      simp only [leftMiss] at hm
      linarith [first_last h hij]
    · exact le_rfl
  have b : 0 ≤ (if rightMiss x (i,j) then charge (gap x i) else 0) := by
    split
    · next hm =>
      apply charge_nonneg
      simp only [rightMiss] at hm
      linarith [first_last h hij]
    · exact le_rfl
  split
  · exact ((kernel_le_test hG).trans (le_add_of_nonneg_right a)).trans (le_add_of_nonneg_right b)
  next hm =>
    by_cases ht : x j-x i ≤ 1/2
    · by_cases hl : 7/24 < gap x i
      · rw [ite_eq_left (show leftMiss x (i,j) from ⟨hij,ht,hl⟩)]
        exact add_nonneg (missing_cost (by linarith [first_last h hij])
          (gap_pos h _).le ht) b
      have hr : 7/24 < gap x (j-1) := by
        by_contra! he
        exact hm ⟨Or.inl ⟨by omega,le_of_not_gt hl⟩,Or.inr ⟨by omega,by omega,he⟩⟩
      rw [ite_eq_left (show rightMiss x (i,j) from ⟨hij,ht,hr⟩), add_right_comm]
      exact add_nonneg (missing_cost (by linarith [first_last h hij])
        (gap_pos h _).le ht) a
    · exact add_nonneg (add_nonneg (test_nonneg (lt_of_not_ge ht)) a) b

/-- Move the debit and the short-gap reserve to the marked side.
Summation cancels the reserves against all three charges and the diagonal. -/
theorem pair_bound (h : StrictMono x) (hG : 3/2 ≤ G) (p : ℕ × ℕ) (hp : p ∈ pairs (n+1)) :
    (if marked x n p.1 ∧ marked x n p.2 then kernel (x p.2-x p.1) else 0) +
      (if p.2 = p.1+1 then debit G (gap x p.1) + reserve x n p.1 else 0) ≤
      test G (x p.2-x p.1) + (if largeAdj x n p then 293 else 0) +
      (if leftMiss x p then charge (gap x (p.2-1)) else 0) +
      (if rightMiss x p then charge (gap x p.1) else 0) := by
  obtain ⟨i,j⟩ := p
  simp only [mem_pairs] at hp
  by_cases e : j = i+1
  · subst j
    have a : ¬leftMiss x (i,i+1) := fun hm ↦ lt_irrefl _ hm.1
    have b : ¬rightMiss x (i,i+1) := fun hm ↦ lt_irrefl _ hm.1
    simp only [a,b,↓reduceIte,add_zero]
    exact adjacent hG (by omega)
  · have a : ¬largeAdj x n (i,j) := fun hm ↦ e hm.1
    simp only [a,e,↓reduceIte,add_zero]
    exact nonadjacent h hG (by omega) (by omega)

theorem reserve_eq (x : ℕ → ℝ) (n : ℕ) :
    ∑ i ∈ range n, reserve x n i =
      (∑ i ∈ range n, budget x n (fun _ ↦ 573) i) +
      (∑ i ∈ range n, budget x n (fun _ ↦ 293) i) +
      2 * ∑ i ∈ range n, budget x n charge i := by
  rw [mul_sum, ← sum_add_distrib, ← sum_add_distrib]
  refine sum_congr rfl fun i _ ↦ ?_
  unfold reserve budget charge
  split <;> ring

/-- The marked-pair inequality, with no local density restriction. -/
theorem finite_bound (h : StrictMono x) (hG : 3/2 ≤ G) (n : ℕ) :
    ∑ i ∈ range n, debit G (gap x i) ≤
      ∑ p ∈ pairs (n+1), test G (x p.2-x p.1) := by
  have a := sum_le_sum (s := pairs (n+1)) (pair_bound h hG)
  rw [sum_add_distrib, sum_adj n (fun i ↦ debit G (gap x i) + reserve x n i),
    sum_add_distrib, reserve_eq, sum_add_distrib, sum_add_distrib, sum_add_distrib] at a
  linarith only [a, psd x (n+1) (marked x n), diag_budget x n, adj_budget x n,
    left_budget h n, right_budget h n]

end
end PoissonGaps
