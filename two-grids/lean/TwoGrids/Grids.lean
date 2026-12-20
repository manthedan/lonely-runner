module

public import TwoGrids.Ordered

/-! Count overlaps, rescale the steps, and return to a circle of period one. -/
@[expose] public section

open Finset

namespace TwoGrids

variable {a b m n D g : ℕ}

theorem grid_card (ha : 0 < a) (m : ℕ) : (grid a m).card = m := by
  unfold grid
  rw [card_image_of_injective _ (fun _ _ e => Nat.eq_of_mul_eq_mul_left ha e), Nat.card_Icc]
  omega

theorem common_grid (ha : 0 < a) (hb : 0 < b) (hc : a.Coprime b) (m n : ℕ) :
    grid a m ∩ grid b n = grid (a*b) (min (m/b) (n/a)) := by
  ext x
  simp only [grid, mem_inter, mem_image, mem_Icc, le_min_iff, Nat.le_div_iff_mul_le ha,
    Nat.le_div_iff_mul_le hb]
  constructor
  · rintro ⟨⟨i,⟨hi,im⟩,rfl⟩,j,⟨_,jn⟩,e⟩
    have dv : b ∣ i := hc.symm.dvd_of_dvd_mul_left ⟨j,e.symm⟩
    obtain ⟨k,rfl⟩ := dv
    have ej : j = a*k := Nat.eq_of_mul_eq_mul_left hb (e.trans (by ring))
    subst j
    refine ⟨k,⟨?_,by rw [mul_comm]; exact im,by rw [mul_comm]; exact jn⟩,by ring⟩
    by_contra! h
    simp [show k = 0 by omega] at hi
  · rintro ⟨k,⟨hk,km,kn⟩,rfl⟩
    exact ⟨⟨k*b,⟨Nat.mul_pos hk hb,km⟩,by ring⟩,⟨k*a,⟨Nat.mul_pos hk ha,kn⟩,by ring⟩⟩

theorem count_union (ha : 0 < a) (hb : 0 < b) (hc : a.Coprime b) (m n : ℕ) :
    (grid a m ∪ grid b n).card + min (m/b) (n/a) = m+n := by
  have h := card_union_add_card_inter (grid a m) (grid b n)
  rwa [common_grid ha hb hc, grid_card (Nat.mul_pos ha hb), grid_card ha, grid_card hb] at h

theorem coprime_win (ha : 0 < a) (hb : 0 < b) (hc : a.Coprime b) (hm : 0 < m) (hn : 0 < n) :
    Win a b m n ((grid a m ∪ grid b n).card+1) := by
  let s := min (m/b) (n/a)
  have hs : a*s ≤ n := by rw [mul_comm]; exact (Nat.le_div_iff_mul_le ha).mp (min_le_right ..)
  have ht : b*s ≤ m := by rw [mul_comm]; exact (Nat.le_div_iff_mul_le hb).mp (min_le_left ..)
  have e : (grid a m ∪ grid b n).card + s = m+n := count_union ha hb hc m n
  rcases le_total n m with h | h
  · exact ordered ha hb hc hn h hs ht (by omega)
  · exact (ordered hb ha hc.symm hm h ht hs (by omega)).swap

theorem scale_card (hg : 0 < g) (a b m n : ℕ) :
    (grid (g*a) m ∪ grid (g*b) n).card = (grid a m ∪ grid b n).card := by
  have e : (grid a m ∪ grid b n).image (g * ·) = grid (g*a) m ∪ grid (g*b) n := by
    simp [grid, image_union, image_image, Function.comp_def, mul_assoc]
  rw [← e, card_image_of_injective _ (fun _ _ eq => Nat.eq_of_mul_eq_mul_left hg eq)]

theorem scale_win (hg : 0 < g) (h : Win a b m n D) : Win (g*a) (g*b) m n D := by
  obtain ⟨x,h₁,h₂⟩ := h
  refine ⟨x/g, ?_, ?_⟩
  · rwa [Nat.cast_mul, mul_comm (g : ℝ), mul_assoc, mul_div_cancel₀ _ (by positivity : (g : ℝ) ≠ 0)]
  · rwa [Nat.cast_mul, mul_comm (g : ℝ), mul_assoc, mul_div_cancel₀ _ (by positivity : (g : ℝ) ≠ 0)]

theorem all_win (ha : 0 < a) (hb : 0 < b) (hm : 0 < m) (hn : 0 < n) :
    Win a b m n ((grid a m ∪ grid b n).card+1) := by
  have hg := Nat.gcd_pos_of_pos_left b ha
  have da := Nat.gcd_dvd_left a b
  have db := Nat.gcd_dvd_right a b
  have ha' : 0 < a/a.gcd b := Nat.div_pos (Nat.le_of_dvd ha da) hg
  have hb' : 0 < b/a.gcd b := Nat.div_pos (Nat.le_of_dvd hb db) hg
  have e := scale_card hg (a/a.gcd b) (b/a.gcd b) m n
  have h := scale_win hg (coprime_win ha' hb' (Nat.coprime_div_gcd_div_gcd hg) hm hn)
  rwa [← e, Nat.mul_div_cancel' da, Nat.mul_div_cancel' db] at h

theorem safe_grid (hd : 0 < D) {x : ℝ} (h : Safe m D (a*x)) :
    ∀ v ∈ grid a m, 1 / (D : ℝ) ≤ distToInt ((v : ℝ) * (x / D)) := by
  intro v hv
  obtain ⟨j,hj,rfl⟩ := mem_image.mp hv
  obtain ⟨hl,hu⟩ := mem_Icc.mp hj
  unfold distToInt
  generalize round (((a*j : ℕ) : ℝ) * (x / D)) = k
  have hp : (0 : ℝ) < D := by positivity
  rw [Nat.cast_mul, ← mul_div_assoc, div_sub' hp.ne', abs_div, abs_of_pos hp,
    div_le_div_iff_of_pos_right hp]
  convert h j hl hu k using 2
  ring

theorem real_time (ha : 0 < a) (hb : 0 < b) (hm : 0 < m) (hn : 0 < n) :
    let V := grid a m ∪ grid b n
    ∃ t : ℝ, ∀ v ∈ V, 1 / (V.card + 1 : ℝ) ≤ distToInt ((v : ℝ)*t) := by
  intro V
  obtain ⟨x,h₁,h₂⟩ := all_win ha hb hm hn
  have hd : 0 < V.card+1 := Nat.succ_pos _
  refine ⟨x/((V.card+1 : ℕ) : ℝ), fun v hv => ?_⟩
  rw [← Nat.cast_add_one]
  rcases mem_union.mp hv with h | h
  · exact safe_grid hd h₁ v h
  · exact safe_grid hd h₂ v h

end TwoGrids
