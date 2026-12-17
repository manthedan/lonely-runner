module

public import CoprimeOdd.ThirdsUpper

/-!
# Charging only pairs of exceptional primes

Remove labels divisible by at least two distinct primes other than three.
A represented difference surviving in the occupied zero class would
have both endpoints and the difference distinguished by just one prime.
Two translates of the original one class away from that prime would give
the desired bound directly. Otherwise Kneser applies to the trimmed sets.
-/

@[expose] public section
namespace CoprimeOdd
open Finset
open scoped Pointwise

namespace ThirdsSplit
variable {n p : ℕ} [NeZero n] {A : Finset (ZMod n)}

def pairBudget (n : ℕ) :=
  ∑ p ∈ other n, ∑ r ∈ (other n).filter (p < ·), n / (3 * (p*r))

def doubleHits (n : ℕ) [NeZero n] :=
  (other n).biUnion fun p => ((other n).filter (p < ·)).biUnion fun q =>
    hits n p ∩ hits n q

lemma double_bound (hd : 3 ∣ n) {r : ZMod 3} {S : Finset (ZMod n)}
    (hr : ∀ x ∈ S, ZMod.castHom hd (ZMod 3) x = r) :
    #(S ∩ doubleHits n) ≤ pairBudget n := by
  let E (p q : ℕ) := S ∩ (hits n p ∩ hits n q)
  let F (p : ℕ) := ((other n).filter (p < ·)).biUnion (E p)
  have sub : S ∩ doubleHits n ⊆ (other n).biUnion F := by
    intro x hx
    obtain ⟨hx,he⟩ := mem_inter.mp hx
    obtain ⟨p,hp,h⟩ := mem_biUnion.mp he
    obtain ⟨q,hq,h⟩ := mem_biUnion.mp h
    exact mem_biUnion.mpr ⟨p,hp,mem_biUnion.mpr ⟨q,hq,mem_inter.mpr ⟨hx,h⟩⟩⟩
  refine ((card_le_card sub).trans card_biUnion_le).trans (sum_le_sum ?_)
  intro p hp
  refine card_biUnion_le.trans (sum_le_sum ?_)
  intro q hq
  obtain ⟨hq,hlt⟩ := mem_filter.mp hq
  obtain ⟨hpp,hpd,hpc⟩ := other_info hp
  obtain ⟨hqp,hqd,hqc⟩ := other_info hq
  have hc := (Nat.coprime_primes hpp hqp).mpr hlt.ne
  refine hit_card hd (hc.mul_dvd_of_dvd_of_dvd hpd hqd)
    (Nat.coprime_mul_iff_right.mpr ⟨hpc,hqc⟩) (fun x hx => hr _ (mem_inter.mp hx).1) ?_
  intro x hx
  obtain ⟨hp,hq⟩ := mem_inter.mp (mem_inter.mp hx).2
  exact hc.mul_dvd_of_dvd_of_dvd (mem_filter.mp hp).2 (mem_filter.mp hq).2

lemma avoids_rest {x : ZMod n} (hx : x ∉ doubleHits n) (hp : p ∈ other n)
    (hpx : p ∣ x.val) : x ∉ rest n p := by
  intro h
  obtain ⟨q,hq,hqx⟩ := mem_biUnion.mp h
  obtain ⟨hne,hq⟩ := mem_erase.mp hq
  have hpx' : x ∈ hits n p := mem_filter.mpr ⟨mem_univ _,hpx⟩
  apply hx
  rcases lt_or_gt_of_ne hne with h|h
  · exact mem_biUnion.mpr ⟨q,hq,mem_biUnion.mpr
      ⟨p,mem_filter.mpr ⟨hp,h⟩,mem_inter.mpr ⟨hqx,hpx'⟩⟩⟩
  · exact mem_biUnion.mpr ⟨p,hp,mem_biUnion.mpr
      ⟨q,mem_filter.mpr ⟨hq,h⟩,mem_inter.mpr ⟨hpx',hqx⟩⟩⟩

