module
public import BandLaws.Collision

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace BandLaws
variable {N H D M b s v x y z u d : ℕ} {V : Finset ℕ}

lemma reduce_fold (hm : 0 < M) (hd : 0 < d) (h : d ∣ M)
    (e : fold M x = fold M y) : fold d x = fold d y := by
  rw [fold_iff hm] at e
  rw [fold_iff hd]
  rcases e with e|e
  · left; simpa only [map_natCast] using congrArg (ZMod.castHom h (ZMod d)) e
  · right; simpa only [map_natCast, map_neg] using congrArg (ZMod.castHom h (ZMod d)) e

lemma fold_project (hm : 3 ≤ M) (hd : 3 ≤ d) (h : d ∣ M) (c : x.Coprime M) :
    fold d (fold M x) = fold d x :=
  reduce_fold (by omega) (by omega) h (fold_same (half_mem.mp (fold_half hm c)).2)

lemma lift_unit (hm : 0 < M) (h : d ∣ M) (c : x.Coprime d) :
    ∃ t : ℕ, t.Coprime M ∧ (t : ZMod d) = x := by
  have : NeZero M := ⟨by omega⟩
  obtain ⟨u, e⟩ := ZMod.unitsMap_surjective h (ZMod.unitOfCoprime x c)
  refine ⟨(u : ZMod M).val, ZMod.val_coe_unit_coprime u, ?_⟩
  have g : ZMod.castHom h (ZMod d) (u : ZMod M) = x :=
    congrArg (fun z : (ZMod d)ˣ => (z : ZMod d)) e
  rw [← g, ← ZMod.natCast_zmod_val (u : ZMod M), map_natCast, ZMod.natCast_zmod_val]

lemma mul_fold_inj (hm : 0 < M) (c : u.Coprime M) (h : fold M (u * x) = fold M (u * y)) :
    fold M x = fold M y := by
  rw [fold_iff hm, Nat.cast_mul, Nat.cast_mul, ← mul_neg] at h
  rw [fold_iff hm]
  exact h.imp ((ZMod.isUnit_iff_coprime .. |>.mpr c).mul_right_inj.mp)
    ((ZMod.isUnit_iff_coprime .. |>.mpr c).mul_right_inj.mp)

lemma fiber_le (hm : 3 ≤ M) (hd : 3 ≤ d) (h : d ∣ M)
    (hx : x ∈ halves d) (hy : y ∈ halves d) : mult (halves M) d x ≤ mult (halves M) d y := by
  have cx := (half_mem.mp hx).1
  have cy := (half_mem.mp hy).1
  have ci := (units_mem.mp (inv_mem (show x ∈ units d from (mem_filter.mp hx).1))).2
  obtain ⟨t, ct, e⟩ := lift_unit (by omega : 0 < M) h (ci.mul_left cy)
  have tx : (t : ZMod d) * x = y := by
    rw [e, Nat.cast_mul, mul_right_comm, mul_comm (invRep d x : ZMod d), inv_eq cx, one_mul]
  apply card_le_card_of_injOn (fun s => fold M (t * s))
  · intro s hs
    obtain ⟨a, b⟩ := mem_filter.mp hs
    have g := ct.mul_left (half_mem.mp a).1
    refine mem_filter.mpr ⟨fold_half hm g, ?_⟩
    rw [fold_project hm hd h g]
    have ex := b.trans (fold_same (half_mem.mp hx).2).symm
    rw [← fold_same (half_mem.mp hy).2, fold_iff (by omega), Nat.cast_mul]
    rcases (fold_iff (by omega)).mp ex with k|k
    · left; rw [k, tx]
    · right; rw [k, mul_neg, tx]
  · intro s hs r hr e
    have g := mul_fold_inj (by omega) ct e
    rwa [fold_same (half_mem.mp (mem_filter.mp hs).1).2,
      fold_same (half_mem.mp (mem_filter.mp hr).1).2] at g

