module

public import PoissonGaps.Bounds

@[expose] public section
open Finset
namespace PoissonGaps
noncomputable section

variable {x : ℕ → ℝ} {n : ℕ}

abbrev short (x : ℕ → ℝ) (n i : ℕ) := i < n ∧ gap x i ≤ 7/24
abbrev marked (x : ℕ → ℝ) (n i : ℕ) :=
  short x n i ∨ (0 < i ∧ short x n (i-1))

def budget (x : ℕ → ℝ) (n : ℕ) (w : ℝ → ℝ) (i : ℕ) : ℝ :=
  if short x n i then w (gap x i) else 0

-- These predicates also allow pairs whose endpoints are both marked.
-- Paying for this larger class simplifies the two injections.
abbrev leftMiss (x : ℕ → ℝ) (p : ℕ × ℕ) :=
  p.1+1 < p.2 ∧ x p.2 - x p.1 ≤ 1/2 ∧ 7/24 < gap x p.1

abbrev rightMiss (x : ℕ → ℝ) (p : ℕ × ℕ) :=
  p.1+1 < p.2 ∧ x p.2 - x p.1 ≤ 1/2 ∧ 7/24 < gap x (p.2-1)

abbrev largeAdj (x : ℕ → ℝ) (n : ℕ) (p : ℕ × ℕ) :=
  p.2 = p.1+1 ∧ 1/2 < gap x p.1 ∧ marked x n p.1

theorem gap_pos (h : StrictMono x) (i : ℕ) : 0 < gap x i :=
  sub_pos.mpr (h (Nat.lt_succ_self _))

theorem first_last (h : StrictMono x) {i j : ℕ} (hij : i+1 < j) :
    gap x i + gap x (j-1) ≤ x j - x i := by
  unfold gap
  rw [Nat.sub_add_cancel (by omega : 1 ≤ j)]
  linarith [h.monotone (show i+1 ≤ j-1 by omega)]

theorem left_unique (h : StrictMono x) {i k j : ℕ}
    (hi : leftMiss x (i,j)) (hk : leftMiss x (k,j)) : i = k := by
  have aux (a b : ℕ) (ha : leftMiss x (a,j)) (hb : leftMiss x (b,j)) (hab : a < b) :
      False := by
    simp only [leftMiss, gap] at ha hb
    linarith [h.monotone (show a+1 ≤ b from hab), h (show b+1 < j from hb.1)]
  exact le_antisymm (le_of_not_gt (aux k i hk hi)) (le_of_not_gt (aux i k hi hk))

theorem right_unique (h : StrictMono x) {i j k : ℕ}
    (hj : rightMiss x (i,j)) (hk : rightMiss x (i,k)) : j = k := by
  have aux (a b : ℕ) (ha : rightMiss x (i,a)) (hb : rightMiss x (i,b)) (hab : a < b) :
      False := by
    simp only [rightMiss, gap] at ha hb
    rw [Nat.sub_add_cancel (by omega : 1 ≤ a)] at ha
    rw [Nat.sub_add_cancel (by omega : 1 ≤ b)] at hb
    linarith [h.monotone (show a ≤ b-1 by omega), h (show i < a-1 by omega)]
  exact le_antisymm (le_of_not_gt (aux k j hk hj)) (le_of_not_gt (aux j k hj hk))

/-- An injective assignment spends at most the sum of all budgets. -/
theorem allocate (P : ℕ × ℕ → Prop) [DecidablePred P] (f : ℕ × ℕ → ℕ)
    (w : ℝ → ℝ) (hw : ∀ g, g ≤ 7/24 → 0 ≤ w g)
    (hs : ∀ p ∈ pairs (n+1), P p → short x n (f p))
    (hinj : ∀ p q, P p → P q → f p = f q → p = q) :
    (∑ p ∈ pairs (n+1), if P p then w (gap x (f p)) else 0) ≤
      ∑ i ∈ range n, budget x n w i := by
  let S := (pairs (n+1)).filter P
  have hi : Set.InjOn f ↑S := by
    intro p hp q hq
    exact hinj p q (mem_filter.mp hp).2 (mem_filter.mp hq).2
  rw [← sum_filter]
  calc
    _ = ∑ i ∈ S.image f, budget x n w i := by
      rw [sum_image hi]
      exact sum_congr rfl fun p hp ↦ by
        obtain ⟨h1,h2⟩ := mem_filter.mp hp
        rw [budget, ite_eq_left (hs p h1 h2)]
    _ ≤ _ := by
      apply sum_le_sum_of_subset_of_nonneg
      · intro i hi'
        obtain ⟨p,hp,rfl⟩ := mem_image.mp hi'
        obtain ⟨h1,h2⟩ := mem_filter.mp hp
        exact mem_range.mpr (hs p h1 h2).1
      · intro i _ _
        unfold budget
        split
        · next h => exact hw _ h.2
        · exact le_rfl

