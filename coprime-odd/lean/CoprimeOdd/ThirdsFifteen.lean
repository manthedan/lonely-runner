module

public import CoprimeOdd.WaveThirdsPeriod

/-! At index five an extra occupied label forces an additional
coset of differences. Only tests away from five can interfere there. -/

@[expose] public section
namespace CoprimeOdd.ThirdsSplit
open Finset Kneser
open scoped Pointwise

variable {n : ℕ} [NeZero n] {A S B T U : Finset (ZMod n)}

private lemma hit_fifteen (hd : 15 ∣ n) {r : ZMod 15}
    (hr : ∀ x ∈ U, ZMod.castHom hd (ZMod 15) x = r)
    (he : ∀ x ∈ U, ∃ p ∈ (other n).erase 5, p ∣ x.val) :
    5 * #U ≤ budget n := by
  have sub : U ⊆ ((other n).erase 5).biUnion (fun p => U ∩ hits n p) := by
    intro x hx
    obtain ⟨p,hp,hpx⟩ := he x hx
    exact mem_biUnion.mpr ⟨p,hp,mem_inter.mpr ⟨hx,mem_filter.mpr ⟨mem_univ _,hpx⟩⟩⟩
  refine (Nat.mul_le_mul_left 5 ((card_le_card sub).trans card_biUnion_le)).trans ?_
  rw [mul_sum]
  refine le_trans ?_ (sum_le_sum_of_subset (erase_subset (s := other n) 5))
  apply sum_le_sum
  intro p hp
  obtain ⟨hne,hp⟩ := mem_erase.mp hp
  obtain ⟨hpp,hpn,hcp⟩ := other_info hp
  have hc : Nat.Coprime 15 p := by
    rw [show 15 = 3*5 by decide,Nat.coprime_mul_iff_left]
    exact ⟨hcp,(Nat.coprime_primes Nat.prime_five hpp).mpr hne.symm⟩
  have hd' := hc.mul_dvd_of_dvd_of_dvd hd hpn
  have : NeZero p := ⟨hpp.ne_zero⟩
  have hU : #(U ∩ hits n p) ≤ n/(15*p) := by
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
    · have h : ZMod.castHom hd (ZMod 15) (x-y) = 0 := by rw [map_sub,hr _ hx,hr _ hy,sub_self]
      rwa [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff] at h
    · rw [← ZMod.natCast_eq_zero_iff, ZMod.natCast_val, ZMod.cast_sub hpn,
        ZMod.cast_eq_val, ZMod.cast_eq_val, (ZMod.natCast_eq_zero_iff _ _).mpr (mem_filter.mp hpx).2,
        (ZMod.natCast_eq_zero_iff _ _).mpr (mem_filter.mp hpy).2,sub_self]
  rw [show 15*p = 3*p*5 by ring,← Nat.div_div_eq_div_mul] at hU
  omega

