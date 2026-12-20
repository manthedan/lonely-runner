module

public import ReplacementRigidity.Lifts

/-! Count a hole twice when it lies in the upper half. Each reduced
denominator b contributes at most 2b incidences with those weights. -/

@[expose] public section

open Finset
namespace ReplacementRigidity.Race
noncomputable section
variable {R : Race} {q v : ℕ}

/-- The multiplier lies above t. It is below 2b or at most t + b.
In the upper half of the template it is also at most 2t + 1. -/
theorem active_limits (hq : q ∈ R.H) (hv : v ∈ R.active q) :
    let l := R.num v / q
    let t := R.num v / R.n
    t < l ∧ (l < 2 * R.den v ∨ l ≤ t + R.den v) ∧ (R.n ≤ 2 * q → l ≤ 2 * t + 1) := by
  let l := R.num v / q
  let t := R.num v / R.n
  obtain ⟨_, he, hl, _⟩ := active_window hq hv
  have ht : R.num v < (t + 1) * R.n := (Nat.div_lt_iff_lt_mul R.npos).mp (Nat.lt_succ_self _)
  refine ⟨(Nat.div_lt_iff_lt_mul R.npos).mpr hl,?_,?_⟩
  · have hy : R.height q ≤ max (R.n : ℝ) (2 * R.gap q) := by
      by_cases hp : R.Paired q
      · rw [height_paired hp]
        apply le_trans _ (le_max_left _ _)
        linarith [pair_small hq (R.mult_spec hp), Nat.cast_nonneg (α := ℝ) R.n]
      · rw [height_unpaired hp]
        exact max_le_max (by linarith [Nat.cast_nonneg (α := ℝ) R.n]) le_rfl
    have h := (mem_active.mp hv).2.2.trans_le
      (mul_le_mul_of_nonneg_left hy (Nat.cast_nonneg (R.den v)))
    rcases le_total (2 * R.gap q) (R.n : ℝ) with h1|h1
    · right
      rw [max_eq_left h1] at h
      have hh : l * R.n < R.num v + R.den v * R.n := by
        rw [← he]
        unfold gap at h
        exact_mod_cast (show (l : ℝ) * R.n < l * (q : ℝ) + R.den v * (R.n : ℝ) by
          change (l : ℝ) * _ < _ at h
          linarith)
      have hh' : l < t + R.den v + 1 := by
        apply (Nat.mul_lt_mul_right R.npos).mp
        linarith
      exact Nat.le_of_lt_succ hh'
    · left
      rw [max_eq_right h1] at h
      exact_mod_cast (mul_lt_mul_iff_left₀ (gap_pos hq)).mp
        (show (l : ℝ) * R.gap q < 2 * R.den v * R.gap q by
          change (l : ℝ) * _ < _ at h
          linarith)
  · intro hq'
    change l * q = R.num v at he
    have h : l < 2 * (t + 1) := by
      apply (Nat.mul_lt_mul_right R.npos).mp
      nlinarith [Nat.mul_le_mul_left l hq']
    change l ≤ 2 * t + 1
    omega

/-- Count a hole in the upper half twice. This pays for the smaller test interval. -/
theorem double_count (R : Race) (v : ℕ) :
    let S := R.H.filter fun q ↦ v ∈ R.active q
    S.card + (S.filter fun q ↦ R.n ≤ 2 * q).card ≤ 2 * R.den v := by
  let S := R.H.filter fun q ↦ v ∈ R.active q
  let f := fun q ↦ R.num v / q
  let t := R.num v / R.n
  let b := R.den v
  have hi : Set.InjOn f (S : Set ℕ) := by
    intro q hq u hu e
    obtain ⟨hp, he, _⟩ := active_window (mem_filter.mp hq).1 (mem_filter.mp hq).2
    obtain ⟨_, he',_⟩ := active_window (mem_filter.mp hu).1 (mem_filter.mp hu).2
    apply Nat.mul_left_cancel hp
    rw [he, show R.num v / q = R.num v / u from e, he']
  have hs : S.card ≤ max (2 * b - 1) (t + b) - t := by
    rw [← Nat.card_Ioc]
    apply card_le_card_of_injOn f _ hi
    intro q hq
    obtain ⟨hl, h, _⟩ := active_limits (mem_filter.mp hq).1 (mem_filter.mp hq).2
    apply mem_Ioc.mpr
    change t < f q at hl
    change f q < 2 * b ∨ f q ≤ t + b at h
    omega
  have ht : (S.filter fun q ↦ R.n ≤ 2 * q).card ≤ 2 * t + 1 - t := by
    rw [← Nat.card_Ioc]
    apply card_le_card_of_injOn f _ (hi.mono (coe_subset.mpr (filter_subset _ _)))
    intro q hq
    obtain ⟨hq',h⟩ := mem_filter.mp hq
    obtain ⟨hl, _, hu⟩ := active_limits (mem_filter.mp hq').1 (mem_filter.mp hq').2
    exact mem_Ioc.mpr ⟨hl, hu h⟩
  have hh := card_le_card (filter_subset (fun q ↦ R.n ≤ 2 * q) S)
  change S.card + (S.filter fun q ↦ R.n ≤ 2 * q).card ≤ 2 * b
  omega

theorem weight_budget (R : Race) :
    (∑ q ∈ R.H, R.weight q) + (∑ q ∈ R.H with R.n ≤ 2 * q, R.weight q) ≤
      2 * (R.fractional.card : ℝ) := by
  classical
  have he (T : Finset ℕ) : ∑ q ∈ T, R.weight q =
      ∑ v ∈ R.fractional, ((T.filter fun q ↦ v ∈ R.active q).card : ℝ) * (1 / (R.den v : ℝ)) := by
    simp only [weight, active, sum_filter]
    rw [sum_comm]
    apply sum_congr rfl
    intro v hv
    rw [← sum_filter, sum_const, nsmul_eq_mul]
    simp [hv]
  rw [he, he, ← sum_add_distrib, mul_comm, ← nsmul_eq_mul, ← sum_const]
  apply sum_le_sum
  intro v hv
  rw [← add_mul,← mul_div_assoc, mul_one, div_le_iff₀
    (by exact_mod_cast R.den_pos v : (0 : ℝ) < R.den v)]
  simpa only [filter_filter, and_comm] using
    (show ((R.H.filter fun q ↦ v ∈ R.active q).card : ℝ) +
      (((R.H.filter fun q ↦ v ∈ R.active q).filter fun q ↦ R.n ≤ 2 * q).card : ℝ) ≤
      2 * (R.den v : ℝ) by exact_mod_cast R.double_count v)

open Classical in
def unpaired (R : Race) := R.H.filter fun q ↦ ¬ R.Paired q

theorem fractional_le (R : Race) : R.fractional.card ≤ R.unpaired.card := by
  classical
  let S := R.H.filter R.Paired
  let f := fun q ↦ R.g * (R.mult q * q)
  have hi : Set.InjOn f (S : Set ℕ) := by
    apply pair_injective (n := R.n) R.hg
    intro q hq
    obtain ⟨hh, hp⟩ := mem_filter.mp hq
    exact ⟨(mem_holes.mp hh).2.1, (R.mult_spec hp).1, (R.mult_spec hp).2.1⟩
  have hs : S.image f ⊆ R.I \ R.fractional := by
    intro v hv
    obtain ⟨q, hq, rfl⟩ := mem_image.mp hv
    exact mem_sdiff.mpr ⟨(R.mult_spec (mem_filter.mp hq).2).2.2,
      fun h ↦ (mem_filter.mp h).2 (dvd_mul_right _ _)⟩
  have hc := card_le_card hs
  rw [card_image_of_injOn hi, card_sdiff_of_subset (show R.fractional ⊆ R.I from filter_subset _ _)] at hc
  have he : S.card + R.unpaired.card = R.I.card := by
    apply Eq.trans _ R.hcard
    exact card_filter_add_card_filter_not _
  have hf : R.fractional.card ≤ R.I.card := card_le_card (filter_subset _ _)
  omega

theorem cheap_hole (R : Race) (h : ¬ Matched R.n R.g R.V) :
    ∃ q ∈ R.H, ¬ R.Paired q ∧
      ((R.n ≤ 2 * q ∧ R.LiftCost q 4) ∨ (2 * q < R.n ∧ R.LiftCost q 16)) := by
  classical
  have hs : R.unpaired.Nonempty := by
    unfold Matched at h
    push Not at h
    obtain ⟨q, hp, hq, hv, h⟩ := h
    refine ⟨q, mem_filter.mpr ⟨mem_holes.mpr ⟨hp, hq, hv⟩,?_⟩⟩
    rintro ⟨k, hk, hd, hi⟩
    exact h k hk hd hi
  let f := fun q ↦ R.weight q + if R.n ≤ 2 * q then R.weight q else 0
  have he : ∑ q ∈ R.unpaired, f q ≤ ∑ _q ∈ R.unpaired, (2 : ℝ) := by
    apply le_trans (b := ∑ q ∈ R.H, f q)
    · apply sum_le_sum_of_subset_of_nonneg (filter_subset _ _)
      intro q _ _
      have := R.weight_nonneg q
      unfold f
      split <;> linarith
    unfold f
    rw [sum_add_distrib, ← sum_filter, sum_const, nsmul_eq_mul, mul_comm]
    exact R.weight_budget.trans (mul_le_mul_of_nonneg_left (Nat.cast_le.mpr R.fractional_le) (by norm_num))
  obtain ⟨q, hq, hf⟩ := exists_le_of_sum_le hs he
  obtain ⟨hh, hp⟩ := mem_filter.mp hq
  refine ⟨q, hh, hp,?_⟩
  unfold f at hf
  by_cases hn : R.n ≤ 2 * q
  · rw [ite_eq_left hn] at hf
    have hc := weighted_cost hh (show R.weight q ≤ 1 by linarith)
    rw [mul_one, two_mul, Real.exp_add, Real.exp_log (by norm_num : (0 : ℝ) < 2)] at hc
    norm_num at hc
    exact Or.inl ⟨hn, hc⟩
  · rw [ite_eq_right hn, add_zero] at hf
    have hc := weighted_cost hh hf
    rw [mul_two, Real.exp_add, two_mul, Real.exp_add, Real.exp_log (by norm_num : (0 : ℝ) < 2)] at hc
    norm_num at hc
    exact Or.inr ⟨lt_of_not_ge hn, hc⟩
