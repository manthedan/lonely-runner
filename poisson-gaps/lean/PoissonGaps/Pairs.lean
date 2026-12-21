module

public import PoissonGaps.Basic

@[expose] public section
open Finset MeasureTheory
namespace PoissonGaps
noncomputable section

def pairs (n : ℕ) := ((range n) ×ˢ (range n)).filter (fun p ↦ p.1 < p.2)

@[simp] theorem mem_pairs {n : ℕ} {p : ℕ × ℕ} :
    p ∈ pairs n ↔ p.1 < p.2 ∧ p.2 < n := by
  simp only [pairs, mem_filter, mem_product, mem_range]
  omega

theorem sum_pairs (n : ℕ) (F : ℕ → ℕ → ℝ) :
    ∑ p ∈ pairs n, F p.1 p.2 =
      ∑ i ∈ range n, ∑ j ∈ range n, if i < j then F i j else 0 := by
  rw [pairs, sum_filter, sum_product]

theorem sum_adj (n : ℕ) (F : ℕ → ℝ) :
    (∑ p ∈ pairs (n+1), if p.2 = p.1+1 then F p.1 else 0) = ∑ i ∈ range n, F i := by
  rw [sum_pairs (n+1) (fun i j ↦ if j = i+1 then F i else 0)]
  simp_rw [← ite_and, and_iff_right_of_imp (show ∀ {i j : ℕ}, j = i+1 → i < j by omega)]
  simp only [sum_ite_eq', mem_range, Nat.succ_lt_succ_iff]
  rw [sum_range_succ]
  simp only [lt_self_iff_false, ite_false, add_zero]
  exact sum_congr rfl fun i hi ↦ ite_eq_left (mem_range.mp hi)

/-- Expand a square using just one orientation of the off-diagonal. -/
theorem square_sum (n : ℕ) (z : ℕ → ℝ) :
    (∑ i ∈ range n, z i)^2 =
      ∑ i ∈ range n, z i ^ 2 + 2 * ∑ p ∈ pairs n, z p.1 * z p.2 := by
  rw [sum_pairs n (fun i j ↦ z i * z j)]
  have swap : (∑ i ∈ range n, ∑ j ∈ range n, if j < i then z i * z j else 0) =
      ∑ i ∈ range n, ∑ j ∈ range n, if i < j then z i * z j else 0 := by
    rw [sum_comm]
    simp_rw [mul_comm]
  rw [two_mul, ← swap] -- split the two orientations
  conv_rhs =>
    arg 2
    arg 2
    rw [swap]
  have diag : ∑ i ∈ range n, z i ^ 2 =
      ∑ i ∈ range n, ∑ j ∈ range n, if i = j then z i * z j else 0 := by
    exact sum_congr rfl fun i hi ↦ by simp [hi, sq]
  rw [diag, sq, sum_mul, ← sum_add_distrib, ← sum_add_distrib]
  refine sum_congr rfl fun i _ ↦ ?_
  rw [mul_sum, ← sum_add_distrib, ← sum_add_distrib]
  refine sum_congr rfl fun j _ ↦ ?_
  rcases lt_trichotomy i j with h|h|h
  · simp [h, h.ne, h.not_gt]
  · simp [h]
  · simp [h, h.ne', h.not_gt]

def box (a b : ℝ) : ℝ → ℝ := (Set.Ioc a b).indicator 1

theorem box_int (a b : ℝ) : Integrable (box a b) := by
  rw [box, integrable_indicator_iff measurableSet_Ioc]
  exact integrableOn_const

theorem box_area (a b : ℝ) : ∫ u, box a b u = max (b-a) 0 := by
  rw [box, integral_indicator_one measurableSet_Ioc, Real.volume_real_Ioc]

theorem box_mul (a b c d : ℝ) :
    (fun u ↦ box a b u * box c d u) = box (max a c) (min b d) := by
  funext u
  simp only [box, ← Set.Ioc_inter_Ioc, Set.indicator, Set.mem_inter_iff, Pi.one_apply]
  split_ifs <;> simp_all

/-- Finite expansion of the integral of a square. -/
theorem square_integral (n : ℕ) (z : ℕ → ℝ → ℝ)
    (hi : ∀ i j, Integrable fun u ↦ z i u * z j u) :
    Integrable (fun u ↦ (∑ i ∈ range n, z i u)^2) ∧
    (∫ u, (∑ i ∈ range n, z i u)^2) =
      ∑ i ∈ range n, (∫ u, z i u * z i u) +
        2 * ∑ p ∈ pairs n, ∫ u, z p.1 u * z p.2 u := by
  have e : (fun u ↦ (∑ i ∈ range n, z i u)^2) =
      fun u ↦ ∑ i ∈ range n, z i u * z i u +
        2 * ∑ p ∈ pairs n, z p.1 u * z p.2 u := by
    funext u
    simpa only [sq] using square_sum n (fun i ↦ z i u)
  have a := integrable_finsetSum (range n) (fun i _ ↦ hi i i)
  have b := (integrable_finsetSum (pairs n) (fun p _ ↦ hi p.1 p.2)).const_mul (2 : ℝ)
  rw [e]
  refine ⟨a.add b, ?_⟩
  rw [integral_add a b, integral_const_mul, integral_finsetSum _ (fun i _ ↦ hi i i),
    integral_finsetSum _ (fun p _ ↦ hi p.1 p.2)]

end
end PoissonGaps
