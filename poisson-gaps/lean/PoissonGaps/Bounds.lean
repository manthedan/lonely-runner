module

public import PoissonGaps.Kernel

@[expose] public section
open Finset MeasureTheory
namespace PoissonGaps
noncomputable section

def test (G t : ℝ) : ℝ :=
  if t ≤ 1/2 then kernel t else if t ≤ G then 4176*(t-1/2) else 0

/-- Half the remaining short-gap budget after the two endpoint diagonals
(573) and the possible adjacent marked pair (293). On a missing pair at
distance t ≥ 7/24 + g, the lower segment bound gives -K(t) ≤ charge g. -/
def charge (g : ℝ) := (4176*(1/2-g)-866)/2

theorem charge_nonneg {g : ℝ} (h : g ≤ 7/24) : 0 ≤ charge g := by
  unfold charge
  linarith

theorem lower_segment {t : ℝ} (ha : 7/24 ≤ t) (hb : t ≤ 1/2) :
    4176*(t-1/2) ≤ kernel t ∧ -kernel t ≤ charge (t-7/24) := by
  rcases hb.eq_or_lt with rfl|hb
  · rw [kernel_half]
    norm_num [charge]
  let j := ⌊24*t⌋₊
  have hl : (j : ℝ) ≤ 24*t := Nat.floor_le (by linarith)
  have hu : 24*t < (j : ℝ)+1 := Nat.lt_floor_add_one _
  have hj : 7 ≤ j := Nat.le_floor (by norm_num; linarith)
  have hj' : j < 12 := (Nat.floor_lt (by linarith : 0 ≤ 24*t)).mpr (by norm_num; linarith)
  obtain ⟨a,b⟩ := (knot_bounds j (by omega)).1 hj hj'.le
  obtain ⟨c,d⟩ := (knot_bounds (j+1) (by omega)).1 (by omega) hj'
  push_cast at c d
  rw [kernel_interp (by omega : j < 36) hl hu.le]
  have s : 0 ≤ 24*t-j := by linarith
  have r : 0 ≤ 1-(24*t-j) := by linarith
  constructor
  · linarith only [mul_le_mul_of_nonneg_right a r, mul_le_mul_of_nonneg_right c s]
  · unfold charge
    linarith only [mul_le_mul_of_nonneg_right b r, mul_le_mul_of_nonneg_right d s]

theorem upper_segment {t : ℝ} (ha : 1/2 ≤ t) :
    kernel t ≤ 293 ∧ kernel t ≤ 4176*(t-1/2) := by
  by_cases hb : 3/2 ≤ t
  · rw [kernel_off hb]
    constructor <;> linarith
  let j := ⌊24*t⌋₊
  have hl : (j : ℝ) ≤ 24*t := Nat.floor_le (by linarith)
  have hu : 24*t < (j : ℝ)+1 := Nat.lt_floor_add_one _
  have hj : 12 ≤ j := Nat.le_floor (by norm_num; linarith)
  have hj' : j < 36 := (Nat.floor_lt (by linarith : 0 ≤ 24*t)).mpr (by norm_num; linarith)
  obtain ⟨a,b⟩ := (knot_bounds j hj'.le).2 hj
  obtain ⟨c,d⟩ := (knot_bounds (j+1) hj').2 (by omega)
  push_cast at d
  rw [kernel_interp hj' hl hu.le]
  have s : 0 ≤ 24*t-j := by linarith
  have r : 0 ≤ 1-(24*t-j) := by linarith
  constructor
  · linarith only [mul_le_mul_of_nonneg_right a r, mul_le_mul_of_nonneg_right c s]
  · linarith only [mul_le_mul_of_nonneg_right b r, mul_le_mul_of_nonneg_right d s]

theorem test_off {G t : ℝ} (hG : 3/2 ≤ G) (h : G < t) : test G t = 0 := by
  rw [test, ite_eq_right (show ¬t ≤ 1/2 by linarith), ite_eq_right h.not_ge]

theorem kernel_le_test {G t : ℝ} (hG : 3/2 ≤ G) : kernel t ≤ test G t := by
  unfold test
  split
  · exact le_rfl
  · next h =>
    split
    · exact (upper_segment (le_of_not_ge h)).2
    · rw [kernel_off (by linarith)]

theorem missing_cost {G t g : ℝ} (hm : 7/24 + g ≤ t) (hg : 0 ≤ g)
    (ht : t ≤ 1/2) : 0 ≤ test G t + charge g := by
  rw [test, ite_eq_left ht]
  have h := (lower_segment (by linarith) ht).2
  unfold charge at *
  linarith

theorem test_nonneg {G t : ℝ} (ht : 1/2 < t) : 0 ≤ test G t := by
  rw [test, ite_eq_right ht.not_ge]
  split <;> linarith

/-- Positive semidefiniteness on an arbitrary selection of points. -/
theorem psd (x : ℕ → ℝ) (n : ℕ) (m : ℕ → Prop) [DecidablePred m] :
    0 ≤ (∑ i ∈ range n, if m i then (573 : ℝ)/2 else 0) +
      ∑ p ∈ pairs n, if m p.1 ∧ m p.2 then kernel (x p.2 - x p.1) else 0 := by
  let z (i : ℕ) := if m i then profile (x i) else (0 : ℝ → ℝ)
  have hi (i j : ℕ) : Integrable fun u ↦ z i u * z j u := by
    by_cases a : m i <;> by_cases b : m j <;>
      simp [z, a, b, (autocorrelation (x i) (x j)).1]
  have he (i j : ℕ) : (∫ u, z i u * z j u) =
      if m i ∧ m j then kernel (x j - x i) else 0 := by
    by_cases a : m i <;> by_cases b : m j <;>
      simp [z, a, b, (autocorrelation (x i) (x j)).2]
  have h : 0 ≤ ∫ u, (∑ i ∈ range n, z i u)^2 := integral_nonneg fun _ ↦ sq_nonneg _
  rw [(square_integral n z hi).2] at h
  simp only [he, and_self, sub_self, kernel_zero] at h
  have e : (∑ i ∈ range n, if m i then (573 : ℝ) / 2 else 0) =
      (∑ i ∈ range n, if m i then (573 : ℝ) else 0)/2 := by
    rw [sum_div]
    exact sum_congr rfl fun i _ ↦ by split <;> simp
  rw [e]
  linarith

end
end PoissonGaps
