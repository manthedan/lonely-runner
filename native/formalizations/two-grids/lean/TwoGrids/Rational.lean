module

public import TwoGrids.Grids

/-! A finite rational search bound applies to *any* finite nonempty set of
positive speeds once existence at the closed threshold is known. -/
@[expose] public section

open Finset

namespace TwoGrids

theorem fract_formula (x : ℝ) : distToInt x = min (Int.fract x) (1 - Int.fract x) :=
  abs_sub_round_eq_min x

/-- Move a feasible time left until one of the finitely many lower bounds becomes tight. -/
theorem endpoint_time {V : Finset ℕ} {D : ℕ} (hne : V.Nonempty)
    (hp : ∀ v ∈ V, 0 < v) (hd : 0 < D)
    (h : ∃ t : ℝ, ∀ v ∈ V, 1 / (D : ℝ) ≤ distToInt (v*t)) :
    ∃ v ∈ V, ∃ k : ℕ, k < v ∧ ∀ w ∈ V,
      1 / (D : ℝ) ≤ distToInt (w * ((k * (D : ℝ) + 1) / (v * (D : ℝ)))) := by
  obtain ⟨t,ht⟩ := h
  let u := Int.fract t
  let r := 1 / (D : ℝ)
  have hr : 0 < r := by unfold r; positivity
  have hu (w : ℕ) (hw : w ∈ V) :
      r ≤ w*u - (⌊w*u⌋ : ℤ) ∧ w*u - (⌊w*u⌋ : ℤ) ≤ 1-r := by
    have e : Int.fract (w*u) = Int.fract (w*t) := by
      rw [show w*u = w*t - ((w : ℤ) * ⌊t⌋ : ℤ) by unfold u Int.fract; push_cast; ring,
        Int.fract_sub_intCast]
    have H := ht w hw
    rw [fract_formula, ← e, le_min_iff] at H
    exact ⟨H.1,by change Int.fract (w*u) ≤ 1 - 1 / (D : ℝ); linarith [H.2]⟩
  let L := fun w : ℕ => ((⌊w*u⌋ : ℤ) + r) / w
  have low (w : ℕ) (hw : w ∈ V) : L w ≤ u := by
    apply (div_le_iff₀' (by exact_mod_cast hp w hw : (0 : ℝ) < w)).mpr
    linarith [(hu w hw).1]
  obtain ⟨v,hv,top⟩ := exists_max_image V L hne
  have vp := hp v hv
  have hv' : (0 : ℝ) < v := by positivity
  have pos : 0 ≤ (v : ℝ)*u := mul_nonneg hv'.le (Int.fract_nonneg t)
  have he : (⌊v*u⌋₊ : ℝ) = (⌊v*u⌋ : ℤ) := by exact_mod_cast Int.natCast_floor_eq_floor pos
  have lt : ⌊v*u⌋₊ < v := by
    have e : (⌊v*u⌋₊ : ℝ) < v := (Nat.floor_le pos).trans_lt
      (by nlinarith [show u < 1 from Int.fract_lt_one t])
    exact_mod_cast e
  refine ⟨v,hv,_,lt,?_⟩
  have e : ((⌊v*u⌋₊ : ℝ) * D + 1) / (v * (D : ℝ)) = L v := by
    unfold L r
    rw [he]
    field_simp
  rw [e]
  intro w hw
  have wp : (0 : ℝ) < w := by exact_mod_cast hp w hw
  have hl : r ≤ w * L v - (⌊w*u⌋ : ℤ) := by
    linarith [(div_le_iff₀' wp).mp (top w hw)]
  have hh : w * L v - (⌊w*u⌋ : ℤ) ≤ 1-r := by
    linarith [(hu w hw).2, mul_le_mul_of_nonneg_left (low v hv) wp.le]
  have eq : Int.fract (w * L v) = w * L v - (⌊w*u⌋ : ℤ) := by
    apply Int.fract_eq_iff.mpr
    exact ⟨by linarith,by linarith,⌊w*u⌋,by ring⟩
  rw [fract_formula, eq, le_min_iff]
  exact ⟨hl, by change r ≤ _; linarith⟩

theorem grid_positive {g v m : ℕ} (hg : 0 < g) (hv : v ∈ grid g m) : 0 < v := by
  obtain ⟨j,hj,rfl⟩ := mem_image.mp hv
  exact Nat.mul_pos hg (mem_Icc.mp hj).1

theorem grid_rational {a b m n : ℕ} (ha : 0 < a) (hb : 0 < b) (hm : 0 < m) (hn : 0 < n) :
    let V := grid a m ∪ grid b n
    let D := V.card+1
    ∃ v ∈ V, ∃ k : ℕ, k < v ∧ ∀ w ∈ V,
      1 / (D : ℝ) ≤ distToInt (w * ((k * (D : ℝ) + 1) / (v * (D : ℝ)))) := by
  intro V D
  apply endpoint_time _ _ (Nat.succ_pos _)
  · simpa only [Nat.cast_add_one] using real_time ha hb hm hn
  · exact ⟨a*1,mem_union_left _ (mem_image.mpr ⟨1,mem_Icc.mpr ⟨le_rfl,hm⟩,rfl⟩)⟩
  · intro v hv
    exact (mem_union.mp hv).elim (grid_positive ha) (grid_positive hb)

end TwoGrids
