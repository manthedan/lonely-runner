module

public import CoprimeOdd.WaveThirdsRestore

/-! At index three, an extra label gives two opposite families of
differences. They avoid one another and the original difference set. -/

@[expose] public section
namespace CoprimeOdd.ThirdsSplit
open Finset
open scoped Pointwise

variable {n : ℕ} [NeZero n] {A S B T U : Finset (ZMod n)}

lemma extra_nine (hd : 9 ∣ n) (h3 : 3 ∣ n) (hf : Free A)
    (hs : ∀ x ∈ S, x ∈ A ∧ ZMod.castHom h3 (ZMod 3) x = 0)
    (hb : ∀ x ∈ B, x ∈ A ∧ ZMod.castHom h3 (ZMod 3) x = 1)
    (ht : #T = n/3) (hS : S ⊆ T) (hD : B - B ⊆ T)
    (hu : U.Nonempty) (hU : U ⊆ B)
    (hk : 100*#B ≤ 100*#U + 8*(n/3))
    (htrim : 100*#(S ∩ (U-U)) ≤ 8*(n/3))
    (hcost : 5*budget n ≤ 3*(n/3))
    (he : U - U = univ.filter fun x => ZMod.castHom hd (ZMod 9) x = 0) :
    5*(#S+2*#B) ≤ 7*(n/3) := by
  let f := ZMod.castHom hd (ZMod 9)
  obtain ⟨x,hx⟩ := hu
  have hu' (y : ZMod n) (hy : y ∈ U) : f y = f x := by
    have h : y-x ∈ U-U := mem_sub.mpr ⟨_,hy,_,hx,rfl⟩
    rw [he] at h
    exact sub_eq_zero.mp (by rw [← map_sub]; exact (mem_filter.mp h).2)
  have hUT : U-U ⊆ T := by
    intro z hz
    obtain ⟨a,ha,b,hb,rfl⟩ := mem_sub.mp hz
    exact hD (mem_sub.mpr ⟨_,hU ha,_,hU hb,rfl⟩)
  have size : #(U-U) = n/9 := by rw [he,card_cast_fiber]
  have h₀ (z) (hz : z ∈ U-U) : f z = 0 := by
    rw [he] at hz
    exact (mem_filter.mp hz).2
  by_cases hall : ∀ y ∈ B, f y = f x
  · have cap (V : Finset (ZMod n)) (hv : ∀ y ∈ V, f y = f x) : #V ≤ n/9 := by
      rw [← card_cast_fiber hd (f x)]
      exact card_le_card fun y hy => mem_filter.mpr ⟨mem_univ _,hv y hy⟩
    have h₁ := card_le_card (union_subset hS hUT)
    have h₂ := card_union_add_card_inter S (U-U)
    have h₃ := cap B hall
    rcases (S ∩ (U-U)).eq_empty_or_nonempty with h|⟨z,hz⟩
    · rw [h,card_empty] at h₂
      omega
    obtain ⟨hz,hz'⟩ := mem_inter.mp hz
    let V := B.image (· + z)
    have hc : #V = #B := card_image_of_injective _ (add_left_injective z)
    have hv : #(B ∪ V) ≤ n/9 := by
      apply cap
      intro y hy
      rcases mem_union.mp hy with hy|hy
      · exact hall y hy
      obtain ⟨a,ha,rfl⟩ := mem_image.mp hy
      rw [map_add,hall _ ha,h₀ _ hz',add_zero]
    have hi : 3 * #(B ∩ V) ≤ budget n := by
      refine hit_nine hd (r := f x) (fun y hy => hall y (mem_inter.mp hy).1) ?_
      intro y hy
      obtain ⟨hy,hy'⟩ := mem_inter.mp hy
      obtain ⟨a,ha,rfl⟩ := mem_image.mp hy'
      obtain ⟨p,hp,_,_,hpy⟩ := prime_obstruction h3 hf (hb _ ha).1
        (hs _ hz).1 (hb _ hy).1 (hb _ ha).2
      exact ⟨p,hp,hpy⟩
    have := card_union_add_card_inter B V
    omega
  push Not at hall
  obtain ⟨y,hy,hny⟩ := hall
  let V := U.image (· - y)
  let W := U.image (y - ·)
  have hc : #V = #U := card_image_of_injective _ sub_left_injective
  have hc' : #W = #U := card_image_of_injective _ sub_right_injective
  have hV : V ⊆ B-B := by
    intro z hz
    obtain ⟨a,ha,rfl⟩ := mem_image.mp hz
    exact mem_sub.mpr ⟨_,hU ha,_,hy,rfl⟩
  have hW : W ⊆ B-B := by
    intro z hz
    obtain ⟨a,ha,rfl⟩ := mem_image.mp hz
    exact mem_sub.mpr ⟨_,hy,_,hU ha,rfl⟩
  let t := f x - f y
  have ht' : t ≠ 0 := sub_ne_zero.mpr hny.symm
  have hn : t ≠ -t := (by decide : ∀ z : ZMod 9, z ≠ 0 → z ≠ -z) t ht'
  have fv (z) (hz : z ∈ V) : f z = t := by
    obtain ⟨a,ha,rfl⟩ := mem_image.mp hz
    rw [map_sub,hu' _ ha]
  have fw (z) (hz : z ∈ W) : f z = -t := by
    obtain ⟨a,ha,rfl⟩ := mem_image.mp hz
    unfold t
    rw [map_sub,hu' _ ha,neg_sub]
  have hdis : Disjoint (U-U) (V ∪ W) := by
    refine disjoint_left.mpr fun z hz hz' => ?_
    rcases mem_union.mp hz' with h|h
    · exact ht' ((fv _ h).symm.trans (h₀ _ hz))
    exact neg_ne_zero.mpr ht' ((fw _ h).symm.trans (h₀ _ hz))
  have hdis' : Disjoint V W := disjoint_left.mpr fun z hv hw =>
    hn ((fv z hv).symm.trans (fw z hw))
  have hit {D : Finset (ZMod n)} {r : ZMod 9} (h : D ⊆ B-B) (hr : ∀ z ∈ D, f z = r) :
      3 * #(S ∩ D) ≤ budget n := by
    refine hit_nine hd (r := r) (fun z hz => hr _ (mem_inter.mp hz).2) ?_
    intro z hz
    obtain ⟨hz,hd⟩ := mem_inter.mp hz
    obtain ⟨a,ha,b,hb',rfl⟩ := mem_sub.mp (h hd)
    obtain ⟨p,hp,_,hpz,_⟩ := prime_obstruction h3 hf (hb _ hb').1
      (hs _ hz).1 (by rw [add_sub_cancel]; exact (hb _ ha).1) (hb _ hb').2
    exact ⟨p,hp,hpz⟩
  have htot := card_le_card (union_subset hS (union_subset hUT
    (union_subset (hV.trans hD) (hW.trans hD))))
  have hsum := card_union_add_card_inter S ((U-U) ∪ (V ∪ W))
  rw [card_union_of_disjoint hdis,card_union_of_disjoint hdis'] at hsum
  have hbound : #(S ∩ ((U-U) ∪ (V ∪ W))) ≤ #(S ∩ (U-U)) + (#(S ∩ V) + #(S ∩ W)) := by
    rw [inter_union_distrib_left,inter_union_distrib_left]
    exact (card_union_le ..).trans (Nat.add_le_add_left (card_union_le ..) _)
  have := hit hV fv
  have := hit hW fw
  omega

end CoprimeOdd.ThirdsSplit