lemma fiber_size (hm : 3 ≤ M) (hd : 3 ≤ d) (h : d ∣ M)
    (hx : x ∈ halves d) : mult (halves M) d x = M.totient / d.totient := by
  have maps : Set.MapsTo (fold d) ↑(halves M) ↑(halves d) :=
    fun _ hs => fold_half hd ((half_mem.mp hs).1.of_dvd_right h)
  have eq : (halves M).card = (halves d).card * mult (halves M) d x := by
    rw [card_eq_sum_card_fiberwise maps, ← smul_eq_mul, ← sum_const]
    exact sum_congr rfl fun y hy => le_antisymm (fiber_le hm hd h hy hx) (fiber_le hm hd h hx hy)
  rw [halves_card hm, halves_card hd, eq, ← mul_assoc, Nat.mul_div_cancel_left]
  exact Nat.mul_pos (by decide) (card_pos.mpr ⟨x, hx⟩)

lemma occ_cost (hm : 3 ≤ M) (hd : 3 ≤ d) (h : d ∣ M) (x : ℕ) :
    mult (occupied V M) d x ≤ mult V d x := by
  have sub : ((occupied V M).filter fun v => fold d v = x) ⊆
      (V.filter fun v => fold d v = x).image (fold M) := by
    intro v hv
    obtain ⟨a, b⟩ := mem_filter.mp hv
    obtain ⟨w, hw, rfl⟩ := mem_image.mp a
    obtain ⟨l, c⟩ := mem_filter.mp hw
    rw [fold_project hm hd h c] at b
    exact mem_image.mpr ⟨w, mem_filter.mpr ⟨l, b⟩, rfl⟩
  exact (card_le_card sub).trans card_image_le

lemma wall (hn : 0 < N) (hm : 3 ≤ M) (a : N ≤ M) (b : M < 2 * N) (f : Free V M)
    (hd : 3 ≤ d) (h : d ∣ M) :
    (∑ x ∈ halves d, 2 * (M.totient / d.totient - mult V d x)) ≤ K N V M := by
  have maps : Set.MapsTo (fold d) ↑(halves M \ occupied V M) ↑(halves d) :=
    fun _ hs => fold_half hd ((half_mem.mp (mem_sdiff.mp hs).1).1.of_dvd_right h)
  rw [count_first hn hm a b f, card_eq_sum_card_fiberwise maps, mul_sum]
  apply sum_le_sum
  intro x hx
  rw [← fiber_size hm hd h hx]
  apply Nat.mul_le_mul_left
  have sub : ((halves M).filter fun v => fold d v = x) ⊆
      ((halves M \ occupied V M).filter fun v => fold d v = x) ∪
        ((occupied V M).filter fun v => fold d v = x) := by
    intro v hv
    simp only [mem_filter, mem_union, mem_sdiff] at *
    tauto
  have l := (card_le_card sub).trans (card_union_le ..)
  have g := occ_cost (V := V) hm hd h x
  unfold mult at *
  omega

lemma divisor_wall (hn : 0 < N) (hm : 3 ≤ M) (a : N ≤ M) (b : M < 2 * N)
    (f : Free V M) (h : d ∣ M) : M.totient - 2 * (eligible V d).card ≤ K N V M := by
  have sub : eligible V M ⊆ eligible V d := by
    intro v hv
    exact mem_filter.mpr ⟨(mem_filter.mp hv).1, (mem_filter.mp hv).2.of_dvd_right h⟩
  have l : (occupied V M).card ≤ (eligible V d).card := card_image_le.trans (card_le_card sub)
  have := (collision hn hm a b f).1
  omega

lemma parity (hn : 0 < N) (hm : 3 ≤ M) (a : N ≤ M) (b : M < 2 * N)
    (he : Even M) : ¬ Free V M ∨ M.totient - 2 * (V.filter Odd).card ≤ K N V M := by
  by_cases f : Free V M
  · right
    simpa only [eligible, Nat.coprime_two_right] using divisor_wall hn hm a b f (even_iff_two_dvd.mp he)
  · exact Or.inl f

lemma wall_sum (hn : 3 ≤ N) (V : Finset ℕ) (d : ℕ) :
    (∑ M ∈ Ico N (2 * N) with d ∣ M ∧ Free V M, (M.totient - 2 * (eligible V d).card)) ≤
      ∑ M ∈ Ico N (2 * N), K N V M := by
  rw [sum_filter]
  apply sum_le_sum
  intro M hM
  obtain ⟨a, b⟩ := mem_Ico.mp hM
  split
  · next e => exact divisor_wall (by omega) (by omega) a b e.2 e.1
  · omega
