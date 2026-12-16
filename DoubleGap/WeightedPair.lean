import DoubleGap.ArithShift

/-! A weighted upper bound for the cost of translating a pair of speeds.
It depends only on the first moments on either side of the mean. -/

noncomputable section
namespace LonelyRunner.DoubleGap.CommonShift

def low (x : ℝ) := max (1-x) 0
def high (x : ℝ) := max (x-1) 0
def weight (x : ℝ) := min 1 x
def clipped (x y : ℝ) := min 1 ((x-y)^2/(4*x*y))

theorem clipped_le (x y : ℝ) : clipped x y ≤ 1 := min_le_left _ _

private theorem low_low {x y : ℝ} (hx : 0 < x) (h : x ≤ y) :
    (x+y)*clipped x y ≤ 1.48*(y-x) := by
  have hy := hx.trans_le h
  by_cases ha : x ≤ 0.19*y
  · refine (mul_le_mul_of_nonneg_left (clipped_le x y) (by positivity : 0 ≤ x+y)).trans ?_
    linarith
  refine (mul_le_mul_of_nonneg_left (min_le_right _ _) (by positivity : 0 ≤ x+y)).trans ?_
  rw [← mul_div_assoc,div_le_iff₀ (by positivity)]
  have hh : y^2-x^2 ≤ 5.92*x*y := by
    nlinarith only [mul_le_mul_of_nonneg_right (le_of_not_ge ha) hy.le,sq_nonneg x,sq_nonneg y]
  nlinarith only [mul_le_mul_of_nonneg_left hh (sub_nonneg.mpr h)]

private theorem high_high {x y : ℝ} (hx : 1 ≤ x) (h : x ≤ y) (hy : y ≤ 2.5) :
    2*clipped x y ≤ 0.3*(y-1) := by
  have hx' : 0 < x := by linarith
  have hy' : 0 < y := by linarith
  apply (mul_le_mul_of_nonneg_left (min_le_right _ _) (by norm_num : (0:ℝ) ≤ 2)).trans
  rw [← mul_div_assoc,div_le_iff₀ (by positivity)]
  have h₁ : (x-y)^2 ≤ (y-1)^2 := by
    nlinarith only [mul_nonneg (sub_nonneg.mpr hx) (show 0 ≤ 2*y-1-x by linarith)]
  have h₂ : y-1 ≤ 0.6*(x*y) := by
    nlinarith only [hy,mul_le_mul_of_nonneg_right hx hy'.le]
  nlinarith only [h₁,mul_le_mul_of_nonneg_left h₂ (show 0 ≤ y-1 by linarith)]

private theorem mixed {x y : ℝ} (hx : 0 < x) (hx' : x ≤ 1) (hy : 1 ≤ y) (hy' : y ≤ 2.5) :
    (1+x)*clipped x y ≤ 1.48*(1-x)+0.3*(y-1)+0.21*(1-x)*(y-1) := by
  have hy0 : 0 < y := by linarith
  have hn := sub_nonneg.mpr hx'
  have ho := sub_nonneg.mpr hy
  rcases le_total x (0.172*y) with ha|ha
  · refine (mul_le_mul_of_nonneg_left (clipped_le x y) (by positivity : 0 ≤ 1+x)).trans ?_
    nlinarith only [ha,hy,hy',mul_nonneg (sub_nonneg.mpr ha) ho,
      mul_nonneg (sub_nonneg.mpr hy') ho]
  have hs : y/(4*x) - (x+2)/(4*y) + 1/2 ≤ 1.48+0.21*(y-1) := by
    have h₁ : y/(4*x) ≤ 1.454 := (div_le_iff₀ (by positivity)).mpr (by linarith)
    have h₂ : 0.043 + 0.5/y ≤ (x+2)/(4*y) := by field_simp; linarith
    have h₃ : 1.911-0.5/y ≤ 1.48+0.21*(y-1) := by
      field_simp
      nlinarith only [sq_nonneg (0.42*y-0.641)]
    linarith
  have he : (1+x)*((x-y)^2/(4*x*y)) = (y-1)^2/(2*y) +
      (1-x)*(y/(4*x) - (x+2)/(4*y) + 1/2) := by field_simp; ring
  have hb : (y-1)^2/(2*y) ≤ 0.3*(y-1) := by
    rw [div_le_iff₀ (by positivity)]
    nlinarith only [mul_nonneg ho (sub_nonneg.mpr hy')]
  refine (mul_le_mul_of_nonneg_left (min_le_right _ _) (by positivity : 0 ≤ 1+x)).trans ?_
  rw [he]
  linarith only [hb,mul_le_mul_of_nonneg_left hs hn]

def part (x y : ℝ) : ℝ :=
  1.48 * low x * weight y + 0.30 * high x + 0.21 * low x * high y

private theorem ordered_pair {x y : ℝ} (hx : 0 < x) (h : x ≤ y) (hy : y ≤ 2.5) :
    (weight x+weight y)*clipped x y ≤ part x y + part y x := by
  unfold part low high weight
  rcases le_total y 1 with hy'|hy'
  · have hx' := h.trans hy'
    rw [min_eq_right hx',min_eq_right hy',max_eq_left (sub_nonneg.mpr hx'),
      max_eq_left (sub_nonneg.mpr hy'),max_eq_right (sub_nonpos.mpr hx'),max_eq_right (sub_nonpos.mpr hy')]
    nlinarith only [low_low hx h,mul_nonneg hx.le (sub_nonneg.mpr hy')]
  · rw [min_eq_left hy',max_eq_right (sub_nonpos.mpr hy'),max_eq_left (sub_nonneg.mpr hy')]
    rcases le_total x 1 with hx'|hx'
    · rw [min_eq_right hx',max_eq_left (sub_nonneg.mpr hx'),max_eq_right (sub_nonpos.mpr hx')]
      nlinarith only [mixed hx hx' hy' hy]
    · rw [min_eq_left hx',max_eq_right (sub_nonpos.mpr hx'),max_eq_left (sub_nonneg.mpr hx')]
      linarith only [hx',high_high hx' h hy]

theorem weighted_pair {x y : ℝ} (hx : 0 < x) (hx' : x ≤ 2.5) (hy : 0 < y) (hy' : y ≤ 2.5) :
    (weight x+weight y)*clipped x y ≤ part x y + part y x := by
  rcases le_total x y with h|h
  · exact ordered_pair hx h hy'
  have hh : clipped x y = clipped y x := by
    unfold clipped
    rw [← neg_sub y x, neg_sq, mul_right_comm]
  rw [hh,add_comm (weight x),add_comm (part x y)]
  exact ordered_pair hy h hx'

end LonelyRunner.DoubleGap.CommonShift
