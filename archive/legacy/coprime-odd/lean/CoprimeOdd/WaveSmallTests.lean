module

public import CoprimeOdd.WaveSmallTriangle

/-! With a minimal set of tested primes, each prime has a witness
triple avoiding all other tests. The translate intersections for
these other tests share a single budget. -/

@[expose] public section
namespace CoprimeOdd.Tests
open Finset Five SmallCycle
open scoped Pointwise

variable {n p : ℕ} [NeZero n] [NeZero p] {A : Finset (ZMod n)}
  {R : Finset ℕ}

def Blocks (A : Finset (ZMod n)) (S : Finset ℕ) : Prop :=
  ∀ x ∈ A, ∀ y ∈ A, x+y ∈ A → ∃ q ∈ S, q ∣ x.val ∧ q ∣ y.val

def cost (n p : ℕ) (R : Finset ℕ) := ∑ q ∈ R, n/p/q

lemma count (hp : p.Prime) (hd : p ∣ n) (hr : R ⊆ n.primeFactors.erase p)
    (i : ZMod p) {Y : Finset (ZMod n)}
    (hs : ∀ y ∈ Y, ZMod.castHom hd (ZMod p) y = i)
    (h : ∀ y ∈ Y, ∃ q ∈ R, q ∣ y.val) : #Y ≤ cost n p R := by
  let F := fun q : ℕ => Y.filter fun y => q ∣ y.val
  have hsub : Y ⊆ R.biUnion F := by
    intro y hy
    obtain ⟨q,hq,hqy⟩ := h _ hy
    exact mem_biUnion.mpr ⟨q,hq,mem_filter.mpr ⟨hy,hqy⟩⟩
  refine ((card_le_card hsub).trans card_biUnion_le).trans (sum_le_sum ?_)
  intro q hq
  obtain ⟨hne,hqm⟩ := mem_erase.mp (hr hq)
  obtain ⟨hqp,hqd,_⟩ := Nat.mem_primeFactors.mp hqm
  have : NeZero q := ⟨hqp.ne_zero⟩
  refine (card_le_card ?_).trans (double_row_card hp hd hqp hqd hne i 0)
  intro y hy
  obtain ⟨hy,he⟩ := mem_filter.mp hy
  exact mem_filter.mpr ⟨mem_filter.mpr ⟨mem_univ _,hs _ hy⟩,(cast_zero hqd y).mpr he⟩

lemma blocked (hd : p ∣ n) (hb : Blocks A (insert p R)) {i : ZMod p}
    (hi : i ≠ 0) {x y : ZMod n} (hx : x ∈ row hd A i) (hy : y ∈ A) (hz : x+y ∈ A) :
    ∃ q ∈ R, q ∣ x.val ∧ q ∣ y.val := by
  obtain ⟨hx,he⟩ := mem_filter.mp hx
  obtain ⟨q,hq,hu,hv⟩ := hb x hx y hy hz
  exact ⟨q,(mem_insert.mp hq).resolve_left (by
    rintro rfl
    exact hi (he.symm.trans ((cast_zero hd _).mpr hu))),hu,hv⟩

lemma overlaps (hp : p.Prime) (hd : p ∣ n) (hr : R ⊆ n.primeFactors.erase p)
    (hb : Blocks A (insert p R)) {i : ZMod p} (hi : i ≠ 0)
    {u : ZMod n} (hu : u ∈ A) :
    #((row hd A i).filter fun x => x+u ∈ row hd A i) ≤
      cost n p (R.filter fun q => q ∣ u.val) := by
  apply count hp hd ((filter_subset ..).trans hr) i
    (fun _ h => (mem_filter.mp (mem_filter.mp h).1).2)
  intro x hx
  obtain ⟨h₁,h₂⟩ := mem_filter.mp hx
  obtain ⟨q,hq,hxq,huq⟩ := blocked hd hb hi h₁ hu (mem_filter.mp h₂).1
  exact ⟨q,mem_filter.mpr ⟨hq,huq⟩,hxq⟩

private lemma packed {G : Type*} [AddCommGroup G] [DecidableEq G]
    {B T : Finset G} {x y : G} (hs : B ⊆ T)
    (hx : ∀ b ∈ B, b+x ∈ T) (hz : ∀ b ∈ B, b+(x+y) ∈ T) :
    3 * #B ≤ #T + #(B.filter fun b => b+x ∈ B) +
      #(B.filter fun b => b+y ∈ B) + #(B.filter fun b => b+(x+y) ∈ B) := by
  let D := fun u : G => B.image (· + u)
  have dc (u : G) : #(D u) = #B := card_image_of_injective _ (add_left_injective u)
  have hit (u : G) : #(B ∩ D u) ≤ #(B.filter fun b => b+u ∈ B) := by
    apply card_le_card_of_injOn (· - u) _ sub_left_injective.injOn
    intro a ha
    obtain ⟨ha,h⟩ := mem_inter.mp ha
    obtain ⟨b,hb,rfl⟩ := mem_image.mp h
    simp only [add_sub_cancel_right]
    exact mem_filter.mpr ⟨hb,ha⟩
  have h₁ : #(D x ∩ D (x+y)) ≤ #(B.filter fun b => b+y ∈ B) := by
    apply card_le_card_of_injOn (· - (x+y)) _ sub_left_injective.injOn
    intro a ha
    obtain ⟨ha,h⟩ := mem_inter.mp ha
    obtain ⟨b,hb,rfl⟩ := mem_image.mp h
    obtain ⟨c,hc,he⟩ := mem_image.mp ha
    simp only [add_sub_cancel_right]
    rw [add_comm x y,← add_assoc] at he
    exact mem_filter.mpr ⟨hb,add_right_cancel he ▸ hc⟩
  have h₂ : #((B ∪ D x) ∩ D (x+y)) ≤ #(B ∩ D (x+y)) + #(D x ∩ D (x+y)) := by
    rw [union_inter_distrib_right]
    exact card_union_le ..
  have h₃ := card_le_card (union_subset (union_subset hs
    (show D x ⊆ T from image_subset_iff.mpr hx))
    (show D (x+y) ⊆ T from image_subset_iff.mpr hz))
  have := hit x
  have := hit (x+y)
  have := dc x
  have := dc (x+y)
  have := card_union_add_card_inter B (D x)
  have := card_union_add_card_inter (B ∪ D x) (D (x+y))
  omega

