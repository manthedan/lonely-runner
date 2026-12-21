module

public import CoprimeClearance.Cover
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

/-! Cut all primary intervals at a common distance from the right edge.
The partner keeps its full length. Only the displacement origin changes. -/

@[expose] public section
noncomputable section
namespace CoprimeClearance
open MeasureTheory Finset

/-- A common cutoff retains exactly one unit of mass, counted with multiplicity. -/
theorem unit_mass {V : Finset ℕ} (hv : ∀ v ∈ V, 0 < v) {D : ℝ}
    (hD : 0 < D) (hn : 1 ≤ V.card * D) :
    ∃ ℓ : ℝ, 0 < ℓ ∧ ∑ v ∈ V, mass D ℓ v = 1 := by
  let f (ℓ : ℝ) := ∑ v ∈ V, mass D ℓ v
  have hc : Continuous f := by unfold f mass kept; fun_prop
  have hz : f 0 = 0 := by
    apply sum_eq_zero
    intro v _
    simp [mass, kept, min_eq_right (div_nonneg hD.le (Nat.cast_nonneg v))]
  have hd : f D = V.card * D := by
    unfold f
    rw [← nsmul_eq_mul, ← sum_const]
    apply sum_congr rfl
    intro v h
    have hv' : (1 : ℝ) ≤ v := by exact_mod_cast hv v h
    have hv₀ : (0 : ℝ) < v := by linarith
    rw [mass, kept, min_eq_left (div_le_self hD.le hv'), mul_div_cancel₀ _ hv₀.ne']
  obtain ⟨ℓ, hℓ, he⟩ := intermediate_value_Icc hD.le hc.continuousOn
    (show (1 : ℝ) ∈ Set.Icc (f 0) (f D) by rw [hz, hd]; exact ⟨zero_le_one, hn⟩)
  refine ⟨ℓ, hℓ.1.lt_of_ne ?_, he⟩
  rintro rfl
  linarith

theorem cut_le_full (D p ℓ : ℝ) (v u : ℕ) : cutCost D p ℓ v u ≤ pairCost D p v u := by
  apply sum_le_sum
  intro q _
  exact measureReal_mono Set.inter_subset_left (measure_ne_top_of_subset
    (show slice p (D / v) (D / u) (gap v u q) ⊆ Set.Icc 0 (D / v) from
      Set.inter_subset_left) (by finiteness))

/-- Preserve the partner’s left endpoint relative to the primary right edge. -/
theorem cut_slice {p a b d ℓ : ℝ} (hp : 0 < p) (ha : 0 < a) (hℓ : 0 < ℓ) :
    slice p a b d ∩ Set.Iic ℓ ⊆ slice p (min a ℓ) b (d - (a - min a ℓ) / 2) := by
  rintro z ⟨⟨⟨hz, hza⟩, _, h₁, h₂, h₃⟩, hzℓ⟩
  have hm := le_min hza (show z ≤ ℓ from hzℓ)
  refine ⟨⟨hz, hm⟩, ?_, by linarith, by linarith, by linarith⟩
  intro he
  have hpos : 0 < min a ℓ := lt_min ha hℓ
  have hz' : 0 < z := by linarith
  linarith [mul_pos hp hz']

theorem cut_sharp {v u : ℕ} (hv : 0 < v) (hu : 0 < u)
    {D p ℓ : ℝ} (hD : 0 < D) (hp : 0 < p) (hℓ : 0 < ℓ) :
    cutCost D p ℓ v u ≤ area (1 + p) (kept D ℓ v) (D / u) * (v * (u : ℝ)) +
      depth p (D / v) (D / u) * Nat.gcd v u := by
  have ha : 0 < D / v := by positivity
  have hb : 0 < D / u := by positivity
  refine le_trans ?_ ((shifted_cost_sharp ((D / v - kept D ℓ v) / 2) hv hu hp
    (lt_min ha hℓ) hb).trans (add_le_add le_rfl ?_))
  · apply sum_le_sum
    intro q _
    refine measureReal_mono (cut_slice hp ha hℓ) ?_
    refine measure_ne_top_of_subset (s := Set.Icc 0 (min (D / v) ℓ)) Set.inter_subset_left ?_
    finiteness
  · exact mul_le_mul_of_nonneg_right (min_le_min (min_le_left ..) le_rfl) (Nat.cast_nonneg _)

theorem cut_area {k a b ℓ : ℝ} (hk : 1 ≤ k) (ha : 0 < a) (hb : 0 < b) (hℓ : 0 < ℓ) :
    area k (min a ℓ) b ≤ k * area 1 (min a ℓ) (min b ℓ) := by
  unfold area
  rw [← intervalIntegral.integral_const_mul]
  apply intervalIntegral.integral_mono_on (lt_min ha hℓ).le
    (Continuous.intervalIntegrable (by fun_prop) ..) (Continuous.intervalIntegrable (by fun_prop) ..)
  intro z hz
  have hk' : 0 ≤ k := by linarith
  rw [one_mul, mul_min_of_nonneg _ _ hk', mul_min_of_nonneg _ _ hk']
  exact le_min (min_le_left ..) (le_min
    ((min_le_right ..).trans (le_mul_of_one_le_left hb.le hk))
    ((min_le_left ..).trans (mul_le_mul_of_nonneg_left (hz.2.trans (min_le_right ..)) hk')))

/-- At slope one the two integrals partition a rectangle along its diagonal. -/
theorem cut_area_pair {k a b ℓ : ℝ} (hk : 1 ≤ k) (ha : 0 < a) (hb : 0 < b) (hℓ : 0 < ℓ)
    (hle : b ≤ a) :
    area k (min a ℓ) b + area k (min b ℓ) a ≤ k * (min a ℓ * min b ℓ) := by
  refine (add_le_add (cut_area hk ha hb hℓ) (cut_area hk hb ha hℓ)).trans ?_
  rw [← mul_add]
  apply mul_le_mul_of_nonneg_left _ (by linarith)
  have h := area_pair (k := 1) le_rfl (lt_min ha hℓ) (lt_min hb hℓ) (min_le_min hle le_rfl)
  norm_num at h
  exact h

theorem cut_tail {v u : ℕ} (hv : 0 < v) (hu : 0 < u) (hvu : v ≤ u)
    {p D T ℓ : ℝ} (hp : 0 < p) (hD : 0 < D) (hT : 0 < T) (hℓ : 0 < ℓ)
    (ht : T * Nat.gcd v u ≤ (u : ℝ) * D) :
    cutCost D p ℓ v u + cutCost D p ℓ u v ≤
      (1 + p) * (mass D ℓ v * mass D ℓ u) + (1 + 1 / p) / T * D ^ 2 := by
  have hx := cut_sharp hv hu hD hp hℓ
  have hy := cut_sharp hu hv hD hp hℓ
  rw [Nat.gcd_comm, mul_comm (u : ℝ) (v : ℝ)] at hy
  refine (add_le_add hx hy).trans ?_
  rw [add_add_add_comm, ← add_mul, ← add_mul]
  refine add_le_add ?_ (depth_tail hu hp hD hT ht)
  have h := cut_area_pair (show 1 ≤ 1 + p by linarith) (show 0 < D / v by positivity)
    (show 0 < D / u by positivity) hℓ (by gcongr)
  refine (mul_le_mul_of_nonneg_right h (show 0 ≤ v * (u : ℝ) by positivity)).trans_eq ?_
  unfold mass kept
  ring

theorem cut_pair_bound {v u : ℕ} (hv : 0 < v) (hu : 0 < u)
    {p D T ℓ : ℝ} (hp : 0 < p) (hp' : p ≤ 1 / 2) (hD : 0 < D) (hT : 0 < T) (hℓ : 0 < ℓ) :
    cutCost D p ℓ v u + cutCost D p ℓ u v ≤
      (1 + p) * (mass D ℓ v * mass D ℓ u) + (1 + 1 / p) / T * D ^ 2 +
      if (max v u : ℕ) * D ≤ T * Nat.gcd v u then (6 + 2 / p) * D ^ 2 else 0 := by
  split
  · refine le_add_of_nonneg_of_le ?_ ((add_le_add (cut_le_full ..) (cut_le_full ..)).trans
      (pair_global hv hu hp hp' hD))
    unfold mass kept
    positivity
  · rename_i h
    have ht := le_of_not_ge h
    rw [add_zero]
    rcases le_total v u with hle | hle
    · rw [max_eq_right hle] at ht
      exact cut_tail hv hu hle hp hD hT hℓ ht
    · rw [max_eq_left hle, Nat.gcd_comm] at ht
      rw [add_comm, mul_comm (mass D ℓ v)]
      exact cut_tail hu hv hle hp hD hT hℓ ht

end CoprimeClearance