private lemma one_translation (hd : 3 ∣ n) (hf : Free A) {B C : Finset (ZMod n)}
    (hb : ∀ x ∈ B, x ∈ A ∧ ZMod.castHom hd (ZMod 3) x = 1)
    (hc : ∀ x ∈ C, x ∈ A ∧ ZMod.castHom hd (ZMod 3) x = -1)
    (he : #C = #B) {x : ZMod n} (hx : x ∈ B) (hn : x ∉ doubleHits n) :
    2 * #B ≤ n/3 + (n/3)/(n/3).minFac := by
  refine (translate_bound hd hb hc he hx).trans (Nat.add_le_add_left ?_ _)
  rcases (B.filter fun y => x+y ∈ C).eq_empty_or_nonempty with h|⟨y,hy⟩
  · simp [h]
  obtain ⟨hy,hz⟩ := mem_filter.mp hy
  obtain ⟨p,hp,hpx,_⟩ := prime_obstruction hd hf (hb _ hx).1 (hb _ hy).1
    (hc _ hz).1 (hb _ hx).2
  have hnr := avoids_rest hn hp hpx
  obtain ⟨hpp,hpn,hcp⟩ := other_info hp
  have hpm : p ∣ n/3 := (Nat.dvd_div_iff_mul_dvd hd).mpr (hcp.mul_dvd_of_dvd_of_dvd hd hpn)
  have h := Nat.div_le_div_left (a := n/3) (Nat.minFac_le_of_dvd hpp.two_le hpm)
    (Nat.minFac_pos _)
  rw [Nat.div_div_eq_div_mul] at h
  refine (card_le_card ?_).trans ((hit_bound hd (S := B) (r := 1)
    (fun _ h => (hb _ h).2) hp).trans h)
  intro z hz
  obtain ⟨hz,hw⟩ := mem_filter.mp hz
  have hz' := obstruct (p := p) hd hf (hb _ hx).1 (hb _ hz).1 (hc _ hw).1 (hb _ hx).2
  exact mem_inter.mpr ⟨hz,(hz'.resolve_right fun h => hnr h.1).2.1⟩

private lemma occupied_difference (hd : 3 ∣ n) (ho : Odd n) (hf : Free A)
    {S B T : Finset (ZMod n)}
    (hs : ∀ x ∈ S, x ∈ A ∧ ZMod.castHom hd (ZMod 3) x = 0)
    (hb : ∀ x ∈ B, x ∈ A ∧ ZMod.castHom hd (ZMod 3) x = 1)
    (ht : #T = n/3) (hS : S ⊆ T) (hD : B - B ⊆ T)
    {z : ZMod n} (hz : z ∈ S \ doubleHits n)
    (hd' : z ∈ (B \ doubleHits n) - (B \ doubleHits n)) : #S + 2*#B ≤ bound n := by
  obtain ⟨u,hu,v,hv,rfl⟩ := mem_sub.mp hd'
  obtain ⟨hu,hun⟩ := mem_sdiff.mp hu
  obtain ⟨hv,hvn⟩ := mem_sdiff.mp hv
  obtain ⟨hz,hzn⟩ := mem_sdiff.mp hz
  obtain ⟨p,hp,hpv,hpz,hpu⟩ := prime_obstruction hd hf (hb _ hv).1 (hs _ hz).1
    (by rw [add_sub_cancel]; exact (hb _ hu).1) (hb _ hv).2
  have hblocked : Blocked S B (rest n p) (hits n p) := by
    intro y hy z hz hh
    exact (obstruct hd hf (hb _ hy).1 (hs _ hz).1 (hb _ hh).1 (hb _ hy).2).symm
  have h := two_translates hS hD hblocked hz (avoids_rest hzn hp hpz) hv
    (by rwa [add_sub_cancel]) (avoids_rest hvn hp hpv)
    (avoids_rest (by rwa [add_sub_cancel]) hp hpu)
  have := hit_bound hd (S := B) (r := 1) (fun _ h => (hb _ h).2) hp
  have := thirds_parameter ho hd hp
  omega

end ThirdsSplit

open ThirdsSplit

theorem thirds_pairs_upper {n : ℕ} [NeZero n] (hd : 3 ∣ n)
    (ht : n / 3 + (n / 3) / (n / 3).minFac + 3 *
      (∑ p ∈ n.primeFactors.erase 3, ∑ r ∈ (n.primeFactors.erase 3).filter (p < ·),
        n / (3 * (p*r))) ≤ bound n)
    {A : Finset (ZMod n)} (hs : Symmetric A) (hf : Free A) : A.card ≤ bound n := by
  change n/3 + (n/3)/(n/3).minFac + 3 * pairBudget n ≤ bound n at ht
  by_cases he : 2 ∣ n
  · exact even_upper he hf
  have ho : Odd n := by rw [Nat.odd_iff]; omega
  obtain ⟨S,B,C,T,hcard,hT,hS,hD,hadd,hs',hb,hc,hcb⟩ := rows hd hs
  let S' := S \ doubleHits n
  let B' := B \ doubleHits n
  have hS' : S' ⊆ T := sdiff_subset.trans hS
  have hD' : B' - B' ⊆ T := by
    intro z hz
    obtain ⟨u,hu,v,hv,rfl⟩ := mem_sub.mp hz
    exact hD (mem_sub.mpr ⟨u,(mem_sdiff.mp hu).1,v,(mem_sdiff.mp hv).1,rfl⟩)
  rw [hcard]
  rcases disjoint_or_nonempty_inter S' (B' - B') with h|⟨z,hz⟩
  · have hsb : #S ≤ #S' + pairBudget n := by
      have h₁ := double_bound hd (S := S) (r := 0) (fun _ h => (hs' _ h).2)
      exact (card_sdiff_add_card_inter S (doubleHits n)).symm.le.trans (Nat.add_le_add_left h₁ _)
    have hbb : #B ≤ #B' + pairBudget n := by
      have h₁ := double_bound hd (S := B) (r := 1) (fun _ h => (hb _ h).2)
      exact (card_sdiff_add_card_inter B (doubleHits n)).symm.le.trans (Nat.add_le_add_left h₁ _)
    have hu := card_le_card (union_subset hS' hD')
    rw [card_union_of_disjoint h] at hu
    rcases B'.eq_empty_or_nonempty with hem|hne
    · rw [hem,card_empty] at hbb
      have hbound := (card_le_card hS).trans_eq hT
      rw [zero_add] at hbb
      exact (Nat.add_le_add (hbound.trans (Nat.le_add_right ..)) (Nat.mul_le_mul (by decide : 2 ≤ 3) hbb)).trans ht
    by_cases hfull : B' - B' = T
    · obtain ⟨x,hx⟩ := hne
      obtain ⟨hx,hn⟩ := mem_sdiff.mp hx
      have := one_translation hd hf hb hc hcb hx hn
      rw [hfull] at hu
      omega
    · have := difference_size hne hadd hD' hfull
      rw [hT] at this
      omega
  exact occupied_difference hd ho hf hs' hb hT hS hD (mem_inter.mp hz).1 (mem_inter.mp hz).2

end CoprimeOdd
