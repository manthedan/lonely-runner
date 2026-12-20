module

public import CoprimeClearance.Aggregate
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

/-! Choose the width, height cutoff and density tolerance as functions of the strict slack. -/

@[expose] public section
noncomputable section
namespace CoprimeClearance
open MeasureTheory Set Finset

theorem nonpositive_measure {V : Finset ℕ} (hv : ∀ v ∈ V, 0 < v) {c : ℝ} (hc : c ≤ 0) :
    1 ≤ volume.real (uncovered V c) := by
  let S := ⋃ v ∈ V, ⋃ i ∈ range (v + 1), ({(i : ℝ) / v} : Set ℝ)
  have hf : S.Finite := V.finite_toSet.biUnion fun v _ =>
    (range (v + 1)).finite_toSet.biUnion fun i _ => finite_singleton _
  have h : Set.Icc (0 : ℝ) 1 ⊆ uncovered V c ∪ S := by
    intro t ht
    by_cases hu : t ∈ uncovered V c
    · exact Or.inl hu
    have h₀ : t ∉ uncovered V 0 := by
      intro h
      apply hu
      exact ⟨ht, fun v hv' => lt_of_le_of_lt
        (div_le_div_of_nonneg_right hc (Nat.cast_nonneg _)) (h.2 v hv')⟩
    obtain ⟨v, hv', i, hi, hh⟩ := find_hit hv (c := 0) (D := 0) (by simp) zero_lt_one ht h₀
    simp only [hit, edge, zero_div, sub_zero, add_zero] at hh
    exact Or.inr (Set.mem_iUnion₂.mpr ⟨v, hv', Set.mem_iUnion₂.mpr ⟨i, hi,
      Set.mem_singleton_iff.mpr (le_antisymm hh.2 hh.1)⟩⟩)
  have hm := (measureReal_mono h (measure_union_lt_top (uncovered_fin V c).lt_top
    (by rw [hf.measure_zero volume]; exact ENNReal.zero_lt_top)).ne).trans (measureReal_union_le _ _)
  rwa [Real.volume_real_Icc_of_le zero_le_one, sub_zero, show volume.real S = 0 by
    simp [measureReal_def, hf.measure_zero volume], add_zero] at hm

theorem strict_witness {V : Finset ℕ} {c δ : ℝ} (hδ : 0 < δ)
    (h : δ ≤ volume.real (uncovered V c)) :
    ∃ t ∈ Set.Icc (0 : ℝ) 1, ∀ v ∈ V, c / V.card < distToInt (v * t) := by
  have hn : (uncovered V c).Nonempty := by
    by_contra! he
    rw [he, measureReal_empty] at h
    linarith
  exact hn

theorem below_limit {c : ℝ} (hc : 0 < c) (hc' : c < 1 / Real.sqrt 2) :
    2 * c ^ 2 < 1 := by
  have h : c * Real.sqrt 2 < 1 := (lt_div_iff₀ (by positivity)).mp hc'
  have h' : (c * Real.sqrt 2) ^ 2 < 1 ^ 2 := by gcongr
  rw [mul_pow, Real.sq_sqrt (by norm_num)] at h'
  linarith

theorem quantitative {V : Finset ℕ} (hv : ∀ v ∈ V, 0 < v) (hn : 2 ≤ V.card)
    {c p : ℝ} (hc : 0 < c) (hp : 0 < p) (hslack : 2 * c ^ 2 + 16 * p ≤ 1)
    (hb : smallRatioDensity V c (1 / p ^ 2) ≤ p ^ 2) :
    p / (1 + (4 / p) / (2 * p)) ≤ volume.real (uncovered V c) := by
  have hp' : p ≤ 1 / 16 := by nlinarith [sq_nonneg c]
  have hc' : c ≤ 3 / 4 := by nlinarith
  have hs : c * (1 + p) < 1 := by nlinarith
  have h := finite_bound hv hn hc hp (by linarith) (show 0 < 4 / p by positivity)
    (show 0 < 1 / p ^ 2 by positivity) hs hb
  have hk : coeff p (1 / p ^ 2) ≤ 1 + 4 * p := by
    unfold coeff
    rw [show (1 + 1 / p) / (1 / p ^ 2) = p ^ 2 + p by field_simp]
    have ha : (1 + 2 * p) / (1 + p) ≤ 1 + p := by
      rw [div_le_iff₀ (by positivity)]; nlinarith
    nlinarith
  have hg : 6 + 2 / p ≤ 12 / p := by field_simp; linarith
  have h₁ : (2 * p * (2 * c) ^ 2 + p * (2 * c)) / (2 * (4 / p) * p) ≤ p := by
    rw [show 2 * (4 / p) * p = 8 by field_simp; norm_num, div_le_iff₀ (by norm_num : (0 : ℝ) < 8)]
    nlinarith [mul_le_mul_of_nonneg_left hslack hp.le, mul_le_mul_of_nonneg_left hc' hp.le]
  have h₂ : ((1 + 4 * p) * (2 * c) ^ 2 + (12 / p) * p ^ 2) / 2 ≤ 1 - 6 * p := by
    rw [show (12 / p) * p ^ 2 = 12 * p by field_simp]
    nlinarith [mul_le_mul_of_nonneg_left hslack hp.le]
  rw [div_le_iff₀' (by positivity)]
  linarith [mul_le_mul_of_nonneg_right hk (sq_nonneg (2 * c)),
    mul_le_mul_of_nonneg_right hg (sq_nonneg p)]

theorem general (c : ℝ) (hc : c < 1 / Real.sqrt 2) :
    ∃ T ε δ : ℝ, 0 < T ∧ 0 < ε ∧ 0 < δ ∧
      ∀ V : Finset ℕ, 2 ≤ V.card → (∀ v ∈ V, 0 < v) → smallRatioDensity V c T ≤ ε →
        δ ≤ volume.real (uncovered V c) ∧
        ∃ t ∈ Set.Icc (0 : ℝ) 1, ∀ v ∈ V, c / V.card < distToInt (v * t) := by
  rcases le_or_gt c 0 with h | h
  · refine ⟨1, 1, 1, zero_lt_one, zero_lt_one, zero_lt_one, fun V _ hv _ => ?_⟩
    have hm := nonpositive_measure hv h
    exact ⟨hm, strict_witness zero_lt_one hm⟩
  let p := (1 - 2 * c ^ 2) / 16
  have hp : 0 < p := div_pos (sub_pos.mpr (below_limit h hc)) (by norm_num)
  have hd : 0 < p / (1 + (4 / p) / (2 * p)) := by positivity
  refine ⟨1 / p ^ 2, p ^ 2, _, by positivity, by positivity, hd, fun V hn hv hb => ?_⟩
  have hm := quantitative hv hn h hp (by unfold p; linarith) hb
  exact ⟨hm, strict_witness hd hm⟩

end CoprimeClearance
