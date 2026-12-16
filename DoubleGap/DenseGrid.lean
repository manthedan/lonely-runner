import DoubleGap.DenseInterval
import LonelyRunner.Fourier
import Mathlib.Data.Int.Interval

/-! One full period of centers, cut at a point outside every original arc. -/

open MeasureTheory Set
open scoped ENNReal
noncomputable section
namespace LonelyRunner.DoubleGap.Dense

variable {V S : Finset ℕ} {n : ℝ} {v : ℕ} {T d x : ℝ} {k : ℤ}

theorem rad_pos (hn : 24 ≤ n) : 0 < rad n := by
  have : 0 < n := by linarith
  unfold rad
  positivity

theorem rad_small (hn : 24 ≤ n) : rad n < 1/4 := by
  have hn' : (24:ℝ) ≤ n := by exact_mod_cast hn
  unfold rad
  rw [div_lt_div_iff₀ (by linarith : (0:ℝ) < 2*n) (by norm_num : (0:ℝ) < 4)]
  linarith

theorem rad_times (hn : 24 ≤ n) : 2 * rad n * n = 1 := by
  have : 0 < n := by linarith
  unfold rad
  field_simp

def covered (V : Finset ℕ) (d : ℝ) := (safeCircle V d)ᶜ

theorem mem_covered {t : UnitAddCircle} :
    t ∈ covered V d ↔ ∃ v ∈ V, t ∈ badArc v d := by
  simp [covered, safeCircle, badArc]

theorem measurable_covered (V : Finset ℕ) (d : ℝ) : MeasurableSet (covered V d) :=
  (measurableSet_safeCircle _ _).compl

theorem vol_safe (V : Finset ℕ) (d : ℝ) :
    volume.real (safeCircle V d) = volume.real (uncovered V d) := by
  rw [Measure.real, Measure.real, volume_uncovered]

theorem vol_covered (V : Finset ℕ) (d : ℝ) :
    volume.real (covered V d) = 1 - volume.real (uncovered V d) := by
  rw [covered, measureReal_compl (measurableSet_safeCircle _ _), vol_safe]
  simp [Measure.real]

theorem vol_covered_rad (hn : 24 ≤ n) (hp : posSpeeds S) :
    volume.real (covered S (rad n)) = fracN n S - excess n S := by
  have hh : rad n ≤ 1/2 := by linarith [rad_small hn]
  rw [vol_covered, excess, excessMass_one S hp (rad_pos hn).le hh]
  have he : 2 * rad n * S.card = fracN n S := by
    unfold rad fracN
    ring
  linarith

/-- Index set for the grid points in $(T,T+1]$. -/
def marks (T : ℝ) (v : ℕ) : Finset ℤ := Finset.Ioc ⌊(v:ℝ)*T⌋ (⌊(v:ℝ)*T⌋ + v)

@[simp] theorem marks_card (T : ℝ) (v : ℕ) : (marks T v).card = v := by
  simp [marks, Int.card_Ioc]

theorem mem_marks (hv : 0 < v) :
    k ∈ marks T v ↔ (k:ℝ)/v ∈ Ioc T (T+1) := by
  have hv' : (0:ℝ) < v := by exact_mod_cast hv
  rw [marks, Finset.mem_Ioc, ← Int.floor_add_natCast, Int.floor_lt, Int.le_floor,
    mem_Ioc, lt_div_iff₀ hv', div_le_iff₀ hv']
  constructor <;> rintro ⟨h,h'⟩ <;> constructor <;> linarith

abbrev Label := (_v : ℕ) × ℤ

def labels (T : ℝ) (V : Finset ℕ) : Finset Label := V.sigma (marks T)

theorem mem_labels {i : Label} :
    i ∈ labels T V ↔ i.1 ∈ V ∧ i.2 ∈ marks T i.1 := Finset.mem_sigma

def center (i : Label) : ℝ := (i.2:ℝ)/i.1
def radius (d : ℝ) (i : Label) : ℝ := d/i.1
def leftEnd (d : ℝ) (i : Label) : ℝ := center i - radius d i
def rightEnd (d : ℝ) (i : Label) : ℝ := center i + radius d i

