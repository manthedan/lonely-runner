module

public import CoprimeOdd.WaveAwayPacking

/-! A coset outside three saturated translates meets the original
packing only in translates of a single exceptional fiber. -/

@[expose] public section
namespace CoprimeOdd.Away
open Finset Kneser
open scoped Pointwise

variable {G : Type} [AddCommGroup G] [DecidableEq G] [Fintype G]
    {D B C T : Finset G} {q : ℕ} [Fact q.Prime] {x y : G}

private lemma small_fiber (f : G →+ ZMod q) {u : G} (hu : u ∈ period D) (hfu : f u ≠ 0)
    (t : G) (K : Finset G) (he : K = {t} + period D) (a : ZMod q) :
    q * #(K.filter fun b => f b = a) ≤ #K := by
  let g (v : ZMod q × G) := v.2 + v.1.val • u
  nth_rw 1 [← ZMod.card q]
  rw [← card_univ,← card_product]
  apply card_le_card_of_injOn g
  · rintro ⟨i,z⟩ h
    have hz := (mem_filter.mp (mem_product.mp h).2).1
    change g (i,z) ∈ K
    rw [he,in_coset] at hz ⊢
    have hm (k : ℕ) : k • u ∈ period D := by
      induction k with
      | zero => rw [zero_smul]; exact zero_period _
      | succ k ih => rw [succ_nsmul]; exact period_add ih hu
    change z + i.val • u - t ∈ period D
    rw [add_sub_right_comm]
    exact period_add hz (hm _)
  · rintro ⟨i,z⟩ hz ⟨j,w⟩ hw h
    have hz' := (mem_filter.mp (mem_product.mp hz).2).2
    have hw' := (mem_filter.mp (mem_product.mp hw).2).2
    change z + i.val • u = w + j.val • u at h
    have h' := congrArg f h
    rw [map_add,map_add,hz',hw',map_nsmul,map_nsmul,nsmul_eq_mul,nsmul_eq_mul,
      ZMod.natCast_zmod_val,ZMod.natCast_zmod_val] at h'
    have hij := mul_right_cancel₀ hfu (add_left_cancel h')
    subst j
    rw [add_right_cancel h]

lemma coset_hits (f : G →+ ZMod q) (hq : 7 ≤ q)
    (fx : f x ≠ 0) (fy : f y ≠ 0) (fz : f (x+y) ≠ 0)
    (hbc : ∀ b ∈ B, b ∉ C → f b = 0)
    (t : G) (K : Finset G) (he : K = {t} + period D)
    (hh : ∀ b ∈ K ∩ (B ∪ (B+{x}) ∪ (B+{x+y})), ∃ c ∈ B \ C, ∃ a ∈ ({0,x,x+y} : Finset G), b = c+a) :
    #(K ∩ (B ∪ (B+{x}) ∪ (B+{x+y}))) ≤ #(B \ C) ∨
    2 * #(K ∩ (B ∪ (B+{x}) ∪ (B+{x+y}))) ≤ #K := by
  let W := K ∩ (B ∪ (B+{x}) ∪ (B+{x+y}))
  have h0 (c : G) (hc : c ∈ B \ C) : f c = 0 :=
    hbc c (mem_sdiff.mp hc).1 (mem_sdiff.mp hc).2
  by_cases hu : ∃ u ∈ period D, f u ≠ 0
  · right
    obtain ⟨u,hu,hfu⟩ := hu
    let F := fun a : G => K.filter fun b => f b = f a
    have hs : W ⊆ F 0 ∪ F x ∪ F (x+y) := by
      intro b hb
      obtain ⟨c,hc,a,ha,h⟩ := hh _ hb
      have hm : b ∈ F a := mem_filter.mpr ⟨(mem_inter.mp hb).1,by rw [h,map_add,h0 c hc,zero_add]⟩
      simp only [mem_insert,mem_singleton] at ha
      rcases ha with rfl|rfl|rfl <;> simp only [mem_union] <;> tauto
    have hF (a : G) : 7 * #(F a) ≤ #K :=
      (Nat.mul_le_mul_right _ hq).trans (small_fiber f hu hfu t K he (f a))
    have := (card_le_card hs).trans (card_union_le ..)
    have := card_union_le (F 0) (F x)
    have := hF 0
    have := hF x
    have := hF (x+y)
    change 2 * #W ≤ #K
    omega
  left
  push Not at hu
  have one (a b : G) (ha : a ∈ ({0,x,x+y} : Finset G))
      (hb : b ∈ ({0,x,x+y} : Finset G)) (hab : f a = f b) : a = b := by
    have hne : f x ≠ f (x+y) := by rw [map_add]; simpa
    simp only [mem_insert,mem_singleton] at ha hb
    rcases ha with rfl|rfl|rfl <;> rcases hb with rfl|rfl|rfl <;>
      try simp only [map_zero] at hab
    all_goals first | rfl | exact False.elim (by tauto)
  have fixed (b : G) (hb : b ∈ W) (c a : G) (hc : c ∈ B \ C) (h : b = c+a) : f a = f t := by
    have hp := (mem_inter.mp hb).1
    rw [he,in_coset] at hp
    have hv := hu _ hp
    rw [map_sub,sub_eq_zero,h,map_add,h0 c hc,zero_add] at hv
    exact hv
  rcases W.eq_empty_or_nonempty with h|⟨b,hb⟩
  · change #W ≤ _
    simp [h]
  obtain ⟨c,hc,a,ha,h⟩ := hh _ hb
  rw [← card_add_singleton (B \ C) a]
  apply card_le_card
  intro b' hb'
  obtain ⟨c',hc',a',ha',h'⟩ := hh _ hb'
  have hq' := one a' a ha' ha ((fixed _ hb' _ _ hc' h').trans (fixed _ hb _ _ hc h).symm)
  exact mem_add.mpr ⟨_,hc',a,mem_singleton_self _,by rw [h',hq']⟩

