module
public import BandLaws.Lifts

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace BandLaws
variable {N H D M b s v x y z u d : ℕ} {V : Finset ℕ}

variable {W L j m : ℕ}

lemma slots_low (_hn : 0 < N) (l : L ≤ 3 * N) : capacity N L ≤ 1 := by
  apply Finset.sup_le_iff.mpr
  intro W hW
  have := (mem_Icc.mp hW).2
  have g : ∀ j ∈ slots N W, j = 1 ∨ j = 2 := by
    intro j hj
    obtain ⟨_, a, b⟩ := mem_filter.mp hj
    have : j < 3 := by nlinarith
    have : j ≠ 0 := by intro e; simp [e] at a
    omega
  apply card_le_one.mpr
  intro i hi j hj
  have a := (mem_filter.mp hi).2
  have b := (mem_filter.mp hj).2
  rcases g i hi with rfl|rfl <;> rcases g j hj with rfl|rfl <;> omega

lemma slots_le (hn : 0 < N) (l : L ≤ m * (2 * N)) : capacity N L ≤ m := by
  apply Finset.sup_le_iff.mpr
  intro W hW
  have hl := (mem_Icc.mp hW).2.trans l
  let k := W / (2 * N)
  have sub : slots N W ⊆ Ioc k (k + m) := by
    intro j hj
    obtain ⟨_, a, b⟩ := mem_filter.mp hj
    have g : W < (k + 1) * (2 * N) := Nat.lt_mul_of_div_lt (Nat.lt_succ_self _) (by omega)
    have e : j < k + 1 + m := by
      by_contra! he
      have := Nat.mul_le_mul_right (2 * N) he
      nlinarith
    exact mem_Ioc.mpr ⟨(Nat.div_lt_iff_lt_mul (by omega)).mpr a, by omega⟩
  exact (card_le_card sub).trans (by simp)

lemma slots_ceil (hn : 0 < N) (L : ℕ) : capacity N L ≤ ⌈L / (2 * (N : ℝ))⌉₊ := by
  apply slots_le hn
  exact_mod_cast (div_le_iff₀ (by positivity)).mp (Nat.le_ceil (L / (2 * (N : ℝ))))

lemma fixed_cap (hn : 0 < N) (hu : 2 * u < N) {C : ℝ} (h : (H : ℝ) ≤ C * N) :
    capacity N (H + u) ≤ ⌈(2 * C + 1) / 4⌉₊ := by
  refine (slots_ceil hn _).trans (Nat.ceil_mono ?_)
  rw [div_le_iff₀ (by positivity)]
  have e : 2 * (u : ℝ) < N := by exact_mod_cast hu
  push_cast
  nlinarith

def divisorsIn (N W : ℕ) := (slots N W).image (fun j => W / j)

lemma divisor_mem (p : 0 < W) (a : N < M) (b : M < 2 * N) (d : M ∣ W) :
    M ∈ divisorsIn N W := by
  obtain ⟨j, rfl⟩ := d
  have jpos : 0 < j := by by_contra! e; simp [Nat.eq_zero_of_le_zero e] at p
  exact mem_image.mpr ⟨j, mem_filter.mpr ⟨mem_range.mpr (by nlinarith), by nlinarith, by nlinarith⟩,
    Nat.mul_div_cancel _ jpos⟩

lemma divisor_cost (h : W ≤ L) : (divisorsIn N W).card ≤ capacity N L := by
  by_cases p : 0 < W
  · exact card_image_le.trans (le_sup (f := fun w => (slots N w).card) (mem_Icc.mpr ⟨p, h⟩))
  · simp [divisorsIn, slots, Nat.eq_zero_of_le_zero (not_lt.mp p)]

def charges (N u v : ℕ) :=
  divisorsIn N v ∪ divisorsIn N (v - u) ∪ divisorsIn N (v + u)

lemma charge_cost (l : v ≤ H) : (charges N u v).card ≤ 3 * capacity N (H + u) := by
  unfold charges
  refine (card_union_le ..).trans ((Nat.add_le_add
    ((card_union_le ..).trans (Nat.add_le_add (divisor_cost (by omega : v ≤ H + u))
      (divisor_cost (by omega : v - u ≤ H + u)))) (divisor_cost (by omega : v + u ≤ H + u))).trans ?_)
  omega

lemma charge (hV : Bounded V H) (hu : u ∉ V) (a : N + u < M) (b : M < 2 * N)
    (h : ¬ Avoid N V M u) : ∃ v ∈ top N V, M ∈ charges N u v := by
  rw [first (by omega) (by omega) b] at h
  by_cases f : Free V M
  · rw [and_iff_right f] at h
    push Not at h
    obtain ⟨v, hv, e⟩ := h
    have p := (hV v hv).1
    rcases (fold_iff (by omega)).mp e with g|g
    · have ne : v ≠ u := by grind
      have l : u + M ≤ v := le_of_not_gt fun lt => ne (only_lift g (by omega) lt)
      have d := (Nat.modEq_iff_dvd' (by omega : u ≤ v)).mp
        ((ZMod.natCast_eq_natCast_iff ..).mp g.symm)
      exact ⟨v, mem_filter.mpr ⟨hv, by omega⟩, mem_union_left _
        (mem_union_right _ (divisor_mem (by omega) (by omega) b d))⟩
    · rw [← add_eq_zero_iff_eq_neg, ← Nat.cast_add, ZMod.natCast_eq_zero_iff] at g
      have := Nat.le_of_dvd (by omega) g
      exact ⟨v, mem_filter.mpr ⟨hv, by omega⟩, mem_union_right _
        (divisor_mem (by omega) (by omega) b g)⟩
  · unfold Free at f
    push Not at f
    obtain ⟨v, hv, d⟩ := f
    have p := (hV v hv).1
    have := Nat.le_of_dvd p d
    exact ⟨v, mem_filter.mpr ⟨hv, by omega⟩, mem_union_left _
      (mem_union_left _ (divisor_mem p (by omega) b d))⟩

lemma third_general (hV : Bounded V H) (hu : u ∉ V) (S : Finset ℕ)
    (h : ∀ M ∈ S, N + u < M ∧ M < 2 * N) :
    S.card ≤ 3 * capacity N (H + u) * (top N V).card + unc N V S u := by
  have sub : S ⊆ (top N V).biUnion (charges N u) ∪ S.filter (fun M => Avoid N V M u) := by
    intro M hm
    by_cases e : Avoid N V M u
    · exact mem_union_right _ (mem_filter.mpr ⟨hm, e⟩)
    · exact mem_union_left _ (mem_biUnion.mpr (charge hV hu (h M hm).1 (h M hm).2 e))
  refine (card_le_card sub).trans ((card_union_le ..).trans (Nat.add_le_add_right ?_ _))
  refine card_biUnion_le.trans ((sum_le_sum fun v hv =>
    charge_cost (N := N) (u := u) (hV v (mem_filter.mp hv).1).2).trans ?_)
  simp [mul_comm, top]
