module

public import CoprimeOdd.Kneser
public import CoprimeOdd.Definitions

/-! # Differences in a proper subset of an additive subgroup

The period of the difference set lies in that set, so its index in the
ambient subgroup is bounded below by the least prime factor of the order. -/

@[expose] public section

namespace CoprimeOdd
open Finset Kneser
open scoped Pointwise

lemma difference_size {G : Type} [AddCommGroup G] [Fintype G] [DecidableEq G]
    {B T : Finset G} (hb : B.Nonempty) (ht : ∀ x ∈ T, ∀ y ∈ T, x + y ∈ T)
    (hs : B - B ⊆ T) (hne : B - B ≠ T) :
    2 * B.card ≤ (B - B).card + T.card / T.card.minFac := by
  have hzero : (0 : G) ∈ B - B := by
    obtain ⟨b,hb⟩ := hb
    exact mem_sub.mpr ⟨b,hb,b,hb,sub_self _⟩
  have hp : period (B - B) ⊆ B - B := by
    intro x hx
    simpa using mem_period.mp hx _ hzero
  have hd : #(period (B - B)) ∣ #T := by
    apply period_dvd
    intro x hx
    exact mem_period.mpr fun y hy => ht y hy x (hs (hp hx))
  have hlt : #(period (B - B)) < #T := (card_le_card hp).trans_lt
    (card_lt_card ⟨hs,fun h => hne (Subset.antisymm hs h)⟩)
  obtain ⟨m,hm⟩ := hd
  have hm2 : 2 ≤ m := by
    by_contra! hm'
    have h := Nat.mul_le_mul_left #(period (B - B)) (show m ≤ 1 by omega)
    rw [← hm, mul_one] at h
    omega
  have hd' : m ∣ #T := by rw [hm]; exact dvd_mul_left _ _
  have hc : #(period (B - B)) ≤ #T / (#T).minFac := by
    apply (Nat.le_div_iff_mul_le (Nat.minFac_pos _)).mpr
    exact (Nat.mul_le_mul_left _ (Nat.minFac_le_of_dvd hm2 hd')).trans_eq hm.symm
  have hk := kneser hb hb.neg
  rw [← sub_eq_add_neg] at hk
  have h₁ := card_le_card (extend B (zero_period (B - B)))
  have h₂ := card_le_card (extend (-B) (zero_period (B - B)))
  rw [card_neg] at h₂
  omega

end CoprimeOdd
