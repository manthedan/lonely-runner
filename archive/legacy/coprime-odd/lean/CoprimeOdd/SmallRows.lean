module

public import CoprimeOdd.Maximum

/-! In a nonzero fiber modulo a prime, a difference returning to the occupied
zero fiber forces its two endpoints and the difference itself to share
another prime. Kneser controls the case of no such return. -/

@[expose] public section
namespace CoprimeOdd.Five
open Finset Kneser
open scoped Pointwise

variable {n l : ℕ} [NeZero n] [NeZero l] {A : Finset (ZMod n)}

def row (hd : l ∣ n) (A : Finset (ZMod n)) (i : ZMod l) :=
  A.filter fun x => ZMod.castHom hd (ZMod l) x = i

omit [NeZero l] in
lemma exceptional (hl : l.Prime) (hd : l ∣ n) (S : Finset (ZMod n)) (r : ZMod l)
    (hr : ∀ x ∈ S, ZMod.castHom hd (ZMod l) x = r)
    (hb : ∀ x ∈ S, ∃ p ∈ n.primeFactors.erase l, p ∣ x.val) :
    l * S.card ≤ ∑ p ∈ n.primeFactors.erase l, n / p := by
  let F := fun p : ℕ => S.filter fun x => p ∣ x.val
  have hs : S ⊆ (n.primeFactors.erase l).biUnion F := by
    intro x hx
    obtain ⟨p,hp,hpx⟩ := hb _ hx
    exact mem_biUnion.mpr ⟨p,hp,mem_filter.mpr ⟨hx,hpx⟩⟩
  refine (Nat.mul_le_mul_left l ((card_le_card hs).trans card_biUnion_le)).trans ?_
  rw [mul_sum]
  apply sum_le_sum
  intro p hp
  obtain ⟨hne,hp⟩ := mem_erase.mp hp
  obtain ⟨hpr,hpd,_⟩ := Nat.mem_primeFactors.mp hp
  have hc := (Nat.coprime_primes hl hpr).mpr hne.symm
  have hd' := hc.mul_dvd_of_dvd_of_dvd hd hpd
  have : NeZero (l*p) := ⟨(Nat.pos_of_dvd_of_pos hd' (NeZero.pos n)).ne'⟩
  rcases (F p).eq_empty_or_nonempty with hh|⟨y,hy⟩
  · simp [hh]
  refine (Nat.mul_le_mul_left l (show #(F p) ≤ n / (l*p) from ?_)).trans ?_
  · rw [← card_cast_fiber hd' 0]
    apply card_le_card_of_injOn (fun x => x-y) _ (fun _ _ _ _ h => sub_left_inj.mp h)
    intro x hx
    obtain ⟨hx,hpx⟩ := mem_filter.mp hx
    obtain ⟨hy,hpy⟩ := mem_filter.mp hy
    refine mem_filter.mpr ⟨mem_univ _,?_⟩
    rw [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff]
    apply hc.mul_dvd_of_dvd_of_dvd
    · have h : ZMod.castHom hd (ZMod l) (x-y) = 0 := by rw [map_sub,hr _ hx,hr _ hy,sub_self]
      rwa [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff] at h
    · have : NeZero p := ⟨hpr.ne_zero⟩
      rw [← ZMod.natCast_eq_zero_iff, ZMod.natCast_val, ZMod.cast_sub hpd,
          ZMod.cast_eq_val, ZMod.cast_eq_val, (ZMod.natCast_eq_zero_iff _ _).mpr hpx,
          (ZMod.natCast_eq_zero_iff _ _).mpr hpy,sub_self]
  · rw [mul_comm l p,← Nat.div_div_eq_div_mul]
    exact Nat.mul_div_le ..

private lemma obstruction (hd : l ∣ n) (hf : Free A) {x y : ZMod n}
    (hx : x ∈ A) (hy : y ∈ A) (hz : x+y ∈ A)
    (hr : ZMod.castHom hd (ZMod l) x ≠ 0) :
    ∃ p ∈ n.primeFactors.erase l, p ∣ x.val ∧ p ∣ y.val := by
  obtain ⟨p,hp,hxy,hn⟩ := Nat.Prime.not_coprime_iff_dvd.mp (hf x hx y hy hz)
  have hh := Nat.dvd_gcd_iff.mp hxy
  have hne : p ≠ l := by
    rintro rfl
    exact hr (by rw [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff]; exact hh.1)
  exact ⟨p,mem_erase.mpr ⟨hne,hp.mem_primeFactors hn (NeZero.ne _)⟩,hh⟩

private lemma three_count_split {G : Type} [AddCommGroup G] [DecidableEq G]
    {A B T : Finset G} {e f : ℕ}
    (hs : A ⊆ T) (hd : B - B ⊆ T)
    (hk : B - B ≠ T → 2 * B.card ≤ (B - B).card + T.card / T.card.minFac)
    (hi : (A ∩ (B - B)).card ≤ e)
    (hj : ∀ z ∈ A, (B.filter fun y => y + z ∈ B).card ≤ f)
    (hb : 2 * B.card ≤ T.card + f) :
    A.card + 2 * B.card ≤ T.card + max (e + f) (T.card / T.card.minFac) := by
  have hU := card_le_card (union_subset hs hd)
  have hC := card_union_add_card_inter A (B - B)
  obtain h0 | ⟨z,hz⟩ := (A ∩ (B - B)).eq_empty_or_nonempty
  · rw [h0,card_empty] at hC
    by_cases hfull : B - B = T
    · rw [hfull, inter_eq_left.mpr hs] at hi
      omega
    · have := hk hfull
      omega
  · obtain ⟨hzA,hzD⟩ := mem_inter.mp hz
    have := (difference_overlap hzD).trans (Nat.add_le_add_left (hj z hzA) _)
    omega

lemma zero_bound_aux (hl : l.Prime) (hd : l ∣ n) (hf : Free A) (i : ZMod l) (hi : i ≠ 0)
    (hz : (row hd A 0).Nonempty) {e' : ℕ}
    (hb' : ∀ Y ⊆ row hd A i, (∀ y ∈ Y, ∃ p ∈ n.primeFactors.erase l, p ∣ y.val) → #Y ≤ e') :
    #(row hd A 0) + 2 * #(row hd A i) ≤ n / l +
      max (((∑ p ∈ n.primeFactors.erase l, n / p) / l) + e') ((n/l) / (n/l).minFac) := by
  let f := ZMod.castHom hd (ZMod l)
  let T := univ.filter fun x => f x = 0
  let S := row hd A 0
  let B := row hd A i
  have ht : T.card = n/l := card_cast_fiber hd 0
  have hS : S ⊆ T := fun _ h => mem_filter.mpr ⟨mem_univ _,(mem_filter.mp h).2⟩
  have hD : B - B ⊆ T := by
    intro z h
    obtain ⟨u,hu,v,hv,rfl⟩ := mem_sub.mp h
    exact mem_filter.mpr ⟨mem_univ _,by
      rw [map_sub,(mem_filter.mp hu).2,(mem_filter.mp hv).2,sub_self]⟩
  let e := (∑ p ∈ n.primeFactors.erase l, n / p) / l
  have hj (z : ZMod n) (hz' : z ∈ S) : (B.filter fun y => y + z ∈ B).card ≤ e' := by
    apply hb' _ (filter_subset ..)
    intro y hy
    obtain ⟨hy,hh⟩ := mem_filter.mp hy
    obtain ⟨p,hp,hpd,_⟩ := obstruction hd hf (mem_filter.mp hy).1 (mem_filter.mp hz').1
      (mem_filter.mp hh).1 (by rw [(mem_filter.mp hy).2]; exact hi)
    exact ⟨p,hp,hpd⟩
  change #S + 2*#B ≤ n/l + max (e+e') ((n/l) / (n/l).minFac)
  rw [← ht]
  rcases B.eq_empty_or_nonempty with hh|hb
  · rw [hh,card_empty,mul_zero,add_zero]
    exact (card_le_card hS).trans (Nat.le_add_right ..)
  refine three_count_split hS hD (difference_size hb ?_ hD) ?_ hj ?_
  · intro u hu v hv
    exact mem_filter.mpr ⟨mem_univ _,by
      rw [map_add,(mem_filter.mp hu).2,(mem_filter.mp hv).2,zero_add]⟩
  · apply (Nat.le_div_iff_mul_le (NeZero.pos l)).mpr
    rw [mul_comm]
    apply exceptional hl hd _ 0 (fun z hz' => (mem_filter.mp (mem_inter.mp hz').1).2)
    intro z hz'
    obtain ⟨ha,hd'⟩ := mem_inter.mp hz'
    obtain ⟨u,hu,v,hv,rfl⟩ := mem_sub.mp hd'
    obtain ⟨p,hp,_,hpd⟩ := obstruction hd hf (mem_filter.mp hv).1 (mem_filter.mp ha).1
      (by rw [add_sub_cancel]; exact (mem_filter.mp hu).1)
      (by rw [(mem_filter.mp hv).2]; exact hi)
    exact ⟨p,hp,hpd⟩
  · obtain ⟨z,hz'⟩ := hz
    let Y := B.image (· + z)
    have hu : #(B ∪ Y) ≤ n/l := by
      rw [← card_cast_fiber hd i]
      apply card_le_card
      intro y hy
      refine mem_filter.mpr ⟨mem_univ _,?_⟩
      rcases mem_union.mp hy with hy|hy
      · exact (mem_filter.mp hy).2
      obtain ⟨x,hx,rfl⟩ := mem_image.mp hy
      rw [map_add,(mem_filter.mp hx).2,(mem_filter.mp hz').2,add_zero]
    have hi' : #(B ∩ Y) ≤ e' := by
      refine le_trans ?_ (hj z hz')
      apply card_le_card_of_injOn (· - z) _ sub_left_injective.injOn
      intro y hy
      obtain ⟨hy,he⟩ := mem_inter.mp hy
      obtain ⟨x,hx,rfl⟩ := mem_image.mp he
      change x + z - z ∈ B.filter (fun y => y + z ∈ B)
      rw [add_sub_cancel_right]
      exact mem_filter.mpr ⟨hx,hy⟩
    have he := card_union_add_card_inter B Y
    have he' : #Y = #B := card_image_of_injective _ (add_left_injective z)
    omega

lemma zero_bound (hl : l.Prime) (hd : l ∣ n) (hf : Free A) (i : ZMod l) (hi : i ≠ 0)
    (hz : (row hd A 0).Nonempty) :
    #(row hd A 0) + 2 * #(row hd A i) ≤ n / l +
      max (2 * ((∑ p ∈ n.primeFactors.erase l, n / p) / l)) ((n/l) / (n/l).minFac) := by
  rw [two_mul ((∑ p ∈ n.primeFactors.erase l, n / p) / l)]
  refine zero_bound_aux hl hd hf i hi hz ?_
  intro Y hy h
  apply (Nat.le_div_iff_mul_le (NeZero.pos l)).mpr
  rw [mul_comm]
  exact exceptional hl hd Y i (fun y h => (mem_filter.mp (hy h)).2) h

omit [NeZero n] in
lemma min_div (hn : n.Coprime 6) (hd : 5 ∣ n) :
    (n / 5) / (n / 5).minFac ≤ (n / 5) / 5 ∨ n / 5 = 1 := by
  by_cases hh : n/5 = 1
  · exact .inr hh
  left
  have hmin := Nat.minFac_prime hh
  have hm : 5 ≤ (n/5).minFac := by
    have h2 := hmin.two_le
    have he := hmin.eq_two_or_odd
    have hu : (n/5).minFac ∣ n/5 := Nat.minFac_dvd _
    by_contra! hlt
    obtain h|h := show (n/5).minFac = 2 ∨ (n/5).minFac = 3 by omega
    · rw [h] at hu
      exact Nat.not_coprime_of_dvd_of_dvd (by decide : 1 < 2)
        (hu.trans (Nat.div_dvd_of_dvd hd)) (by decide) hn
    · rw [h] at hu
      exact Nat.not_coprime_of_dvd_of_dvd (by decide : 1 < 3)
        (hu.trans (Nat.div_dvd_of_dvd hd)) (by decide) hn
  exact Nat.div_le_div_left hm (by decide)

end CoprimeOdd.Five
