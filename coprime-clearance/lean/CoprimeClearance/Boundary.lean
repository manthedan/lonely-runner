module

public import CoprimeClearance.Consequences
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! The singleton obstruction is exact. The elementary union bound handles its admissible range. -/

@[expose] public section
noncomputable section
namespace CoprimeClearance
open MeasureTheory Set Finset

theorem singleton_fail (v : ℕ) (c T : ℝ) (hc : 1 / 2 ≤ c) :
    smallRatioDensity {v} c T = 0 ∧ uncovered {v} c = ∅ := by
  constructor
  · simp [smallRatioDensity]
  apply Set.eq_empty_of_forall_notMem
  intro t ht
  have h := ht.2 v (mem_singleton_self v)
  rw [Finset.card_singleton, Nat.cast_one, div_one, distance_round] at h
  exact (h.trans_le (abs_sub_round _)).not_ge hc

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

theorem admissible (c : ℝ) (hc : c < 1 / Real.sqrt 2) :
    ∃ T ε δ : ℝ, 0 < T ∧ 0 < ε ∧ 0 < δ ∧
      ∀ V : Finset ℕ, V.Nonempty → (V.card = 1 → c < 1 / 2) →
        (∀ v ∈ V, 0 < v) → smallRatioDensity V c T ≤ ε →
        δ ≤ volume.real (uncovered V c) ∧
        ∃ t ∈ Set.Icc (0 : ℝ) 1, ∀ v ∈ V, c / V.card < distToInt (v * t) := by
  rcases lt_or_ge c (1 / 2) with h | h
  · rcases lt_or_ge 0 c with h₁ | h₁
    · have hd : 0 < 1 - 2 * c := by linarith
      refine ⟨1, 1, _, zero_lt_one, zero_lt_one, hd, fun V hn _ hv _ => ?_⟩
      have hm := union_estimate hv hn h₁ h
      exact ⟨hm, strict_witness hd hm⟩
    · refine ⟨1, 1, 1, zero_lt_one, zero_lt_one, zero_lt_one, fun V _ _ hv _ => ?_⟩
      have hm := nonpositive_measure hv h₁
      exact ⟨hm, strict_witness zero_lt_one hm⟩
  obtain ⟨T, ε, δ, hT, hε, hδ, H⟩ := general c hc
  refine ⟨T, ε, δ, hT, hε, hδ, fun V hn hh => H V ?_⟩
  have h₁ : V.card ≠ 1 := fun he => h.not_gt (hh he)
  have h₂ := card_pos.mpr hn
  omega

end CoprimeClearance
