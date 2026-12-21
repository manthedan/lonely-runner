module
public import BandLaws.Collision

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace BandLaws
variable {N H D M b s v x y z u d : ℕ} {V : Finset ℕ}

lemma only_lift (h : (v : ZMod M) = x) (a : x < M) (b : v < x + M) : v = x := by
  have he := (ZMod.natCast_eq_natCast_iff ..).mp h
  rcases le_total v x with l|l
  · exact he.eq_of_lt_of_lt (by omega) a
  · have d := (Nat.modEq_iff_dvd' l).mp he.symm
    by_contra ne
    have := Nat.le_of_dvd (by omega) d
    omega

lemma fold_lifts (e : M = x + y) (a : 0 < x) (b : 0 < y)
    (l : v < x + M) (r : v < y + M) : fold M v = fold M x ↔ v = x ∨ v = y := by
  have g : (y : ZMod M) = -(x : ZMod M) := by
    rw [← add_eq_zero_iff_eq_neg, ← Nat.cast_add, Nat.add_comm, ← e, ZMod.natCast_self]
  rw [fold_iff (by omega), ← g]
  exact or_congr ⟨fun h => only_lift h (by omega) l, fun h => by rw [h]⟩
    ⟨fun h => only_lift h (by omega) r, fun h => by rw [h]⟩

lemma free_large (hV : Bounded V H) (h : H < M) : Free V M :=
  fun v hv d => (Nat.le_of_dvd (hV v hv).1 d).not_gt ((hV v hv).2.trans_lt h)

lemma free_double (hV : Bounded V H) (h : H < 2 * M) : Free V M ↔ M ∉ V := by
  constructor
  · exact fun f hv => f M hv dvd_rfl
  · intro g v hv d
    obtain ⟨p, l⟩ := hV v hv
    rcases small_dvd d (by omega) with a|a
    · omega
    · exact g (a ▸ hv)

lemma free_triple (hV : Bounded V H) (h : H < 3 * M) :
    Free V M ↔ M ∉ V ∧ 2 * M ∉ V := by
  constructor
  · exact fun f => ⟨fun hv => f M hv dvd_rfl, fun hv => f _ hv (dvd_mul_left ..)⟩
  · rintro ⟨a, b⟩ v hv ⟨j, rfl⟩
    obtain ⟨p, l⟩ := hV _ hv
    have : j < 3 := by nlinarith
    interval_cases j
    · simp at p
    · exact a (by simpa using hv)
    · exact b (by rwa [mul_comm])

lemma four (hV : Bounded V H) (hx : 0 < x) (hz : 0 < z) (e : M = 2 * x + z)
    (h : H < M) (a : 2 * N ≤ M) (b : M < 3 * N) :
    Avoid N V M x ↔ x ∉ V ∧ 2 * x ∉ V ∧ z ∉ V ∧ x + z ∉ V := by
  rw [second (by omega) a b, and_iff_right (free_large hV h)]
  have eq : ∀ v ∈ V, (fold M v ≠ fold M x ∧ fold M v ≠ fold M (2 * x)) ↔
      (v ≠ x ∧ v ≠ x + z) ∧ v ≠ 2 * x ∧ v ≠ z := by
    intro v hv
    have := (hV v hv).2
    simp only [ne_eq, fold_lifts (show M = x + (x + z) by omega) hx (by omega)
      (by omega : v < x + M) (by omega), fold_lifts e (by omega) hz
      (by omega : v < 2 * x + M) (by omega), not_or]
  grind

lemma mediant (hV : Bounded V H) (hx : 0 < x) (hy : x < y) (e : M = x + y)
    (h : H < 2 * x + y) (a : N ≤ M) (b : M < 2 * N) :
    Avoid N V M x ↔ x ∉ V ∧ y ∉ V ∧ M ∉ V := by
  rw [first (by omega) a b, free_double hV (by omega)]
  have eq : ∀ v ∈ V, fold M v ≠ fold M x ↔ v ≠ x ∧ v ≠ y := by
    intro v hv
    have := (hV v hv).2
    rw [ne_eq, fold_lifts e hx (by omega) (by omega) (by omega), not_or]
  grind

lemma schur (hV : Bounded V H) (P : Finset (ℕ × ℕ))
    (hp : ∀ p ∈ P, 0 < p.1 ∧ p.1 < p.2 ∧ p.1.Coprime p.2 ∧
      p.1 + p.2 ∈ Ico N (2 * N) ∧ H < 2 * p.1 + p.2 ∧ p.1 ∉ V ∧ p.2 ∉ V ∧ p.1 + p.2 ∉ V) :
    2 * P.card ≤ ∑ M ∈ Ico N (2 * N), K N V M := by
  have maps : Set.MapsTo (fun p : ℕ × ℕ => p.1 + p.2) ↑P ↑(Ico N (2 * N)) :=
    fun p h => (hp p h).2.2.2.1
  rw [card_eq_sum_card_fiberwise maps, mul_sum]
  apply sum_le_sum
  intro m hm
  obtain ⟨a, b⟩ := mem_Ico.mp hm
  by_cases h : 3 ≤ m
  · rw [witness_halves (by omega) h a b]
    apply Nat.mul_le_mul_left
    apply card_le_card_of_injOn Prod.fst
    · rintro ⟨x, y⟩ hxy
      obtain ⟨g, e⟩ := mem_filter.mp hxy
      obtain ⟨p, l, c, _, t, hx, hy, hz⟩ := hp _ g
      dsimp at *
      subst m
      exact mem_filter.mpr ⟨half_mem.mpr ⟨by rw [add_comm]; exact Nat.coprime_add_self_right.mpr c,
        by omega⟩, (mediant hV p l rfl t a b).mpr ⟨hx, hy, hz⟩⟩
    · rintro ⟨x, y⟩ u ⟨z, w⟩ v e
      have f := (mem_filter.mp u).2
      have g := (mem_filter.mp v).2
      dsimp at *
      exact Prod.ext e (by omega)
  · have empty : (P.filter fun p => p.1 + p.2 = m) = ∅ := by
      apply filter_eq_empty_iff.mpr
      intro p hp'
      obtain ⟨g, l, _⟩ := hp _ hp'
      omega
    rw [empty, card_empty, mul_zero]
    omega
