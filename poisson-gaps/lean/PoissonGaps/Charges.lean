module

public import PoissonGaps.Missing

@[expose] public section
open Finset
namespace PoissonGaps
noncomputable section
open scoped Classical

variable {x : ℕ → ℝ} {n i j : ℕ}

/-- Only the first unselected gap in a given direction can bill that side. -/
def fromLeft (x : ℕ → ℝ) (n : ℕ) (p : ℕ × ℕ) :=
  p.1+1 < p.2 ∧ ¬selected x n p.1 ∧
    ∀ k, p.1 < k → k+1 < p.2 → selected x n k

def fromRight (x : ℕ → ℝ) (n : ℕ) (p : ℕ × ℕ) :=
  p.1+1 < p.2 ∧ ¬selected x n (p.2-1) ∧
    ∀ k, p.1 < k → k+1 < p.2 → selected x n k

def chargeL (x : ℕ → ℝ) (n : ℕ) (p : ℕ × ℕ) :=
  if fromLeft x n p then payL x n (p.2-1) else 0

def chargeR (x : ℕ → ℝ) (n : ℕ) (p : ℕ × ℕ) :=
  if fromRight x n p then payR x n p.1 else 0

theorem chargeL_nonneg (x : ℕ → ℝ) (n : ℕ) (p : ℕ × ℕ) : 0 ≤ chargeL x n p := by
  unfold chargeL
  split
  · exact payL_nonneg ..
  · exact le_rfl

theorem chargeR_nonneg (x : ℕ → ℝ) (n : ℕ) (p : ℕ × ℕ) : 0 ≤ chargeR x n p := by
  unfold chargeR
  split
  · exact payR_nonneg ..
  · exact le_rfl

theorem two_left (x : ℕ → ℝ) (n i : ℕ) :
    chargeL x n (i,i+2) = if selected x n i then 0 else payL x n (i+1) := by
  have h : fromLeft x n (i,i+2) ↔ ¬selected x n i :=
    ⟨fun a ↦ a.2.1,fun a ↦ ⟨by omega,a,fun _ _ _ ↦ by omega⟩⟩
  simp [chargeL,h]

theorem two_right (x : ℕ → ℝ) (n i : ℕ) :
    chargeR x n (i,i+2) = if selected x n (i+1) then 0 else payR x n i := by
  have h : fromRight x n (i,i+2) ↔ ¬selected x n (i+1) :=
    ⟨fun a ↦ a.2.1,fun a ↦ ⟨by omega,a,fun _ _ _ ↦ by omega⟩⟩
  simp [chargeR,h]

theorem missing_cost (h : StrictMono x) (hij : i+1 < j) (hj : j ≤ n)
    (ht : x j-x i ≤ 47) (hm : ¬(marked x n i ∧ marked x n j)) :
    47-(x j-x i) ≤ chargeL x n (i,j) + chargeR x n (i,j) := by
  have he : ¬selected x n i ∨ ¬selected x n (j-1) := by
    by_contra! he
    exact hm ⟨Or.inl he.1,Or.inr ⟨by omega,he.2⟩⟩
  rcases (show i+2 ≤ j by omega).eq_or_lt with rfl|ha
  · rw [two_left,two_right]
    exact two_cost (by omega) he
  rcases he with hi|hi
  · have a : fromLeft x n (i,j) := by
      refine ⟨hij,hi,fun k hk hk' ↦ ?_⟩
      exact (suffix_link h (unselected (by omega : i < n) hi) hj ht hk hk').both.1
    rw [chargeL,ite_eq_left a]
    exact (left_cost h ha hj ht hi).trans (le_add_of_nonneg_right (chargeR_nonneg ..))
  · have a : fromRight x n (i,j) := by
      refine ⟨hij,hi,fun k hk hk' ↦ ?_⟩
      have b := prefix_link h (unselected (by omega : j-1 < n) hi) hj ht
        (by omega : i ≤ k-1) (by omega)
      simpa [Nat.sub_add_cancel (show 1 ≤ k by omega)] using b.both.2
    rw [chargeR,ite_eq_left a]
    exact (right_cost h ha hj ht hi).trans (le_add_of_nonneg_left (chargeL_nonneg ..))

theorem allocate (P : ℕ × ℕ → Prop) (f : ℕ × ℕ → ℕ) (w : ℕ → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hs : ∀ p ∈ pairs (n+1), P p → f p < n)
    (hinj : ∀ p q, P p → P q → f p = f q → p = q) :
    (∑ p ∈ pairs (n+1), if P p then w (f p) else 0) ≤ ∑ i ∈ range n, w i := by
  let S := (pairs (n+1)).filter P
  have hi : Set.InjOn f ↑S := by
    intro p hp q hq
    exact hinj p q (mem_filter.mp hp).2 (mem_filter.mp hq).2
  rw [← sum_filter,← sum_image hi]
  apply sum_le_sum_of_subset_of_nonneg
  · intro i hi'
    obtain ⟨p,hp,rfl⟩ := mem_image.mp hi'
    obtain ⟨h1,h2⟩ := mem_filter.mp hp
    exact mem_range.mpr (hs p h1 h2)
  · exact fun i _ _ ↦ hw i

theorem left_budget (x : ℕ → ℝ) (n : ℕ) :
    (∑ p ∈ pairs (n+1), chargeL x n p) ≤ ∑ i ∈ range n, payL x n i := by
  apply allocate (fromLeft x n) (fun p ↦ p.2-1) _ (payL_nonneg x n)
  · intro p hp _
    rw [mem_pairs] at hp
    omega
  · rintro ⟨i,j⟩ ⟨k,l⟩ hi hk (he : j-1 = l-1)
    simp only [fromLeft] at hi hk
    obtain rfl : j = l := by omega
    rcases lt_trichotomy i k with h|rfl|h
    · exact False.elim (hk.2.1 (hi.2.2 k h hk.1))
    · rfl
    · exact False.elim (hi.2.1 (hk.2.2 i h hi.1))

theorem right_budget (x : ℕ → ℝ) (n : ℕ) :
    (∑ p ∈ pairs (n+1), chargeR x n p) ≤ ∑ i ∈ range n, payR x n i := by
  apply allocate (fromRight x n) Prod.fst _ (payR_nonneg x n)
  · intro p hp _
    rw [mem_pairs] at hp
    omega
  · rintro ⟨i,j⟩ ⟨k,l⟩ hi hk (he : i = k)
    subst k
    simp only [fromRight] at hi hk
    rcases lt_trichotomy j l with h|rfl|h
    · exact False.elim (hi.2.1 (hk.2.2 (j-1) (by omega) (by omega)))
    · rfl
    · exact False.elim (hk.2.1 (hi.2.2 (l-1) (by omega) (by omega)))

end
end PoissonGaps
