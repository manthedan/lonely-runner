module

public import PoissonGaps.Spare
public import PoissonGaps.Charges

@[expose] public section
open Finset
namespace PoissonGaps
noncomputable section
open scoped Classical

variable {x : ℕ → ℝ} {n i : ℕ} {G : ℝ}

def Long (x : ℕ → ℝ) (n i : ℕ) :=
  47 < gap x i ∧ marked x n i ∧ marked x n (i+1)

/-- Move half the marked cost to each of the two pairs spanning this
gap and one neighbor. Both neighbors exist and are selected. -/
def transfer (x : ℕ → ℝ) (n i : ℕ) :=
  if Long x n i then kernel (gap x i)/2 else 0

theorem Long.skip (a : Long x n i) (h : StrictMono x) : ¬selected x n i :=
  fun hs ↦ a.1.not_ge (hs.small h)

theorem Long.prev (a : Long x n i) (h : StrictMono x) :
    0 < i ∧ selected x n (i-1) := a.2.1.resolve_left (a.skip h)

theorem Long.next (a : Long x n i) (h : StrictMono x) : selected x n (i+1) :=
  a.2.2.resolve_right fun he ↦ a.skip h (by simpa using he.2)

theorem Long.range (a : Long x n i) (h : StrictMono x) : 0 < i ∧ i+1 < n :=
  ⟨(a.prev h).1,(a.next h).1⟩

theorem transfer_zero (h : StrictMono x) (ha : i = 0 ∨ n ≤ i+1) : transfer x n i = 0 :=
  ite_eq_right fun a ↦ by have := a.range h; omega

theorem sum_two (m : ℕ) (F : ℕ → ℝ) :
    (∑ p ∈ pairs (m+2), if p.2 = p.1+2 then F p.1 else 0) = ∑ i ∈ range m, F i := by
  rw [sum_pairs (m+2) (fun i j ↦ if j = i+2 then F i else 0)]
  simp_rw [← ite_and, and_iff_right_of_imp (show ∀ {i j : ℕ}, j = i+2 → i < j by omega)]
  simp only [sum_ite_eq', mem_range, Nat.succ_lt_succ_iff]
  rw [sum_range_succ,sum_range_succ]
  simp only [lt_self_iff_false,Nat.not_succ_lt_self,ite_false,add_zero]
  exact sum_congr rfl fun i hi ↦ ite_eq_left (mem_range.mp hi)

theorem transfer_total (h : StrictMono x) (n : ℕ) :
    (∑ p ∈ pairs (n+1), if p.2 = p.1+2 then
      transfer x n p.1 + transfer x n (p.1+1) else 0) =
      2 * ∑ i ∈ range n, transfer x n i := by
  cases n with
  | zero =>
    have e : pairs 1 = ∅ := eq_empty_of_forall_notMem fun p hp ↦ by rw [mem_pairs] at hp; omega
    rw [e,sum_empty,sum_range_zero,mul_zero]
  | succ m =>
    rw [sum_two m (fun i ↦ transfer x (m+1) i + transfer x (m+1) (i+1)),sum_add_distrib]
    have a := sum_range_succ (transfer x (m+1)) m
    have b := sum_range_succ' (transfer x (m+1)) m
    rw [transfer_zero h (Or.inr le_rfl),add_zero] at a
    rw [transfer_zero h (Or.inl rfl),add_zero] at b
    linarith

theorem two_transfer (h : StrictMono x) (hG : 125 ≤ G)
    (ht : 47 < x (i+2)-x i) :
    (if marked x n i ∧ marked x n (i+2) then kernel (x (i+2)-x i) else 0) +
      (transfer x n i + transfer x n (i+1)) ≤
      test G (x (i+2)-x i) + chargeL x n (i,i+2) + chargeR x n (i,i+2) := by
  have e : x (i+2)-x i = gap x i + gap x (i+1) := by unfold gap; ring
  by_cases a : Long x n i
  · have b := a.next h
    have c : ¬Long x n (i+1) := fun c ↦ c.skip h b
    rw [ite_eq_left (And.intro a.2.1 b.ends.2),transfer,ite_eq_left a,
      transfer,ite_eq_right c,two_left,ite_eq_right (a.skip h),
      payL,ite_eq_left b,exteriorL (a.skip h),e]
    linarith [long_side a.1 (gap_pos h (i+1)).le (b.small h) hG,chargeR_nonneg x n (i,i+2)]
  rw [transfer,ite_eq_right a,zero_add]
  by_cases b : Long x n (i+1)
  · have c : selected x n i := by simpa using (b.prev h).2
    rw [ite_eq_left (And.intro c.ends.1 b.2.2),transfer,ite_eq_left b,
      two_right,ite_eq_right (b.skip h),payR,ite_eq_left c,exteriorR (b.skip h),e,add_comm (gap x i)]
    linarith [long_side b.1 (gap_pos h i).le (c.small h) hG,chargeL_nonneg x n (i,i+2)]
  rw [transfer,ite_eq_right b,add_zero]
  split <;> linarith [kernel_le_test (t := x (i+2)-x i) hG,test_nonneg (G := G) ht,
    chargeL_nonneg x n (i,i+2),chargeR_nonneg x n (i,i+2)]

end
end PoissonGaps
