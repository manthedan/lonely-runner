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

theorem union_estimate {V : Finset ℕ} (hv : ∀ v ∈ V, 0 < v) (hne : V.Nonempty)
    {c : ℝ} (hc : 0 < c) (hc' : c < 1 / 2) :
    1 - 2 * c ≤ volume.real (uncovered V c) := by
  let D := 2 * c / V.card
  have hn : (1 : ℝ) ≤ V.card := by exact_mod_cast card_pos.mpr hne
  have hn' : (0 : ℝ) < V.card := by linarith
  have hD : 0 < D := by unfold D; positivity
  have hD' : D < 1 := by unfold D; rw [div_lt_iff₀ hn']; linarith
  have h := cover_of_last hv (c := c) (D := D) (by unfold D; ring) hD'
    (fun v _ => Set.Icc 0 (D / v)) (fun _ _ => by finiteness)
    (by
      intro v i t _ _ hl
      have hh := hl.1
      unfold hit edge at hh
      unfold edge
      constructor <;> linarith)
  have he : ∀ v ∈ V, ∑ _i ∈ range v, volume.real (Set.Icc 0 (D / v)) = D := by
    intro v htv
    have hv' := hv v htv
    rw [sum_const, card_range, nsmul_eq_mul, Real.volume_real_Icc_of_le (by positivity),
      sub_zero, mul_div_cancel₀ _ (by positivity)]
  rw [sum_congr rfl he, sum_const, nsmul_eq_mul, show V.card * D = 2 * c from
    mul_div_cancel₀ _ hn'.ne'] at h
  linarith

theorem quantitative {V : Finset ℕ} (hv : ∀ v ∈ V, 0 < v) (hn : 2 ≤ V.card)
    {c p : ℝ} (hc : 1 / 2 ≤ c) (hp : 0 < p) (hslack : 2 * c + 8 * p ≤ 3 / 2)
    (hb : smallRatioDensity V c (1 / p ^ 2) ≤ p ^ 2) :
    p / (1 + (4 / p) / (2 * p)) ≤ volume.real (uncovered V c) := by
  have hp' : p ≤ 1 / 16 := by linarith
  have hc' : c ≤ 3 / 4 := by linarith
  have hs : c * (1 + p) < 1 := by nlinarith
  have h := finite_bound hv hn hc hp (by linarith) (show 0 < 4 / p by positivity)
    (show 0 < 1 / p ^ 2 by positivity) hs hb
  rw [show (1 + 1 / p) / (1 / p ^ 2) = p ^ 2 + p by field_simp,
      show (6 + 2 / p) * p ^ 2 = 6 * p ^ 2 + 2 * p by field_simp,
      show 2 * (4 / p) * p = 8 by field_simp; norm_num] at h
  have hsq : (2 * c) ^ 2 ≤ 9 / 4 := by nlinarith
  have hfar := mul_le_mul_of_nonneg_left hsq (show 0 ≤ p ^ 2 + p by positivity)
  have hwing := mul_le_mul_of_nonneg_left hsq hp.le
  rw [div_le_iff₀' (by positivity)]
  nlinarith [mul_le_mul_of_nonneg_left hc' hp.le]

theorem admissible (c : ℝ) (hc : c < 3 / 4) :
    ∃ T ε δ : ℝ, 0 < T ∧ 0 < ε ∧ 0 < δ ∧
      ∀ V : Finset ℕ, V.Nonempty → (V.card = 1 → c < 1 / 2) →
        (∀ v ∈ V, 0 < v) → smallRatioDensity V c T ≤ ε →
        δ ≤ volume.real (uncovered V c) ∧
        ∃ t ∈ Set.Icc (0 : ℝ) 1, ∀ v ∈ V, c / V.card < distToInt (v * t) := by
  rcases le_or_gt c 0 with h | h
  · refine ⟨1, 1, 1, zero_lt_one, zero_lt_one, zero_lt_one, fun V _ _ hv _ => ?_⟩
    have hm := nonpositive_measure hv h
    exact ⟨hm, strict_witness zero_lt_one hm⟩
  rcases lt_or_ge c (1 / 2) with hsmall | hlarge
  · have hd : 0 < 1 - 2 * c := by linarith
    refine ⟨1, 1, _, zero_lt_one, zero_lt_one, hd, fun V hn _ hv _ => ?_⟩
    have hm := union_estimate hv hn h hsmall
    exact ⟨hm, strict_witness hd hm⟩
  let p := (3 / 2 - 2 * c) / 8
  have hp : 0 < p := by unfold p; linarith
  have hd : 0 < p / (1 + (4 / p) / (2 * p)) := by positivity
  refine ⟨1 / p ^ 2, p ^ 2, _, by positivity, by positivity, hd, fun V hne hsingle hv hb => ?_⟩
  have hn : 2 ≤ V.card := by
    have h₁ : V.card ≠ 1 := fun he => hlarge.not_gt (hsingle he)
    have h₂ := card_pos.mpr hne
    omega
  have hm := quantitative hv hn hlarge hp (by unfold p; linarith) hb
  exact ⟨hm, strict_witness hd hm⟩

theorem general (c : ℝ) (hc : c < 3 / 4) :
    ∃ T ε δ : ℝ, 0 < T ∧ 0 < ε ∧ 0 < δ ∧
      ∀ V : Finset ℕ, 2 ≤ V.card → (∀ v ∈ V, 0 < v) → smallRatioDensity V c T ≤ ε →
        δ ≤ volume.real (uncovered V c) ∧
        ∃ t ∈ Set.Icc (0 : ℝ) 1, ∀ v ∈ V, c / V.card < distToInt (v * t) := by
  obtain ⟨T, ε, δ, hT, hε, hδ, H⟩ := admissible c hc
  exact ⟨T, ε, δ, hT, hε, hδ, fun V hn => H V (card_pos.mp (by omega)) (by omega)⟩

end CoprimeClearance
