import DoubleGap.DenseGrid

/-!
A measurable partition for reflection.  A projected point belongs to
one side of a covering interval.  Every interval containing the point
with a farther endpoint on that side must have smaller radius than the
point's distance from the chosen endpoint.  This local condition alone
prevents the two directions of reflection from charging the same point.
-/

open MeasureTheory Set
noncomputable section
namespace LonelyRunner.DoubleGap.Dense

def orient (e : Bool) (x : ℝ) : ℝ := if e then x else -x

def flipCircle (e : Bool) (t : UnitAddCircle) : UnitAddCircle := if e then t else -t

theorem orient_cont (e) : Continuous (orient e) := by
  cases e
  · exact continuous_id.neg
  · exact continuous_id

@[simp] theorem orient_twice (e : Bool) (x : ℝ) : orient e (orient e x) = x := by
  cases e <;> simp [orient]

@[simp] theorem coe_orient (e : Bool) (x : ℝ) :
    (orient e x : UnitAddCircle) = flipCircle e (x : UnitAddCircle) := by
  cases e <;> simp [orient,flipCircle]

theorem flip_hit (e) {v : ℕ} {d : ℝ} {t : UnitAddCircle} :
    flipCircle e t ∈ badArc v d ↔ t ∈ badArc v d := by
  cases e <;> simp [flipCircle,badArc]

theorem orient_abs (e) (x y : ℝ) : |orient e x - orient e y| = |x-y| := by
  cases e <;> simp [orient,neg_add_eq_sub,sub_eq_add_neg]
  rw [add_comm, ← sub_eq_add_neg, abs_sub_comm]
  ring_nf

theorem orient_opposite {e f : Bool} (h : e ≠ f) (x : ℝ) :
    orient f x = -orient e x := by
  cases e <;> cases f <;> simp_all [orient]

abbrev EndKey := Bool × ℝ

/-- The second entry is an endpoint in the oriented coordinate. -/
def key (d : ℝ) (e : Bool) (i : Label) : EndKey :=
  (e, orient e (center i) + radius d i)

def keys (S : Finset Label) (d : ℝ) : Finset EndKey :=
  (Finset.univ ×ˢ S).image (fun p : Bool × Label => key d p.1 p.2)

def zone (S : Finset Label) (d : ℝ) (b : EndKey) : Set ℝ :=
  {z | (∃ i ∈ S, b.2 = orient b.1 (center i) + radius d i ∧
        orient b.1 (center i) < orient b.1 z ∧ orient b.1 z < b.2) ∧
     ∀ j ∈ S, |z-center j| < radius d j →
       b.2 < orient b.1 (center j) + radius d j → radius d j < b.2 - orient b.1 z}

variable {S : Finset Label} {d z : ℝ} {e f : Bool} {a b : ℝ}

theorem key_mem {i : Label} (hi : i ∈ S) (d : ℝ) (e) : key d e i ∈ keys S d :=
  Finset.mem_image.mpr ⟨(e,i),Finset.mem_product.mpr ⟨Finset.mem_univ _,hi⟩,rfl⟩

theorem measurable_zone (S : Finset Label) (d : ℝ) (b : EndKey) :
    MeasurableSet (zone S d b) := by
  have h₁ : MeasurableSet {z | ∃ i ∈ S, b.2 = orient b.1 (center i) + radius d i ∧
        orient b.1 (center i) < orient b.1 z ∧ orient b.1 z < b.2} := by
    simp only [ofPred_exists]
    apply MeasurableSet.iUnion
    intro i
    by_cases hi : i ∈ S
    case neg => simp [hi]
    simp only [hi,true_and]
    by_cases h : b.2 = orient b.1 (center i) + radius d i
    · simp only [h, true_and]
      exact (isOpen_lt continuous_const (orient_cont b.1)).measurableSet.inter
        (isOpen_lt (orient_cont b.1) continuous_const).measurableSet
    · simp [h]
  refine h₁.inter ?_
  change MeasurableSet {z | ∀ j ∈ S, |z-center j| < radius d j →
       b.2 < orient b.1 (center j) + radius d j → radius d j < b.2 - orient b.1 z}
  simp only [ofPred_forall]
  apply MeasurableSet.iInter
  intro j
  apply MeasurableSet.iInter
  intro _
  by_cases h : b.2 < orient b.1 (center j) + radius d j
  · simp only [h,imp_iff_not_or,not_true_eq_false,false_or]
    exact (isOpen_lt (continuous_id.sub continuous_const).abs continuous_const).measurableSet.compl.union
      (isOpen_lt continuous_const (continuous_const.sub (orient_cont b.1))).measurableSet
  · simp [h]

theorem zone_inner {i : Label} (hb : b = orient e (center i) + radius d i)
    (hl : orient e (center i) < orient e z) (hr : orient e z < b) :
    |z-center i| < radius d i ∧ b - orient e z < radius d i := by
  rw [← orient_abs e, abs_of_pos (sub_pos.mpr hl)]
  constructor <;> linarith only [hb,hl,hr]

