module

public import PoissonGaps.Selection

@[expose] public section
open Finset
namespace PoissonGaps
noncomputable section
open scoped Classical

variable {x : ℕ → ℝ} {n i j : ℕ}

/-- A gap next to an unselected gap is always on an exterior side. -/
theorem exteriorL (h : ¬selected x n i) :
    left x n (i+1) = allowance (gap x (i+1)) := by
  have hl : ¬link x n i := fun hl ↦ h hl.both.1
  simp [left,hl]

theorem exteriorR (h : ¬selected x n (i+1)) : right x n i = allowance (gap x i) :=
  ite_eq_right fun hl ↦ h hl.both.2

theorem unselected (hi : i < n) (h : ¬selected x n i) : 13 < gap x i :=
  lt_of_not_ge fun a ↦ h ⟨hi,Or.inl a⟩

theorem failed {a u : ℝ} (ha : 13 < a) (hb : ¬Good a u) :
    47-a-u < allowance u := by
  have h : allowance a = delta := by
    rw [allowance,max_eq_right (sub_nonpos.mpr ha.le)]; ring
  by_contra! hn
  exact hb ⟨by linarith [allowance_ge u],by linarith⟩

theorem compact_pair {a b : ℝ} (ha : 0 < a) (hb : 0 < b) (he : a+b ≤ 34) :
    Good a b := by
  unfold Good allowance
  constructor <;> simp only [max_def] <;> split <;> linarith [delta_le]

theorem two_cost (hi : i+1 < n)
    (hm : ¬selected x n i ∨ ¬selected x n (i+1)) :
    47 - (x (i+2)-x i) ≤
      (if selected x n i then 0 else payL x n (i+1)) +
      (if selected x n (i+1) then 0 else payR x n i) := by
  have e : x (i+2)-x i = gap x i + gap x (i+1) := by unfold gap; ring
  rw [e]
  have hl : ¬Good (gap x i) (gap x (i+1)) := by
    intro hg
    have a : link x n i := ⟨hi,hg⟩
    exact hm.elim (fun b ↦ b a.both.1) (fun b ↦ b a.both.2)
  by_cases a : selected x n i
  · have b := hm.resolve_left (not_not.mpr a)
    rw [ite_eq_left a,ite_eq_right b,payR,ite_eq_left a,exteriorR b]
    linarith [failed (unselected hi b) (fun h ↦ hl h.symm),payL_nonneg x n (i+1)]
  have f := failed (unselected (by omega : i < n) a) hl
  by_cases b : selected x n (i+1)
  · rw [ite_eq_right a,ite_eq_left b,payL,ite_eq_left b,exteriorL a]
    linarith [payR_nonneg x n i]
  rw [ite_eq_right a,ite_eq_right b,payL,payR,ite_eq_right b,ite_eq_right a]
  rw [allowance,max_eq_right (sub_nonpos.mpr (unselected hi b).le)] at f
  unfold half
  linarith [delta_le,le_max_left ((47-gap x i-423/20)/2) 0,
    le_max_left ((47-gap x (i+1)-423/20)/2) 0]

