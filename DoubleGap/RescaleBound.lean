import DoubleGap.RescaleTranslate

/-! A bound for a prime-power class at a radius with few holes. -/

open MeasureTheory Set
noncomputable section
namespace LonelyRunner.DoubleGap.Rescale
open _root_.LonelyRunner.DoubleGap.Dense CommonShift

variable {n d : ℝ} {p h : ℕ} {V A : Finset ℕ}

private theorem covered_iff {t : UnitAddCircle} :
    t ∈ covered A (rad n) ↔ cov n A t = 1 := by
  rw [mem_covered]
  constructor
  · rintro ⟨a,ha,h⟩
    have ha' : arc n a t = 1 := by rw [arc_apply,indicator_of_mem h]
    rw [cov_apply,min_eq_left]
    rw [X,sf_sum_apply]
    exact ha'.symm.le.trans (Finset.single_le_sum (f:=fun v => arc n v t) (fun _ _ => arc_nn _ _ t) ha)
  · intro he
    by_contra! h
    have hz : X n A t = 0 := by
      rw [X,sf_sum_apply]
      apply Finset.sum_eq_zero
      intro v hv
      rw [arc_apply, indicator_of_notMem (h v hv)]
    linarith [cov_le n A t]

private theorem intersection_sum (n : ℝ) (A W : Finset ℕ) :
    (∑ w ∈ W, volume.real (covered A (rad n) ∩ badArc w (rad n))) =
      av (cov n A * X n W) := by
  have he (t) : (cov n A * X n W) t =
      (covered A (rad n)).indicator (fun t => (hitCount W (rad n) t : ℝ)) t := by
    rw [SimpleFunc.mul_apply,X_apply]
    rcases cov_int n A t with h|h
    · rw [indicator_of_notMem (mt covered_iff.mp (by rw [h]; norm_num)),h,zero_mul]
    · rw [indicator_of_mem (covered_iff.mpr h),h,one_mul]
  change _ = ∫ t, (cov n A * X n W) t
  simp_rw [he]
  rw [integral_indicator (measurable_covered _ _),integral_hitCount_on _ _ _ (measurable_covered _ _)]

private theorem split_cost (n : ℝ) (V : Finset ℕ) (Q : ℕ) :
    (∑ w ∈ exc Q V, volume.real (covered (mult Q V) (rad n) ∩ badArc w (rad n))) ≤
      excess n V - excess n (mult Q V) := by
  rw [intersection_sum,← av_surplus n V,← av_surplus n (mult Q V),← map_sub]
  apply av_mono
  intro t
  have h₁ := split_X n Q V t
  have h₂ : cov n V t ≤ 1 := min_le_left _ _
  simp only [SimpleFunc.mul_apply,SimpleFunc.sub_apply,surplus]
  rcases cov_int n (mult Q V) t with h|h
  · rw [h,zero_mul,cov_zero h]
    linarith [cov_le n V t]
  · rw [h,one_mul]
    linarith

private theorem separated_cost (n : ℝ) (V : Finset ℕ) (Q p : ℕ) :
    volume.real (divided p (mult Q V) (rad n)) ≤
      holes n V + volume.real (divided p (mult Q V) (rad n) ∩ covered (mult Q V) (rad n)) +
        ∑ w ∈ exc Q V, volume.real (divided p (mult Q V) (rad n) ∩ badArc w (rad n)) := by
  let D := divided p (mult Q V) (rad n)
  have hsub : D ⊆ (safeCircle V (rad n) ∪ (D ∩ covered (mult Q V) (rad n))) ∪
      ⋃ w ∈ exc Q V, D ∩ badArc w (rad n) := by
    intro t ht
    by_cases hs : t ∈ safeCircle V (rad n)
    · exact Or.inl (Or.inl hs)
    obtain ⟨w,hw,h⟩ := mem_covered.mp (show t ∈ covered V (rad n) from hs)
    by_cases hq : Q ∣ w
    · exact Or.inl (Or.inr ⟨ht,mem_covered.mpr ⟨w,Finset.mem_filter.mpr ⟨hw,hq⟩,h⟩⟩)
    · exact Or.inr (mem_iUnion₂.mpr ⟨w,Finset.mem_filter.mpr ⟨hw,hq⟩,ht,h⟩)
  refine (measureReal_mono (μ:=volume) hsub (measure_ne_top _ _)).trans
    ((measureReal_union_le _ _).trans (add_le_add ?_ (measureReal_biUnion_finset_le _ _)))
  rw [holes,← vol_safe]
  exact measureReal_union_le _ _

theorem prime_power (hn : 24 ≤ n) (hv : posSpeeds V) (hp : p.Prime) (hh : 0 < h) :
    let q := fracN n (mult (p^h) V)
    q*(1-1/(p:ℝ)-q) ≤ p*excess n V + holes n V := by
  let A := mult (p^h) V
  let W := exc (p^h) V
  let q := fracN n A
  have hA : posSpeeds A := fun v ha => hv v (Finset.mem_filter.mp ha).1
  have hdiv : ∀ a ∈ A, p^h ∣ a := fun _ ha => (Finset.mem_filter.mp ha).2
  have hpd : ∀ a ∈ A, p ∣ a := fun a ha =>
    dvd_trans (dvd_pow_self p hh.ne') (hdiv a ha)
  have hvol : volume.real (divided p A (rad n)) = q - excess n A := by
    unfold q
    rw [← vol_covered_rad hn hA,← divided_preimage p A (rad n) hpd]
    unfold Measure.real
    rw [(preserving_mul hp.pos).measure_preimage (divided_meas p A (rad n)).nullMeasurableSet]
  have hw : (∑ w ∈ W, volume.real (divided p A (rad n) ∩ badArc w (rad n))) ≤
      p * (excess n V - excess n A) := by
    apply le_trans _ (mul_le_mul_of_nonneg_left (split_cost n V (p^h)) (by positivity))
    rw [Finset.mul_sum]
    exact Finset.sum_le_sum fun w hw => inter_shift hp (Finset.mem_filter.mp hw).2 hdiv
      (rad_pos hn).le
  have hsep := separated_cost n V (p^h) p
  have hb := divided_upper hn hp.pos hA hpd
  dsimp only
  unfold q W A at *
  linear_combination hw + hsep + hb - hvol

end LonelyRunner.DoubleGap.Rescale
