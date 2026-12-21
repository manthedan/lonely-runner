module

public import PoissonGaps.Pairs
public import PoissonGaps.Knots

@[expose] public section
open Finset MeasureTheory
namespace PoissonGaps
noncomputable section

def overlap (a b : ℝ) := max (min (a+1) (b+1) - max a b) 0

def raw (t : ℝ) : ℝ :=
  ∑ b ∈ range 189, ∑ a ∈ range 189,
    (height a : ℝ) * height b * overlap a (t + b)

def cell (x : ℝ) (a : ℕ) (u : ℝ) :=
  (height a : ℝ) * box (x + a) (x + a + 1) u

def profile (x u : ℝ) := ∑ a ∈ range 189, cell x a u

theorem cell_product (x y : ℝ) (a b : ℕ) :
    (fun u ↦ cell x a u * cell y b u) =
    fun u ↦ (height a : ℝ) * height b *
      box (max (x + a) (y + b)) (min (x + a + 1) (y + b + 1)) u := by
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
      (height a : ℝ) * height b * overlap a ((y-x) + b) := by
  rw [cell_product, integral_const_mul, box_area, overlap]
  have e : y + (b : ℝ) = x + ((y-x) + b) := by ring
  rw [e, add_assoc x (a : ℝ) 1, add_assoc x ((y-x) + b) 1,
    ← add_min, ← add_max, add_sub_add_left_eq_sub]

theorem autocorrelation (x y : ℝ) :
    Integrable (fun u ↦ profile x u * profile y u) ∧
    (∫ u, profile x u * profile y u) = raw (y-x) := by
  simp only [profile, mul_sum, sum_mul]
  have h := fun b ↦ integrable_finsetSum (range 189) fun a _ ↦ cell_int x y a b
  refine ⟨integrable_finsetSum _ fun b _ ↦ h b, ?_⟩
  rw [integral_finsetSum _ fun b _ ↦ h b]
  simp_rw [integral_finsetSum _ (fun a _ ↦ cell_int x y a _), cell_area]
  rfl

theorem raw_even (t : ℝ) : raw (-t) = raw t := by
  have a := (autocorrelation t 0).2
  have b := (autocorrelation 0 t).2
  rw [zero_sub] at a
  rw [sub_zero] at b
  rw [← a, ← b]
  simp_rw [mul_comm]

theorem raw_off {t : ℝ} (ht : 189 ≤ t) : raw t = 0 := by
  apply sum_eq_zero
  intro b _
  apply sum_eq_zero
  intro a ha
  have ha' : (a : ℝ) ≤ 188 := by exact_mod_cast Nat.le_of_lt_succ (mem_range.mp ha)
  have hb : (0 : ℝ) ≤ b := by positivity
  have e : overlap a (t + b) = 0 := by
    apply max_eq_right
    linarith [min_le_left ((a : ℝ)+1) (t+b+1), le_max_right (a : ℝ) (t+b)]
  rw [e, mul_zero]

theorem raw_support {t : ℝ} (ht : 189 ≤ |t|) : raw t = 0 := by
  rcases le_total 0 t with h|h
  · rw [abs_of_nonneg h] at ht
    exact raw_off ht
  · rw [abs_of_nonpos h] at ht
    rw [← raw_even t, raw_off ht]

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

theorem diag_sum (j : ℕ) (hj : j ≤ 189) (v : ℝ) :
    (∑ b ∈ range 189, ∑ a ∈ range 189, (height a : ℝ) * height b *
      (if a = b+j then v else 0)) = (knot j : ℝ) * v := by
  rw [knot_calc _ hj, Int.cast_sum, sum_mul]
  refine sum_congr rfl fun b _ ↦ ?_
  simp only [mul_ite, mul_zero, sum_ite_eq', mem_range, Int.cast_mul]
  split
  · rfl
  · next h => simp [height_zero _ (le_of_not_gt h)]

theorem raw_interp {t : ℝ} {j : ℕ} (hj : j < 189)
    (ha : (j : ℝ) ≤ t) (hb : t ≤ (j : ℝ)+1) :
    raw t = (knot j : ℝ) * (1-(t-j)) + (knot (j+1) : ℝ) * (t-j) := by
  let s := t-j
  have h (a b : ℕ) : overlap a (t+b) = (if a = b+j then 1-s else 0) +
      (if a = b+(j+1) then s else 0) := by
    rw [← overlap_interp a b j s (sub_nonneg.mpr ha) (by unfold s; linarith)]
    simp [s]
  unfold raw
  simp_rw [h, mul_add, sum_add_distrib]
  rw [diag_sum j hj.le, diag_sum (j+1) hj]

def kernel (t : ℝ) := raw t / denom

theorem kernel_interp {t : ℝ} {j : ℕ} (hj : j < 189)
    (ha : (j : ℝ) ≤ t) (hb : t ≤ (j : ℝ)+1) :
    kernel t = value j * (1-(t-j)) + value (j+1) * (t-j) := by
  rw [kernel, raw_interp hj ha hb, add_div, value, value, div_mul_eq_mul_div,
    div_mul_eq_mul_div]

theorem kernel_zero : kernel 0 = peak := by
  rw [kernel_interp (j := 0) (by decide) (by norm_num) (by norm_num), value_zero]
  norm_num

theorem kernel_break : kernel 47 = 0 := by
  rw [kernel_interp (j := 47) (by decide) (by norm_num) (by norm_num), value_break]
  norm_num

/-- Positive semidefiniteness on an arbitrary selection of points. -/
theorem psd (x : ℕ → ℝ) (n : ℕ) (m : ℕ → Prop) [DecidablePred m] :
    0 ≤ (∑ i ∈ range n, if m i then peak/2 else 0) +
      ∑ p ∈ pairs n, if m p.1 ∧ m p.2 then kernel (x p.2 - x p.1) else 0 := by
  have h0 : raw 0 / (denom : ℝ) = peak := kernel_zero
  rw [← h0]
  have iteDiv (p : Prop) [Decidable p] (v : ℝ) : (if p then v / denom else 0) = (if p then v else 0) / denom := by split <;> simp
  simp only [kernel, div_right_comm _ (denom : ℝ) 2, iteDiv, ← sum_div, ← add_div]
  apply div_nonneg _ denom_pos.le
  let z (i : ℕ) := if m i then profile (x i) else (0 : ℝ → ℝ)
  have hi (i j : ℕ) : Integrable fun u ↦ z i u * z j u := by
    by_cases a : m i <;> by_cases b : m j <;>
      simp [z, a, b, (autocorrelation (x i) (x j)).1]
  have he (i j : ℕ) : (∫ u, z i u * z j u) =
      if m i ∧ m j then raw (x j - x i) else 0 := by
    by_cases a : m i <;> by_cases b : m j <;>
      simp [z, a, b, (autocorrelation (x i) (x j)).2]
  have h : 0 ≤ ∫ u, (∑ i ∈ range n, z i u)^2 := integral_nonneg fun _ ↦ sq_nonneg _
  rw [(square_integral n z hi).2] at h
  simp only [he, and_self, sub_self] at h
  have e : (∑ i ∈ range n, if m i then raw 0 / 2 else 0) =
      (∑ i ∈ range n, if m i then raw 0 else 0)/2 := by
    rw [sum_div]
    exact sum_congr rfl fun i _ ↦ by split <;> simp
  rw [e]
  linarith

end
end PoissonGaps
