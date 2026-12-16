import DoubleGap.WeightedPair

/-! A shifted product estimate for a subset of the retained speeds. -/

open MeasureTheory
noncomputable section
namespace LonelyRunner.DoubleGap.CommonShift

variable {n m : ℝ} {U W S V : Finset ℕ} {p h : ℕ}

def loSum (n m : ℝ) (U : Finset ℕ) := (∑ v ∈ U, low ((v:ℝ)/m))/n
def hiSum (n m : ℝ) (U : Finset ℕ) := (∑ v ∈ U, high ((v:ℝ)/m))/n

theorem mass_lo (n m : ℝ) (U : Finset ℕ) :
    mass n U (wt m) = fracN n U - loSum n m U := by
  have he (x : ℕ) : wt m x = 1-low ((x:ℝ)/m) := by
    unfold wt low
    rcases le_total ((x:ℝ)/m) 1 with h|h
    · rw [min_eq_right h,max_eq_left (sub_nonneg.mpr h)]
      ring
    · rw [min_eq_left h,max_eq_right (sub_nonpos.mpr h),sub_zero]
  unfold mass fracN loSum
  simp_rw [he]
  rw [Finset.sum_sub_distrib,Finset.sum_const,nsmul_eq_mul]
  ring

theorem high_eq (hn : 0 < n) (hm : 0 < m) (hs : S.Nonempty) (he : m = avgSp S) :
    hiSum n m S = negJ n S m := by
  have hc : (0:ℝ) < S.card := by exact_mod_cast Finset.card_pos.mpr hs
  have hh (v : ℕ) : high ((v:ℝ)/m) = max (1-v/m) 0 + ((v:ℝ)/m - 1) := by
    unfold high
    rcases le_total ((v:ℝ)/m) 1 with h|h
    · rw [max_eq_right (sub_nonpos.mpr h), max_eq_left (sub_nonneg.mpr h)]
      ring
    · rw [max_eq_left (sub_nonneg.mpr h), max_eq_right (sub_nonpos.mpr h)]
      ring
  rw [avgSp,eq_div_iff hc.ne'] at he
  unfold hiSum negJ
  simp_rw [hh]
  rw [Finset.sum_add_distrib, Finset.sum_sub_distrib,← Finset.sum_div,← he,
    Finset.sum_const,nsmul_eq_mul]
  field_simp
  ring

private theorem pair_clip {x y : ℕ} (hm : 0 < m) :
    min 1 (err x y) = clipped ((x:ℝ)/m) ((y:ℝ)/m) := by
  unfold clipped err
  congr 1
  by_cases hx : x = 0
  · simp [hx]
  by_cases hy : y = 0
  · simp [hy]
  field_simp

private theorem symmetric_cost (hn : 0 < n) (hm : 0 < m) (hp : posSpeeds U)
    (hc : ∀ x ∈ U, (x:ℝ) ≤ 5*m/2) :
    (∑ x ∈ U, ∑ y ∈ U, wt m x * (1 + min 1 (err x y))) / n^2 ≤
      mass n U (wt m) * fracN n U + 1.48 * loSum n m U * mass n U (wt m) +
      0.30 * hiSum n m U * fracN n U + 0.21 * loSum n m U * hiSum n m U := by
  let f := fun x y : ℕ => wt m x * min 1 (err x y)
  let g := fun x y : ℕ => part ((x:ℝ)/m) (y/m)
  have hv (x : ℕ) (hx : x ∈ U) : (0:ℝ) < x/m ∧ (x:ℝ)/m ≤ 2.5 := by
    have hp' := hp x hx
    exact ⟨by positivity,(div_le_iff₀ hm).mpr (by linarith [hc x hx])⟩
  have hs (x) (hx : x ∈ U) (y) (hy : y ∈ U) :
      f x y + f y x ≤ g x y + g y x := by
    have hr : err y x = err x y := by unfold err; rw [← neg_sub (x:ℝ) y,neg_sq,mul_right_comm]
    dsimp only [f,g]
    rw [hr, ← add_mul, pair_clip hm]
    exact weighted_pair (hv x hx).1 (hv x hx).2 (hv y hy).1 (hv y hy).2
  have hb := Finset.sum_le_sum (s:=U) (fun x hx => Finset.sum_le_sum (s:=U) (hs x hx))
  simp_rw [Finset.sum_add_distrib] at hb
  rw [Finset.sum_comm (f:=fun x y => f y x),Finset.sum_comm (f:=fun x y => g y x)] at hb
  have hcost : (∑ x ∈ U, ∑ y ∈ U, f x y) ≤ ∑ x ∈ U, ∑ y ∈ U, g x y := by linarith only [hb]
  have h : (∑ x ∈ U, ∑ y ∈ U, wt m x * (1 + min 1 (err x y))) =
      (∑ x ∈ U, wt m x) * U.card + ∑ x ∈ U, ∑ y ∈ U, f x y := by
    simp only [f,mul_add,mul_one,Finset.sum_add_distrib,Finset.sum_const,nsmul_eq_mul,
      ← Finset.mul_sum,mul_comm (U.card:ℝ)]
    rw [Finset.sum_mul]
  rw [h]
  have h' := add_le_add_right hcost ((∑ x ∈ U, wt m x)*U.card)
  refine (div_le_div_of_nonneg_right h' (sq_nonneg n)).trans_eq ?_
  unfold g part
  simp only [Finset.sum_add_distrib,Finset.sum_const,nsmul_eq_mul, ← Finset.mul_sum,
    ← Finset.sum_mul]
  unfold mass fracN loSum hiSum wt weight
  field_simp
  ring

private theorem coarse_remainder (hn : 0 < n) (hm : 0 < m) (hs : U ⊆ W)
    (hmain : (∑ x ∈ U, ∑ y ∈ U, wt m x*(1+min 1 (err x y)))/n^2 ≤
      mass n U (wt m)*fracN n U + 1.48*loSum n m U*mass n U (wt m) +
        0.30*hiSum n m U*fracN n U + 0.21*loSum n m U*hiSum n m U) :
    (∑ x ∈ U, ∑ y ∈ W, wt m x*1*(1+min 1 (err x y)))/n^2 ≤
      mass n U (wt m)*(2*fracN n W-fracN n U+1.48*loSum n m U) +
        0.30*hiSum n m U*fracN n U + 0.21*loSum n m U*hiSum n m U := by
  have he (x : ℕ) : (∑ y ∈ W, wt m x*1*(1+min 1 (err x y))) ≤
      (∑ y ∈ U, wt m x*(1+min 1 (err x y))) + ∑ _y ∈ W \ U, 2*wt m x := by
    simp only [mul_one]
    rw [← Finset.sum_sdiff hs,add_comm]
    apply add_le_add le_rfl
    apply Finset.sum_le_sum
    intro y _
    have hw : 0 ≤ wt m x := le_min zero_le_one (by positivity)
    linarith only [mul_le_mul_of_nonneg_left (min_le_left (1:ℝ) (err x y)) hw]
  have hr := div_le_div_of_nonneg_right (Finset.sum_le_sum (s:=U) (fun x _ => he x)) (sq_nonneg n)
  rw [Finset.sum_add_distrib, add_div] at hr
  refine hr.trans ((add_le_add hmain le_rfl).trans_eq ?_)
  simp only [Finset.sum_const,nsmul_eq_mul,Finset.card_sdiff_of_subset hs,
    Nat.cast_sub (Finset.card_le_card hs),← Finset.mul_sum]
  unfold mass fracN
  field_simp
  ring

theorem upper_cost (hn : 0 < n) (hm : 0 < m) (hs : U ⊆ W) (hp : posSpeeds U)
    (hc : ∀ x ∈ U, (x:ℝ) ≤ 5*m/2) :
    (∑ x ∈ U, ∑ y ∈ W, wt m x*1*(1+min 1 (err x y)))/n^2 ≤
      mass n U (wt m)*(2*fracN n W-fracN n U+1.48*loSum n m U) +
        0.30*hiSum n m U*fracN n U + 0.21*loSum n m U*hiSum n m U :=
  coarse_remainder hn hm hs (symmetric_cost hn hm hp hc)

end LonelyRunner.DoubleGap.CommonShift
