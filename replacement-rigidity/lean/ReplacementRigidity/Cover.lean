module

public import ReplacementRigidity.Residues
public import ReplacementRigidity.Lifts
import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
import Mathlib.MeasureTheory.Measure.Real

/-! A strip for error z is clipped to [3C/4,C]. Sum its length first over
all errors, then over possible lifts, to bound the number of tests. -/

public section
open Finset MeasureTheory
namespace ReplacementRigidity

private def strip (n M v U : ℕ) (C : ℝ) (z : ℤ) :=
  {x : ℝ | x ∈ Set.Icc (3 * C / 4) C ∧ U ∈ solutions M v (Nat.gcd M v * z) ∧
    |(v : ℝ) * x - n * ((Nat.gcd M v : ℤ) * z : ℤ)| ≤ M}

private theorem strip_length {n M v U : ℕ} {C : ℝ} (hv : 0 < v) (hC : 0 < C) (z : ℤ) :
    volume.real (strip n M v U C z) ≤
      if U ∈ solutions M v (Nat.gcd M v * z) then width M v C else 0 := by
  split
  · refine le_min ?_ ?_
    · have h : strip n M v U C z ⊆ Set.Icc (3 * C / 4) C := fun _ h ↦ h.1
      apply (measureReal_mono h measure_Icc_lt_top.ne).trans
      rw [Real.volume_real_Icc_of_le (by linarith)]
      linarith
    · let a : ℝ := n * ((Nat.gcd M v : ℤ) * z : ℤ)
      have hp : (0 : ℝ) < v := by exact_mod_cast hv
      have h : strip n M v U C z ⊆ Set.Icc ((a - M) / v) ((a + M) / v) := by
        intro x hx
        have he : |(v : ℝ) * x - a| ≤ M := hx.2.2
        rw [abs_le] at he
        exact ⟨(div_le_iff₀ hp).mpr (by linarith), (le_div_iff₀ hp).mpr (by linarith)⟩
      apply (measureReal_mono h measure_Icc_lt_top.ne).trans
      rw [Real.volume_real_Icc_of_le (by gcongr; linarith [Nat.cast_nonneg (α := ℝ) M])]
      exact le_of_eq (by ring)
  · rename_i he
    have h : strip n M v U C z = ∅ := Set.eq_empty_of_forall_notMem fun _ h ↦ he h.2.1
    simp [h]

/-- A finite union of bad strips covering an open test interval pays its full length. -/
theorem covered_length {n g q U : ℕ} {S : Finset ℕ} {a b C : ℝ}
    (hn : 0 < n) (hu : U < g * q) (hs : ∀ v ∈ S, 0 < v)
    (ha : 0 ≤ a) (hab : a < b) (hb : b ≤ C) (hlo : 3 * C / 4 ≤ a)
    (cover : ∀ x : ℝ, a < x → x < b → ∃ v ∈ S, ∃ e : ℤ, e ≠ 0 ∧ Hit n g q U v x e) :
    b - a ≤ ∑ v ∈ S, fee n (g * q) v U C := by
  let B := fun v ↦ ⋃ z ∈ indices n (g * q) v C, strip n (g * q) v U C z
  have h₁ : Set.Ioo a b ⊆ ⋃ v ∈ S, B v := by
    intro x hx
    obtain ⟨v, hv, e, he, hit⟩ := cover x hx.1 hx.2
    have hx' := ha.trans_lt hx.1
    have hxC := hx.2.le.trans hb
    obtain ⟨z, hz, rfl, hu'⟩ := index_of_hit hn hu hx' hxC he hit
    exact Set.mem_iUnion₂.mpr ⟨v, hv, Set.mem_iUnion₂.mpr ⟨z, hz, ⟨hlo.trans hx.1.le, hxC⟩, hu',
      by rw [Nat.cast_mul]; exact hit.2⟩⟩
  have h₂ : (⋃ v ∈ S, B v) ⊆ Set.Icc (3 * C / 4) C := by
    intro x hx
    obtain ⟨_, _, hx'⟩ := Set.mem_iUnion₂.mp hx
    obtain ⟨_, _, h⟩ := Set.mem_iUnion₂.mp hx'
    exact h.1
  rw [← Real.volume_real_Ioo_of_le hab.le]
  apply (measureReal_mono h₁ ((measure_mono h₂).trans_lt measure_Icc_lt_top).ne).trans
  apply (measureReal_biUnion_finset_le S B).trans
  apply sum_le_sum
  intro v hv
  exact (measureReal_biUnion_finset_le _ _).trans (sum_le_sum fun z _ ↦
    strip_length (hs v hv) ((ha.trans_lt hab).trans_le hb) z)

