import DoubleGap.DenseChoice
import DoubleGap.DenseWings

/-! Transfer the disjoint reflection domains to circle measure. -/

open MeasureTheory Set
open scoped ENNReal
noncomputable section
namespace LonelyRunner.DoubleGap.Dense

variable {F U : Finset ℕ} {n : ℝ} {s : ℕ} {T d q x : ℝ} {e : Bool} {b : ℝ}
variable {D : Set ℝ} {B : Set UnitAddCircle}

def origin (a : EndKey) : ℝ := orient a.1 a.2

/-- Pick the lift in a unit interval centered at the endpoint. -/
def liftAt (a : EndKey) (t : UnitAddCircle) : ℝ :=
  (AddCircle.measurableEquivIoc 1 (origin a - 1/2) t).val

theorem liftAt_eq {a : EndKey} (h : x ∈ Ioc (origin a - 1/2) (origin a - 1/2+1)) :
    liftAt a (x : UnitAddCircle) = x := by
  change ((AddCircle.equivIoc 1 (origin a - 1/2)) (x : UnitAddCircle)).1 = x
  exact (AddCircle.coe_eq_coe_iff_of_mem_Ioc (Subtype.property _) h).mp
    ((AddCircle.equivIoc 1 (origin a - 1/2)).symm_apply_apply (x : UnitAddCircle))

theorem liftAt_measurable (a : EndKey) : Measurable (liftAt a) :=
  (AddCircle.measurableEquivIoc 1 (origin a - 1/2)).measurable.subtype_val

