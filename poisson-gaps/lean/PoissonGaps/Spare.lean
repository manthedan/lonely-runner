module

public import PoissonGaps.Bounds

@[expose] public section
namespace PoissonGaps
noncomputable section

/-- Affine extensions of the two pieces of the allowance and the test.
At a grid vertex on the jump we can use either extension. -/
theorem vertex {x y : ℕ} (ha : 47 ≤ x) (hb : x ≤ 125) (hc : x ≤ y) (hd : y ≤ x+47)
    {l : ℕ} (he : l ≤ y) {w : ℝ}
    (hw : (w = 1 ∧ y ≤ x+13) ∨ (w = 0 ∧ x+13 ≤ y)) :
    value x / 2 + value y ≤ delta + w * (13 + (x : ℝ) - y) / 2 +
      (if l < 125 then (1 : ℝ) else 0) * (y-47 : ℝ) := by
  apply (spare_knot ha hb hc hd).trans
  apply add_le_add
  · rcases hw with ⟨rfl,h⟩|⟨rfl,h⟩
    · have a : (y : ℝ) ≤ x+13 := by exact_mod_cast h
      rw [max_eq_left (by linarith : (0 : ℝ) ≤ 13+x-y), one_mul]
    · have a : (x : ℝ)+13 ≤ y := by exact_mod_cast h
      rw [max_eq_right (by linarith : (13 : ℝ)+x-y ≤ 0), zero_mul]
  · have a : (47 : ℝ) ≤ y := by exact_mod_cast ha.trans hc
    split_ifs <;> linarith

