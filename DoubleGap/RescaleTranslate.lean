import DoubleGap.RescaleUpper
import DoubleGap.ArithDivisor

/-! Pulling an intersection back through multiplication by a prime. -/

open MeasureTheory Set
noncomputable section
namespace LonelyRunner.DoubleGap.Rescale
open _root_.LonelyRunner.DoubleGap.Dense CommonShift

variable {d : ℝ} {w p h : ℕ} {A : Finset ℕ}

theorem divided_preimage (p : ℕ) (A : Finset ℕ) (d : ℝ) (ha : ∀ a ∈ A, p ∣ a) :
    (fun t : UnitAddCircle => p • t) ⁻¹' divided p A d = covered A d := by
  ext t
  rw [mem_preimage,mem_covered, divided,mem_iUnion₂]
  refine exists_congr fun v => ?_
  simp only [exists_prop]
  refine and_congr_right fun hv => ?_
  simp only [badArc,mem_ofPred_eq,← mul_smul,Nat.div_mul_cancel (ha _ hv)]

private theorem extract_power (hw : ¬ p^h ∣ w) :
    ∃ e b : ℕ, e+1 ≤ h ∧ w = p^e*b ∧ ¬p ∣ b := by
  let e := Nat.findGreatest (fun i => p^i ∣ w) h
  have he : p^e ∣ w := Nat.findGreatest_spec (P:=fun i => p^i ∣ w) (Nat.zero_le h) (by simp)
  have hh : e+1 ≤ h := by
    have hm : e ≤ h := Nat.findGreatest_le _
    by_contra! hl
    exact hw ((show e = h by omega) ▸ he)
  obtain ⟨b,hb⟩ := he
  refine ⟨e,b,hh,hb,fun hbp => ?_⟩
  apply Nat.findGreatest_is_greatest (P:=fun i => p^i ∣ w) (Nat.lt_succ_self e) hh
  rw [hb,pow_succ]
  exact Nat.mul_dvd_mul_left _ hbp

private theorem small_move (hp : p.Prime) {b e : ℕ} (hb : ¬p ∣ b)
    (hw : w = p^e*b) (hd : 0 ≤ d) {t : UnitAddCircle}
    (ht : p • t ∈ badArc w d) :
    ∃ j ∈ Finset.range p, t + offset p (e+1) j ∈ badArc w d := by
  have : NeZero p := ⟨hp.ne_zero⟩
  have hp' : (0:ℝ) < p := by exact_mod_cast hp.pos
  have h1 : (1:ℝ) ≤ p := by exact_mod_cast hp.pos
  obtain ⟨x,hx⟩ : ∃ x : ℝ, (x : UnitAddCircle) = w • t :=
    QuotientAddGroup.mk_surjective _
  let k := -round ((p:ℝ)*x)
  have hk : |(k:ℝ)+p*x| ≤ d := by
    change ‖w • (p • t)‖ ≤ d at ht
    rw [smul_comm,← hx,← AddCircle.coe_nsmul,nsmul_eq_mul,← distZ_eq_norm] at ht
    unfold k
    rw [Int.cast_neg,neg_add_eq_sub]
    exact ht
  obtain ⟨u,hu⟩ := (ZMod.isUnit_iff_coprime b p).mpr (hp.coprime_iff_not_dvd.mpr hb).symm
  let j := ((↑u⁻¹ : ZMod p) * k).val
  have hj : (b:ZMod p)*j = k := by
    unfold j
    rw [← hu,ZMod.natCast_zmod_val,← mul_assoc,Units.mul_inv,one_mul]
  have hc : (k:ZMod p) = (((b:ℤ)*j:ℤ):ZMod p) := by simpa using hj.symm
  obtain ⟨m,hm⟩ := (ZMod.intCast_eq_intCast_iff_dvd_sub _ _ p).mp hc
  have he : (b:ℝ)*j-k=p*m := by exact_mod_cast hm
  refine ⟨j,Finset.mem_range.mpr (ZMod.val_lt _),?_⟩
  change ‖w • (t + offset p (e+1) j)‖ ≤ d
  rw [smul_add,← hx,offset,← AddCircle.coe_nsmul,nsmul_eq_mul,← AddCircle.coe_add,← distZ_eq_norm]
  apply le_trans (round_le _ m)
  have hmul : (p:ℝ) * (x+w*(j/(p:ℝ)^(e+1))-m) = k+p*x := by
    rw [hw,Nat.cast_mul,Nat.cast_pow,pow_succ]
    field_simp
    linarith
  apply (mul_le_mul_iff_right₀ hp').mp
  rw [← abs_of_pos hp', ← abs_mul,abs_of_pos hp',hmul]
  exact hk.trans (le_mul_of_one_le_left hd h1)

theorem inter_shift (hp : p.Prime) (hw : ¬ p^h ∣ w) (ha : ∀ a ∈ A, p^h ∣ a)
    (hd : 0 ≤ d) :
    volume.real (divided p A d ∩ badArc w d) ≤ p * volume.real (covered A d ∩ badArc w d) := by
  obtain ⟨e,b,hh,he,hb⟩ := extract_power hw
  let z := offset p (e+1)
  let U := divided p A d ∩ badArc w d
  let C := covered A d ∩ badArc w d
  have hdv : ∀ a ∈ A, p ∣ a := fun a ha' =>
    dvd_trans (dvd_pow_self p (by omega : h ≠ 0)) (ha a ha')
  have hpre : (fun t : UnitAddCircle => p • t) ⁻¹' U ⊆
      ⋃ j ∈ Finset.range p, (fun t : UnitAddCircle => t + z j) ⁻¹' C := by
    intro t ht
    obtain ⟨j,hj,hj'⟩ := small_move hp hb he hd ht.2
    have h₁ : t ∈ covered A d := by
      rw [← divided_preimage p A d hdv]
      exact ht.1
    obtain ⟨v,hv,hvt⟩ := mem_covered.mp h₁
    refine mem_iUnion₂.mpr ⟨j,hj,?_,hj'⟩
    change t + z j ∈ covered A d
    refine mem_covered.mpr ⟨v,hv,?_⟩
    have hz : v • z j = 0 := offset_period hp (dvd_trans (pow_dvd_pow p hh) (ha v hv))
    simpa only [badArc,mem_ofPred_eq,smul_add,hz,add_zero] using hvt
  have hm : MeasurableSet U := (divided_meas _ _ _).inter (measurableSet_badArc _ _)
  have hm' : MeasurableSet C := (measurable_covered _ _).inter (measurableSet_badArc _ _)
  have hvol := (measureReal_mono (μ:=volume) hpre (measure_ne_top _ _)).trans (measureReal_biUnion_finset_le _ _)
  have heq (j : ℕ) : volume.real ((fun t : UnitAddCircle => t + z j) ⁻¹' C) =
      volume.real C := by
    rw [Measure.real, (measurePreserving_add_right volume (z j)).measure_preimage hm'.nullMeasurableSet]
    rfl
  simp_rw [heq] at hvol
  rw [Measure.real,(preserving_mul hp.pos).measure_preimage hm.nullMeasurableSet,
    Finset.sum_const,Finset.card_range,nsmul_eq_mul] at hvol
  exact hvol

end LonelyRunner.DoubleGap.Rescale
