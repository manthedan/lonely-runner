module

public import PoissonGaps.Transfer
public import PoissonGaps.Blocks

@[expose] public section
open Finset
namespace PoissonGaps
noncomputable section
open scoped Classical

variable {x : ℕ → ℝ} {n i j : ℕ} {G : ℝ}

def debit (G g : ℝ) := if g ≤ G then g-47 else 0

theorem adjacent (h : StrictMono x) (hG : 125 ≤ G) (i : ℕ) :
    (if marked x n i ∧ marked x n (i+1) then kernel (gap x i) else 0) +
      (debit G (gap x i) + fund x n i - 2*transfer x n i) ≤ test G (gap x i) := by
  by_cases ht : gap x i ≤ 47
  · have a : ¬Long x n i := fun a ↦ a.1.not_ge ht
    rw [transfer,ite_eq_right a,test,ite_eq_left ht,debit,ite_eq_left (by linarith : gap x i ≤ G)]
    by_cases hs : selected x n i
    · rw [ite_eq_left hs.ends,fund,ite_eq_left hs]
      linarith
    rw [fund,ite_eq_right hs,half,max_def]
    obtain ⟨b,c⟩ := inner_segment (gap_pos h i).le ht
    split_ifs <;> linarith
  have hs : ¬selected x n i := fun hs ↦ ht (hs.small h)
  rw [fund,ite_eq_right hs,half,max_eq_right (by linarith : (47-gap x i-423/20)/2 ≤ 0),
    test,ite_eq_right ht,transfer,debit]
  have he : Long x n i ↔ marked x n i ∧ marked x n (i+1) :=
    ⟨fun a ↦ a.2,fun a ↦ ⟨lt_of_not_ge ht,a⟩⟩
  simp only [he]
  split <;> linarith

theorem nonadjacent (h : StrictMono x) (hG : 125 ≤ G) (hij : i+1 < j) (hj : j ≤ n) :
    (if marked x n i ∧ marked x n j then kernel (x j-x i) else 0) +
      (if j = i+2 then transfer x n i + transfer x n (i+1) else 0) ≤
      test G (x j-x i) + chargeL x n (i,j) + chargeR x n (i,j) := by
  have a := chargeL_nonneg x n (i,j)
  have b := chargeR_nonneg x n (i,j)
  rcases le_or_gt (x j-x i) 47 with ht|ht
  · have e : (if j = i+2 then transfer x n i + transfer x n (i+1) else 0) = 0 := by
      split
      · next he =>
        subst j
        have eq : x (i+2)-x i = gap x i + gap x (i+1) := by unfold gap; ring
        have c : ¬Long x n i := fun c ↦ by linarith [c.1,gap_pos h (i+1)]
        have d : ¬Long x n (i+1) := fun d ↦ by linarith [d.1,gap_pos h i]
        rw [transfer,transfer,ite_eq_right c,ite_eq_right d,zero_add]
      · rfl
    rw [e,add_zero,test,ite_eq_left ht]
    split
    · linarith
    · next hm =>
      linarith [missing_cost h hij hj ht hm,
        (inner_segment (sub_nonneg.mpr (h.monotone (by omega : i ≤ j))) ht).1]
  split_ifs with hm he he
  · subst j
    simpa only [hm,true_and,↓reduceIte] using two_transfer (i := i) (n := n) h hG ht
  · linarith [kernel_le_test (t := x j-x i) hG]
  · subst j
    simpa only [hm,↓reduceIte] using two_transfer (i := i) (n := n) h hG ht
  · linarith [test_nonneg (G := G) ht]

theorem pair_bound (h : StrictMono x) (hG : 125 ≤ G) (p : ℕ × ℕ) (hp : p ∈ pairs (n+1)) :
    (if marked x n p.1 ∧ marked x n p.2 then kernel (x p.2-x p.1) else 0) +
      (if p.2 = p.1+1 then debit G (gap x p.1) + fund x n p.1 - 2*transfer x n p.1 else 0) +
      (if p.2 = p.1+2 then transfer x n p.1 + transfer x n (p.1+1) else 0) ≤
      test G (x p.2-x p.1) + chargeL x n p + chargeR x n p := by
  obtain ⟨i,j⟩ := p
  simp only [mem_pairs] at hp
  by_cases he : j = i+1
  · subst j
    simp only [↓reduceIte,show i+1 ≠ i+2 by omega,add_zero]
    exact ((adjacent (n := n) h hG i).trans (le_add_of_nonneg_right
      (chargeL_nonneg ..))).trans (le_add_of_nonneg_right (chargeR_nonneg ..))
  simp only [he,↓reduceIte,add_zero]
  exact nonadjacent h hG (by omega) (by omega)

/-- The finite inequality in mesh units. No bound on local density is needed. -/
theorem finite_bound (h : StrictMono x) (hG : 125 ≤ G) (n : ℕ) :
    ∑ i ∈ range n, debit G (gap x i) ≤
      ∑ p ∈ pairs (n+1), test G (x p.2-x p.1) := by
  have a := sum_le_sum (s := pairs (n+1)) (pair_bound h hG)
  rw [sum_add_distrib,transfer_total h,sum_add_distrib,
    sum_adj n (fun i ↦ debit G (gap x i) + fund x n i - 2*transfer x n i),
    sum_sub_distrib,sum_add_distrib,← mul_sum,sum_add_distrib,sum_add_distrib] at a
  have b := diag_budget x n
  simp only [net,sum_sub_distrib] at b
  linarith only [a,b,psd x (n+1) (marked x n),left_budget x n,right_budget x n]

end
end PoissonGaps