lemma triangle (hp : p.Prime) (hd : p ∣ n) (hr : R ⊆ n.primeFactors.erase p)
    (hb : Blocks A (insert p R)) {i : ZMod p} (hi : i ≠ 0) {x y : ZMod n}
    (hx : x ∈ row hd A 0) (hy : y ∈ row hd A 0) (hz : x+y ∈ A)
    (ht : ∀ q ∈ R, q ∣ x.val → ¬q ∣ y.val) :
    3 * #(row hd A i) ≤ n/p + cost n p R := by
  let T := univ.filter fun u => ZMod.castHom hd (ZMod p) u = i
  have h := packed (x := x) (y := y) (show row hd A i ⊆ T from
    filter_subset_filter _ (subset_univ _))
    (fun _ h => mem_filter.mpr ⟨mem_univ _,by
      rw [map_add,(mem_filter.mp h).2,(mem_filter.mp hx).2,add_zero]⟩)
    (fun _ h => mem_filter.mpr ⟨mem_univ _,by
      rw [map_add,map_add,(mem_filter.mp h).2,(mem_filter.mp hx).2,
        (mem_filter.mp hy).2,zero_add,add_zero]⟩)
  have hh : cost n p (R.filter fun q => q ∣ x.val) +
      cost n p (R.filter fun q => q ∣ y.val) +
      cost n p (R.filter fun q => q ∣ (x+y).val) ≤ cost n p R := by
    unfold cost
    rw [sum_filter,sum_filter,sum_filter,← sum_add_distrib,← sum_add_distrib]
    apply sum_le_sum
    intro q hq
    have hqd := Nat.dvd_of_mem_primeFactors (mem_erase.mp (hr hq)).2
    have ht' := ht q hq
    simp only [ZMod.val_add,Nat.dvd_mod_iff hqd]
    split <;> split <;> split <;> first | omega | grind [Nat.dvd_add_left, Nat.dvd_add_right]
  have := overlaps hp hd hr hb hi (mem_filter.mp hx).1
  have := overlaps hp hd hr hb hi (mem_filter.mp hy).1
  have := overlaps hp hd hr hb hi hz
  have : #T = n/p := card_cast_fiber hd _
  omega

lemma zero (hp : p.Prime) (hd : p ∣ n) (hr : R ⊆ n.primeFactors.erase p)
    (hb : Blocks A (insert p R)) {i : ZMod p} (hi : i ≠ 0)
    (h : 3 * #(row hd A i) ≤ n/p + cost n p R) :
    #(row hd A 0) + 2 * #(row hd A i) ≤ n/p +
      max (2 * cost n p R) ((n/p)/(n/p).minFac) := by
  let T := univ.filter fun u => ZMod.castHom hd (ZMod p) u = 0
  let B := row hd A i
  have ht : #T = n/p := card_cast_fiber hd _
  have hs : row hd A 0 ⊆ T := filter_subset_filter _ (subset_univ _)
  have hD : B-B ⊆ T := by
    intro z hz
    obtain ⟨u,hu,v,hv,rfl⟩ := mem_sub.mp hz
    exact mem_filter.mpr ⟨mem_univ _,by
      rw [map_sub,(mem_filter.mp hu).2,(mem_filter.mp hv).2,sub_self]⟩
  change _ + 2 * #B ≤ _
  rw [← ht]
  rcases B.eq_empty_or_nonempty with he|hB
  · rw [he,card_empty,mul_zero,add_zero]
    exact (card_le_card hs).trans (Nat.le_add_right ..)
  refine three_count hs hD (difference_size hB ?_ hD) ?_ ?_ ?_
  · intro u hu v hv
    exact mem_filter.mpr ⟨mem_univ _,by
      rw [map_add,(mem_filter.mp hu).2,(mem_filter.mp hv).2,zero_add]⟩
  · apply count hp hd hr 0 (fun _ h => (mem_filter.mp (mem_inter.mp h).1).2)
    intro z hz
    obtain ⟨ha,hd'⟩ := mem_inter.mp hz
    obtain ⟨u,hu,v,hv,rfl⟩ := mem_sub.mp hd'
    obtain ⟨q,hq,_,he⟩ := blocked hd hb hi hv (mem_filter.mp ha).1
      (by rw [add_sub_cancel]; exact (mem_filter.mp hu).1)
    exact ⟨q,hq,he⟩
  · intro z hz
    refine (overlaps hp hd hr hb hi (mem_filter.mp hz).1).trans ?_
    exact sum_le_sum_of_subset (filter_subset ..)
  · unfold B
    omega

end CoprimeOdd.Tests
