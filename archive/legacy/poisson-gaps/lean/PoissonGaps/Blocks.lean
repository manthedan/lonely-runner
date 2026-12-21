module

public import PoissonGaps.Selection

@[expose] public section
open Finset
namespace PoissonGaps
noncomputable section
open scoped Classical

variable {x : ℕ → ℝ} {n i : ℕ}

/-- The interior exception pays for itself. Its long neighbor is at
most 34 and the short gap is at most delta. -/
theorem saved {a g : ℝ} (h : Good a g) (ha : 13 < a) :
    a + g + inside g a ≤ 47 - allowance g := by
  unfold inside
  rw [ite_eq_right ha.not_ge]
  split_ifs
  · rename_i hg he
    rw [allowance, max_eq_left (by linarith : 0 ≤ 13-g)]
    linarith [he.1,he.2,delta_le]
  all_goals linarith [h.2]

theorem short_net (h : selected x n i) (hg : gap x i ≤ 13) :
    peak ≤ net x n i := by
  rw [h.net_eq]
  have a := (left_bounds x n i).2
  have b := (right_bounds x n i).2
  rw [allowance,max_eq_left (sub_nonneg.mpr hg)] at a b
  linarith [single_limit]

theorem inside_long {g : ℝ} (hg : 13 < g) (a : ℝ) : inside g a = 0 := by
  rw [inside,ite_eq_right hg.not_ge]

theorem long_pair (h : link x n i) (ha : 13 < gap x i ∨ 13 < gap x (i+1)) :
    3*peak/2 ≤ net x n i + net x n (i+1) := by
  rw [h.both.1.net_eq,h.both.2.net_eq,h.cost.1,h.cost.2]
  have a := (left_bounds x n i).2
  have b := (right_bounds x n (i+1)).2
  rcases ha with ha|ha
  · rw [allowance,max_eq_right (sub_nonpos.mpr ha.le)] at a
    rw [inside,ite_eq_right ha.not_ge]
    linarith [saved h.2 ha,double_limit]
  · rw [allowance,max_eq_right (sub_nonpos.mpr ha.le)] at b
    rw [inside_long ha]
    linarith [saved h.2.symm ha,double_limit]

theorem pair_net (h : link x n i) : 3*peak/2 ≤ net x n i + net x n (i+1) := by
  by_cases ha : 13 < gap x i ∨ 13 < gap x (i+1)
  · exact long_pair h ha
  push Not at ha
  linarith [short_net h.both.1 ha.1,short_net h.both.2 ha.2,peak_pos]

theorem triple_net (h : link x n i) (k : link x n (i+1)) :
    2*peak ≤ net x n i + net x n (i+1) + net x n (i+2) := by
  rcases le_or_gt (gap x i) 13 with ha|ha
  · linarith [short_net h.both.1 ha,pair_net k,peak_pos]
  rcases le_or_gt (gap x (i+2)) 13 with hb|hb
  · linarith [short_net k.both.2 hb,pair_net h,peak_pos]
  rw [h.both.1.net_eq,h.both.2.net_eq,k.both.2.net_eq,h.cost.1,h.cost.2,k.cost.1,k.cost.2]
  have a := (left_bounds x n i).2
  have b := (right_bounds x n (i+2)).2
  rw [allowance,max_eq_right (sub_nonpos.mpr ha.le)] at a
  rw [allowance,max_eq_right (sub_nonpos.mpr hb.le)] at b
  rw [inside_long ha,inside_long hb]
  have c : 13+2*delta ≤ gap x (i+1) + 2*allowance (gap x (i+1)) := by
    unfold allowance
    linarith [le_max_left (13-gap x (i+1)) 0]
  linarith [saved h.2 ha,saved k.2.symm hb,triple_limit]

def startCost (x : ℕ → ℝ) (n i : ℕ) := if selected x n i then peak/2 else 0
def endCost (x : ℕ → ℝ) (n i : ℕ) := if selected x n i ∧ ¬link x n i then peak/2 else 0

def balance (x : ℕ → ℝ) (n i : ℕ) := net x n i - startCost x n i - endCost x n i

theorem balance_ge (x : ℕ → ℝ) (n i : ℕ) : net x n i - peak ≤ balance x n i := by
  unfold balance startCost endCost
  split_ifs <;> linarith [peak_pos]