/-- The first unselected gap is longer than 13. Hence every neighboring
pair in the suffix has sum at most 34, and is linked. -/
theorem suffix_link (h : StrictMono x) (hi : 13 < gap x i) (hj : j ≤ n)
    (ht : x j-x i ≤ 47) {k : ℕ} (hk : i < k) (hk' : k+1 < j) : link x n k := by
  refine ⟨by omega,compact_pair (gap_pos h _) (gap_pos h _) ?_⟩
  unfold gap at *
  linarith [h.monotone hk,h.monotone (show k+2 ≤ j by omega)]

theorem prefix_link (h : StrictMono x) (hj : 13 < gap x (j-1)) (hn : j ≤ n)
    (ht : x j-x i ≤ 47) {k : ℕ} (hk : i ≤ k) (hk' : k+2 < j) : link x n k := by
  refine ⟨by omega,compact_pair (gap_pos h _) (gap_pos h _) ?_⟩
  unfold gap at *
  rw [Nat.sub_add_cancel (by omega : 1 ≤ j)] at hj
  linarith [h.monotone hk,h.monotone (show k+2 ≤ j-1 by omega)]

/-- For three or more gaps, u is second, a penultimate and g last.
If a is not u, it fits in the remainder after the first two. -/
theorem inside_cost {s u a g t : ℝ} (hu : 0 < u) (hg : 0 < g) (ht : t ≤ 47)
    (hf : 47-s-u < allowance u) (hb : s+u+g ≤ t) (ha : a+g ≤ 34)
    (he : a = u ∨ s+u+a+g ≤ t) : 47-t ≤ inside g a := by
  by_cases h : u ≤ 13
  · rw [allowance,max_eq_left (sub_nonneg.mpr h)] at hf
    have hm : a ≤ 13 := by rcases he with he|he <;> linarith [delta_le]
    have hn : g ≤ 13 := by linarith [delta_le]
    rw [inside,ite_eq_left hn,ite_eq_left hm,allowance,max_eq_left (sub_nonneg.mpr hn)]
    linarith
  rw [allowance,max_eq_right (by linarith : 13-u ≤ 0)] at hf
  have h1 : g ≤ delta := by linarith
  rw [inside,ite_eq_left (show g ≤ 13 by linarith [delta_le]),
    ite_eq_left (show g ≤ delta ∧ a ≤ 34 from ⟨h1,by linarith⟩)]
  split <;> linarith [allowance_ge g]

theorem left_cost (h : StrictMono x) (hij : i+2 < j) (hj : j ≤ n)
    (ht : x j-x i ≤ 47) (hm : ¬selected x n i) :
    47-(x j-x i) ≤ payL x n (j-1) := by
  have hs := unselected (by omega : i < n) hm
  have hl := suffix_link h hs hj ht (by omega : i < j-2) (by omega)
  have hf := failed hs (show ¬Good (gap x i) (gap x (i+1)) from
    fun he ↦ hm (link.both (x := x) (n := n) (i := i) ⟨by omega,he⟩).1)
  rw [show j-1 = j-2+1 by omega,payL,ite_eq_left hl.both.2,hl.cost.2]
  apply inside_cost (gap_pos h _) (gap_pos h _) ht hf
  · unfold gap
    rw [show j-2+1+1 = j by omega]
    linarith [h.monotone (show i+2 ≤ j-2+1 by omega)]
  · unfold gap at *
    rw [show j-2+1+1 = j by omega]
    linarith [h.monotone (show i+1 ≤ j-2 by omega)]
  · by_cases e : j-2 = i+1
    · exact Or.inl (by rw [e])
    right
    unfold gap
    rw [show j-2+1+1 = j by omega]
    linarith [h.monotone (show i+2 ≤ j-2 by omega)]

theorem right_cost (h : StrictMono x) (hij : i+2 < j) (hj : j ≤ n)
    (ht : x j-x i ≤ 47) (hm : ¬selected x n (j-1)) :
    47-(x j-x i) ≤ payR x n i := by
  have hs := unselected (by omega : j-1 < n) hm
  have hl := prefix_link h hs hj ht (le_refl i) hij
  have hf := failed hs (show ¬Good (gap x (j-1)) (gap x (j-2)) from by
    intro he
    have a : link x n (j-2) := ⟨by omega,by rw [show j-2+1 = j-1 by omega]; exact he.symm⟩
    exact hm (by rw [show j-1 = j-2+1 by omega]; exact a.both.2))
  rw [payR,ite_eq_left hl.both.1,hl.cost.1]
  apply inside_cost (gap_pos h _) (gap_pos h _) ht hf
  · unfold gap
    rw [show j-2+1 = j-1 by omega,show j-1+1 = j by omega]
    linarith [h.monotone (show i+1 ≤ j-2 by omega)]
  · unfold gap at *
    rw [show j-1+1 = j by omega] at hs
    linarith [h.monotone (show i+2 ≤ j-1 by omega)]
  · by_cases e : j-2 = i+1
    · exact Or.inl (by rw [e])
    right
    unfold gap
    rw [show j-2+1 = j-1 by omega,show j-1+1 = j by omega]
    linarith [h.monotone (show i+2 ≤ j-2 by omega)]

end
end PoissonGaps
