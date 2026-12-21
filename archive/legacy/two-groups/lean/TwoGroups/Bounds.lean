module

public import TwoGroups.Sorting

public section
open Finset
namespace TwoGroups

variable {G : Type*} [Group G] [Fintype G] [DecidableEq G]
  {E : Type} [CommGroup E] [Fintype E] [DecidableEq E]

/-- Induct only on the unsplit factor. Each step transfers one central bit
to the ordered binary factor while preserving all earlier coordinates. -/
theorem upper_product (n : ℕ) (size : Fintype.card G = 2^n)
    (v : Binary E) (A : Finset (G × E)) : schur A ≤ maximum A.card := by
  classical
  induction n generalizing G E with
  | zero =>
    have : Subsingleton G := Fintype.card_le_one_iff_subsingleton.mp (by simp [size])
    let f : G × E ↪ E := ⟨Prod.snd, fun _ _ h => Prod.ext (Subsingleton.elim _ _) h⟩
    have h := Binary.upper (A.map f) v
    rw [card_map, schur_map _ (by intros; rfl)] at h
    exact h
  | succ n ih =>
    obtain ⟨z,hz,hc⟩ := central_bit size
    let L := Subgroup.zpowers z
    have : L.Normal := Subgroup.normal_of_le_center (Subgroup.zpowers_le.mpr hc)
    let : Fintype (G ⧸ L) := Fintype.ofFinite _
    have hL : Nat.card L = 2 := (Nat.card_zpowers z).trans hz
    have eq := L.card_mul_index
    rw [hL, Subgroup.index_eq_card, Nat.card_eq_fintype_card, Nat.card_eq_fintype_card, size,
      pow_succ, mul_comm 2] at eq
    have hQ := Nat.eq_of_mul_eq_mul_right (by decide : 0 < 2) eq
    obtain ⟨e,twist⟩ := coordinates (QuotientGroup.mk' L) (QuotientGroup.mk'_surjective L)
      (by rw [size,hQ,pow_succ]) z hz hc ((QuotientGroup.eq_one_iff z).mpr (Subgroup.mem_zpowers z))
    obtain ⟨B,card,le⟩ := split_step e twist A
    exact le.trans (by rw [← card]; exact ih hQ v.extend B)

theorem universal_max (n : ℕ) (size : Fintype.card G = 2^n) (A : Finset G) :
    schur A ≤ maximum A.card := by
  let f : G ↪ G × PUnit.{1} := ⟨fun x => (x,1), fun _ _ h => congrArg Prod.fst h⟩
  have h := upper_product n size Binary.empty (A.map f)
  rw [card_map, schur_map f (by intros; rfl)] at h
  exact h

theorem realize_min (n : ℕ) (size : Fintype.card G = 2^n) (a : ℕ) (ha : a ≤ 2^n) :
    ∃ A : Finset G, A.card = a ∧ schur A = minimum (2^n) a := by
  obtain ⟨B,hB,eq⟩ := realize_max n size (2^n - a) (Nat.sub_le _ _)
  have card : Bᶜ.card = a := by rw [card_compl,size,hB]; omega
  have h := minimum_of_maximum Bᶜ (by rw [compl_compl, hB, eq])
  rw [size,card] at h
  exact ⟨Bᶜ,card,h⟩

end TwoGroups
