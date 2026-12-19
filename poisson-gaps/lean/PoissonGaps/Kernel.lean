module

public import PoissonGaps.Pairs
public import PoissonGaps.Knots

@[expose] public section
open Finset MeasureTheory
namespace PoissonGaps
noncomputable section

def overlap (a b : ℝ) := max (min (a+1) (b+1) - max a b) 0

def kernel (t : ℝ) : ℝ :=
  ∑ b ∈ range 36, ∑ a ∈ range 36,
    (height a : ℝ) * height b * overlap a (24*t + b)

def cell (x : ℝ) (a : ℕ) (u : ℝ) :=
  (height a : ℝ) * box (24*x + a) (24*x + a + 1) u

def profile (x u : ℝ) := ∑ a ∈ range 36, cell x a u

theorem cell_product (x y : ℝ) (a b : ℕ) :
    (fun u ↦ cell x a u * cell y b u) =
    fun u ↦ (height a : ℝ) * height b *
      box (max (24*x + a) (24*y + b)) (min (24*x + a + 1) (24*y + b + 1)) u := by
  rw [← box_mul]
  funext u
  unfold cell
  ring

theorem cell_int (x y : ℝ) (a b : ℕ) :
    Integrable fun u ↦ cell x a u * cell y b u := by
  rw [cell_product]
  exact (box_int ..).const_mul _

theorem cell_area (x y : ℝ) (a b : ℕ) :
    (∫ u, cell x a u * cell y b u) =
      (height a : ℝ) * height b * overlap a (24*(y-x) + b) := by
  rw [cell_product, integral_const_mul, box_area, overlap]
  have e : 24*y + (b : ℝ) = 24*x + (24*(y-x) + b) := by ring
  rw [e, add_assoc (24*x) (a : ℝ) 1, add_assoc (24*x) (24*(y-x) + b) 1,
    ← add_min, ← add_max, add_sub_add_left_eq_sub]

theorem autocorrelation (x y : ℝ) :
    Integrable (fun u ↦ profile x u * profile y u) ∧
    (∫ u, profile x u * profile y u) = kernel (y-x) := by
  simp only [profile, mul_sum, sum_mul]
  have h := fun b ↦ integrable_finsetSum (range 36) fun a _ ↦ cell_int x y a b
  refine ⟨integrable_finsetSum _ fun b _ ↦ h b, ?_⟩
  rw [integral_finsetSum _ fun b _ ↦ h b]
  simp_rw [integral_finsetSum _ (fun a _ ↦ cell_int x y a _), cell_area]
  rfl

theorem kernel_even (t : ℝ) : kernel (-t) = kernel t := by
  have a := (autocorrelation t 0).2
  have b := (autocorrelation 0 t).2
  rw [zero_sub] at a
  rw [sub_zero] at b
  rw [← a, ← b]
  simp_rw [mul_comm]

theorem kernel_off {t : ℝ} (ht : 3/2 ≤ t) : kernel t = 0 := by
  apply sum_eq_zero
  intro b _
  apply sum_eq_zero
  intro a ha
  have ha' : (a : ℝ) ≤ 35 := by exact_mod_cast Nat.le_of_lt_succ (mem_range.mp ha)
  have hb : (0 : ℝ) ≤ b := by positivity
  have e : overlap a (24*t + b) = 0 := by
    apply max_eq_right
    linarith [min_le_left ((a : ℝ)+1) (24*t+b+1), le_max_right (a : ℝ) (24*t+b)]
  rw [e, mul_zero]

theorem kernel_support {t : ℝ} (ht : 3/2 ≤ |t|) : kernel t = 0 := by
  rcases le_total 0 t with h|h
  · rw [abs_of_nonneg h] at ht
    exact kernel_off ht
  · rw [abs_of_nonpos h] at ht
    rw [← kernel_even t, kernel_off ht]

/-- At offset j+s only the two diagonals indexed by j and j+1 can overlap. -/
theorem overlap_interp (a b j : ℕ) (s : ℝ) (hs : 0 ≤ s) (hs' : s ≤ 1) :
    overlap a (j+s+b) = (if a = b+j then 1-s else 0) +
      (if a = b+(j+1) then s else 0) := by
  unfold overlap
  by_cases h : a = b+j
  · have h' : a ≠ b+(j+1) := by omega
    rw [ite_eq_left h, ite_eq_right h', h]
    push_cast
    rw [min_eq_left (by linarith), max_eq_right (show (b : ℝ)+j ≤ j+s+b by linarith), max_eq_left (by linarith)]
    ring
  by_cases h' : a = b+(j+1)
  · rw [ite_eq_right h, ite_eq_left h', h']
    push_cast
    rw [min_eq_right (by linarith), max_eq_left (show (j : ℝ)+s+b ≤ b+((j : ℝ)+1) by linarith), max_eq_left (by linarith)]
    ring
  rw [ite_eq_right h, ite_eq_right h', add_zero]
  apply max_eq_right
  rcases (show a+1 ≤ b+j ∨ b+j+2 ≤ a by omega) with ha|ha
  · have v : (a : ℝ)+1 ≤ b+j := by exact_mod_cast ha
    linarith [min_le_left ((a : ℝ)+1) (j+s+b+1), le_max_right (a : ℝ) (j+s+b)]
  · have v : (b : ℝ)+j+2 ≤ a := by exact_mod_cast ha
    linarith [min_le_right ((a : ℝ)+1) (j+s+b+1), le_max_left (a : ℝ) (j+s+b)]

theorem diag_sum (j : ℕ) (hj : j ≤ 36) (v : ℝ) :
    (∑ b ∈ range 36, ∑ a ∈ range 36, (height a : ℝ) * height b *
      (if a = b+j then v else 0)) = (knot j : ℝ) * v := by
  rw [knot_calc _ hj, Int.cast_sum, sum_mul]
  refine sum_congr rfl fun b _ ↦ ?_
  simp only [mul_ite, mul_zero, sum_ite_eq', mem_range, Int.cast_mul]
  split
  · rfl
  · next h => simp [height_zero _ (le_of_not_gt h)]

theorem kernel_interp {t : ℝ} {j : ℕ} (hj : j < 36)
    (ha : (j : ℝ) ≤ 24*t) (hb : 24*t ≤ (j : ℝ)+1) :
    kernel t = (knot j : ℝ) * (1-(24*t-j)) + (knot (j+1) : ℝ) * (24*t-j) := by
  let s := 24*t-j
  have h (a b : ℕ) : overlap a (24*t+b) = (if a = b+j then 1-s else 0) +
      (if a = b+(j+1) then s else 0) := by
    rw [← overlap_interp a b j s (sub_nonneg.mpr ha) (by unfold s; linarith)]
    simp [s]
  unfold kernel
  simp_rw [h, mul_add, sum_add_distrib]
  rw [diag_sum j hj.le, diag_sum (j+1) hj]

theorem kernel_zero : kernel 0 = 573 := by
  rw [kernel_interp (j := 0) (by decide) (by norm_num) (by norm_num)]
  norm_num [show knot 0 = 573 by decide]

theorem kernel_half : kernel (1/2) = 0 := by
  rw [kernel_interp (j := 12) (by decide) (by norm_num) (by norm_num)]
  norm_num [show knot 12 = 0 by decide]

end
end PoissonGaps
