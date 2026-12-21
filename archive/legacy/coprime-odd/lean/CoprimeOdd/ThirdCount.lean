module

public import CoprimeOdd.Definitions

/-! # Counting in the three residue classes

Two translates inside the difference set measure the cost of an
occupied difference. When no difference is occupied, the bound for a
proper difference set suffices unless all labels are differences.
-/

@[expose] public section

namespace CoprimeOdd
open Finset
open scoped Pointwise

/-- A difference with few representations forces a large difference set. -/
lemma difference_overlap {G : Type} [AddCommGroup G] [DecidableEq G]
    {B : Finset G} {z : G} (hz : z ∈ B - B) :
    2 * B.card ≤ (B - B).card + (B.filter fun y => y + z ∈ B).card := by
  obtain ⟨u,hu,v,hv,rfl⟩ := mem_sub.mp hz
  let D (a : G) := B.image (· - a)
  have inside (a : G) (ha : a ∈ B) : D a ⊆ B - B := by
    intro x hx
    obtain ⟨y,hy,rfl⟩ := mem_image.mp hx
    exact mem_sub.mpr ⟨y,hy,a,ha,rfl⟩
  have back (a x : G) (hx : x ∈ D a) : x + a ∈ B := by
    obtain ⟨y,hy,rfl⟩ := mem_image.mp hx
    rwa [sub_add_cancel]
  have hI : #(D u ∩ D v) ≤ #(B.filter fun y => y + (u-v) ∈ B) := by
    refine card_le_card_of_injOn (· + v) ?_ (add_left_injective v).injOn
    intro x hx
    obtain ⟨hxu,hxv⟩ := mem_inter.mp hx
    refine mem_filter.mpr ⟨back v x hxv,?_⟩
    change x + v + (u - v) ∈ B
    rw [show x + v + (u - v) = x + u by abel]
    exact back u x hxu
  have hc (a : G) : #(D a) = #B := card_image_of_injective _ sub_left_injective
  have he := card_union_add_card_inter (D u) (D v)
  rw [hc,hc,← two_mul] at he
  rw [← he]
  exact Nat.add_le_add (card_le_card (union_subset (inside u hu) (inside v hv))) hI

/-- Combine the difference-set estimate and the two overlap bounds.
The repeated nonzero class contributes twice by symmetry. -/
lemma three_count {G : Type} [AddCommGroup G] [DecidableEq G]
    {A B T : Finset G} {e : ℕ}
    (hs : A ⊆ T) (hd : B - B ⊆ T)
    (hk : B - B ≠ T → 2 * B.card ≤ (B - B).card + T.card / T.card.minFac)
    (hi : (A ∩ (B - B)).card ≤ e)
    (hj : ∀ z ∈ A, (B.filter fun y => y + z ∈ B).card ≤ e)
    (hb : 2 * B.card ≤ T.card + e) :
    A.card + 2 * B.card ≤ T.card + max (2 * e) (T.card / T.card.minFac) := by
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

end CoprimeOdd