/-- The period of a large packing restricted on the exceptional
fiber has size at most twice the number of original holes. -/
lemma small_period (f : G →+ ZMod q) (hq : 7 ≤ q)
    (fx : f x ≠ 0) (fy : f y ≠ 0) (fz : f (x+y) ≠ 0)
    (hbc : ∀ b ∈ B, b ∉ C → f b = 0)
    (hsize : 3 * #B + 2 * #(B \ C) ≤ #T)
    (ht : ¬3 ∣ #T) (hP : ∀ a ∈ T, ∀ u ∈ period (C-C), a+u ∈ T)
    (hB : B ∪ (B+{x}) ∪ (B+{x+y}) ⊆ T)
    (hx : x ∉ B-B) (hy : y ∉ B-B) (hz : x+y ∉ B-B)
    (hc : C ⊆ B) : #(period (C-C)) + 6 * #B ≤ 2 * #T := by
  let P := period (C-C)
  let U := C + P
  let Q := U ∪ (U+{x}) ∪ (U+{x+y})
  let W := B ∪ (B+{x}) ∪ (B+{x+y})
  have hu : U-U ⊆ B-B := by
    intro z hm
    obtain ⟨a,ha,b,hb,rfl⟩ := mem_sub.mp hm
    obtain ⟨c,hc',u,hu,rfl⟩ := mem_add.mp ha
    obtain ⟨d,hd',v,hv,rfl⟩ := mem_add.mp hb
    rw [add_sub_add_comm]
    exact sub_subset_sub hc hc (mem_period.mp (period_sub hu hv) _ (mem_sub.mpr ⟨c,hc',d,hd',rfl⟩))
  have hQ : #Q = 3 * #U := pack (fun h => hx (hu h)) (fun h => hy (hu h)) (fun h => hz (hu h))
  have hW : #W = 3 * #B := pack hx hy hz
  have hQT : Q ⊆ T := by
    have ht' (a) (ha : a ∈ U) (r : G) (hr : r ∈ ({0,x,x+y} : Finset G)) : a+r ∈ T := by
      obtain ⟨c,hc',u,hu,rfl⟩ := mem_add.mp ha
      rw [add_right_comm]
      apply hP _ _ _ hu
      apply hB
      simp only [mem_insert,mem_singleton] at hr
      rcases hr with rfl|rfl|rfl
      · rw [add_zero]; exact mem_union_left _ (mem_union_left _ (hc hc'))
      · exact mem_union_left _ (mem_union_right _ (mem_add.mpr ⟨c,hc hc',_,mem_singleton_self _,rfl⟩))
      · exact mem_union_right _ (mem_add.mpr ⟨c,hc hc',_,mem_singleton_self _,rfl⟩)
    intro a ha
    rcases mem_union.mp ha with h|h
    · rcases mem_union.mp h with h|h
      · simpa using ht' _ h 0 (by simp)
      obtain ⟨b,hb,r,hr,rfl⟩ := mem_add.mp h
      exact ht' _ hb r (by simp [mem_singleton.mp hr])
    obtain ⟨b,hb,r,hr,rfl⟩ := mem_add.mp h
    exact ht' _ hb r (by simp [mem_singleton.mp hr])
  have hne : ¬T ⊆ Q := fun h => ht ⟨#U,by rw [Subset.antisymm h hQT,hQ]⟩
  obtain ⟨t,ht',htQ⟩ := not_subset.mp hne
  let K := ({t} : Finset G) + P
  have hK : K ⊆ T := by
    intro a ha
    simpa using hP t ht' _ (in_coset.mp ha)
  have hex (b : G) (hb : b ∈ K ∩ W) :
      ∃ c ∈ B \ C, ∃ a ∈ ({0,x,x+y} : Finset G), b = c+a := by
    obtain ⟨hb,hb'⟩ := mem_inter.mp hb
    have htb : t-b ∈ P := by simpa only [neg_sub] using period_neg (in_coset.mp hb)
    have htC (c : G) (h : c ∈ C) : c+(t-b) ∈ U := mem_add.mpr ⟨_,h,_,htb,rfl⟩
    rcases mem_union.mp hb' with h|h
    · rcases mem_union.mp h with h|h
      · refine ⟨b,mem_sdiff.mpr ⟨h,fun hc' => htQ ?_⟩,0,by simp,by simp⟩
        exact mem_union_left _ (mem_union_left _ (by simpa using htC _ hc'))
      obtain ⟨c,hc',r,hr,he⟩ := mem_add.mp h
      refine ⟨c,mem_sdiff.mpr ⟨hc',fun hc'' => htQ ?_⟩,r,by simp [mem_singleton.mp hr],he.symm⟩
      exact mem_union_left _ (mem_union_right _ (mem_add.mpr
        ⟨_,htC _ hc'',r,hr,by rw [← he]; abel⟩))
    obtain ⟨c,hc',r,hr,he⟩ := mem_add.mp h
    refine ⟨c,mem_sdiff.mpr ⟨hc',fun hc'' => htQ ?_⟩,r,by simp [mem_singleton.mp hr],he.symm⟩
    exact mem_union_right _ (mem_add.mpr ⟨_,htC _ hc'',r,hr,by rw [← he]; abel⟩)
  have hcard : #K = #P := card_singleton_add ..
  have hi := coset_hits f hq fx fy fz hbc t K rfl hex
  change #(K ∩ W) ≤ _ ∨ 2 * #(K ∩ W) ≤ #K at hi
  have hj := card_union_add_card_inter K W
  have hk : #(K ∪ W) ≤ #T := card_le_card (union_subset hK hB)
  change #P + 6 * #B ≤ 2 * #T
  omega

end CoprimeOdd.Away
