module
public import BandLaws.Lifts

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace BandLaws
variable {N H D M b s v x y z u d : ℕ} {V : Finset ℕ}

variable {A B C k w : ℕ}

lemma candidates (ap : A + C = 2 * B) (hB : 2 * H < 3 * B) (hC : 2 * H < 3 * C)
    (hz : z ≤ H) (hw : 0 < w ∧ w ≤ H) (p : 0 < k) (t : k = z + C - A)
    (h : H < k + C) (e : fold C w = fold C k) :
    w = k ∨ w + A = z ∨ w + z = A ∨ w + z = 2 * B := by
  rcases (fold_iff (by omega)).mp e with g|g
  · by_cases l : k ≤ w
    · have d := (Nat.modEq_iff_dvd' l).mp ((ZMod.natCast_eq_natCast_iff ..).mp g.symm)
      have := small_dvd d (by omega)
      omega
    · have d := (Nat.modEq_iff_dvd' (by omega : w ≤ k)).mp ((ZMod.natCast_eq_natCast_iff ..).mp g)
      have := small_dvd d (by omega)
      omega
  · rw [← add_eq_zero_iff_eq_neg, ← Nat.cast_add, ZMod.natCast_eq_zero_iff] at g
    obtain ⟨i, hi⟩ := g
    have g : w + k < 3 * C := by omega
    have : i < 3 := by nlinarith
    interval_cases i <;> omega

lemma shift_alternative (hV : Bounded V H) (ap : A + C = 2 * B)
    (ha : 3 ≤ A) (hb : 3 ≤ B) (hB : 2 * H < 3 * B) (hC : 2 * H < 3 * C)
    (a : N ≤ C) (b : C < 2 * N) (f : Free V C) (hz : Shift V H A B C z) :
    z ∈ repeated V A ∨ z ∈ repeated V B ∨ Avoid N V C (z + C - A) := by
  obtain ⟨vz, h, p, ne, ca, cb, _⟩ := hz
  rw [first (by omega) a b, and_iff_right f]
  by_cases h1 : z ∈ repeated V A
  · exact Or.inl h1
  by_cases h2 : z ∈ repeated V B
  · exact Or.inr (Or.inl h2)
  refine Or.inr (Or.inr ?_)
  intro w hw e
  rcases candidates ap hB hC (hV z vz).2 (hV w hw) p rfl h e with u|u|u|u
  · exact ne (u ▸ hw)
  · apply h1
    refine mem_filter.mpr ⟨mem_filter.mpr ⟨vz, ca⟩, w, hw, by omega, ?_⟩
    apply (fold_iff (by omega)).mpr
    left
    rw [← u, Nat.cast_add, ZMod.natCast_self, add_zero]
  · apply h1
    refine mem_filter.mpr ⟨mem_filter.mpr ⟨vz, ca⟩, w, hw, ?_, ?_⟩
    · intro g
      have := ca.eq_one_of_dvd (show z ∣ A from ⟨2, by omega⟩)
      omega
    · apply (fold_iff (by omega)).mpr
      right
      rw [← add_eq_zero_iff_eq_neg, ← Nat.cast_add, u, ZMod.natCast_self]
  · apply h2
    refine mem_filter.mpr ⟨mem_filter.mpr ⟨vz, cb⟩, w, hw, ?_, ?_⟩
    · intro g
      have := cb.eq_one_of_dvd (show z ∣ B by rw [show z = B by omega])
      omega
    · apply (fold_iff (by omega)).mpr
      right
      rw [← add_eq_zero_iff_eq_neg, ← Nat.cast_add, u, Nat.cast_mul, ZMod.natCast_self, mul_zero]

lemma shift_bound (hV : Bounded V H) (ap : A + C = 2 * B)
    (ha : 3 ≤ A) (hb : 3 ≤ B) (hB : 2 * H < 3 * B) (hC : 2 * H < 3 * C)
    (a : N ≤ C) (b : C < 2 * N) (f : Free V C) :
    (V.filter (Shift V H A B C)).card ≤ 2 * coll V A + 2 * coll V B + 2 * K N V C := by
  let T := V.filter (Shift V H A B C)
  let S := T.filter fun z => Avoid N V C (z + C - A)
  have sub : T ⊆ repeated V A ∪ repeated V B ∪ S := by
    intro z hz
    rcases shift_alternative hV ap ha hb hB hC a b f (mem_filter.mp hz).2 with e|e|e
    · exact mem_union_left _ (mem_union_left _ e)
    · exact mem_union_left _ (mem_union_right _ e)
    · exact mem_union_right _ (mem_filter.mpr ⟨hz, e⟩)
  refine (card_le_card sub).trans ((card_union_le ..).trans (Nat.add_le_add
    ((card_union_le ..).trans (Nat.add_le_add (repeated_bound ha V) (repeated_bound hb V))) ?_))
  have hc : 0 < C := by omega
  rw [count_avoid (by omega) hc, ← card_range 2, ← card_product]
  apply card_le_card_of_injOn (fun z => ((z + C - A) / C, (z + C - A)%C))
  · intro z hz
    obtain ⟨g, e⟩ := mem_filter.mp hz
    obtain ⟨vz, _, _, _, _, _, c⟩ := (mem_filter.mp g).2
    have := (hV z vz).2
    refine mem_product.mpr ⟨mem_range.mpr ((Nat.div_lt_iff_lt_mul hc).mpr (by omega)),
      mem_filter.mpr ⟨units_mem.mpr ⟨Nat.mod_lt _ hc, ?_⟩, ?_⟩⟩
    · rw [← ZMod.isUnit_iff_coprime, residue_cast, ZMod.isUnit_iff_coprime]
      exact c
    · intro v hv j hj
      rw [residue_cast]
      exact e v hv j hj
  · intro x hx y hy e
    have px := (mem_filter.mp (mem_filter.mp hx).1).2.2.2.1
    have py := (mem_filter.mp (mem_filter.mp hy).1).2.2.2.1
    simp only [Prod.mk.injEq] at e
    have g := Nat.div_add_mod (x + C - A) C
    rw [e.1, e.2, Nat.div_add_mod] at g
    omega