theorem left_budget (h : StrictMono x) (n : ℕ) :
    (∑ p ∈ pairs (n+1), if leftMiss x p then charge (gap x (p.2-1)) else 0) ≤
      ∑ i ∈ range n, budget x n charge i := by
  apply allocate (leftMiss x) (fun p ↦ p.2-1) charge (fun _ ↦ charge_nonneg)
  · intro p hp hm
    rw [mem_pairs] at hp
    obtain ⟨a,b,c⟩ := hm
    exact ⟨by omega, by linarith [first_last h a]⟩
  · rintro ⟨i,j⟩ ⟨k,l⟩ hi hk he
    have a : i+1 < j := hi.1
    have b : k+1 < l := hk.1
    change j-1 = l-1 at he
    obtain rfl : j = l := by omega
    rw [left_unique h hi hk]

theorem right_budget (h : StrictMono x) (n : ℕ) :
    (∑ p ∈ pairs (n+1), if rightMiss x p then charge (gap x p.1) else 0) ≤
      ∑ i ∈ range n, budget x n charge i := by
  apply allocate (rightMiss x) Prod.fst charge (fun _ ↦ charge_nonneg)
  · intro p hp hm
    rw [mem_pairs] at hp
    obtain ⟨a,b,c⟩ := hm
    exact ⟨by omega, by linarith [first_last h a]⟩
  · rintro ⟨i,j⟩ ⟨k,l⟩ hi hk (he : i = k)
    subst k
    rw [right_unique h hi hk]

theorem previous {i : ℕ} (hm : marked x n i) (hg : 1/2 < gap x i) :
    0 < i ∧ short x n (i-1) := by
  rcases hm with h|h
  · linarith [h.2]
  · exact h

theorem adj_budget (x : ℕ → ℝ) (n : ℕ) :
    (∑ p ∈ pairs (n+1), if largeAdj x n p then (293 : ℝ) else 0) ≤
      ∑ i ∈ range n, budget x n (fun _ ↦ 293) i := by
  apply allocate (largeAdj x n) (fun p ↦ p.1-1) (fun _ ↦ 293) (by intros; norm_num)
  · exact fun _ _ h ↦ (previous h.2.2 h.2.1).2
  · rintro ⟨i,j⟩ ⟨k,l⟩ hi hk (he : i-1 = k-1)
    have a : 0 < i := (previous hi.2.2 hi.2.1).1
    have b : 0 < k := (previous hk.2.2 hk.2.1).1
    have c : j = i+1 := hi.1
    have d : l = k+1 := hk.1
    exact Prod.ext (by dsimp; omega) (by dsimp; omega)

theorem diag_budget (x : ℕ → ℝ) (n : ℕ) :
    (∑ i ∈ range (n+1), if marked x n i then (573 : ℝ)/2 else 0) ≤
      ∑ i ∈ range n, budget x n (fun _ ↦ 573) i := by
  let f := budget x n (fun _ ↦ 573)
  calc
    _ ≤ ∑ i ∈ range (n+1), (f i + (if 0 < i then f (i-1) else 0))/2 := by
      refine sum_le_sum fun i _ ↦ ?_
      unfold f budget marked
      split_ifs <;> norm_num <;> tauto
    _ = _ := by
      rw [← sum_div, sum_add_distrib, sum_range_succ f, sum_range_succ']
      simp [f, budget, short]

end
end PoissonGaps