theorem labels_ne (T : ℝ) (hp : posSpeeds S) (he : S.Nonempty) : (labels T S).Nonempty := by
  obtain ⟨v,hv⟩ := he
  obtain ⟨k,hk⟩ := Finset.card_pos.mp (show 0 < (marks T v).card by simpa using hp v hv)
  exact ⟨⟨v,k⟩,mem_labels.mpr ⟨hv,hk⟩⟩

theorem center_mem {i : Label} (hp : posSpeeds S) (hi : i ∈ labels T S) :
    center i ∈ Ioc T (T+1) :=
  (mem_marks (hp _ (mem_labels.mp hi).1)).mp (mem_labels.mp hi).2

theorem radius_pos {i : Label} (hp : posSpeeds S) (hd : 0 < d) (hi : i ∈ labels T S) :
    0 < radius d i :=
  div_pos hd (by exact_mod_cast hp _ (mem_labels.mp hi).1)

theorem in_grid_arc {i : Label} (hv : 0 < i.1)
    (hx : x ∈ Icc (leftEnd d i) (rightEnd d i)) :
    (x : UnitAddCircle) ∈ badArc i.1 d := by
  have hv' : (0:ℝ) < i.1 := by exact_mod_cast hv
  change ‖i.1 • (x : UnitAddCircle)‖ ≤ d
  rw [← AddCircle.coe_nsmul, nsmul_eq_mul, ← distZ_eq_norm]
  apply (round_le _ i.2).trans
  change center i - d/i.1 ≤ x ∧ x ≤ center i + d/i.1 at hx
  have h₀ : center i * i.1 = (i.2:ℝ) := div_mul_cancel₀ _ hv'.ne'
  have h₁ : d / i.1 * i.1 = d := div_mul_cancel₀ _ hv'.ne'
  rw [abs_le]
  constructor <;> linarith only [h₀,h₁, mul_le_mul_of_nonneg_right hx.1 hv'.le,
    mul_le_mul_of_nonneg_right hx.2 hv'.le]

theorem center_zero {i : Label} (hv : 0 < i.1) :
    i.1 • (center i : UnitAddCircle) = 0 := by
  have hv' : (0:ℝ) < i.1 := by exact_mod_cast hv
  rw [← AddCircle.coe_nsmul, nsmul_eq_mul, center, mul_div_cancel₀ _ hv'.ne']
  exact (AddCircle.coe_eq_zero_iff 1).mpr ⟨i.2,by simp [zsmul_eq_mul]⟩

theorem grid_inside (hp : posSpeeds S) (hd : 0 < d)
    (hT : (T : UnitAddCircle) ∈ safeCircle S d) {i : Label} (hi : i ∈ labels T S) :
    T < leftEnd d i ∧ rightEnd d i < T+1 := by
  have hv := hp _ (mem_labels.mp hi).1
  have hc := center_mem hp hi
  have hr := radius_pos hp hd hi
  have hl : leftEnd d i < center i := sub_lt_self _ hr
  have hu : center i < rightEnd d i := lt_add_of_pos_right _ hr
  have hnot : (T : UnitAddCircle) ∉ badArc i.1 d :=
    not_le.mpr (hT i.1 (mem_labels.mp hi).1)
  constructor
  · by_contra! h
    exact hnot (in_grid_arc (i := i) hv ⟨h,hc.1.le.trans hu.le⟩)
  · by_contra! h
    have hh := in_grid_arc (i := i) hv (x := T+1) ⟨hl.le.trans hc.2,h⟩
    rw [AddCircle.coe_add_period] at hh
    exact hnot hh


theorem repr_interval (T : ℝ) (t : UnitAddCircle) :
    ∃ x ∈ Ioc T (T+1), (x : UnitAddCircle) = t :=
  ⟨_, ((AddCircle.equivIoc 1 T) t).property, (AddCircle.equivIoc 1 T).symm_apply_apply t⟩

theorem arc_lift {t : UnitAddCircle} (ht : t ∈ badArc v d) :
    ∃ z : ℝ, (z : UnitAddCircle) = v • t ∧ |z| ≤ d := by
  obtain ⟨x,_,hx⟩ := repr_interval 0 t
  subst t
  refine ⟨(v:ℝ)*x - round ((v:ℝ)*x),?_,?_⟩
  · have hz : (((round ((v:ℝ)*x) : ℤ) : ℝ) : UnitAddCircle) = 0 :=
      (AddCircle.coe_eq_zero_iff 1).mpr ⟨_,by rw [zsmul_eq_mul, mul_one]⟩
    rw [AddCircle.coe_sub, hz, sub_zero, ← nsmul_eq_mul, AddCircle.coe_nsmul]
  · change distZ ((v:ℝ)*x) ≤ d
    rw [distZ_eq_norm, ← nsmul_eq_mul, AddCircle.coe_nsmul]
    exact ht

/-- The lifted point can be outside the cut period when the radius is
expanded. Its center always belongs to the chosen period. -/
theorem grid_lift (T : ℝ) (hp : posSpeeds S) {t : UnitAddCircle}
    (ht : t ∈ covered S d) :
    ∃ i ∈ labels T S, ∃ x : ℝ, (x : UnitAddCircle) = t ∧
      x ∈ Icc (leftEnd d i) (rightEnd d i) := by
  obtain ⟨v,hv,ht⟩ := mem_covered.mp ht
  obtain ⟨z,hz,hzd⟩ := arc_lift ht
  have hv' : (0:ℝ) < v := by exact_mod_cast hp v hv
  obtain ⟨c,hc,hct⟩ := repr_interval T (t-((z/v : ℝ) : UnitAddCircle))
  have hsz : ((v:ℝ)*c : UnitAddCircle) = 0 := by
    rw [← nsmul_eq_mul, AddCircle.coe_nsmul, hct, smul_sub, ← AddCircle.coe_nsmul,
      nsmul_eq_mul, mul_div_cancel₀ _ hv'.ne', hz, sub_self]
  obtain ⟨k,hkc⟩ := (AddCircle.coe_eq_zero_iff 1).mp hsz
  have hkc' : (k:ℝ) / v = c := by
    rw [div_eq_iff hv'.ne', mul_comm]
    simpa only [zsmul_eq_mul, mul_one] using hkc
  refine ⟨⟨v,k⟩,mem_labels.mpr ⟨hv,(mem_marks (hp v hv)).mpr (hkc'.symm ▸ hc)⟩,
    c + z/v,?_,?_⟩
  · rw [AddCircle.coe_add, hct, sub_add_cancel]
  · dsimp only [leftEnd,rightEnd,center,radius]
    rw [hkc',mem_Icc]
    have h := abs_le.mp hzd
    have hlo := div_le_div_of_nonneg_right h.1 hv'.le
    have hhi := div_le_div_of_nonneg_right h.2 hv'.le
    rw [neg_div] at hlo
    constructor <;> linarith only [hlo,hhi]

theorem segs_eq_grid (hp : posSpeeds S) (hd : 0 < d)
    (hT : (T : UnitAddCircle) ∈ safeCircle S d) :
    segs (labels T S) (leftEnd d) (rightEnd d) =
      ((fun x : ℝ => (x : UnitAddCircle)) ⁻¹' covered S d) ∩ Ioc T (T+1) := by
  ext x
  constructor
  · intro hx
    obtain ⟨i,hi,hix⟩ := mem_segs.mp hx
    have h := grid_inside hp hd hT hi
    have hv := (mem_labels.mp hi).1
    exact ⟨mem_covered.mpr ⟨i.1,hv,in_grid_arc (hp _ hv) hix⟩,h.1.trans_le hix.1,
      hix.2.trans h.2.le⟩
  · rintro ⟨hx,hxt⟩
    obtain ⟨i,hi,y,hy,hiy⟩ := grid_lift T hp hx
    have h := grid_inside hp hd hT hi
    have hyt : y ∈ Ioc T (T+1) := ⟨h.1.trans_le hiy.1,hiy.2.trans h.2.le⟩
    have hyx := (AddCircle.coe_eq_coe_iff_of_mem_Ioc hyt hxt).mp hy
    exact mem_segs.mpr ⟨i,hi,hyx ▸ hiy⟩

theorem vol_segs (hp : posSpeeds S) (hd : 0 < d)
    (hT : (T : UnitAddCircle) ∈ safeCircle S d) :
    volume.real (segs (labels T S) (leftEnd d) (rightEnd d)) =
    volume.real (covered S d) := by
  rw [segs_eq_grid hp hd hT, Measure.real, Measure.real,
    AddCircle.add_projection_respects_measure 1 T (measurable_covered S d)]

end LonelyRunner.DoubleGap.Dense