def charged (S : Finset Label) (d : ℝ) (B : Set UnitAddCircle) (a : EndKey) : Set ℝ :=
  zone S d a ∩ ((fun z : ℝ => (z : UnitAddCircle)) ⁻¹' B)

def reflected (q : ℝ) (a : EndKey) (D : Set ℝ) : Set UnitAddCircle :=
  {t | mirror q a.1 a.2 (liftAt a t) ∈ D}

theorem charged_measurable (S : Finset Label) (d : ℝ) (hB : MeasurableSet B)
    (a : EndKey) : MeasurableSet (charged S d B a) :=
  (measurable_zone S d a).inter (hB.preimage AddCircle.measurable_mk')

theorem reflected_measurable (q : ℝ) (a : EndKey) (hD : MeasurableSet D) :
    MeasurableSet (reflected q a D) := by
  apply hD.preimage
  exact (orient_cont a.1).measurable.comp (measurable_const.sub
    (((orient_cont a.1).measurable.comp (liftAt_measurable a)).sub measurable_const |>.div_const q))

private theorem mirror_volume (e) (b : ℝ) (D : Set ℝ) (hq : 0 < q) :
    volume.real ((mirror q e b) ⁻¹' D) = q * volume.real D := by
  let c := orient e b * (1+q⁻¹)
  have he : mirror q e b = (fun y : ℝ => c+y) ∘ (fun x : ℝ => (-q⁻¹)*x) := by
    funext x
    cases e <;> simp only [mirror,c,orient,Function.comp_apply] <;> norm_num <;> ring
  have hq' : -q⁻¹ ≠ 0 := neg_ne_zero.mpr (inv_ne_zero hq.ne')
  rw [he,Set.preimage_comp, Measure.real,Real.volume_preimage_mul_left hq',
    measure_preimage_add, ENNReal.toReal_mul, inv_neg, inv_inv,abs_neg,abs_of_pos hq,
    ENNReal.toReal_ofReal hq.le]
  rfl

theorem mirror_in_period (hn : 24 ≤ n) (hs : s = 2 ∨ s = 3) (hp : posSpeeds F)
    {a : EndKey} (hz : mirror ((s:ℝ)-1) a.1 a.2 x ∈ zone (labels T F) (rad n) a) :
    x ∈ Ioc (origin a - 1/2) (origin a - 1/2+1) := by
  obtain ⟨i,hi,he,hl,hr⟩ := hz.1
  have hi' : (1:ℝ) ≤ i.1 := by exact_mod_cast hp _ (mem_labels.mp hi).1
  have hs' : (s:ℝ)-1 ≤ 2 := by rcases hs with rfl|rfl <;> norm_num
  have hq := q_pos hs
  have hw := zone_inner he hl hr
  have hr' : radius (rad n) i < 1/4 :=
    (div_le_self (rad_pos hn).le hi').trans_lt (rad_small hn)
  rw [mirror_coord] at hr
  have hd : (orient a.1 x - a.2)/((s:ℝ)-1) < 1/4 := by
    have hh := hw.2
    rw [mirror_coord] at hh
    linarith only [hh,hr']
  have h₁ : 0 < orient a.1 x - a.2 := by
    by_contra! h
    have hn := div_nonpos_of_nonpos_of_nonneg h hq.le
    linarith only [hr,hn]
  have h₂ := (div_lt_iff₀ hq).mp hd
  have habs : |x - origin a| < 1/2 := by
    rw [← orient_abs a.1,origin,orient_twice,abs_of_pos h₁]
    linarith only [h₂,hs']
  rw [abs_lt] at habs
  constructor <;> linarith only [habs.1,habs.2]

theorem reflected_equal (hn : 24 ≤ n) (hs : s = 2 ∨ s = 3) (hp : posSpeeds F)
    (hB : MeasurableSet B) (a : EndKey) :
    volume.real (reflected ((s:ℝ)-1) a (charged (labels T F) (rad n) B a)) =
    ((s:ℝ)-1) * volume.real (charged (labels T F) (rad n) B a) := by
  let D := charged (labels T F) (rad n) B a
  let q := (s:ℝ)-1
  have hD := charged_measurable (labels T F) (rad n) hB a
  have he : ((fun x : ℝ => (x : UnitAddCircle)) ⁻¹' reflected q a D) ∩
      Ioc (origin a - 1/2) (origin a - 1/2+1) = (mirror q a.1 a.2) ⁻¹' D := by
    ext x
    constructor
    · rintro ⟨h,hx⟩
      change mirror q a.1 a.2 (liftAt a (x : UnitAddCircle)) ∈ D at h
      rw [liftAt_eq hx] at h
      exact h
    · intro h
      have hx := mirror_in_period hn hs hp (T := T) (x := x) (a := a) h.1
      refine ⟨?_,hx⟩
      change mirror q a.1 a.2 (liftAt a (x : UnitAddCircle)) ∈ D
      rw [liftAt_eq hx]
      exact h
  rw [← mirror_volume a.1 a.2 _ (q_pos hs), Measure.real, Measure.real,
    AddCircle.add_projection_respects_measure 1 (origin a - 1/2) (reflected_measurable q a hD)]
  exact congrArg (fun Y : Set ℝ => (volume Y).toReal) he

def reflectedSet (T : ℝ) (n : ℝ) (s : ℕ) (F : Finset ℕ) (B : Set UnitAddCircle) :
    Set UnitAddCircle :=
  ⋃ a ∈ keys (labels T F) (rad n),
    reflected ((s:ℝ)-1) a (charged (labels T F) (rad n) B a)

theorem reflection_bound (hn : 24 ≤ n) (hs : s = 2 ∨ s = 3) (hp : posSpeeds F)
    (hT : (T : UnitAddCircle) ∈ safeCircle F (rad n)) (hB : MeasurableSet B) :
    volume.real (reflectedSet T n s F B) ≤
      ((s:ℝ)-1) * volume.real (covered F (rad n) ∩ B) := by
  let A := labels T F
  let K := keys A (rad n)
  let D := charged A (rad n) B
  have hi (a : EndKey) : D a ⊆ segs A (leftEnd (rad n)) (rightEnd (rad n)) := by
    intro z hz
    obtain ⟨i,hi,he,hl,hr⟩ := hz.1.1
    have h := abs_lt.mp (zone_inner he hl hr).1
    apply mem_segs.mpr ⟨i,hi,?_⟩
    unfold leftEnd rightEnd
    constructor <;> linarith only [h.1,h.2]
  have hf (a : EndKey) : volume (D a) ≠ ⊤ :=
    measure_ne_top_of_subset (hi a) (segs_compact _ _ _).measure_lt_top.ne
  have hd : (K:Set EndKey).PairwiseDisjoint D := by
    intro a _ b _ hab
    exact disjoint_left.mpr fun _ ha hb => hab (zone_unique ha.1 hb.1)
  have hsub : (⋃ a ∈ K, D a) ⊆
      ((fun z : ℝ => (z : UnitAddCircle)) ⁻¹' (covered F (rad n) ∩ B)) ∩ Ioc T (T+1) := by
    intro z hz
    obtain ⟨a,_,ha⟩ := mem_iUnion₂.mp hz
    have h := hi a ha
    rw [show A = labels T F from rfl,segs_eq_grid hp (rad_pos hn) hT] at h
    exact ⟨⟨h.1,ha.2⟩,h.2⟩
  have hv : (∑ a ∈ K, volume.real (D a)) ≤ volume.real (covered F (rad n) ∩ B) := by
    rw [← measureReal_biUnion_finset hd (fun a _ => charged_measurable _ _ hB a) (fun a _ => hf a),
      Measure.real,Measure.real,AddCircle.add_projection_respects_measure 1 T
        ((measurable_covered _ _).inter hB)]
    exact ENNReal.toReal_mono (measure_ne_top_of_subset inter_subset_right measure_Ioc_lt_top.ne)
      (measure_mono hsub)
  refine (measureReal_biUnion_finset_le K
    (fun a => reflected ((s:ℝ)-1) a (D a))).trans ?_
  apply le_trans _ (mul_le_mul_of_nonneg_left hv (q_pos hs).le)
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum fun a _ => (reflected_equal hn hs hp hB a).le

end LonelyRunner.DoubleGap.Dense