private theorem zone_direction (ha : z ∈ zone S d (e,a)) (hb : z ∈ zone S d (f,b))
    (h : a - orient e z ≤ b - orient f z) : e = f ∧ a = b := by
  obtain ⟨j,hj,hbj,hjl,hjr⟩ := hb.1
  change b = orient f (center j) + radius d j at hbj
  change orient f (center j) < orient f z at hjl
  change orient f z < b at hjr
  obtain ⟨hjz,hd⟩ := zone_inner hbj hjl hjr
  have hstop : orient e (center j) + radius d j ≤ a := by
    by_contra! h'
    exact (h.trans hd.le).not_gt (ha.2 j hj hjz h')
  by_cases hef : e = f
  · subst f
    exact ⟨rfl,by linarith only [hbj,h,hstop]⟩
  · rw [orient_opposite hef, orient_opposite hef] at hjl
    rw [orient_opposite hef] at h hd
    exfalso
    linarith only [h,hd,hstop,hjl]

theorem zone_unique {a b : EndKey} (ha : z ∈ zone S d a) (hb : z ∈ zone S d b) :
    a = b := by
  rcases a with ⟨e,a⟩
  rcases b with ⟨f,b⟩
  rcases le_total (a - orient e z) (b - orient f z) with h|h
  · exact Prod.ext (zone_direction ha hb h).1 (zone_direction ha hb h).2
  · exact (Prod.ext (zone_direction hb ha h).1 (zone_direction hb ha h).2).symm


def mirror (q : ℝ) (e : Bool) (b x : ℝ) : ℝ :=
  orient e (b - (orient e x-b)/q)

theorem mirror_coord (q : ℝ) (e : Bool) (b x : ℝ) :
    orient e (mirror q e b x) = b - (orient e x-b)/q := orient_twice _ _

/-- Choose the furthest eligible endpoint. A competing interval containing
the reflected point cannot extend to the source, which yields the zone
inequality without constructing any connected components. -/
theorem choose_endpoint {q x : ℝ} (hq : 0 < q)
    (hout : ∀ j ∈ S, radius d j < |x-center j|)
    (he : ∃ i ∈ S, orient e (center i) + radius d i < orient e x ∧
      orient e x < orient e (center i) + (q+1)*radius d i) :
    ∃ i ∈ S, orient e (center i) + radius d i < orient e x ∧
      orient e x < orient e (center i) + (q+1)*radius d i ∧
      mirror q e (orient e (center i) + radius d i) x ∈ zone S d (key d e i) := by
  classical
  let B := fun i => orient e (center i) + radius d i
  let A := S.filter (fun i => B i < orient e x ∧
      orient e x < orient e (center i) + (q+1)*radius d i)
  have hA : A.Nonempty := by
    obtain ⟨i,hi,h⟩ := he
    exact ⟨i,Finset.mem_filter.mpr ⟨hi,h⟩⟩
  obtain ⟨i,hi,hmax⟩ := Finset.exists_max_image A B hA
  obtain ⟨hi,hlo,hhi⟩ := Finset.mem_filter.mp hi
  refine ⟨i,hi,hlo,hhi,?_⟩
  let z := mirror q e (B i) x
  have hcoord : orient e z = B i - (orient e x-B i)/q := mirror_coord _ _ _ _
  have hdist : B i - orient e z = (orient e x-B i)/q := by linarith only [hcoord]
  have hpos : 0 < B i - orient e z := by
    rw [hdist]
    exact div_pos (sub_pos.mpr hlo) hq
  have hsmall : B i - orient e z < radius d i := by
    rw [hdist, div_lt_iff₀ hq]
    dsimp only [B]
    linarith only [hhi]
  have hz : orient e (center i) < orient e z := by
    dsimp only [B] at hsmall
    linarith only [hsmall]
  change z ∈ zone S d (e,B i)
  refine ⟨⟨i,hi,rfl,hz,sub_pos.mp hpos⟩,?_⟩
  intro j hj hjz hb
  change B i < B j at hb
  change radius d j < B i - orient e z
  by_contra! hr
  have hleft : orient e (center j) - radius d j < orient e x := by
    rw [← orient_abs e] at hjz
    linarith only [(abs_lt.mp hjz).1,hlo,hpos]
  have hright : B j < orient e x := by
    have hn := hout j hj
    rw [← orient_abs e,lt_abs] at hn
    dsimp only [B]
    rcases hn with hn|hn <;> linarith only [hn,hleft]
  have hfull : orient e x < orient e (center j) + (q+1)*radius d j := by
    have hm := (div_le_iff₀ hq).mp (hdist ▸ hr : (orient e x - B i)/q ≤ radius d j)
    dsimp only [B] at hb hm
    linarith only [hb,hm]
  exact hb.not_ge (hmax j (Finset.mem_filter.mpr ⟨hj,hright,hfull⟩))

end LonelyRunner.DoubleGap.Dense
