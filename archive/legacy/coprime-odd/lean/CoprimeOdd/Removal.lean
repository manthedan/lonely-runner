module

public import CoprimeOdd.Definitions
public import CoprimeOdd.UniformRemovalProof

/-! # Symmetric removal in the cyclic group

The graph argument uses positive labels. Remove zero first and make
the three deletion sets common and symmetric on return to the group.
-/

@[expose] public section

namespace CoprimeOdd
open Finset

variable {n : ℕ} [NeZero n] {A : Finset (ZMod n)}

private lemma positive_labels (hs : Symmetric A) :
    PositiveSymmetric n ((A.erase 0).image ZMod.val) := by
  intro v hv
  obtain ⟨x,hx,rfl⟩ := mem_image.mp hv
  obtain ⟨hx0,hxA⟩ := mem_erase.mp hx
  let : NeZero x := ⟨hx0⟩
  exact ⟨ZMod.val_pos.mpr hx0, x.val_lt,
    mem_image.mpr ⟨-x, mem_erase.mpr ⟨neg_ne_zero.mpr hx0,hs x hxA⟩,
      ZMod.val_neg_of_ne_zero x⟩⟩

private lemma tested_count (A : Finset (ZMod n)) :
    #(testedPairs n n ((A.erase 0).image ZMod.val)) ≤ #(triples A) := by
  let f : ZMod n × ZMod n → ℕ × ℕ := fun t => (t.1.val,t.2.val)
  suffices testedPairs n n ((A.erase 0).image ZMod.val) ⊆ (triples A).image f from
    (card_le_card this).trans card_image_le
  rintro ⟨v,w⟩ hvw
  obtain ⟨⟨hv,hw⟩,hs,hc⟩ := mem_testedPairs.mp hvw
  obtain ⟨x,hx,rfl⟩ := mem_image.mp hv
  obtain ⟨y,hy,rfl⟩ := mem_image.mp hw
  rw [← ZMod.val_add] at hs
  obtain ⟨z,hz,he⟩ := mem_image.mp hs
  obtain rfl := ZMod.val_injective n he
  refine mem_image.mpr ⟨(x,y),mem_filter.mpr ⟨mem_product.mpr
    ⟨(mem_erase.mp hx).2, (mem_erase.mp hy).2⟩, ?_⟩,rfl⟩
  exact ⟨(mem_erase.mp hz).2,hc⟩

private lemma common_deletions (D : Fin 3 → Finset ℕ) :
    ∃ F : Finset (ZMod n), Symmetric F ∧ 0 ∈ F ∧
      (∀ i : Fin 3, ∀ x : ZMod n, x.val ∈ D i → x ∈ F) ∧
      #F ≤ 2 * (#(D 0) + #(D 1) + #(D 2)) + 1 := by
  let E := D 0 ∪ D 1 ∪ D 2
  let U := E.image (Nat.cast : ℕ → ZMod n)
  refine ⟨insert 0 (U ∪ U.image Neg.neg),?_,mem_insert_self ..,?_,?_⟩
  · intro x hx
    rcases mem_insert.mp hx with rfl | hx
    · simp
    apply mem_insert_of_mem
    rcases mem_union.mp hx with hu | hu
    · exact mem_union_right _ (mem_image_of_mem _ hu)
    obtain ⟨y,hy,rfl⟩ := mem_image.mp hu
    rw [neg_neg]
    exact mem_union_left _ hy
  · intro i x hx
    have he : x.val ∈ E := by
      fin_cases i
      · exact mem_union_left _ (mem_union_left _ hx)
      · exact mem_union_left _ (mem_union_right _ hx)
      · exact mem_union_right _ hx
    exact mem_insert_of_mem (mem_union_left _ (mem_image.mpr ⟨x.val,he,by simp⟩))
  · have he : #E ≤ #(D 0) + #(D 1) + #(D 2) :=
      (card_union_le ..).trans (Nat.add_le_add_right (card_union_le ..) _)
    have hu : #U ≤ #E := card_image_le
    have h := card_union_le U (U.image Neg.neg)
    have hi : #(U.image Neg.neg) ≤ #U := card_image_le
    exact (card_insert_le ..).trans (by omega)

/-- A common symmetric deletion eliminates all primitive sums. -/
theorem removal (ε : ℝ) (he : 0 < ε) :
    ∃ δ : ℝ, 0 < δ ∧ ∃ N : ℕ, ∀ (n : ℕ) [NeZero n], N ≤ n →
      ∀ A : Finset (ZMod n), Symmetric A → ((triples A).card : ℝ) < δ * n^2 →
        ∃ B ⊆ A, Symmetric B ∧ Free B ∧ ((A \ B).card : ℝ) ≤ ε * n := by
  obtain ⟨_,δ,hδ,hr⟩ := uniformRemoval (ε/12) (by positivity)
  obtain ⟨N,hN⟩ := exists_nat_ge (2/ε)
  refine ⟨δ,hδ,N,?_⟩
  intro n inst hn A hs hc
  obtain ⟨D,hD,hgood⟩ := hr n n (NeZero.pos n) dvd_rfl _ (positive_labels hs)
    ((Nat.cast_le.mpr (tested_count A)).trans_lt hc)
  obtain ⟨F,hF,h0,hdel,hsize⟩ := common_deletions (n := n) D
  refine ⟨A \ F,sdiff_subset,?_,?_,?_⟩
  · intro x hx
    obtain ⟨ha,hf⟩ := mem_sdiff.mp hx
    exact mem_sdiff.mpr ⟨hs x ha,fun h => hf (by simpa using hF _ h)⟩
  · have retain (i : Fin 3) (x : ZMod n) (hx : x ∈ A \ F) :
        x.val ∈ (A.erase 0).image ZMod.val \ D i := by
      obtain ⟨ha,hf⟩ := mem_sdiff.mp hx
      have hx0 : x ≠ 0 := by rintro rfl; exact hf h0
      exact mem_sdiff.mpr ⟨mem_image_of_mem _ (mem_erase.mpr ⟨hx0,ha⟩),
        fun hd => hf (hdel i x hd)⟩
    intro x hx y hy hxy
    obtain ⟨p,hp,_,hpn,hpx,hpy⟩ := hgood _ (retain 0 x hx) _ (retain 1 y hy)
      (by rw [← ZMod.val_add]; exact retain 2 _ hxy)
    exact Nat.not_coprime_of_dvd_of_dvd hp.one_lt (Nat.dvd_gcd hpx hpy) hpn
  · have hsub : A \ (A \ F) ⊆ F := by grind
    have h := Nat.cast_le (α := ℝ) |>.mpr ((card_le_card hsub).trans hsize)
    have hn' := (div_le_iff₀ he).mp (hN.trans (Nat.cast_le.mpr hn))
    push_cast at h
    linarith [hD 0,hD 1,hD 2]

end CoprimeOdd
