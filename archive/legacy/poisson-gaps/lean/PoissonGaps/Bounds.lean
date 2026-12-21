module

public import PoissonGaps.Kernel
public import PoissonGaps.Certificate

@[expose] public section
namespace PoissonGaps
noncomputable section

def test (G t : ℝ) : ℝ :=
  if t ≤ 47 then kernel t else if t ≤ G then t-47 else 0

def allowance (g : ℝ) := delta + max (13-g) 0 / 2

theorem allowance_ge (g : ℝ) : delta ≤ allowance g := by
  unfold allowance
  linarith [le_max_right (13-g) 0]

theorem allowance_pos (g : ℝ) : 0 < allowance g := delta_pos.trans_le (allowance_ge _)

theorem inner_segment {t : ℝ} (ha : 0 ≤ t) (hb : t ≤ 47) :
    t-47 ≤ kernel t ∧ -(423/20) ≤ kernel t := by
  rcases hb.eq_or_lt with rfl|hb
  · rw [kernel_break]
    norm_num
  let j := ⌊t⌋₊
  have hl : (j : ℝ) ≤ t := Nat.floor_le ha
  have hu : t < (j : ℝ)+1 := Nat.lt_floor_add_one _
  have hj : j < 47 := (Nat.floor_lt ha).mpr (by norm_num; exact hb)
  obtain ⟨a,b⟩ := inner_knot hj.le
  obtain ⟨c,d⟩ := inner_knot (show j+1 ≤ 47 from hj)
  push_cast at c
  rw [kernel_interp (by omega : j < 189) hl hu.le]
  have s : 0 ≤ t-j := by linarith
  have r : 0 ≤ 1-(t-j) := by linarith
  constructor
  · linarith only [mul_le_mul_of_nonneg_right a r, mul_le_mul_of_nonneg_right c s]
  · linarith only [mul_le_mul_of_nonneg_right b r, mul_le_mul_of_nonneg_right d s]

theorem outer_segment {t : ℝ} (ha : 47 ≤ t) :
    kernel t ≤ t-47 ∧ (125 ≤ t → kernel t ≤ 0) := by
  by_cases hb : 189 ≤ t
  · rw [kernel,raw_off hb,zero_div]
    constructor <;> intros <;> linarith
  let j := ⌊t⌋₊
  have hl : (j : ℝ) ≤ t := Nat.floor_le (by linarith)
  have hu : t < (j : ℝ)+1 := Nat.lt_floor_add_one _
  have hj : 47 ≤ j := Nat.le_floor (by norm_num; exact ha)
  have hj' : j < 189 := (Nat.floor_lt (by linarith : 0 ≤ t)).mpr (by norm_num; linarith)
  obtain ⟨a,b⟩ := outer_knot hj hj'.le
  obtain ⟨c,d⟩ := outer_knot (by omega : 47 ≤ j+1) hj'
  push_cast at c
  rw [kernel_interp hj' hl hu.le]
  have s : 0 ≤ t-j := by linarith
  have r : 0 ≤ 1-(t-j) := by linarith
  constructor
  · linarith only [mul_le_mul_of_nonneg_right a r, mul_le_mul_of_nonneg_right c s]
  · intro ht
    have h : 125 ≤ j := Nat.le_floor (by norm_num; exact ht)
    exact add_nonpos (mul_nonpos_of_nonpos_of_nonneg (b h) r)
      (mul_nonpos_of_nonpos_of_nonneg (d (by omega)) s)

theorem test_off {G t : ℝ} (hG : 125 ≤ G) (h : G < t) : test G t = 0 := by
  rw [test, ite_eq_right (show ¬t ≤ 47 by linarith), ite_eq_right h.not_ge]

theorem kernel_le_test {G t : ℝ} (hG : 125 ≤ G) : kernel t ≤ test G t := by
  unfold test
  split
  · exact le_rfl
  · next h =>
    obtain ⟨a,b⟩ := outer_segment (le_of_not_ge h)
    split
    · exact a
    · exact b (by linarith)

theorem test_nonneg {G t : ℝ} (ht : 47 < t) : 0 ≤ test G t := by
  rw [test, ite_eq_right ht.not_ge]
  split <;> linarith

end
end PoissonGaps
