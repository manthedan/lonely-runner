module

public import CoprimeOdd.WaveThirdsFour

/-! Labels divisible by at least two primes other than three are
uniformly distributed across the three residue classes. Translate by
multiples of the product of all tested primes other than three. -/

@[expose] public section
namespace CoprimeOdd.ThirdsSplit
open Finset

lemma uniform_count {n : ℕ} [NeZero n] (hd : 3 ∣ n) {i : ZMod 3} {S : Finset (ZMod n)}
    (hr : ∀ x ∈ S, ZMod.castHom hd (ZMod 3) x = i) :
    3 * #(S ∩ doubleHits n) ≤ #(doubleHits n) := by
  let D := ∏ p ∈ other n, p
  have hc : Nat.Coprime 3 D :=
    Nat.coprime_prod_right_iff.mpr fun p hp => (other_info hp).2.2
  have hD : (D : ZMod 3) ≠ 0 :=
    (ZMod.natCast_eq_zero_iff _ _).not.mpr (Nat.prime_three.coprime_iff_not_dvd.mp hc)
  let F (a : ZMod 3 × ZMod n) := a.2 + ↑(a.1.val * D)
  have shift (p : ℕ) (hp : p ∈ other n) (j : ZMod 3) (x : ZMod n)
      (hx : x ∈ hits n p) : F (j,x) ∈ hits n p := by
    have hpD : p ∣ D := dvd_prod_of_mem (fun p => p) hp
    have hpn := (other_info hp).2.1
    refine mem_filter.mpr ⟨mem_univ _,?_⟩
    change p ∣ (x + ↑(j.val * D)).val
    rw [ZMod.val_add,Nat.dvd_mod_iff hpn,ZMod.val_natCast]
    exact Nat.dvd_add (mem_filter.mp hx).2 ((Nat.dvd_mod_iff hpn).mpr (dvd_mul_of_dvd_right hpD _))
  have cast (j : ZMod 3) (x : ZMod n) (hx : x ∈ S) :
      ZMod.castHom hd (ZMod 3) (F (j,x)) = i + j * ↑D := by
    change ZMod.castHom hd (ZMod 3) (x + ↑(j.val * D)) = _
    rw [map_add,hr _ hx,map_natCast,Nat.cast_mul,ZMod.natCast_zmod_val]
  rw [show 3 = #(univ : Finset (ZMod 3)) by decide,← card_product]
  apply card_le_card_of_injOn F
  · rintro ⟨j,x⟩ h
    obtain ⟨p,hp,h⟩ := mem_biUnion.mp (mem_inter.mp (mem_product.mp h).2).2
    obtain ⟨q,hq,h⟩ := mem_biUnion.mp h
    obtain ⟨hx,hy⟩ := mem_inter.mp h
    exact mem_biUnion.mpr ⟨p,hp,mem_biUnion.mpr ⟨q,hq,mem_inter.mpr
      ⟨shift p hp j x hx,shift q (mem_filter.mp hq).1 j x hy⟩⟩⟩
  · rintro ⟨j,x⟩ hx ⟨k,y⟩ hy h
    have h' := congrArg (ZMod.castHom hd (ZMod 3)) h
    rw [cast _ _ (mem_inter.mp (mem_product.mp hx).2).1,
      cast _ _ (mem_inter.mp (mem_product.mp hy).2).1] at h'
    have hj := mul_right_cancel₀ hD (add_left_cancel h')
    subst k
    exact Prod.ext rfl (add_right_cancel h)

end CoprimeOdd.ThirdsSplit
