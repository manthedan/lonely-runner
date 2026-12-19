module

public import GroupCubes.Links
public import GroupCubes.Kneser

/-! The full stabilizer of a difference set. Its quotient preserves sum-freeness. -/
@[expose] public section
noncomputable section
namespace GroupCubes
open Finset Function Kneser
open scoped Pointwise Classical

variable {G : Type*} [AddCommGroup G] [Fintype G] {A : Finset G}

def diff (A : Finset G) := A + -A

omit [Fintype G] in
lemma mem_diff {x : G} : x ∈ diff A ↔ ∃ a ∈ A, ∃ b ∈ A, a - b = x := by
  simp only [diff, mem_add, mem_neg, sub_eq_add_neg]
  constructor
  · rintro ⟨a, ha, _, ⟨b, hb, rfl⟩, e⟩
    exact ⟨a, ha, b, hb, e⟩
  · rintro ⟨a, ha, b, hb, e⟩
    exact ⟨a, ha, -b, ⟨b, hb, rfl⟩, e⟩

def stab (A : Finset G) : AddSubgroup G where
  carrier := ↑(period (diff A))
  zero_mem' := zero_period _
  add_mem' := period_add
  neg_mem' := period_neg

lemma stab_card (A : Finset G) : Nat.card (stab A) = #(period (diff A)) := by
  let P := period (diff A)
  change Nat.card P = #P
  rw [Nat.card_eq_fintype_card, Fintype.card_coe]

lemma stab_subset (ha : A.Nonempty) : period (diff A) ⊆ diff A := by
  obtain ⟨x, hx⟩ := ha
  have hz : (0:G) ∈ diff A := mem_diff.mpr ⟨x, hx, x, hx, sub_self x⟩
  intro y hy
  simpa using mem_period.mp hy 0 hz

lemma kneser_diff (ha : A.Nonempty) :
    2 * #(A + period (diff A)) ≤ #(diff A) + #(period (diff A)) := by
  have hn : (-A).Nonempty := by
    obtain ⟨x, hx⟩ := ha
    exact ⟨-x, mem_neg.mpr ⟨x, hx, rfl⟩⟩
  have h := kneser ha hn
  have hk : #(A + period (diff A)) ≤ #(-A + period (diff A)) := by
    apply card_le_card_of_injOn (fun x => -x) _ neg_injective.injOn
    intro x hx
    obtain ⟨a, h₁, b, h₂, rfl⟩ := mem_add.mp hx
    exact mem_add.mpr ⟨-a, mem_neg.mpr ⟨a, h₁, rfl⟩, -b, period_neg h₂, by abel_nf⟩
  rw [two_mul]
  exact le_trans (Nat.add_le_add_left hk _) h

lemma SF.miss (h : SF A) : Disjoint (A + period (diff A)) (diff A) := by
  refine disjoint_left.mpr fun x hx hd => ?_
  obtain ⟨a, ha, b, hb, rfl⟩ := mem_add.mp hx
  have ha' : a ∈ diff A := by simpa using mem_period.mp (period_neg hb) _ hd
  obtain ⟨u, hu, v, hv, e⟩ := mem_diff.mp ha'
  exact h a ha v hv (by rwa [← e, sub_add_cancel])

lemma SF.bound (h : SF A) (ha : A.Nonempty) :
    3 * #(A + period (diff A)) ≤ Fintype.card G + #(period (diff A)) := by
  have hu := card_le_univ ((A + period (diff A)) ∪ diff A)
  rw [card_union_of_disjoint h.miss] at hu
  have := kneser_diff ha
  omega