theorem linked_balance (h : link x n i) : balance x n i = net x n i - peak/2 := by
  simp [balance,startCost,endCost,h,h.both.1]

theorem pair_balance (h : link x n i) : 0 ≤ balance x n i + balance x n (i+1) := by
  linarith [linked_balance h,pair_net h,balance_ge x n (i+1)]

theorem triple_balance (h : link x n i) (k : link x n (i+1)) :
    0 ≤ balance x n i + balance x n (i+1) + balance x n (i+2) := by
  linarith [linked_balance h,linked_balance k,triple_net h k,balance_ge x n (i+2)]

/-- A prefix may be cut here without leaving a selected nonshort
singleton at its right end. -/
def valid (x : ℕ → ℝ) (n m : ℕ) :=
  ∀ i, m = i+1 → selected x n i → gap x i ≤ 13 ∨ (0 < i ∧ link x n (i-1))

theorem invalid {m : ℕ} (h : ¬valid x n m) :
    ∃ i, m = i+1 ∧ link x n i ∧ valid x n i := by
  unfold valid at h
  push Not at h
  obtain ⟨i,rfl,hi,ha,hb⟩ := h
  refine ⟨i,rfl,?_,?_⟩
  · rcases hi.2 with a|a|a
    · exact False.elim (ha.not_ge a)
    · exact a
    · exact False.elim (hb a.1 a.2)
  · intro j hj hj'
    subst i
    rcases hj'.2 with a|a|a
    · exact Or.inl a
    · exact False.elim (hb (by omega) (by simpa using a))
    · exact Or.inr a

/-- Peel off a singleton, a linked pair, or (when the pair would
strand a singleton) a linked triple. -/
theorem prefix_balance (x : ℕ → ℝ) (n m : ℕ) (hv : valid x n m) :
    0 ≤ ∑ i ∈ range m, balance x n i := by
  induction m using Nat.strong_induction_on with
  | ind m ih =>
    cases m with
    | zero => simp
    | succ i =>
      rw [sum_range_succ]
      by_cases hl : 0 < i ∧ link x n (i-1)
      · obtain ⟨j,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show i ≠ 0 by omega)
        have hj : link x n j := by simpa using hl.2
        rw [sum_range_succ]
        by_cases he : valid x n j
        · linarith [ih j (by omega) he,pair_balance hj]
        obtain ⟨k,rfl,hk,hv'⟩ := invalid he
        rw [sum_range_succ]
        linarith [ih k (by omega) hv',triple_balance hk hj]
      · have hi : valid x n i := by
          by_contra he
          obtain ⟨k,rfl,hk,_⟩ := invalid he
          exact hl ⟨by omega,by simpa using hk⟩
        apply add_nonneg (ih i (by omega) hi)
        by_cases hs : selected x n i
        · linarith [short_net hs ((hv i rfl hs).resolve_right hl),balance_ge x n i]
        simp only [balance,net,fund,payL,payR,startCost,endCost,hs,false_and,↓reduceIte]
        linarith

theorem diag_budget (x : ℕ → ℝ) (n : ℕ) :
    (∑ i ∈ range (n+1), if marked x n i then peak/2 else 0) ≤
      ∑ i ∈ range n, net x n i := by
  have hv : valid x n n := by
    rintro i rfl hi
    rcases hi.2 with a|a|a
    · exact Or.inl a
    · exact False.elim (lt_irrefl _ a.1)
    · exact Or.inr a
  have h := prefix_balance x n n hv
  simp only [balance,sum_sub_distrib] at h
  calc
    _ ≤ ∑ i ∈ range (n+1), (startCost x n i + if 0 < i then endCost x n (i-1) else 0) := by
      refine sum_le_sum fun i _ ↦ ?_
      have he (hi : 0 < i) (hl : link x n (i-1)) : selected x n i := by
        simpa [Nat.sub_add_cancel hi] using hl.both.2
      unfold marked startCost endCost
      split_ifs <;> first | linarith [peak_pos] | tauto
    _ ≤ _ := by
      rw [sum_add_distrib,sum_range_succ (startCost x n),sum_range_succ']
      have he : startCost x n n = 0 := by simp [startCost,selected]
      simp only [he,add_zero,lt_self_iff_false,↓reduceIte,Nat.succ_pos,Nat.add_sub_cancel]
      linarith

end
end PoissonGaps
