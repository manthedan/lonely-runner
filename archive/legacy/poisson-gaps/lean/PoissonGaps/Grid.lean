module

public import PoissonGaps.Integration

@[expose] public section
open Finset MeasureTheory
namespace PoissonGaps
noncomputable section

def grid (k : ℕ) (d : ℕ) := (d : ℝ)/k

def gridCount (k v : ℕ) := countTo (Ico 1 v) (grid k)

variable {k v : ℕ} {G u a b : ℝ}

theorem grid_filter (hk : (0 : ℝ) < k) (hv : (k : ℝ)*G < v)
    (hu : 0 ≤ u) (hu' : u ≤ G) :
    (Ico 1 v).filter (fun d ↦ grid k d ≤ u) = Ico 1 (⌊(k:ℝ)*u⌋₊+1) := by
  have h0 : 0 ≤ (k:ℝ)*u := by positivity
  have hv' : ⌊(k:ℝ)*u⌋₊ < v := (Nat.floor_lt h0).mpr
    ((mul_le_mul_of_nonneg_left hu' hk.le).trans_lt hv)
  ext d
  rw [mem_filter,mem_Ico,mem_Ico,grid,div_le_iff₀ hk,mul_comm u,← Nat.le_floor_iff h0]
  omega

theorem grid_upper (hk : (0 : ℝ) < k) (hv : (k : ℝ)*G < v) (hG : 0 ≤ G) :
    gridCount k v G ≤ k*G := by
  unfold gridCount countTo
  simp only [step,sum_boole,grid_filter hk hv hG le_rfl,Nat.card_Ico,Nat.add_sub_cancel]
  exact Nat.floor_le (by positivity)

theorem arithmetic (k m : ℕ) (u : ℝ) :
    (∑ d ∈ Ico 1 (m+1), (u-grid k d)) = m*u - m*(m+1 : ℝ)/(2*k) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_Ico_succ_top (by omega : 1 ≤ m+1),ih,grid]
    push_cast
    by_cases h : (k : ℝ) = 0
    · simp [h,add_mul]
    field_simp
    ring

/-- With r the fractional part of k*u, the integrated count differs
from k*u²/2 - u/2 by r(1-r)/(2k). -/
theorem primitive_error (hk : (100000 : ℝ) ≤ k) (hv : (k : ℝ)*G < v)
    (hu : 0 ≤ u) (hu' : u ≤ G) :
    0 ≤ (∫ t in (0 : ℝ)..u, gridCount k v t) - (k*u^2/2-u/2) ∧
    (∫ t in (0 : ℝ)..u, gridCount k v t) - (k*u^2/2-u/2) ≤ 1/800000 := by
  have hk' : (0 : ℝ) < k := by linarith
  let m := ⌊(k:ℝ)*u⌋₊
  let r := (k : ℝ)*u-m
  have hr : 0 ≤ r := sub_nonneg.mpr (Nat.floor_le (by positivity))
  have hr' : r ≤ 1 := by unfold r m; linarith [Nat.lt_floor_add_one ((k:ℝ)*u)]
  have e : (∫ t in (0 : ℝ)..u, gridCount k v t) - (k*u^2/2-u/2) = r*(1-r)/(2*k) := by
    rw [gridCount,count_integral]
    have he (d : ℕ) : (∫ t in (0 : ℝ)..u, step (grid k d) t) =
        if grid k d ≤ u then u-grid k d else 0 := by
      rw [step_area hu,ramp,max_eq_right (by unfold grid; simp; positivity : 0-grid k d ≤ 0),sub_zero]
      split
      · exact max_eq_left (by linarith)
      · exact max_eq_right (by linarith)
    simp_rw [he]
    rw [← sum_filter,grid_filter hk' hv hu hu',arithmetic]
    unfold r m
    field_simp
    ring
  rw [e]
  refine ⟨div_nonneg (mul_nonneg hr (by linarith)) (by positivity),?_⟩
  apply (div_le_iff₀ (by positivity : 0 < 2*(k : ℝ))).mpr
  linarith [sq_nonneg (r-1/2)]

theorem segment_error (hk : (100000 : ℝ) ≤ k) (hv : (k : ℝ)*G < v)
    (ha : 0 ≤ a) (hab : a ≤ b) (hb : b ≤ G) :
    |(∫ t in a..b, gridCount k v t) - k*((b^2-a^2)/2) + (b-a)/2| ≤ 1/800000 := by
  have hm : Monotone (gridCount k v) := count_mono ..
  have h : (∫ t in (0 : ℝ)..a, gridCount k v t) + (∫ t in a..b, gridCount k v t) =
      ∫ t in (0 : ℝ)..b, gridCount k v t :=
    intervalIntegral.integral_add_adjacent_intervals hm.intervalIntegrable hm.intervalIntegrable
  obtain ⟨c,d⟩ := primitive_error hk hv ha (hab.trans hb)
  obtain ⟨e,f⟩ := primitive_error hk hv (ha.trans hab) hb
  exact abs_le.mpr ⟨by linarith,by linarith⟩

theorem fall_sum : ∑ j ∈ range 47, fall j = peak := by
  unfold fall
  rw [sum_range_sub',value_zero,value_break,sub_zero]

theorem low_error {w : ℝ} (hw : 0 < w) (hG : 125*w ≤ G)
    (hk : (100000 : ℝ) ≤ k) (hv : (k : ℝ)*G < v) :
    (∑ j ∈ range 47, fall j * ∫ t in edge w j..edge w (j+1), gridCount k v t) -
      k * (∑ j ∈ range 47, fall j * ((edge w (j+1)^2 - edge w j^2)/2)) +
      peak*(w/2) ≤ 70/800000 := by
  apply le_trans _ (div_le_div_of_nonneg_right kernel_variation (by norm_num : (0:ℝ) ≤ 800000))
  rw [← fall_sum,mul_sum,← sum_sub_distrib,sum_mul,← sum_add_distrib,sum_div]
  refine sum_le_sum fun j hj ↦ ?_
  have e : (j:ℝ)+1 ≤ 47 := by exact_mod_cast mem_range.mp hj
  have he := segment_error hk hv (by unfold edge; positivity) (edge_le hw j)
    (by rw [edge_succ,edge]; linarith [mul_le_mul_of_nonneg_right e hw.le])
  rw [show edge w (j+1) - edge w j = w by rw [edge_succ]; ring] at he
  rw [mul_left_comm (k:ℝ),← mul_sub,← mul_add]
  apply le_trans (le_abs_self _)
  rw [abs_mul]
  linarith only [mul_le_mul_of_nonneg_left he (abs_nonneg (fall j))]

theorem grid_bound {w : ℝ} (hw : 0 < w) (hG : 125*w ≤ G)
    (hk : (100000 : ℝ) ≤ k) (hv : (k : ℝ)*G < v) :
    ∑ d ∈ Ico 1 v, probe w G (grid k d) ≤
      k * area w G + (G-47*w-peak*w)/2 + 71/800000 := by
  rw [test_sum _ _ hw hG (by intros; unfold grid; positivity),← transform_id]
  change transform w G (gridCount k v) ≤ _
  have a := low_error hw hG hk hv
  have b := (abs_le.mp (segment_error hk hv (by positivity : 0 ≤ 47*w)
    (by linarith : 47*w ≤ G) le_rfl)).1
  have c := mul_le_mul_of_nonneg_left (grid_upper (by linarith) hv (by linarith))
    (show 0 ≤ G-47*w by linarith)
  simp only [transform,id_eq,integral_id]
  linarith only [a,b,c]

end
end PoissonGaps
