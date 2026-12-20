module
public import WindowForcing.Collision

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace WindowForcing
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
