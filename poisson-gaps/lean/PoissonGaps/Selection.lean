module

public import PoissonGaps.Bounds

@[expose] public section
open Finset
namespace PoissonGaps
noncomputable section
open scoped Classical

/-- Both orientations use the same rule. -/
def Good (a b : ℝ) : Prop :=
  a+b ≤ 47-allowance a ∧ a+b ≤ 47-allowance b

theorem Good.symm {a b : ℝ} (h : Good a b) : Good b a := by
  unfold Good at *
  rw [add_comm]
  exact h.symm

def link (x : ℕ → ℝ) (n i : ℕ) :=
  i+1 < n ∧ Good (gap x i) (gap x (i+1))

def selected (x : ℕ → ℝ) (n i : ℕ) :=
  i < n ∧ (gap x i ≤ 13 ∨ link x n i ∨ (0 < i ∧ link x n (i-1)))

def marked (x : ℕ → ℝ) (n i : ℕ) :=
  selected x n i ∨ (0 < i ∧ selected x n (i-1))

variable {x : ℕ → ℝ} {n i : ℕ}

theorem gap_pos (h : StrictMono x) (i : ℕ) : 0 < gap x i :=
  sub_pos.mpr (h (Nat.lt_succ_self _))

theorem link.both (h : link x n i) : selected x n i ∧ selected x n (i+1) :=
  ⟨⟨Nat.lt_of_succ_lt h.1,Or.inr (Or.inl h)⟩,
    ⟨h.1,Or.inr (Or.inr ⟨Nat.succ_pos _,by simpa using h⟩)⟩⟩

theorem selected.ends (h : selected x n i) : marked x n i ∧ marked x n (i+1) :=
  ⟨Or.inl h,Or.inr ⟨Nat.succ_pos _,by simpa using h⟩⟩

theorem selected.small (hs : selected x n i) (h : StrictMono x) : gap x i ≤ 47 := by
  rcases hs.2 with a|a|⟨b,a⟩
  · linarith
  · linarith [a.2.1, allowance_pos (gap x i), gap_pos h (i+1)]
  · have c := a.2.2
    rw [Nat.sub_add_cancel b] at c
    linarith [allowance_pos (gap x i), gap_pos h (i-1)]

/-- Interior charges are possible only on a short gap. When the
neighbor is long, the preceding two gaps leave at most delta. -/
def inside (g a : ℝ) :=
  if g ≤ 13 then
    if a ≤ 13 then allowance g else if g ≤ delta ∧ a ≤ 34 then delta else 0
  else 0

theorem inside_bounds (g a : ℝ) : 0 ≤ inside g a ∧ inside g a ≤ allowance g := by
  unfold inside
  split_ifs <;> constructor <;> linarith [allowance_ge g,delta_pos]

def left (x : ℕ → ℝ) (n i : ℕ) :=
  if 0 < i ∧ link x n (i-1) then inside (gap x i) (gap x (i-1)) else allowance (gap x i)

def right (x : ℕ → ℝ) (n i : ℕ) :=
  if link x n i then inside (gap x i) (gap x (i+1)) else allowance (gap x i)

theorem left_bounds (x : ℕ → ℝ) (n i : ℕ) :
    0 ≤ left x n i ∧ left x n i ≤ allowance (gap x i) := by
  unfold left
  split
  · exact inside_bounds ..
  · exact ⟨(allowance_pos _).le,le_rfl⟩

theorem right_bounds (x : ℕ → ℝ) (n i : ℕ) :
    0 ≤ right x n i ∧ right x n i ≤ allowance (gap x i) := by
  unfold right
  split
  · exact inside_bounds ..
  · exact ⟨(allowance_pos _).le,le_rfl⟩

theorem link.cost (h : link x n i) :
    right x n i = inside (gap x i) (gap x (i+1)) ∧
    left x n (i+1) = inside (gap x (i+1)) (gap x i) := by
  simp [left,right,h]

/-- Each unselected gap contributes half this residual budget to each side. -/
def half (g : ℝ) := max ((47-g-423/20)/2) 0

def payL (x : ℕ → ℝ) (n i : ℕ) :=
  if selected x n i then left x n i else half (gap x i)

def payR (x : ℕ → ℝ) (n i : ℕ) :=
  if selected x n i then right x n i else half (gap x i)

theorem payL_nonneg (x : ℕ → ℝ) (n i : ℕ) : 0 ≤ payL x n i := by
  unfold payL
  split
  · exact (left_bounds ..).1
  · exact le_max_right ..

theorem payR_nonneg (x : ℕ → ℝ) (n i : ℕ) : 0 ≤ payR x n i := by
  unfold payR
  split
  · exact (right_bounds ..).1
  · exact le_max_right ..

def fund (x : ℕ → ℝ) (n i : ℕ) :=
  if selected x n i then 47-gap x i else 2*half (gap x i)

def net (x : ℕ → ℝ) (n i : ℕ) := fund x n i - payL x n i - payR x n i

theorem selected.net_eq (h : selected x n i) :
    net x n i = 47-gap x i - left x n i - right x n i := by
  simp only [net,fund,payL,payR,h,↓reduceIte]

end
end PoissonGaps
