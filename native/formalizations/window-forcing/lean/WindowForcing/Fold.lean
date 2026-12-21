module
public import WindowForcing.Band

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace WindowForcing
variable {N H D M b s v x y z u d : ℕ} {V : Finset ℕ}

lemma small_dvd (h : M ∣ x) (e : x < 2 * M) : x = 0 ∨ x = M := by
  obtain ⟨k, rfl⟩ := h
  have : k < 2 := by nlinarith
  interval_cases k <;> simp

lemma residue_cast (M x : ℕ) : ((x % M : ℕ) : ZMod M) = x :=
  (ZMod.natCast_eq_natCast_iff' ..).mpr (Nat.mod_mod ..)

lemma fold_iff (hm : 0 < M) : fold M x = fold M y ↔
    (x : ZMod M) = y ∨ (x : ZMod M) = -(y : ZMod M) := by
  rw [← residue_cast M x, ← residue_cast M y, ZMod.natCast_eq_natCast_iff',
    Nat.mod_mod, Nat.mod_mod, ← add_eq_zero_iff_eq_neg, ← Nat.cast_add, ZMod.natCast_eq_zero_iff]
  have a := Nat.mod_lt x hm
  have b := Nat.mod_lt y hm
  unfold fold
  constructor
  · intro h
    by_cases e : x%M = y%M
    · exact Or.inl e
    · right; rw [show x%M + y%M = M by omega]
  · rintro (h|h)
    · rw [h]
    · have := small_dvd h (by omega)
      omega

lemma fold_same (h : 2 * x < M) : fold M x = x := by
  rw [fold, Nat.mod_eq_of_lt (by omega)]
  omega

lemma fold_cop (hm : 0 < M) (h : fold M x = fold M y) (c : y.Coprime M) : x.Coprime M := by
  rw [← ZMod.isUnit_iff_coprime] at c ⊢
  rcases (fold_iff hm).mp h with e|e
  · rwa [e]
  · rw [e]; exact c.neg

lemma cop_pos (hm : 2 ≤ M) (c : x.Coprime M) : 0 < x := by
  by_contra! e
  rw [Nat.eq_zero_of_le_zero e, Nat.coprime_zero_left] at c
  omega

lemma fold_half (hm : 3 ≤ M) (c : x.Coprime M) : fold M x ∈ halves M := by
  have a := Nat.mod_lt x (by omega : 0 < M)
  have cp : (x%M).Coprime M := by
    rw [← ZMod.isUnit_iff_coprime, residue_cast, ZMod.isUnit_iff_coprime]
    exact c
  have b : 2 * (x%M) ≠ M := by
    intro e
    have t := cp.eq_one_of_dvd (show x%M ∣ M by exact ⟨2, by omega⟩)
    omega
  have l : 2 * fold M x < M := by unfold fold; omega
  exact mem_filter.mpr ⟨units_mem.mpr ⟨by omega,
    fold_cop (by omega) (fold_same l) c⟩, l⟩

lemma half_mem : x ∈ halves M ↔ x.Coprime M ∧ 2 * x < M := by
  simp only [halves, mem_filter, units_mem]
  exact ⟨fun h => ⟨h.1.2, h.2⟩, fun h => ⟨⟨by omega, h.1⟩, h.2⟩⟩

lemma fold_two (hm : 3 ≤ M) (h : x ∈ halves M) :
    ((units M).filter fun s => fold M s = x).card = 2 := by
  obtain ⟨c, a⟩ := half_mem.mp h
  have p := cop_pos (by omega) c
  have f : fold M (M - x) = x := by rw [fold, Nat.mod_eq_of_lt (by omega)]; omega
  apply card_eq_two.mpr
  refine ⟨x, M - x, by omega, ?_⟩
  ext s
  simp only [mem_filter, units_mem, mem_insert, mem_singleton]
  constructor
  · rintro ⟨⟨l, _⟩, e⟩
    rw [fold, Nat.mod_eq_of_lt l] at e
    omega
  · rintro (rfl|rfl)
    · exact ⟨⟨by omega, c⟩, fold_same a⟩
    · exact ⟨⟨by omega, fold_cop (by omega) (f.trans (fold_same a).symm) c⟩, f⟩

lemma double_count (hm : 3 ≤ M) (P : ℕ → Prop) [DecidablePred P] :
    ((units M).filter fun s => P (fold M s)).card = 2 * ((halves M).filter P).card := by
  have maps : Set.MapsTo (fold M) ↑((units M).filter fun s => P (fold M s))
      ↑((halves M).filter P) := by
    intro s hs
    obtain ⟨a, b⟩ := mem_filter.mp hs
    exact mem_filter.mpr ⟨fold_half hm (units_mem.mp a).2, b⟩
  rw [card_eq_sum_card_fiberwise maps]
  calc
    _ = ∑ _x ∈ (halves M).filter P, 2 := by
      apply sum_congr rfl
      intro x hx
      obtain ⟨l, p⟩ := mem_filter.mp hx
      rw [← fold_two hm l]
      congr 1
      ext s
      simp only [mem_filter]
      exact ⟨fun h => ⟨h.1.1, h.2⟩, fun h => ⟨⟨h.1, h.2.symm ▸ p⟩, h.2⟩⟩
    _ = _ := by simp [mul_comm]

lemma halves_card (hm : 3 ≤ M) : M.totient = 2 * (halves M).card := by
  simpa [units_card] using double_count hm (fun _ => True)

lemma first (hn : 0 < N) (a : N ≤ M) (b : M < 2 * N) :
    Avoid N V M s ↔ Free V M ∧ ∀ v ∈ V, fold M v ≠ fold M s := by
  have k : M / N = 1 := by
    have := (Nat.le_div_iff_mul_le hn).mpr (show 1 * N ≤ M by omega)
    have := (Nat.div_lt_iff_lt_mul hn).mpr b
    omega
  constructor
  · intro h
    refine ⟨avoid_free h, ?_⟩
    intro v hv e
    rcases (fold_iff (by omega)).mp e with e|e
    · exact h v hv 1 (by omega) (by simpa using e)
    · exact h v hv (-1) (by omega) (by simpa using e)
  · rintro ⟨f, h⟩ v hv j hj e
    rcases (show j = 0 ∨ j = 1 ∨ j = -1 by omega) with rfl|rfl|rfl
    · exact f v hv ((ZMod.natCast_eq_zero_iff ..).mp (by simpa using e))
    · exact h v hv ((fold_iff (by omega)).mpr (Or.inl (by simpa using e)))
    · exact h v hv ((fold_iff (by omega)).mpr (Or.inr (by simpa using e)))

lemma second (hn : 0 < N) (a : 2 * N ≤ M) (b : M < 3 * N) :
    Avoid N V M s ↔ Free V M ∧ ∀ v ∈ V,
      fold M v ≠ fold M s ∧ fold M v ≠ fold M (2 * s) := by
  have k : M / N = 2 := by
    have := (Nat.le_div_iff_mul_le hn).mpr a
    have := (Nat.div_lt_iff_lt_mul hn).mpr b
    omega
  constructor
  · intro h
    refine ⟨avoid_free h, ?_⟩
    intro v hv
    constructor
    · intro e
      rcases (fold_iff (by omega)).mp e with e|e
      · exact h v hv 1 (by omega) (by simpa using e)
      · exact h v hv (-1) (by omega) (by simpa using e)
    · intro e
      rcases (fold_iff (by omega)).mp e with e|e
      · exact h v hv 2 (by omega) (by simpa using e)
      · exact h v hv (-2) (by omega) (by simpa using e)
  · rintro ⟨f, h⟩ v hv j hj e
    rcases (show j = 0 ∨ j = 1 ∨ j = -1 ∨ j = 2 ∨ j = -2 by omega) with rfl|rfl|rfl|rfl|rfl
    · exact f v hv ((ZMod.natCast_eq_zero_iff ..).mp (by simpa using e))
    · exact (h v hv).1 ((fold_iff (by omega)).mpr (Or.inl (by simpa using e)))
    · exact (h v hv).1 ((fold_iff (by omega)).mpr (Or.inr (by simpa using e)))
    · exact (h v hv).2 ((fold_iff (by omega)).mpr (Or.inl (by simpa using e)))
    · exact (h v hv).2 ((fold_iff (by omega)).mpr (Or.inr (by simpa using e)))
