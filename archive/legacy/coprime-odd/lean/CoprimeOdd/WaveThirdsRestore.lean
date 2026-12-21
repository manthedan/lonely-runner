module

public import CoprimeOdd.WaveThirdsPeriod

/-!
# Restoring the deleted labels at index three

A nearly full class modulo nine has too many primitive partners to
allow an occupied difference in the zero class. An extra label outside
the class would then exclude a second, disjoint family of differences.
-/

@[expose] public section
namespace CoprimeOdd.ThirdsSplit
open Finset
open scoped Pointwise

variable {n : ℕ} [NeZero n] {A S B T U : Finset (ZMod n)}

lemma hit_nine (hd : 9 ∣ n) {r : ZMod 9}
    (hr : ∀ x ∈ U, ZMod.castHom hd (ZMod 9) x = r)
    (he : ∀ x ∈ U, ∃ p ∈ other n, p ∣ x.val) :
    3 * #U ≤ budget n := by
  have sub : U ⊆ (other n).biUnion (fun p => U ∩ hits n p) := by
    intro x hx
    obtain ⟨p,hp,hpx⟩ := he x hx
    exact mem_biUnion.mpr ⟨p,hp,mem_inter.mpr ⟨hx,mem_filter.mpr ⟨mem_univ _,hpx⟩⟩⟩
  refine (Nat.mul_le_mul_left 3 ((card_le_card sub).trans card_biUnion_le)).trans ?_
  rw [mul_sum]
  apply sum_le_sum
  intro p hp
  obtain ⟨hpp,hpn,hcp⟩ := other_info hp
  have hc : Nat.Coprime 9 p := hcp.pow_left 2
  have hd' := hc.mul_dvd_of_dvd_of_dvd hd hpn
  have : NeZero p := ⟨hpp.ne_zero⟩
  have hU : #(U ∩ hits n p) ≤ n/(9*p) := by
    rcases (U ∩ hits n p).eq_empty_or_nonempty with hh|⟨y,hy⟩
    · simp [hh]
    rw [← card_cast_fiber hd' 0]
    apply card_le_card_of_injOn (fun x => x-y) _ (fun _ _ _ _ h => sub_left_inj.mp h)
    intro x hx
    obtain ⟨hx,hpx⟩ := mem_inter.mp hx
    obtain ⟨hy,hpy⟩ := mem_inter.mp hy
    refine mem_filter.mpr ⟨mem_univ _,?_⟩
    rw [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff]
    apply hc.mul_dvd_of_dvd_of_dvd
    · have h : ZMod.castHom hd (ZMod 9) (x-y) = 0 := by rw [map_sub,hr _ hx,hr _ hy,sub_self]
      rwa [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff] at h
    · rw [← ZMod.natCast_eq_zero_iff, ZMod.natCast_val, ZMod.cast_sub hpn,
        ZMod.cast_eq_val, ZMod.cast_eq_val, (ZMod.natCast_eq_zero_iff _ _).mpr (mem_filter.mp hpx).2,
        (ZMod.natCast_eq_zero_iff _ _).mpr (mem_filter.mp hpy).2,sub_self]
  rw [show 9*p = 3*p*3 by ring,← Nat.div_div_eq_div_mul] at hU
  omega

lemma restore_nine {a b : ℕ} (hd : 9 ∣ n) (h3 : 3 ∣ n) (hf : Free A)
    (hs : ∀ x ∈ S, x ∈ A ∧ ZMod.castHom h3 (ZMod 3) x = 0)
    (hb : ∀ x ∈ B, x ∈ A ∧ ZMod.castHom h3 (ZMod 3) x = 1)
    (ht : #T = n/3) (hS : S ⊆ T) (hD : B - B ⊆ T)
    (hu : U.Nonempty) (hU : U ⊆ B) (hk : #B ≤ #U + b)
    (htrim : #S + n/9 ≤ n/3 + a)
    (hbound : n/3 + a + 2*b + budget n / 3 ≤ bound n)
    (h9 : n/3 + n/9 ≤ bound n)
    (he : U - U = univ.filter fun x => ZMod.castHom hd (ZMod 9) x = 0) :
    #S + 2 * #B ≤ bound n := by
  let f := ZMod.castHom hd (ZMod 9)
  obtain ⟨x,hx⟩ := hu
  have hu' (y : ZMod n) (hy : y ∈ U) : f y = f x := by
    have ht : y-x ∈ U-U := mem_sub.mpr ⟨_,hy,_,hx,rfl⟩
    rw [he] at ht
    exact sub_eq_zero.mp (by rw [← map_sub]; exact (mem_filter.mp ht).2)
  have cap (V : Finset (ZMod n)) (hv : ∀ y ∈ V, f y = f x) : #V ≤ n/9 := by
    rw [← card_cast_fiber hd (f x)]
    exact card_le_card fun y hy => mem_filter.mpr ⟨mem_univ _,hv y hy⟩
  have hcap := cap U hu'
  have hUT : U-U ⊆ T := by
    intro z hz
    obtain ⟨a,ha,b,hb,rfl⟩ := mem_sub.mp hz
    exact hD (mem_sub.mpr ⟨_,hU ha,_,hU hb,rfl⟩)
  have size : #(U-U) = n/9 := by rw [he,card_cast_fiber]
  by_contra! bad
  have disj : Disjoint S (U-U) := by
    refine disjoint_left.mpr fun z hz hz' => ?_
    rw [he] at hz'
    have hz0 : f z = 0 := (mem_filter.mp hz').2
    let V := U.image (· + z)
    have hc : #V = #U := card_image_of_injective _ (add_left_injective z)
    have hv : #(U ∪ V) ≤ n/9 := by
      apply cap
      intro y hy
      rcases mem_union.mp hy with hy|hy
      · exact hu' y hy
      obtain ⟨a,ha,rfl⟩ := mem_image.mp hy
      rw [map_add,hu' _ ha,hz0,add_zero]
    have hi : 3 * #(U ∩ V) ≤ budget n := by
      refine hit_nine hd (r := f x) (fun y hy => hu' y (mem_inter.mp hy).1) ?_
      intro y hy
      obtain ⟨hy,hy'⟩ := mem_inter.mp hy
      obtain ⟨a,ha,rfl⟩ := mem_image.mp hy'
      obtain ⟨p,hp,_,_,hpy⟩ := prime_obstruction h3 hf (hb _ (hU ha)).1
        (hs _ hz).1 (hb _ (hU hy)).1 (hb _ (hU ha)).2
      exact ⟨p,hp,hpy⟩
    have := card_union_add_card_inter U V
    have := card_le_card hS
    omega
  have sizeS := card_le_card (union_subset hS hUT)
  rw [card_union_of_disjoint disj,size] at sizeS
  by_cases hall : ∀ y ∈ B, f y = f x
  · have := cap B hall
    omega
  push Not at hall
  obtain ⟨y,hy,hny⟩ := hall
  let V := U.image (· - y)
  have hc : #V = #U := card_image_of_injective _ sub_left_injective
  have hVT : V ⊆ T := by
    intro z hz
    obtain ⟨a,ha,rfl⟩ := mem_image.mp hz
    exact hD (mem_sub.mpr ⟨_,hU ha,_,hy,rfl⟩)
  have hdis : Disjoint (U-U) V := by
    refine disjoint_left.mpr fun z hz hz' => ?_
    obtain ⟨a,ha,rfl⟩ := mem_image.mp hz'
    rw [he] at hz
    apply hny
    exact (sub_eq_zero.mp (by rw [← hu' _ ha,← map_sub]; exact (mem_filter.mp hz).2 :
      f x - f y = 0)).symm
  have hi : 3 * #(S ∩ V) ≤ budget n := by
    refine hit_nine hd (r := f x - f y) ?_ ?_
    · intro z hz
      obtain ⟨a,ha,rfl⟩ := mem_image.mp (mem_inter.mp hz).2
      exact (map_sub f _ _).trans (congrArg (· - f y) (hu' _ ha))
    intro z hz
    obtain ⟨hz,hz'⟩ := mem_inter.mp hz
    obtain ⟨a,ha,rfl⟩ := mem_image.mp hz'
    obtain ⟨p,hp,_,hpz,_⟩ := prime_obstruction h3 hf (hb _ hy).1
      (hs _ hz).1 (by rw [add_sub_cancel]; exact (hb _ (hU ha)).1) (hb _ hy).2
    exact ⟨p,hp,hpz⟩
  have htotal := card_le_card (union_subset hUT (union_subset hS hVT))
  rw [card_union_of_disjoint (disjoint_union_right.mpr ⟨disj.symm,hdis⟩),size] at htotal
  have := card_union_add_card_inter S V
  omega

end CoprimeOdd.ThirdsSplit