/- Split each unit square along the diagonal of equal fractional parts.
All three vertices then lie on one affine piece of each comparison. -/
set_option maxHeartbeats 800000 in
theorem interpolate_spare {s t : ℝ} (hs : 47 ≤ s) (hs' : s < 125)
    (ht : s ≤ t) (ht' : t ≤ s+47) :
    kernel s / 2 + kernel t ≤ allowance (t-s) + (if t < 125 then t-47 else 0) := by
  let j := ⌊s⌋₊
  let l := ⌊t⌋₊
  have js : (j : ℝ) ≤ s := Nat.floor_le (by linarith)
  have lt : (l : ℝ) ≤ t := Nat.floor_le (by linarith)
  have sj : s < (j : ℝ)+1 := Nat.lt_floor_add_one _
  have tl : t < (l : ℝ)+1 := Nat.lt_floor_add_one _
  have hj : 47 ≤ j := Nat.le_floor (by norm_num; exact hs)
  have hj' : j < 125 := (Nat.floor_lt (by linarith : 0 ≤ s)).mpr (by norm_num; exact hs')
  have hl : j ≤ l := Nat.floor_mono ht
  have hl' : l ≤ j+47 := by
    have h : (l : ℝ) < ↑(j+48 : ℕ) := by push_cast; linarith
    have : l < j+48 := by exact_mod_cast h
    omega
  let p := if l < 125 then (1 : ℝ) else 0
  have ep : (if t < 125 then t-47 else 0) = p*(t-47) := by
    have h : l < 125 ↔ t < 125 := by
      rw [show l = ⌊t⌋₊ from rfl, Nat.floor_lt (by linarith)]
      norm_num
    simp only [p,h]
    split <;> ring
  have bound (w : ℝ) (hw : w = 1 ∨ w = 0) :
      delta + w*(13+s-t)/2 ≤ allowance (t-s) := by
    unfold allowance
    rcases hw with rfl|rfl <;> linarith [le_max_left (13-(t-s)) 0, le_max_right (13-(t-s)) 0]
  rw [ep, kernel_interp (by omega : j < 189) js sj.le,
    kernel_interp (by omega : l < 189) lt tl.le]
  rcases lt_trichotomy (s-j) (t-l) with h|h|h
  · have hjl : l < j+47 := by
      by_contra! hn
      have a : (j : ℝ)+47 ≤ l := by exact_mod_cast hn
      linarith
    obtain ⟨w,hw⟩ : ∃ w : ℝ, (w = 1 ∧ l+1 ≤ j+13) ∨ (w = 0 ∧ j+13 ≤ l) := by
      by_cases h : l < j+13
      · exact ⟨1,Or.inl ⟨rfl,h⟩⟩
      · exact ⟨0,Or.inr ⟨rfl,by omega⟩⟩
    have a := vertex hj hj'.le hl hl' le_rfl (w := w) (by grind)
    have b := vertex hj hj'.le (by omega : j ≤ l+1) hjl (Nat.le_succ _) (w := w) (by grind)
    have c := vertex (by omega : 47 ≤ j+1) hj' (by omega : j+1 ≤ l+1) (by omega)
      (Nat.le_succ _) (w := w) (by grind)
    push_cast at b c
    unfold p
    linarith only [bound w (by tauto), mul_le_mul_of_nonneg_right a
      (show 0 ≤ 1-(t-l) by linarith), mul_le_mul_of_nonneg_right b (sub_nonneg.mpr h.le),
      mul_le_mul_of_nonneg_right c (sub_nonneg.mpr js)]
  · obtain ⟨w,hw⟩ : ∃ w : ℝ, (w = 1 ∧ l ≤ j+13) ∨ (w = 0 ∧ j+13 ≤ l) := by
      by_cases h : l ≤ j+13
      · exact ⟨1,Or.inl ⟨rfl,h⟩⟩
      · exact ⟨0,Or.inr ⟨rfl,by omega⟩⟩
    have a := vertex hj hj'.le hl hl' le_rfl hw
    have c := vertex (by omega : 47 ≤ j+1) hj' (by omega : j+1 ≤ l+1) (by omega)
      (Nat.le_succ _) (w := w) (by grind)
    push_cast at c
    unfold p
    rw [h]
    linarith only [congrArg (fun z ↦ w * z) h, bound w (by tauto), mul_le_mul_of_nonneg_right a
      (show 0 ≤ 1-(t-l) by linarith), mul_le_mul_of_nonneg_right c (sub_nonneg.mpr lt)]
  · have hjl : j < l := by
      by_contra! hn
      have a : (l : ℝ) ≤ j := by exact_mod_cast hn
      linarith
    obtain ⟨w,hw⟩ : ∃ w : ℝ, (w = 1 ∧ l ≤ j+13) ∨ (w = 0 ∧ j+14 ≤ l) := by
      by_cases h : l ≤ j+13
      · exact ⟨1,Or.inl ⟨rfl,h⟩⟩
      · exact ⟨0,Or.inr ⟨rfl,by omega⟩⟩
    have a := vertex hj hj'.le hl hl' le_rfl (w := w) (by grind)
    have b := vertex (by omega : 47 ≤ j+1) hj' hjl (by omega) le_rfl
      (w := w) (by grind)
    have c := vertex (by omega : 47 ≤ j+1) hj' (by omega : j+1 ≤ l+1) (by omega)
      (Nat.le_succ _) (w := w) (by grind)
    push_cast at b c
    unfold p
    linarith only [bound w (by tauto), mul_le_mul_of_nonneg_right a
      (show 0 ≤ 1-(s-j) by linarith), mul_le_mul_of_nonneg_right b (sub_nonneg.mpr h.le),
      mul_le_mul_of_nonneg_right c (sub_nonneg.mpr lt)]

theorem long_side {s g G : ℝ} (hs : 47 < s) (hg : 0 ≤ g) (hg' : g ≤ 47) (hG : 125 ≤ G) :
    kernel s / 2 ≤ allowance g + (test G (s+g) - kernel (s+g)) := by
  by_cases h : s < 125
  · have a := interpolate_spare hs.le h (by linarith : s ≤ s+g) (by linarith)
    rw [add_sub_cancel_left] at a
    rw [test,ite_eq_right (by linarith : ¬s+g ≤ 47)]
    split_ifs at * <;> linarith
  linarith [(outer_segment hs.le).2 (le_of_not_gt h), allowance_pos g,
    kernel_le_test (t := s+g) hG]

end
end PoissonGaps