lemma index_cases (ho : Odd n) (hd : 3 ∣ n)
    (hu : U.Nonempty) (ht : #T = n/3)
    (hadd : ∀ x ∈ T, ∀ y ∈ T, x+y ∈ T) (hs : U - U ⊆ T)
    (hlt : #(U - U) < #T) (h : #(U - U) + n/21 < 2 * #U) :
    9 * #(period (U-U)) = n ∨ 15 * #(period (U-U)) = n := by
  let P := period (U-U)
  have hz : (0 : ZMod n) ∈ U - U := by
    obtain ⟨x,hx⟩ := hu
    exact mem_sub.mpr ⟨x,hx,x,hx,sub_self _⟩
  have hP : P ⊆ U-U := fun x hx => by simpa using mem_period.mp hx _ hz
  have hdv : #P ∣ #T := by
    apply period_dvd
    intro x hx
    exact mem_period.mpr fun y hy => hadd y hy x (hs (hP hx))
  have hk := kneser hu hu.neg
  rw [← sub_eq_add_neg] at hk
  have h₁ := card_le_card (extend U (zero_period (U-U)))
  have h₂ := card_le_card (extend (-U) (zero_period (U-U)))
  rw [card_neg] at h₂
  have h₃ := card_le_card hP
  obtain ⟨m,hm⟩ := hdv
  have hm' : m ∣ n := (show m ∣ #T by rw [hm]; exact dvd_mul_left _ _).trans
    (by rw [ht]; exact Nat.div_dvd_of_dvd hd)
  have hodd := Nat.odd_iff.mp ho
  have h2 : ¬2 ∣ m := fun h => by have := h.trans hm'; omega
  have h7 : m < 7 := by
    by_contra! hh
    have := Nat.mul_le_mul_left (#P) hh
    unfold P at *
    omega
  have h1 : 1 < m := by
    by_contra! hh
    have := Nat.mul_le_mul_left (#P) hh
    omega
  rcases (show m=3 ∨ m=5 by omega) with h|h <;> rw [h] at hm <;> unfold P at * <;> omega

lemma extra_fifteen (hd : 15 ∣ n) (h3 : 3 ∣ n) (hf : Free A)
    (hs : ∀ x ∈ S, x ∈ A ∧ ZMod.castHom h3 (ZMod 3) x = 0)
    (hb : ∀ x ∈ B, x ∈ A ∧ ZMod.castHom h3 (ZMod 3) x = 1)
    (ht : #T = n/3) (hS : S ⊆ T) (hD : B - B ⊆ T)
    (hu : U.Nonempty) (hU : U ⊆ B)
    (hk : 100*#B ≤ 100*#U + 8*(n/3))
    (htrim : 100*#(S ∩ (U-U)) ≤ 8*(n/3))
    (hcost : 5*budget n ≤ 3*(n/3)) (he : 15 * #(period (U-U)) = n) :
    5*(#S+2*#B) ≤ 7*(n/3) := by
  let P := period (U-U)
  let D := U-U
  have hdt : D ⊆ T := by
    intro z hz
    obtain ⟨u,hu,v,hv,rfl⟩ := mem_sub.mp hz
    exact hD (mem_sub.mpr ⟨u,hU hu,v,hU hv,rfl⟩)
  have hu₀ := card_le_card (union_subset hS hdt)
  have hi₀ := card_union_add_card_inter S D
  change 100*#(S ∩ D) ≤ _ at htrim
  change 15*#P = n at he
  by_cases hall : U-B ⊆ D
  · have hEq : U - B = D := Subset.antisymm hall (by
      intro z hz
      obtain ⟨u,hu,v,hv,rfl⟩ := mem_sub.mp hz
      exact mem_sub.mpr ⟨u,hu,v,hU hv,rfl⟩)
    have hkn := kneser hu (hu.mono hU).neg
    rw [← sub_eq_add_neg,hEq] at hkn
    have := card_le_card (extend U (zero_period D))
    have hh := card_le_card (extend (-B) (zero_period D))
    rw [card_neg] at hh
    change 15*#(period D) = n at he
    omega
  obtain ⟨z,hz,hzd⟩ := not_subset.mp hall
  obtain ⟨x,hx,y,hy,rfl⟩ := mem_sub.mp hz
  let K := ({x} : Finset (ZMod n)) + P
  let W := K ∩ U
  let V := W.image (· - y)
  have hV : #V = #W := card_image_of_injective _ sub_left_injective
  have hW : #P + #U ≤ #W + #(U+P) := by
    have h := card_le_card (union_subset
      (show K ⊆ U+P from add_subset_add_right (singleton_subset_iff.mpr hx))
      (show U ⊆ U+P from extend U (zero_period _)))
    have hc : #K = #P := card_singleton_add ..
    have := card_union_add_card_inter K U
    unfold W; omega
  have hvt : V ⊆ T := by
    intro z hz
    obtain ⟨a,ha,rfl⟩ := mem_image.mp hz
    exact hD (mem_sub.mpr ⟨a,hU (mem_inter.mp ha).2,y,hy,rfl⟩)
  have hvp (z) (hz : z ∈ V) : z-(x-y) ∈ P := by
    obtain ⟨a,ha,rfl⟩ := mem_image.mp hz
    rw [sub_sub_sub_cancel_right]
    exact in_coset.mp (mem_inter.mp ha).1
  have hdis : Disjoint D V := by
    refine disjoint_left.mpr fun z hz hv => hzd ?_
    simpa using mem_period.mp (period_neg (hvp _ hv)) _ hz
  have hn : (0 : ZMod n) ∈ D := mem_sub.mpr ⟨x,hx,x,hx,sub_self _⟩
  have hi : 5 * #(S ∩ V) ≤ budget n := by
    refine hit_fifteen hd (r := ZMod.castHom hd (ZMod 15) (x-y)) ?_ ?_
    · intro z hz
      have hp := hvp z (mem_inter.mp hz).2
      unfold P at hp
      rw [period_cast hd he] at hp
      exact sub_eq_zero.mp (by rw [← map_sub]; exact (mem_filter.mp hp).2)
    intro z hz
    obtain ⟨hz,hv⟩ := mem_inter.mp hz
    obtain ⟨a,ha,heq⟩ := mem_image.mp hv
    have ha' := hU (mem_inter.mp ha).2
    obtain ⟨p,hp,_,hpz,_⟩ := prime_obstruction h3 hf (hb _ hy).1
      (hs _ hz).1 (by rw [← heq,add_sub_cancel]; exact (hb _ ha').1) (hb _ hy).2
    refine ⟨p,mem_erase.mpr ⟨?_,hp⟩,hpz⟩
    rintro rfl
    have h₃ := (hs _ hz).2
    rw [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff] at h₃
    have hp : z ∈ period D := by
      rw [period_cast hd he]
      exact mem_filter.mpr ⟨mem_univ _,by
        rw [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff]; omega⟩
    exact disjoint_left.mp hdis (by simpa using mem_period.mp hp _ hn) hv
  have hkn := kneser hu hu.neg
  rw [← sub_eq_add_neg] at hkn
  change #(U+P) + #(-U+P) ≤ #D + #P at hkn
  have hneg := card_le_card (extend (-U) (zero_period (U-U)))
  rw [card_neg] at hneg
  change #U ≤ #(-U+P) at hneg
  have hc := card_le_card (union_subset hS (union_subset hdt hvt))
  have ha := card_union_add_card_inter S (D ∪ V)
  rw [inter_union_distrib_left,card_union_of_disjoint hdis] at ha
  have := card_union_le (S ∩ D) (S ∩ V)
  omega

end CoprimeOdd.ThirdsSplit
