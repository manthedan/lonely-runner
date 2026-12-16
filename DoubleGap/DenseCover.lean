import DoubleGap.DenseReflect

/-! Each new point belongs to a hole, a charged reflection, a directed
two-speed contact, or the finite set of expanded endpoints. -/
open MeasureTheory Set
noncomputable section
namespace LonelyRunner.DoubleGap.Dense

variable {n : ℝ} {s u v : ℕ} {F U V : Finset ℕ} {t : UnitAddCircle}
variable {d T x z : ℝ} {e : Bool} {i : Label}

def contacts (n : ℝ) (s : ℕ) (F U : Finset ℕ) : Set UnitAddCircle :=
  ⋃ v ∈ F, ⋃ u ∈ U, wingPair n s v u ∪ (Neg.neg ⁻¹' wingPair n s v u)

theorem contacts_volume (hn : 24 ≤ n) (hs : s = 2 ∨ s = 3) (hf : posSpeeds F)
    (hu : posSpeeds U) :
    volume.real (contacts n s F U) ≤
      ((s:ℝ)-1) * ((∑ v ∈ F, ∑ u ∈ U, (1+(u:ℝ)/v-shellLoss n s v u)) /
        (2*(n:ℝ)^2)) := by
  simp_rw [Finset.sum_div, Finset.mul_sum]
  unfold contacts
  apply (measureReal_biUnion_finset_le _ _).trans
  apply Finset.sum_le_sum
  intro v hv
  apply (measureReal_biUnion_finset_le _ _).trans
  apply Finset.sum_le_sum
  intro u hsu
  apply (measureReal_union_le _ _).trans
  have he : volume.real (Neg.neg ⁻¹' wingPair n s v u) = volume.real (wingPair n s v u) := by
    rw [Measure.real, Measure.measure_preimage_neg]
    rfl
  rw [he,← two_mul]
  exact wing_pair_bound hn hs (hf v hv) (hu u hsu)

theorem coe_wing_hit {t : UnitAddCircle} (hy : (z : UnitAddCircle) = u • t)
    (hz : |z| ≤ d) : t ∈ badArc u d := by
  change ‖u • t‖ ≤ d
  rw [← hy,← distZ_eq_norm]
  exact (round_le z (0:ℤ)).trans (by simpa using hz)

theorem slow_departure (_hu : 0 < u) (hx : (x : UnitAddCircle) = t)
    (ht : t ∈ badArc u d) (hout : (z : UnitAddCircle) ∉ badArc u d)
    (hz : orient e z < orient e x) :
    ∃ y : ℝ, (y : UnitAddCircle) = u • flipCircle e t ∧ -d ≤ y ∧ y ≤ d ∧
      y+d < u * (orient e x - orient e z) := by
  obtain ⟨y,hy,hy'⟩ := arc_lift ((flip_hit e).mpr ht)
  have h := abs_le.mp hy'
  refine ⟨y,hy,h.1,h.2,?_⟩
  by_contra! hle
  apply hout
  apply (flip_hit e).mp
  have hcoe : ((y-u*(orient e x-orient e z) : ℝ) : UnitAddCircle) =
      u • flipCircle e (z : UnitAddCircle) := by
    rw [AddCircle.coe_sub,hy,← nsmul_eq_mul,AddCircle.coe_nsmul,AddCircle.coe_sub,
      smul_sub,coe_orient,coe_orient,hx,sub_sub_cancel]
  apply coe_wing_hit hcoe
  have hnn := mul_nonneg (Nat.cast_nonneg u : (0:ℝ) ≤ u) (sub_nonneg.mpr hz.le)
  rw [abs_le]
  constructor <;> linarith only [h.2,hle,hnn]

private theorem mirror_miss (_hn : 24 ≤ n) (hs : s = 2 ∨ s = 3)
    (hv : 0 < i.1) (hu : 0 < u) (hx : (x : UnitAddCircle) = t)
    (ht : t ∈ badArc u (rad n))
    (hlo : orient e (center i) + radius (rad n) i < orient e x)
    (hhi : orient e x < orient e (center i) + ((s:ℝ)-1+1)*radius (rad n) i)
    (hz : z = mirror ((s:ℝ)-1) e (orient e (center i) + radius (rad n) i) x)
    (hout : (z : UnitAddCircle) ∉ badArc u (rad n)) :
    flipCircle e t ∈ wingPair n s i.1 u := by
  let v := i.1
  let b := orient e (center i) + radius (rad n) i
  have hv' : (0:ℝ) < v := by exact_mod_cast hv
  have hq := q_pos hs
  have hcoord : orient e z = b - (orient e x - b)/((s:ℝ)-1) := by
    rw [hz]
    exact mirror_coord _ _ _ _
  have hzx : orient e z < orient e x := by
    have hp : 0 < (orient e x - b)/((s:ℝ)-1) := div_pos (sub_pos.mpr hlo) hq
    change b < orient e x at hlo
    linarith only [hp,hlo,hcoord]
  obtain ⟨y,hy,hyl,hyu,hy'⟩ := slow_departure hu hx ht hout hzx
  let w := (v:ℝ)*(orient e x - orient e (center i))
  have hw : (w : UnitAddCircle) = v • flipCircle e t := by
    have hh : v • flipCircle e (center i : UnitAddCircle) = 0 := by
      cases e <;> simp [flipCircle, v, center_zero hv]
    unfold w
    rw [← nsmul_eq_mul,AddCircle.coe_nsmul,AddCircle.coe_sub,smul_sub,coe_orient,coe_orient,
      hx,hh,sub_zero]
  have hr : (v:ℝ)*radius (rad n) i = rad n := mul_div_cancel₀ _ hv'.ne'
  refine ⟨w,y,hw,hy,?_,?_,hyl,hyu,?_⟩
  · unfold w
    linarith only [hr, mul_lt_mul_of_pos_left hlo hv']
  · unfold w
    have hp := mul_lt_mul_of_pos_left hhi hv'
    rw [show (s:ℝ)-1+1 = s by ring] at hp
    rw [← hr]
    linarith only [hp]
  · have hdist : ((s:ℝ)-1) * (orient e x - orient e z) = s * (orient e x - b) := by
      rw [hcoord]
      field_simp
      ring
    have hwd : (v:ℝ) * (orient e x - b) = w - rad n := by
      unfold b w
      linarith only [hr]
    change ((s:ℝ)-1)*v*(y+rad n) < _
    have hlt := mul_lt_mul_of_pos_left hy' (mul_pos hq hv')
    apply hlt.trans_eq
    calc
      _ = (v:ℝ)*u * (((s:ℝ)-1)*(orient e x - orient e z)) := by ring
      _ = s*(u:ℝ)*((v:ℝ)*(orient e x-b)) := by rw [hdist]; ring
      _ = _ := by rw [hwd]

def tips (T : ℝ) (n : ℝ) (s : ℕ) (F : Finset ℕ) : Finset UnitAddCircle :=
  ((Finset.univ : Finset Bool) ×ˢ labels T F).image fun a =>
    ((center a.2 + orient a.1 (s*radius (rad n) a.2) : ℝ) : UnitAddCircle)

private theorem start_wing (T : ℝ) (hp : posSpeeds F)
    (ht : t ∈ covered F (s*rad n)) (ht' : t ∉ covered F (rad n))
    (hnot : t ∉ (↑(tips T n s F) : Set UnitAddCircle)) :
    ∃ (e : Bool) (x : ℝ), (x : UnitAddCircle) = t ∧
      ∃ i ∈ labels T F, orient e (center i) + radius (rad n) i < orient e x ∧
      orient e x < orient e (center i) + ((s:ℝ)-1+1)*radius (rad n) i := by
  obtain ⟨i,hi,x,hx,hi'⟩ := grid_lift T hp ht
  have hout : x ∉ Icc (leftEnd (rad n) i) (rightEnd (rad n) i) := by
    intro h
    apply ht'
    rw [← hx]
    exact mem_covered.mpr ⟨i.1,(mem_labels.mp hi).1,
      in_grid_arc (hp _ (mem_labels.mp hi).1) h⟩
  have htip (e : Bool) : x ≠ center i + orient e (s*radius (rad n) i) := by
    intro hh
    apply hnot
    apply Finset.mem_image.mpr ⟨(e,i), Finset.mem_product.mpr ⟨Finset.mem_univ _,hi⟩,?_⟩
    dsimp only
    rw [← hh,hx]
  have hhi := htip true
  have hlo := htip false
  simp only [orient,ite_true,Bool.false_eq_true,ite_false] at hhi hlo
  rw [mem_Icc,leftEnd,rightEnd] at hout hi'
  rw [show radius (s*rad n) i = s * radius (rad n) i by unfold radius; ring] at hi'
  rcases lt_or_ge x (center i - radius (rad n) i) with h|h
  · refine ⟨false,x,hx,i,hi,?_⟩
    simp only [orient,Bool.false_eq_true,ite_false]
    have hl := lt_of_le_of_ne hi'.1 (by simpa only [sub_eq_add_neg] using hlo.symm)
    constructor <;> linarith only [h,hl]
  · have hh : center i + radius (rad n) i < x := lt_of_not_ge fun h' => hout ⟨h,h'⟩
    refine ⟨true,x,hx,i,hi,?_⟩
    simp only [orient,ite_true]
    constructor <;> linarith only [hh,lt_of_le_of_ne hi'.2 hhi]


theorem covered_union (F U : Finset ℕ) (d : ℝ) :
    covered (F ∪ U) d = covered F d ∪ covered U d := by
  ext t
  simp only [mem_covered,Finset.mem_union,mem_union]
  grind

theorem new_cover (T : ℝ) (hn : 24 ≤ n) (hs : s = 2 ∨ s = 3)
    (hf : posSpeeds F) (hu : posSpeeds U) :
    covered F (s*rad n) \ covered F (rad n) ⊆
      ((safeCircle (F ∪ U) (rad n) ∪ (↑(tips T n s F) : Set UnitAddCircle)) ∪
        reflectedSet T n s F (covered U (rad n))) ∪ contacts n s F U := by
  rintro t ⟨ht,ht'⟩
  by_cases hslow : t ∈ covered U (rad n)
  case neg =>
    left; left; left
    have hh : t ∉ covered (F ∪ U) (rad n) := by rw [covered_union]; exact not_or.mpr ⟨ht',hslow⟩
    exact not_not.mp hh
  by_cases htip : t ∈ (↑(tips T n s F) : Set UnitAddCircle)
  · exact Or.inl (Or.inl (Or.inr htip))
  obtain ⟨e,x,hx,hwing⟩ := start_wing T hf ht ht' htip
  have hout (j) (hj : j ∈ labels T F) : radius (rad n) j < |x-center j| := by
    by_contra! h
    apply ht'
    rw [← hx]
    have hj' := (mem_labels.mp hj).1
    refine mem_covered.mpr ⟨j.1,hj',in_grid_arc (i := j) (hf j.1 hj') ?_⟩
    rw [mem_Icc,leftEnd,rightEnd]
    constructor <;> linarith only [(abs_le.mp h).1,(abs_le.mp h).2]
  obtain ⟨i,hi,hlo,hhi,hzone⟩ := choose_endpoint (q_pos hs) hout hwing
  let a := key (rad n) e i
  let z := mirror ((s:ℝ)-1) e (orient e (center i)+radius (rad n) i) x
  by_cases hz : (z : UnitAddCircle) ∈ covered U (rad n)
  · left; right
    have hxp := mirror_in_period hn hs hf (a := a) (T := T) (x := x) hzone
    apply mem_iUnion₂.mpr ⟨a,key_mem hi (rad n) e,?_⟩
    change mirror ((s:ℝ)-1) a.1 a.2 (liftAt a t) ∈
      charged (labels T F) (rad n) (covered U (rad n)) a
    rw [← hx,liftAt_eq hxp]
    exact ⟨hzone,hz⟩
  · right
    obtain ⟨u,hu',huarc⟩ := mem_covered.mp hslow
    have hznot : (z : UnitAddCircle) ∉ badArc u (rad n) := fun h => hz (mem_covered.mpr ⟨u,hu',h⟩)
    have hi' := (mem_labels.mp hi).1
    have hpair := mirror_miss (i := i) hn hs (hf _ hi') (hu _ hu') hx huarc
      hlo hhi (show z = _ from rfl) hznot
    refine mem_iUnion₂.mpr ⟨i.1,hi',mem_iUnion₂.mpr ⟨u,hu',?_⟩⟩
    cases e
    · exact Or.inr hpair
    · exact Or.inl hpair

end LonelyRunner.DoubleGap.Dense
