import DoubleGap.RescaleGrid

/-! An upper estimate for the overlap of a union with its rescaling. -/

open MeasureTheory Set
noncomputable section
namespace LonelyRunner.DoubleGap.Rescale
open _root_.LonelyRunner.DoubleGap.Dense

variable {n d : ℝ} {u v b g p : ℕ} {V E : Finset ℕ}

def divided (p : ℕ) (V : Finset ℕ) (d : ℝ) : Set UnitAddCircle :=
  ⋃ v ∈ V, badArc (v/p) d

theorem divided_meas (p : ℕ) (V : Finset ℕ) (d : ℝ) :
    MeasurableSet (divided p V d) :=
  MeasurableSet.biUnion (Finset.countable_toSet V) (fun _ _ => measurableSet_badArc _ _)

private theorem slice_fraction (hg : 0 < g) (_hb : 0 < b) (_hp : 0 < p) (hgb : g ∣ b) :
    slice g b (d/p) = slice g (b*p) d := by
  unfold slice
  rw [show b*p/g = b/g*p by
    obtain ⟨k,rfl⟩ := hgb
    rw [mul_assoc,Nat.mul_div_cancel_left _ hg,Nat.mul_div_cancel_left _ hg], Nat.cast_mul]
  congr 1
  ring

theorem mask_earlier (hd : 0 ≤ d) (hp : 0 < p) (hb : 0 < b)
    (hE : ∀ v ∈ E, v < b*p) :
    mask b E (d/p) ⊆ badArc (b*p) d ∩ covered E d := by
  apply iUnion₂_subset
  intro v hv
  have hg := Nat.gcd_pos_of_pos_left v hb
  have hg' := Nat.gcd_dvd_left b v
  have hgb := dvd_mul_of_dvd_left hg' p
  rw [slice_fraction hg hb hp hg']
  refine subset_inter (slice_sub hg (Nat.mul_pos hb hp) hd hgb) ?_
  exact fun _ h => mem_covered.mpr ⟨v,hv,
    slice_inc hg (Nat.mul_pos hb hp) hgb (Nat.gcd_dvd_right _ _) (hE v hv).le hd h⟩

private theorem joint_small (hd : 0 ≤ d) (hp : 0 < p) (hb : 0 < b)
    (h : b*p ≤ v) : joint b v d ⊆ badArc b (d/p) := by
  have hbb := Nat.le_mul_of_pos_right b hp
  have hb' := hbb.trans h
  have hg := Nat.gcd_pos_of_pos_left v hb
  have hg' := Nat.gcd_dvd_left b v
  have hgb := dvd_mul_of_dvd_left hg' p
  rw [joint, max_eq_right hb']
  apply subset_trans _ (slice_sub hg hb (by positivity) hg')
  rw [slice_fraction hg hb hp hg']
  intro t ht
  have hz := Nat.div_pos (Nat.le_of_dvd (Nat.mul_pos hb hp) hgb) hg
  have h1 : ((b*p/(b.gcd v):ℕ):ℝ) ≤ ((v/(b.gcd v):ℕ):ℝ) :=
    by exact_mod_cast Nat.div_le_div_right h
  exact (show ‖b.gcd v • t‖ ≤ d/((v/(b.gcd v):ℕ):ℝ) from ht).trans
    (div_le_div_of_nonneg_left hd (by positivity) h1)

private theorem joint_large (hd : 0 ≤ d) (hb : 0 < b)
    (hv : v ∈ E) : joint b v d ⊆ mask b E d := by
  intro t ht
  have hg := Nat.gcd_pos_of_pos_left v hb
  have hgb := Nat.gcd_dvd_left b v
  have hz := Nat.div_pos (Nat.le_of_dvd hb hgb) hg
  have h1 : ((b/(b.gcd v):ℕ):ℝ) ≤ ((max b v/(b.gcd v):ℕ):ℝ) :=
    by exact_mod_cast Nat.div_le_div_right (le_max_left b v)
  exact mem_iUnion₂.mpr ⟨v,hv,(show ‖b.gcd v • t‖ ≤ d/((max b v/(b.gcd v):ℕ):ℝ) from ht).trans
    (div_le_div_of_nonneg_left hd (by positivity) h1)⟩

private theorem center_budget (hd : 0 ≤ d) (hd' : d < 1/2) (hp : 0 < p) (hb : 0 < b)
    (hE : ∀ v ∈ E, v < b*p) :
    volume.real (badArc b (d/p) ∪ mask b E d) ≤
      2*d/p + (p-1:ℝ)*volume.real (badArc (b*p) d ∩ covered E d) := by
  have hp' : (1:ℝ) ≤ p := by exact_mod_cast hp
  have hm : mask b E (d/p) ⊆ badArc b (d/p) ∩ mask b E d := by
    refine subset_inter (mask_sub hb (by positivity) E) ?_
    intro t ht
    obtain ⟨v,hv,ht⟩ := mem_iUnion₂.mp ht
    refine mem_iUnion₂.mpr ⟨v,hv,?_⟩
    exact le_trans ht (div_le_div_of_nonneg_right (div_le_self hd hp') (by positivity))
  have he : volume.real (badArc b (d/p)) = 2*d/p := by
    rw [Measure.real,volume_badArc hb,min_eq_right
      (by linarith [div_le_self hd hp'] : 2*(d/p) ≤ 1),ENNReal.toReal_ofReal (by positivity)]
    ring
  have hu := measureReal_union_add_inter (s := badArc b (d/p)) (μ := volume)
    (mask_meas b E d) (measure_ne_top _ _) (measure_ne_top _ _)
  rw [he, mask_scale hb E hd hd' hp'] at hu
  have hm' := measureReal_mono (μ := volume) hm
  have hj := measureReal_mono (μ := volume) (mask_earlier hd hp hb hE)
  linarith only [hu,hm',mul_le_mul_of_nonneg_left hj (sub_nonneg.mpr hp')]

theorem single_bound (hd : 0 ≤ d) (hd' : d < 1/2) (hp : 0 < p) (hb : 0 < b)
    (hV : posSpeeds V) :
    volume.real (badArc b d ∩ covered V d) ≤
      V.card * (4*d^2) + 2*d/p +
        (p-1:ℝ) * volume.real (badArc (b*p) d ∩ covered (V.filter (· < b*p)) d) := by
  let E := V.filter (· < b*p)
  let D (v : ℕ) := (badArc b d ∩ badArc v d) \ joint b v d
  have hs : badArc b d ∩ covered V d ⊆
      (⋃ v ∈ V, D v) ∪ (badArc b (d/p) ∪ mask b E d) := by
    rintro t ⟨ht,hu⟩
    obtain ⟨v,hv,hv'⟩ := mem_covered.mp hu
    by_cases h : t ∈ joint b v d
    · right
      rcases lt_or_ge v (b*p) with he|he
      · exact Or.inr (joint_large hd hb (Finset.mem_filter.mpr ⟨hv,he⟩ : v ∈ E) h)
      · exact Or.inl (joint_small hd hp hb he h)
    · exact Or.inl (mem_iUnion₂.mpr ⟨v,hv,⟨ht,hv'⟩,h⟩)
  have hn : volume.real (⋃ v ∈ V, D v) ≤ V.card * (4*d^2) := by
    refine (measureReal_biUnion_finset_le V D).trans ?_
    convert Finset.sum_le_sum (s := V) (fun v hv =>
      noncentral hb (hV v hv) hd hd') using 1
    simp
  have hc := center_budget hd hd' hp hb (E:=E) (fun _ h => (Finset.mem_filter.mp h).2)
  exact (measureReal_mono hs).trans ((measureReal_union_le _ _).trans
    ((add_le_add hn hc).trans_eq (add_assoc _ _ _).symm))

theorem sum_overlap (hn : 24 ≤ n) (hV : posSpeeds V) :
    (∑ v ∈ V, volume.real (badArc v (rad n) ∩ covered (V.filter (· < v)) (rad n))) =
      excess n V := by
  induction V using Finset.induction_on_max with
  | empty => simp [excess, excessMass, hitCount]
  | insert v V hmax ih =>
    have hv : v ∉ V := fun hv => (hmax v hv).false
    have hv' := hV v (Finset.mem_insert_self _ _)
    have hp : posSpeeds V := fun u hu => hV u (Finset.mem_insert_of_mem hu)
    have h₁ : (insert v V).filter (· < v) = V := by
      rw [Finset.filter_insert,ite_eq_right (lt_irrefl _),Finset.filter_true_of_mem hmax]
    have h₂ (u) (hu : u ∈ V) : (insert v V).filter (· < u) = V.filter (· < u) := by
      rw [Finset.filter_insert,ite_eq_right (not_lt.mpr (hmax u hu).le)]
    rw [Finset.sum_insert hv,h₁,Finset.sum_congr rfl (fun u hu => congrArg
      (fun A => volume.real (badArc u (rad n) ∩ covered A (rad n))) (h₂ u hu)), ih hp]
    have hu := measureReal_union_add_inter (s := badArc v (rad n)) (μ := volume)
      (measurable_covered V (rad n)) (measure_ne_top _ _) (measure_ne_top _ _)
    have hEq : badArc v (rad n) ∪ covered V (rad n) = covered (insert v V) (rad n) := by
      ext t
      simp only [mem_union,mem_covered,Finset.mem_insert]
      aesop
    rw [hEq, vol_covered_rad hn hV,vol_covered_rad hn hp] at hu
    have ht : volume.real (badArc v (rad n)) = 2 * rad n := by
      rw [Measure.real,volume_badArc hv',min_eq_right (by linarith [rad_small hn] : 2*rad n ≤ 1),
        ENNReal.toReal_ofReal (mul_nonneg (by norm_num) (rad_pos hn).le)]
    rw [ht,fracN,fracN,Finset.card_insert_of_notMem hv,Nat.cast_add,Nat.cast_one,rad] at hu
    unfold rad
    linear_combination hu

theorem divided_upper (hn : 24 ≤ n) (hp : 0 < p) (hV : posSpeeds V) (hd : ∀ v ∈ V, p ∣ v) :
    volume.real (divided p V (rad n) ∩ covered V (rad n)) ≤
      (fracN n V)^2 + fracN n V / p + ((p:ℝ)-1)*excess n V := by
  rw [← sum_overlap hn hV, Finset.mul_sum]
  have hrad : rad n < 1/2 := by linarith [rad_small hn]
  rw [divided,iUnion₂_inter]
  refine (measureReal_biUnion_finset_le _ _).trans ?_
  have hsum (v) (hv : v ∈ V) := single_bound (rad_pos hn).le hrad hp
    (Nat.div_pos (Nat.le_of_dvd (hV v hv) (hd v hv)) hp) hV
  calc
    _ ≤ ∑ v ∈ V, (V.card * (4*rad n^2) + 2*rad n/p +
        (p-1:ℝ) * volume.real (badArc v (rad n) ∩ covered (V.filter (· < v)) (rad n))) := by
      refine Finset.sum_le_sum fun v hv => ?_
      simpa only [Nat.div_mul_cancel (hd v hv)] using hsum v hv
    _ = _ := by
      rw [Finset.sum_add_distrib,Finset.sum_const,nsmul_eq_mul]
      unfold fracN rad
      ring

end LonelyRunner.DoubleGap.Rescale