lemma SF.index_bound (h : SF A) (ha : A.Nonempty) :
    (3 * dens A - 1) * (stab A).index ≤ 1 := by
  have hc := h.bound ha
  have he := card_le_card (extend A (zero_period (diff A)))
  have hi := (stab A).index_mul_card
  rw [stab_card, Nat.card_eq_fintype_card] at hi
  have ht : (3:ℚ) * #A ≤ Fintype.card G + (#(period (diff A)) : ℚ) := by
    exact_mod_cast (show 3 * #A ≤ Fintype.card G + #(period (diff A)) by omega)
  rw [dens_eq]
  have hi' : ((stab A).index : ℚ) * #(period (diff A)) = Fintype.card G := by exact_mod_cast hi
  have hp : (0:ℚ) < Fintype.card G := by positivity
  field_simp
  nlinarith [mul_le_mul_of_nonneg_left ht (Nat.cast_nonneg (α := ℚ) (stab A).index)]

lemma SF.image {Q : Type*} [AddCommGroup Q] [DecidableEq Q]
    (h : SF A) {φ : G →+ Q} (he : φ.ker = stab A) : SF (A.image φ) := by
  intro x hx y hy hz
  obtain ⟨a, ha, rfl⟩ := mem_image.mp hx
  obtain ⟨b, hb, rfl⟩ := mem_image.mp hy
  obtain ⟨c, hc, e⟩ := mem_image.mp hz
  have hp : c - b - a ∈ φ.ker := by rw [AddMonoidHom.mem_ker, map_sub, map_sub, e]; abel
  rw [he] at hp
  exact disjoint_left.mp h.miss
    (mem_add.mpr ⟨a, ha, c-b-a, hp, add_sub_cancel ..⟩) (mem_diff.mpr ⟨c, hc, b, hb, rfl⟩)

lemma thick_pull {Q : Type*} [AddCommGroup Q] [DecidableEq Q]
    {φ : G →+ Q} (he : φ.ker = stab A) :
    A + period (diff A) = pull φ (A.image φ) := by
  ext x
  rw [mem_pull, mem_image, mem_add]
  constructor
  · rintro ⟨a, ha, b, hb, rfl⟩
    change b ∈ stab A at hb
    rw [← he, AddMonoidHom.mem_ker] at hb
    exact ⟨a, ha, by simp [hb]⟩
  · rintro ⟨a, ha, e⟩
    refine ⟨a, ha, x-a, ?_, add_sub_cancel ..⟩
    change x-a ∈ stab A
    rw [← he, AddMonoidHom.mem_ker, map_sub, e, sub_self]

lemma SF.support {Q : Type*} [AddCommGroup Q] [DecidableEq Q] [Fintype Q]
    (h : SF A) (ha : A.Nonempty) {φ : G →+ Q} (hf : Surjective φ)
    (he : φ.ker = stab A) :
    SF (A.image φ) ∧ dens A ≤ dens (A.image φ) ∧ 3 * #(A.image φ) ≤ Fintype.card Q + 1 := by
  have hd := pull_dens hf (A.image φ)
  rw [← thick_pull he] at hd
  refine ⟨h.image he, ?_, ?_⟩
  · rw [← hd, dens_eq, dens_eq]
    exact div_le_div_of_nonneg_right
      (by exact_mod_cast card_le_card (extend A (zero_period (diff A)))) (by positivity)
  have hi := (stab A).index_mul_card
  rw [stab_card, ← he, ker_index hf, Nat.card_eq_fintype_card, Nat.card_eq_fintype_card] at hi
  rw [dens_eq, dens_eq, div_eq_div_iff (by positivity) (by positivity)] at hd
  have ht : #(A + period (diff A)) * Fintype.card Q = #(A.image φ) * Fintype.card G := by
    exact_mod_cast hd
  have hb := Nat.mul_le_mul_right (Fintype.card Q) (h.bound ha)
  rw [mul_assoc, ht, add_mul, mul_comm (#(period (diff A))), hi] at hb
  apply Nat.le_of_mul_le_mul_right _ (Fintype.card_pos (α := G))
  rw [add_mul, one_mul, mul_assoc, mul_comm (Fintype.card Q)]
  exact hb

end GroupCubes