namespace Race
variable {R : Race} {q : ℕ} {T S : Finset ℕ} {P C a b : ℝ}

/-- Different F in a single period have disjoint sets of inverse lifts. -/
theorem usable_count (hc : R.LiftCost q P) (hf : ∀ F ∈ T, Nat.Coprime F q)
    (ht : T ⊆ Ico (R.n - q) R.n) :
    (T.card : ℝ) * R.g ≤ P * (T.biUnion (R.usable q)).card := by
  have hd : (T : Set ℕ).PairwiseDisjoint (R.usable q) := by
    intro F hF G hG hne
    apply disjoint_left.mpr
    intro U hU hU'
    have hf₁ := (mem_filter.mp hU).2.1
    have hf₂ := (mem_filter.mp hU').2.1
    have hq' := Nat.coprime_of_mul_modEq_one _ hf₁
    have he := Nat.ModEq.cancel_left_of_coprime hq'.symm (hf₁.trans hf₂.symm)
    obtain ⟨_, _⟩ := mem_Ico.mp (ht hF)
    obtain ⟨_, _⟩ := mem_Ico.mp (ht hG)
    exact hne (le_antisymm (he.le_of_lt_add (by omega)) (he.symm.le_of_lt_add (by omega)))
  rw [card_biUnion hd, Nat.cast_sum, mul_sum]
  simpa only [sum_const, nsmul_eq_mul] using
    (sum_le_sum (s := T) fun F h ↦ hc.2 F (hf F h))

/-- Double counting usable lifts and lengths. S need only include insertions
that can obstruct one of the tests. -/
theorem test_bound (hq : q ∈ R.H) (hc : R.LiftCost q P)
    (ht : T ⊆ Ico (R.n - q) R.n) (hf : ∀ F ∈ T, Nat.Coprime F q)
    (hs : S ⊆ R.I) (ha : 0 ≤ a) (hab : a < b) (hb : b ≤ C) (hlo : 3 * C / 4 ≤ a) (hlen : C / 4 ≤ b - a)
    (window : ∀ F ∈ T, ∀ x : ℝ, a < x → x < b →
      R.gap q < x * R.height q ∧ x * F < R.gap q)
    (exclude : ∀ F ∈ T, ∀ x : ℝ, a < x → x < b → ∀ U : ℕ, U * F ≡ 1 [MOD q] →
      ∀ v ∈ R.I, ∀ e : ℤ, Hit R.n R.g q U v x e → v ∈ S) :
    (T.card : ℝ) * R.n ≤ 10 * P * S.card * q := by
  let L := T.biUnion (R.usable q)
  let M := R.g * q
  have hM : 0 < M := Nat.mul_pos R.hg (mem_holes.mp hq).1
  have hp : 0 < P := zero_lt_one.trans_le hc.1
  have hC := (ha.trans_lt hab).trans_le hb
  have hS : ∀ v ∈ S, 0 < v := fun v h ↦ R.pos v (mem_sdiff.mp (hs h)).1
  have hL : L ⊆ range M := by
    intro U h
    obtain ⟨_, _, hu⟩ := mem_biUnion.mp h
    exact (mem_filter.mp hu).1
  have hw (U : ℕ) (hu : U ∈ L) : b - a ≤ ∑ v ∈ S, fee R.n M v U C := by
    apply covered_length R.npos (mem_range.mp (hL hu)) hS ha hab hb hlo
    obtain ⟨F, hF, hU⟩ := mem_biUnion.mp hu
    obtain ⟨_, hi, hd⟩ := mem_filter.mp hU
    intro x hx hx'
    obtain ⟨v, hv, e, hit⟩ := obstruction hq U x
    obtain ⟨hl, hxf⟩ := window F hF x hx hx'
    have hv' : v ∈ R.I := mem_sdiff.mpr ⟨hv, fun h ↦
      retained hq hi (mem_Ico.mp (ht hF)).1 (ha.trans_lt hx) hl hxf hv h hit⟩
    refine ⟨v, exclude F hF x hx hx' U hi v hv' e hit, e,?_, hit⟩
    rintro rfl
    obtain ⟨h₁, h₂⟩ := zero_hit hq hi hl hv' hit
    exact hd v h₁ h₂
  have hsum : (L.card : ℝ) * (b - a) ≤ S.card * (10 * (M : ℝ) * (C / 4) / R.n) := by
    calc
      _ = ∑ _U ∈ L, (b - a) := by simp [mul_sub]
      _ ≤ ∑ U ∈ L, ∑ v ∈ S, fee R.n M v U C := sum_le_sum hw
      _ ≤ ∑ U ∈ range M, ∑ v ∈ S, fee R.n M v U C :=
        sum_le_sum_of_subset_of_nonneg hL fun _ _ _ ↦ sum_nonneg fun _ _ ↦ fee_nonneg _ _ _ _ hC
      _ ≤ _ := by
        rw [sum_comm]
        simpa only [sum_const, nsmul_eq_mul] using
          (sum_le_sum fun v hv ↦ fee_bound R.npos hM (hS v hv) hC)
  have hc' : (T.card : ℝ) * R.g * (C / 4) ≤ P * (S.card * (10 * (M : ℝ) * (C / 4) / R.n)) := by
    calc
      _ ≤ P * L.card * (b - a) :=
        mul_le_mul (usable_count hc hf ht) hlen (by positivity) (by positivity)
      _ = P * (L.card * (b - a)) := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left hsum (by positivity)
  have hn : (0 : ℝ) < R.n := by exact_mod_cast R.npos
  have hg : (0 : ℝ) < R.g := by exact_mod_cast R.hg
  unfold M at hc'
  rw [Nat.cast_mul] at hc'
  field_simp at hc'
  linarith

/-- The initial family uses the interval d / Y < x < 4d / (3Y). -/
theorem basic_tests (hq : q ∈ R.H) (hc : R.LiftCost q P)
    (ht : T ⊆ Ico (R.n - q) R.n) (hf : ∀ F ∈ T, Nat.Coprime F q)
    (hy : ∀ F ∈ T, 4 * (F : ℝ) ≤ 3 * R.height q) :
    (T.card : ℝ) * R.n ≤ 10 * P * R.r * q := by
  let t := R.gap q / R.height q
  have hd := gap_pos hq
  have hY := height_pos hq
  have hp : 0 < t := div_pos hd hY
  apply test_bound (a := t) (b := 4 * t / 3) (C := 4 * t / 3) hq hc ht hf (Subset.refl R.I)
    hp.le (by linarith) le_rfl (by linarith) (by linarith)
  · intro F hF x hx hx'
    have he : t * R.height q = R.gap q := div_mul_cancel₀ _ hY.ne'
    exact ⟨he.symm.trans_lt (mul_lt_mul_of_pos_right hx hY), by
      linarith [mul_le_mul_of_nonneg_left (hy F hF) (hp.trans hx).le,
        mul_lt_mul_of_pos_right hx' hY]⟩
  · exact fun _ _ _ _ _ _ _ _ h _ _ ↦ h
