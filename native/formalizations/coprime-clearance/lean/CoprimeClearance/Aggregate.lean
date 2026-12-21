module

public import CoprimeClearance.Truncation
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

/-! Sum both orientations over ordered distinct pairs. The diagonal receives no density charge. -/

@[expose] public section
noncomputable section
namespace CoprimeClearance
open MeasureTheory Finset

theorem sum_off (V : Finset ℕ) (f : ℕ → ℕ → ℝ) :
    (∑ v ∈ V, ∑ u ∈ V.erase v, f v u) =
      ∑ v ∈ V, ∑ u ∈ V, if v ≠ u then f v u else 0 := by
  apply sum_congr rfl
  intro v _
  rw [← sum_filter]
  congr 1
  ext u
  simp [and_comm, ne_comm]

theorem total_twice (V : Finset ℕ) (D p ℓ : ℝ) :
    2 * total V D p ℓ = ∑ q ∈ V ×ˢ V,
      if q.1 ≠ q.2 then cutCost D p ℓ q.1 q.2 + cutCost D p ℓ q.2 q.1 else 0 := by
  unfold total
  rw [sum_off, two_mul, sum_product]
  conv_lhs => lhs; rw [sum_comm]
  rw [← sum_add_distrib]
  apply sum_congr rfl
  intro v _
  rw [← sum_add_distrib]
  apply sum_congr rfl
  intro u _
  by_cases h : v = u
  · simp [h]
  · simp [h, Ne.symm h, add_comm]

theorem total_bound {V : Finset ℕ} (hv : ∀ v ∈ V, 0 < v) {c D p T ℓ : ℝ}
    (he : D = 2 * c / V.card) (hD : 0 < D) (hp : 0 < p) (hp' : p ≤ 1 / 2) (hT : 0 < T)
    (hℓ : 0 < ℓ) (hm : ∑ v ∈ V, mass D ℓ v = 1) :
    2 * total V D p ℓ ≤ (1 + p) + (1 + 1 / p) / T * (V.card * D) ^ 2 +
      (6 + 2 / p) * smallRatioDensity V c T := by
  rw [total_twice]
  let A (q : ℕ × ℕ) := q.1 ≠ q.2 ∧ (max q.1 q.2 : ℕ) * D ≤ T * Nat.gcd q.1 q.2
  calc
    _ ≤ ∑ q ∈ V ×ˢ V, ((1 + p) * (mass D ℓ q.1 * mass D ℓ q.2) +
        (1 + 1 / p) / T * D ^ 2 + if A q then (6 + 2 / p) * D ^ 2 else 0) := by
      apply sum_le_sum
      intro q hq
      obtain ⟨h₁, h₂⟩ := mem_product.mp hq
      by_cases hn : q.1 ≠ q.2
      · rw [ite_eq_left hn]
        unfold A
        simp only [and_iff_right hn]
        exact cut_pair_bound (hv _ h₁) (hv _ h₂) hp hp' hD hT hℓ
      · simp only [A, hn, false_and, ite_false, add_zero]
        unfold mass kept
        positivity
    _ = _ := by
      have hs : (∑ q ∈ V ×ˢ V, (1 + p) * (mass D ℓ q.1 * mass D ℓ q.2)) = 1 + p := by
        rw [← mul_sum, sum_product]
        simp only [← mul_sum, hm, mul_one]
      rw [sum_add_distrib, sum_add_distrib, hs, ← sum_filter, sum_const, sum_const,
        nsmul_eq_mul, nsmul_eq_mul, card_product, Nat.cast_mul]
      unfold smallRatioDensity
      rw [← he]
      dsimp [A]
      ring

/-- A sufficient finite estimate. L controls the contribution of the missed wings. -/
theorem finite_bound {V : Finset ℕ} (hv : ∀ v ∈ V, 0 < v) (hn : 2 ≤ V.card)
    {c p L ε T : ℝ} (hc₀ : 1 / 2 ≤ c) (hp : 0 < p) (hp' : p ≤ 1 / 2) (hL : 0 < L) (hT : 0 < T)
    (hs : c * (1 + p) < 1) (hb : smallRatioDensity V c T ≤ ε) :
    1 ≤ (1 + L / (2 * p)) * volume.real (uncovered V c) +
      (2 * c - 1) + ((1 + p) + (1 + 1 / p) / T * (2 * c) ^ 2 + (6 + 2 / p) * ε) / 2 +
      (2 * p * (2 * c) ^ 2 + p * (2 * c)) / (2 * L * p) := by
  have hc : 0 < c := by linarith
  let D := 2 * c / V.card
  have hn' : (2 : ℝ) ≤ V.card := by exact_mod_cast hn
  have hn₀ : (0 : ℝ) < V.card := by linarith
  have hD : 0 < D := by unfold D; positivity
  have hD' : D * (1 + p) < 1 := by
    unfold D
    rw [div_mul_eq_mul_div, div_lt_iff₀ hn₀]
    linarith
  have hd : V.card * D = 2 * c := mul_div_cancel₀ _ hn₀.ne'
  obtain ⟨ℓ, hℓ, hm⟩ := unit_mass hv hD (by rw [hd]; linarith)
  have h₁ := pairing ℓ hv (show D / 2 = c / V.card by unfold D; ring) hD hp hD'
  have h₂ := wing_moment hv hD hp hp' (uncovered_meas V c) (uncovered_fin V c) L
  have h₃ := total_bound hv (show D = 2 * c / V.card by rfl) hD hp hp' hT hℓ hm
  rw [hm, hd] at h₁
  rw [hd] at h₂ h₃
  have h₄ := mul_le_mul_of_nonneg_left hb (show 0 ≤ 6 + 2 / p by positivity)
  let W := ∑ v ∈ V, ∑ i ∈ range v, volume.real (uncovered V c ∩ wing V D p v i)
  have h₅ : p⁻¹ * W ≤ L / (2 * p) * volume.real (uncovered V c) +
      (2 * p * (2 * c) ^ 2 + p * (2 * c)) / (2 * L * p) := by
    field_simp
    unfold W
    linarith
  unfold W at h₅
  linarith

end CoprimeClearance
