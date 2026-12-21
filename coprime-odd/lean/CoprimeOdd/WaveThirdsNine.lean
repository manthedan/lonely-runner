module

public import CoprimeOdd.WaveThirdsRestore

/-!
# A pair budget for multiples of nine

The index-three period can be treated at no extra cost in the
difference bound, leaving an allowance for pairs of exceptional primes.
-/

@[expose] public section
namespace CoprimeOdd
open Finset ThirdsSplit
open scoped Pointwise

variable {n : ℕ} [NeZero n] {A : Finset (ZMod n)}

lemma pure_translate (hd : 3 ∣ n) (ho : Odd n) (hf : Free A)
    {B C : Finset (ZMod n)}
    (hb : ∀ x ∈ B, x ∈ A ∧ ZMod.castHom hd (ZMod 3) x = 1)
    (hc : ∀ x ∈ C, x ∈ A ∧ ZMod.castHom hd (ZMod 3) x = -1)
    (he : #C = #B) {x : ZMod n} (hx : x ∈ B \ doubleHits n) :
    2 * #B ≤ n/3 + (if 9 ∣ n then max (n/15) (budget n / 3) else (n/3)/(n/3).minFac) := by
  obtain ⟨hx,hn⟩ := mem_sdiff.mp hx
  refine (translate_bound hd hb hc he hx).trans (Nat.add_le_add_left ?_ _)
  rcases (B.filter fun y => x+y ∈ C).eq_empty_or_nonempty with h|⟨y,hy⟩
  · simp [h]
  obtain ⟨hy,hz⟩ := mem_filter.mp hy
  obtain ⟨p,hp,hpx,_⟩ := prime_obstruction hd hf (hb _ hx).1 (hb _ hy).1
    (hc _ hz).1 (hb _ hx).2
  have hnr := avoids_rest hn hp hpx
  obtain ⟨hpp,hpn,hcp⟩ := other_info hp
  have hp5 : 5 ≤ p := by
    rw [Nat.odd_iff] at ho
    have hop := Nat.odd_iff.mp <| hpp.odd_of_ne_two (by rintro rfl; omega)
    have := hpp.two_le
    have := (mem_erase.mp hp).1
    omega
  have hfit : n / (3*p) ≤
      (if 9 ∣ n then max (n/15) (budget n / 3) else (n/3)/(n/3).minFac) := by
    split
    · exact (Nat.div_le_div_left (by omega) (by decide)).trans (le_max_left ..)
    have hpm : p ∣ n/3 :=
      (Nat.dvd_div_iff_mul_dvd hd).mpr (hcp.mul_dvd_of_dvd_of_dvd hd hpn)
    rw [← Nat.div_div_eq_div_mul]
    exact Nat.div_le_div_left (Nat.minFac_le_of_dvd hpp.two_le hpm) (Nat.minFac_pos _)
  refine (card_le_card ?_).trans ((hit_bound hd (S := B) (r := 1)
    (fun _ h => (hb _ h).2) hp).trans hfit)
  intro z hz
  obtain ⟨hz,hw⟩ := mem_filter.mp hz
  have hz' := obstruct (p := p) hd hf (hb _ hx).1 (hb _ hz).1 (hc _ hw).1 (hb _ hx).2
  exact mem_inter.mpr ⟨hz,(hz'.resolve_right fun h => hnr h.1).2.1⟩

private lemma joint_count (hd : 3 ∣ n) {S B : Finset (ZMod n)}
    (hs : ∀ x ∈ S, ZMod.castHom hd (ZMod 3) x = 0)
    (hb : ∀ x ∈ B, ZMod.castHom hd (ZMod 3) x = 1) :
    #(S ∩ doubleHits n) + 2 * #(B ∩ doubleHits n) ≤ #(doubleHits n) := by
  let f := ZMod.castHom hd (ZMod 3)
  let U := S ∩ doubleHits n
  let V := B ∩ doubleHits n
  have hU (x : ZMod n) (hx : x ∈ U) : f x = 0 := hs _ (mem_inter.mp hx).1
  have hV (x : ZMod n) (hx : x ∈ V) : f x = 1 := hb _ (mem_inter.mp hx).1
  have hW (x : ZMod n) (hx : x ∈ -V) : f x = -1 := by
    obtain ⟨y,hy,rfl⟩ := mem_neg.mp hx
    rw [map_neg,hV _ hy]
  have neg : -V ⊆ doubleHits n := by
    intro x hx
    obtain ⟨y,hy,rfl⟩ := mem_neg.mp hx
    obtain ⟨p,hp,h⟩ := mem_biUnion.mp (mem_inter.mp hy).2
    obtain ⟨q,hq,h⟩ := mem_biUnion.mp h
    have hn (r : ℕ) (hr : r ∈ other n) (h : y ∈ hits n r) : -y ∈ hits n r := by
      obtain ⟨hrp,hrn,_⟩ := other_info hr
      have : NeZero r := ⟨hrp.ne_zero⟩
      refine mem_filter.mpr ⟨mem_univ _,?_⟩
      rw [← ZMod.natCast_eq_zero_iff,ZMod.natCast_val,ZMod.cast_neg hrn,
        ZMod.cast_eq_val,(ZMod.natCast_eq_zero_iff _ _).mpr (mem_filter.mp h).2,neg_zero]
    exact mem_biUnion.mpr ⟨p,hp,mem_biUnion.mpr ⟨q,hq,mem_inter.mpr
      ⟨hn _ hp (mem_inter.mp h).1,hn _ (mem_filter.mp hq).1 (mem_inter.mp h).2⟩⟩⟩
  have h₁ : Disjoint U (V ∪ -V) := by
    refine disjoint_left.mpr fun x hx hy => ?_
    rcases mem_union.mp hy with h|h
    · exact zero_ne_one ((hU x hx).symm.trans (hV x h))
    · exact (by decide : (0 : ZMod 3) ≠ -1) ((hU x hx).symm.trans (hW x h))
  have h₂ : Disjoint V (-V) := disjoint_left.mpr fun x hx hy =>
    (by decide : (1 : ZMod 3) ≠ -1) ((hV x hx).symm.trans (hW x hy))
  have hsub : U ∪ (V ∪ -V) ⊆ doubleHits n :=
    union_subset inter_subset_right (union_subset inter_subset_right neg)
  have h := card_le_card hsub
  rw [card_union_of_disjoint h₁,card_union_of_disjoint h₂,card_neg,← two_mul] at h
  exact h

private lemma thirds_cost_upper (h3 : 3 ∣ n) {c : ℕ}
    (hcost : ∀ S B : Finset (ZMod n), (∀ x ∈ S, ZMod.castHom h3 (ZMod 3) x = 0) →
      (∀ x ∈ B, ZMod.castHom h3 (ZMod 3) x = 1) →
      #(S ∩ doubleHits n) + 2 * #(B ∩ doubleHits n) ≤ c)
    (ht : n/3 + c + (if 9 ∣ n then max (n/15) (budget n / 3) else (n/3)/(n/3).minFac)
      ≤ bound n)
    (hs : Symmetric A) (hf : Free A) : A.card ≤ bound n := by
  by_cases he : 2 ∣ n
  · exact even_upper he hf
  have ho : Odd n := by rw [Nat.odd_iff]; omega
  obtain ⟨S,B,C,T,hcard,hT,hS,hD,hadd,hs',hb,hc,hcb⟩ := rows h3 hs
  let S' := S \ doubleHits n
  let B' := B \ doubleHits n
  have hS' : S' ⊆ T := sdiff_subset.trans hS
  have hD' : B' - B' ⊆ T := by
    intro z hz
    obtain ⟨u,hu,v,hv,rfl⟩ := mem_sub.mp hz
    exact hD (mem_sub.mpr ⟨u,(mem_sdiff.mp hu).1,v,(mem_sdiff.mp hv).1,rfl⟩)
  rw [hcard]
  rcases disjoint_or_nonempty_inter S' (B' - B') with h|⟨z,hz⟩
  · have hsb : #S = #S' + #(S ∩ doubleHits n) := (card_sdiff_add_card_inter ..).symm
    have hbb : #B = #B' + #(B ∩ doubleHits n) := (card_sdiff_add_card_inter ..).symm
    have htotal := hcost S B (fun _ h => (hs' _ h).2) (fun _ h => (hb _ h).2)
    have hu := card_le_card (union_subset hS' hD')
    rw [card_union_of_disjoint h] at hu
    rcases B'.eq_empty_or_nonempty with hem|hne
    · rw [hem,card_empty] at hbb
      have := card_le_card hS
      omega
    by_cases hfull : #(B' - B') < #T
    · by_cases hd : 9 ∣ n
      · rw [ite_eq_left hd] at ht
        have h9 : n/3 + n/9 ≤ bound n := by
          rw [bound,ite_eq_right he]
          split <;> omega
        by_cases hsmall : 2 * #B' ≤ #(B' - B') + n/15
        · omega
        have heq := large_loss ho hd hne hT hadd hD' hfull (lt_of_not_ge hsmall)
        refine restore_nine (a := #(S ∩ doubleHits n)) (b := #(B ∩ doubleHits n))
          hd h3 hf hs' hb hT hS hD hne sdiff_subset hbb.le ?_ (by omega) h9 heq
        rw [heq,card_cast_fiber] at hu
        omega
      rw [ite_eq_right hd] at ht
      have hdiff := difference_size hne hadd hD' (fun h => hfull.ne (congrArg card h))
      rw [hT] at hdiff
      omega
    · obtain ⟨x,hx⟩ := hne
      have := pure_translate h3 ho hf hb hc hcb hx
      omega
  obtain ⟨hZ,hZ'⟩ := mem_inter.mp hz
  obtain ⟨u,hu,v,hv,rfl⟩ := mem_sub.mp hZ'
  obtain ⟨hu,hun⟩ := mem_sdiff.mp hu
  obtain ⟨hv,hvn⟩ := mem_sdiff.mp hv
  obtain ⟨hz,hzn⟩ := mem_sdiff.mp hZ
  obtain ⟨p,hp,hpv,hpz,hpu⟩ := prime_obstruction h3 hf (hb _ hv).1 (hs' _ hz).1
    (by rw [add_sub_cancel]; exact (hb _ hu).1) (hb _ hv).2
  have hblocked : Blocked S B (rest n p) (hits n p) := by
    intro y hy z hz hh
    exact (obstruct h3 hf (hb _ hy).1 (hs' _ hz).1 (hb _ hh).1 (hb _ hy).2).symm
  have h := two_translates hS hD hblocked hz (avoids_rest hzn hp hpz) hv
    (by rwa [add_sub_cancel]) (avoids_rest hvn hp hpv)
    (avoids_rest (by rwa [add_sub_cancel]) hp hpu)
  have := hit_bound h3 (S := B) (r := 1) (fun _ h => (hb _ h).2) hp
  have := thirds_parameter ho h3 hp
  omega

/-- Count each exceptional label once, regardless of how many pairs
of distinct primes divide it. -/
theorem thirds_distinct_upper (hd : 3 ∣ n)
    (ht : n/3 + #(doubleHits n) +
      (if 9 ∣ n then max (n/15) (budget n / 3) else (n/3)/(n/3).minFac) ≤ bound n)
    (hs : Symmetric A) (hf : Free A) : A.card ≤ bound n :=
  thirds_cost_upper hd (fun _ _ => joint_count hd) ht hs hf

theorem thirds_nine_upper (hd : 9 ∣ n)
    (ht : n/3 + 3 * pairBudget n + max (n/15) (budget n / 3) ≤ bound n)
    (hs : Symmetric A) (hf : Free A) : A.card ≤ bound n := by
  have h3 : 3 ∣ n := by omega
  apply thirds_cost_upper h3 (c := 3 * pairBudget n) _ (by rwa [ite_eq_left hd]) hs hf
  intro S B hS hB
  have := double_bound h3 hS
  have := double_bound h3 hB
  omega

end CoprimeOdd
