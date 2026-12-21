module

public import CoprimeOdd.MultiplesAux
public import CoprimeOdd.ThirdKneser
public import CoprimeOdd.ThirdCount
public import CoprimeOdd.ThirdArithmetic

/-! Three residue classes. A represented difference in the zero row
forces every representation to fail a prime test. If there is no such
difference, Kneser bounds the loss by a proper period. -/

@[expose] public section
namespace CoprimeOdd
open Finset
open scoped Pointwise

variable {n : ℕ} [NeZero n] {A : Finset (ZMod n)}

private lemma exceptional (hd : 3 ∣ n) (S : Finset (ZMod n)) (r : ZMod 3)
    (hr : ∀ x ∈ S, ZMod.castHom hd (ZMod 3) x = r)
    (hb : ∀ x ∈ S, ∃ p ∈ other n, p ∣ x.val) : S.card ≤ budget n := by
  let F := fun p : ℕ => S.filter fun x => p ∣ x.val
  have hs : S ⊆ (other n).biUnion F := by
    intro x hx
    obtain ⟨p,hp,hpx⟩ := hb _ hx
    exact mem_biUnion.mpr ⟨p,hp,mem_filter.mpr ⟨hx,hpx⟩⟩
  refine ((card_le_card hs).trans card_biUnion_le).trans (sum_le_sum ?_)
  intro p hp
  obtain ⟨hne,hp⟩ := mem_erase.mp hp
  obtain ⟨hpr,hpd,_⟩ := Nat.mem_primeFactors.mp hp
  have hc := (Nat.coprime_primes Nat.prime_three hpr).mpr hne.symm
  have hd' := hc.mul_dvd_of_dvd_of_dvd hd hpd
  have : NeZero (3*p) := ⟨(Nat.pos_of_dvd_of_pos hd' (NeZero.pos n)).ne'⟩
  rcases (F p).eq_empty_or_nonempty with hh|⟨y,hy⟩
  · simp [hh]
  rw [← card_cast_fiber hd' 0]
  apply card_le_card_of_injOn (fun x => x-y) _ (fun _ _ _ _ h => sub_left_inj.mp h)
  intro x hx
  obtain ⟨hx,hpx⟩ := mem_filter.mp hx
  obtain ⟨hy,hpy⟩ := mem_filter.mp hy
  refine mem_filter.mpr ⟨mem_univ _,?_⟩
  rw [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff]
  apply hc.mul_dvd_of_dvd_of_dvd
  · have h : ZMod.castHom hd (ZMod 3) (x-y) = 0 := by rw [map_sub,hr _ hx,hr _ hy,sub_self]
    rwa [ZMod.castHom_apply,ZMod.cast_eq_val,ZMod.natCast_eq_zero_iff] at h
  · have : NeZero p := ⟨hpr.ne_zero⟩
    rw [← ZMod.natCast_eq_zero_iff, ZMod.natCast_val, ZMod.cast_sub hpd,
        ZMod.cast_eq_val, ZMod.cast_eq_val, (ZMod.natCast_eq_zero_iff _ _).mpr hpx,
        (ZMod.natCast_eq_zero_iff _ _).mpr hpy,sub_self]

private lemma obstruction (hd : 3 ∣ n) (hf : Free A) {x y : ZMod n}
    (hx : x ∈ A) (hy : y ∈ A) (hz : x+y ∈ A)
    (hr : ZMod.castHom hd (ZMod 3) x = 1) :
    ∃ p ∈ other n, p ∣ x.val ∧ p ∣ y.val := by
  obtain ⟨p,hp,hxy,hn⟩ := Nat.Prime.not_coprime_iff_dvd.mp (hf x hx y hy hz)
  have hh := Nat.dvd_gcd_iff.mp hxy
  have hne : p ≠ 3 := by
    rintro rfl
    rw [ZMod.castHom_apply,ZMod.cast_eq_val,(ZMod.natCast_eq_zero_iff _ _).mpr hh.1] at hr
    exact zero_ne_one hr
  exact ⟨p,mem_erase.mpr ⟨hne,hp.mem_primeFactors hn (NeZero.ne _)⟩,hh⟩

theorem third_bound (hd : 3 ∣ n) (hs : Symmetric A) (hf : Free A) :
    A.card ≤ n / 3 + max (2*budget n) ((n/3) / (n/3).minFac) := by
  let f := ZMod.castHom hd (ZMod 3)
  let T := univ.filter fun x => f x = 0
  let S := A.filter fun x => f x = 0
  let B := A.filter fun x => f x = 1
  let C := A.filter fun x => f x = -1
  have hc : -B = C := by
    ext x
    rw [mem_neg,mem_filter]
    constructor
    · rintro ⟨y,hy,rfl⟩
      exact ⟨hs _ (mem_filter.mp hy).1, by rw [map_neg,(mem_filter.mp hy).2]⟩
    · rintro ⟨hx,he⟩
      exact ⟨-x,mem_filter.mpr ⟨hs _ hx,by rw [map_neg,he,neg_neg]⟩,neg_neg _⟩
  have hcard : A.card = S.card + 2*B.card := by
    have hn := sum_card_fiberwise_eq_card_filter A univ f
    rw [filter_true_of_mem (fun _ _ => mem_univ _),
      show (univ : Finset (ZMod 3)) = {0,1,-1} by decide,
      sum_insert (by decide),sum_insert (by decide),sum_singleton] at hn
    change #S + (#B + #C) = #A at hn
    rw [← hc, card_neg] at hn
    omega
  have ht : T.card = n/3 := card_cast_fiber hd 0
  have hS : S ⊆ T := fun _ h => mem_filter.mpr ⟨mem_univ _,(mem_filter.mp h).2⟩
  have hD : B - B ⊆ T := by
    intro z hz
    obtain ⟨u,hu,v,hv,rfl⟩ := mem_sub.mp hz
    exact mem_filter.mpr ⟨mem_univ _,by
      rw [map_sub,(mem_filter.mp hu).2,(mem_filter.mp hv).2,sub_self]⟩
  rw [hcard,← ht]
  rcases B.eq_empty_or_nonempty with hh|⟨x,hx⟩
  · have := card_le_card hS
    rw [hh,card_empty]
    omega
  refine three_count hS hD (difference_size ⟨x,hx⟩ ?_ hD) ?_ ?_ ?_
  · intro u hu v hv
    exact mem_filter.mpr ⟨mem_univ _,by
      rw [map_add,(mem_filter.mp hu).2,(mem_filter.mp hv).2,zero_add]⟩
  · apply exceptional hd _ 0 (fun z hz => (mem_filter.mp (mem_inter.mp hz).1).2)
    intro z hz
    obtain ⟨ha,hd'⟩ := mem_inter.mp hz
    obtain ⟨u,hu,v,hv,rfl⟩ := mem_sub.mp hd'
    obtain ⟨p,hp,_,hpd⟩ := obstruction hd hf (mem_filter.mp hv).1 (mem_filter.mp ha).1
      (by rw [add_sub_cancel]; exact (mem_filter.mp hu).1) (mem_filter.mp hv).2
    exact ⟨p,hp,hpd⟩
  · intro z hz
    apply exceptional hd _ 1 (fun y hy => (mem_filter.mp (mem_filter.mp hy).1).2)
    intro y hy
    obtain ⟨hy,hh⟩ := mem_filter.mp hy
    obtain ⟨p,hp,hpd,_⟩ := obstruction hd hf (mem_filter.mp hy).1 (mem_filter.mp hz).1
      (mem_filter.mp hh).1 (mem_filter.mp hy).2
    exact ⟨p,hp,hpd⟩
  · let D := B.image (x + ·)
    have hu : #(C ∪ D) ≤ n / 3 := by
      rw [← card_cast_fiber hd (-1)]
      apply card_le_card
      intro y hy
      refine mem_filter.mpr ⟨mem_univ _,?_⟩
      rcases mem_union.mp hy with hy|hy
      · exact (mem_filter.mp hy).2
      obtain ⟨z,hz,rfl⟩ := mem_image.mp hy
      change f (x+z) = -1
      rw [map_add,(mem_filter.mp hx).2,(mem_filter.mp hz).2]
      decide
    have hi : #(C ∩ D) ≤ budget n := by
      apply exceptional hd _ (-1) (fun z hz => (mem_filter.mp (mem_inter.mp hz).1).2)
      intro z hz
      obtain ⟨ha,hh⟩ := mem_inter.mp hz
      obtain ⟨y,hy,rfl⟩ := mem_image.mp hh
      obtain ⟨p,hp,hpx,hpy⟩ := obstruction hd hf (mem_filter.mp hx).1 (mem_filter.mp hy).1
        (mem_filter.mp ha).1 (mem_filter.mp hx).2
      refine ⟨p,hp,?_⟩
      rw [ZMod.val_add,Nat.dvd_mod_iff (Nat.dvd_of_mem_primeFactors (mem_erase.mp hp).2)]
      exact Nat.dvd_add hpx hpy
    have he := card_union_add_card_inter C D
    have he' : #D = #B := card_image_of_injective _ (add_right_injective x)
    have hh : #C = #B := hc ▸ card_neg _
    omega

end CoprimeOdd
