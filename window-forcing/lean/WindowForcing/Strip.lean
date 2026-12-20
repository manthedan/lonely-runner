module
public import WindowForcing.Lifts

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace WindowForcing
variable {N H D M b s v x y z u' d a n m p : ℕ} {V : Finset ℕ}

lemma witness_pos (hn : 0 < N) (hm : 0 < M) (ha : a ∈ units M)
    (h : Avoid N V M a) : 0 < K N V M := by
  rw [count_avoid hn hm]
  exact card_pos.mpr ⟨a, mem_filter.mpr ⟨ha, h⟩⟩

lemma signs (hn : 3 ≤ N) (g : strip N H M) (V : Finset ℕ) :
    K N V M = 2 * ((halves M).filter (Avoid N V M)).card := by
  obtain ⟨_, l, r⟩ := g
  have hm : 3 ≤ M := by omega
  rw [count_avoid (by omega) (by omega), ← double_count hm]
  congr 1
  apply filter_congr
  intro s hs
  have f := fold_same (half_mem.mp (fold_half hm (units_mem.mp hs).2)).2
  have d : fold M (2 * fold M s) = fold M (2 * s) := by
    apply (fold_iff (by omega)).mpr
    rcases (fold_iff (by omega)).mp f with e|e
    · left; push_cast; rw [e]
    · right; push_cast; rw [e, mul_neg]
  rw [second (by omega) l r, second (by omega) l r, f, d]

lemma forms (_hn : 3 ≤ N) (hV : Bounded V H) (g : strip N H M) (ha : a ∈ halves M) :
    Avoid N V M a ↔ gap V a ∧ M - 2 * a ∉ V ∧ M - a ∉ V := by
  obtain ⟨h, l, r⟩ := g
  obtain ⟨c, t⟩ := half_mem.mp ha
  rw [four hV (cop_pos (by omega) c) (z := M - 2 * a) (by omega) (by omega) h l r,
    show a + (M - 2 * a) = M - a by omega, gap, and_assoc]

lemma count_strip (hn : 3 ≤ N) (hV : Bounded V H) (g : strip N H M) :
    K N V M = 2 * ((halves M).filter fun a => gap V a ∧ M - 2 * a ∉ V ∧ M - a ∉ V).card := by
  rw [signs hn g]
  exact congrArg (fun S : Finset ℕ => 2 * S.card) (filter_congr fun _ => forms hn hV g)

lemma split_forms (hn : 3 ≤ N) (hV : Bounded V H) (g : strip N H M) (ha : a ∈ halves M) :
    (H + 2 * a < M → (Avoid N V M a ↔ gap V a)) ∧
    (H + a < M → (Avoid N V M a ↔ gap V a ∧ M - 2 * a ∉ V)) ∧
    (H < 2 * a → (Avoid N V M a ↔ a ∉ V ∧ M - 2 * a ∉ V ∧ M - a ∉ V)) := by
  have h : ∀ x, H < x → x ∉ V := fun x l t => l.not_ge (hV x t).2
  rw [forms hn hV g ha]
  refine ⟨fun l => ?_, fun l => ?_, fun l => ?_⟩
  · simp [h (M - 2 * a) (by omega), h (M - a) (by omega)]
  · simp [h (M - a) (by omega)]
  · simp [gap, h (2 * a) l]

lemma ladder_iff (hV : Bounded V H) (h : H + (M / N) * s < M) :
    Avoid N V M s ↔ ∀ j ∈ Icc 1 (M / N), j * s ∉ V := by
  constructor
  · intro e j hj hv
    exact e _ hv j (by simpa using (mem_Icc.mp hj).2) (by simp)
  · intro e v hv j hj c
    obtain ⟨l, r⟩ := hV v hv
    have t := Nat.mul_le_mul_right s hj
    rcases le_total 0 j with k|k
    · have q : (v : ZMod M) = ↑(j.natAbs * s) := by
        rw [Nat.cast_mul, ← Int.cast_natCast (R := ZMod M) j.natAbs, Int.natCast_natAbs, abs_of_nonneg k]; exact c
      have eq := cast_inj (by omega : v < M) (by omega : j.natAbs * s < M) q
      exact e _ (mem_Icc.mpr ⟨by by_contra! z; simp [show j.natAbs = 0 by omega] at eq; omega, hj⟩)
        (eq ▸ hv)
    · have q : (v : ZMod M) = -↑(j.natAbs * s) := by
        rw [Nat.cast_mul, ← Int.cast_natCast (R := ZMod M) j.natAbs, Int.natCast_natAbs, abs_of_nonpos k]
        simpa using c
      have d := (ZMod.natCast_eq_zero_iff (v + j.natAbs * s) M).mp
        (by rw [Nat.cast_add, q, neg_add_cancel])
      have := Nat.le_of_dvd (by omega) d
      omega

lemma top_fill (hn : 3 ≤ N) (hV : Bounded V H) (g : strip N H (2 * a + v))
    (hv : 0 < v) (c : a.Coprime v) (l : H + a < 2 * a + v) (e : gap V a)
    (z : K N V (2 * a + v) = 0) : v ∈ V := by
  have ha : a ∈ halves (2 * a + v) := half_mem.mpr
    ⟨(Nat.coprime_mul_right_add_right ..).mpr c, by omega⟩
  by_contra t
  have h := ((split_forms hn hV g ha).2.1 l).mpr ⟨e, by simpa using t⟩
  have := witness_pos (by omega) (by omega) (mem_filter.mp ha).1 h
  omega
