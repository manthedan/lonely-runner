module

public import CoprimeClearance.Selection
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! The variable z measures distance backwards from the primary right endpoint.
The outside point moves forwards with slope p. Endpoint exceptions cost zero measure. -/

@[expose] public section
noncomputable section
namespace CoprimeClearance
open MeasureTheory Set Finset

def outside (D p : ℝ) (v i : ℕ) (z : ℝ) := edge D v i + p * z

def bill (V : Finset ℕ) (c D p : ℝ) (v i : ℕ) : Set ℝ :=
  Set.Icc 0 (D / v) ∩ (({0} ∪
    (outside D p v i ⁻¹' (uncovered V c ∩ wing V D p v i))) ∪
    ⋃ u ∈ V.erase v, ⋃ j ∈ range (u + 1), slice p (D / v) (D / u) (gap v u (i, j)))

theorem outside_bounds {v i : ℕ} (hi : i ∈ range v)
    {D p z : ℝ} (hD : 0 < D) (hp : 0 < p) (hs : D * (1 + p) < 1)
    (hz : z ∈ Set.Icc 0 (D / v)) :
    outside D p v i z ∈ Set.Icc (0 : ℝ) 1 := by
  have hi' : (i : ℝ) + 1 ≤ v := by exact_mod_cast mem_range.mp hi
  have hv : (0 : ℝ) < v := by linarith [Nat.cast_nonneg (α := ℝ) i]
  unfold outside edge
  constructor
  · have := hz.1
    positivity
  · have h : p * z ≤ p * (D / v) := mul_le_mul_of_nonneg_left hz.2 hp.le
    refine (add_le_add le_rfl h).trans ?_
    field_simp
    linarith

theorem partner_slice {V : Finset ℕ} {D p t : ℝ} {v i u j : ℕ}
    (hp : 0 < p) (hs : D * (1 + p) < 1) (hv : 0 < v)
    (hl : lastHit V D v i t) (hu : u ∈ V)
    (hz : 0 < edge D v i - t)
    (hh : hit D u j (outside D p v i (edge D v i - t))) :
    u ≠ v ∧ edge D v i - t ∈ slice p (D / v) (D / u) (gap v u (i, j)) := by
  let z := edge D v i - t
  have hpz : 0 < p * z := mul_pos hp hz
  have he : edge D v i < edge D u j := by
    have ho : edge D v i + p * z ≤ edge D u j := hh.2
    linarith
  have hm : t < (j : ℝ) / u - D / u / 2 := by
    by_contra! hn
    exact he.not_ge (hl.2 u hu j ⟨hn, hl.1.2.trans he.le⟩)
  have h₁ : z ≤ D / v := by
    have h := hl.1.1
    unfold z edge
    linarith
  have h₂ : (j : ℝ) / u - D / u / 2 ≤ edge D v i + p * z := hh.1
  have h₃ : edge D v i + p * z ≤ edge D u j := hh.2
  have h₄ : 0 < gap v u (i, j) := by
    change 0 < (j : ℝ) / u - (i : ℝ) / v
    have ht : (i : ℝ) / v - D / v / 2 ≤ t := hl.1.1
    unfold edge at he
    linarith
  constructor
  · intro huv
    subst u
    have hp' : 0 < (v : ℝ) := by positivity
    have hij : i < j := by
      change 0 < (j : ℝ) / v - (i : ℝ) / v at h₄
      exact_mod_cast (div_lt_div_iff_of_pos_right hp').mp (sub_pos.mp h₄)
    have hij' : (i : ℝ) + 1 ≤ j := by exact_mod_cast hij
    have h₅ := h₂.trans (add_le_add le_rfl (mul_le_mul_of_nonneg_left h₁ hp.le))
    unfold edge at h₅
    field_simp at h₅
    linarith
  · refine ⟨⟨hz.le, h₁⟩, h₄.ne', ?_, ?_, ?_⟩
    all_goals
      unfold gap
      dsimp only
      unfold z edge at *
      linarith

theorem pay_last {V : Finset ℕ} (hv : ∀ v ∈ V, 0 < v) {c D p t : ℝ}
    (he : D / 2 = c / V.card) (hD : 0 < D) (hp : 0 < p) (hs : D * (1 + p) < 1)
    {v i : ℕ} (hv' : v ∈ V) (hi : i ∈ range v) (hl : lastHit V D v i t) :
    edge D v i - t ∈ bill V c D p v i := by
  let z := edge D v i - t
  have hz : z ∈ Set.Icc 0 (D / v) := by
    have h := hl.1
    unfold hit edge at h
    unfold z edge
    constructor <;> linarith
  refine ⟨hz, ?_⟩
  rcases hz.1.eq_or_lt with hz' | hz'
  · exact Or.inl (Or.inl (show z = 0 from hz'.symm))
  by_cases hu : outside D p v i z ∈ uncovered V c
  · refine Or.inl (Or.inr ⟨hu, ⟨?_, ?_⟩, last_retained hv hD hl⟩)
    · exact le_add_of_nonneg_right (mul_nonneg hp.le hz.1)
    · exact add_le_add le_rfl (mul_le_mul_of_nonneg_left hz.2 hp.le)
  obtain ⟨u, hu', j, hj, hh⟩ := find_hit hv he (by nlinarith)
    (outside_bounds hi hD hp hs hz) hu
  obtain ⟨hne, hpay⟩ := partner_slice hp hs (hv v hv') hl hu' hz' hh
  exact Or.inr (Set.mem_iUnion₂.mpr ⟨u, mem_erase.mpr ⟨hne, hu'⟩,
    Set.mem_iUnion₂.mpr ⟨j, hj, hpay⟩⟩)

theorem outside_volume (D : ℝ) {p : ℝ} (hp : 0 < p) (v i : ℕ) (S : Set ℝ) :
    volume.real (outside D p v i ⁻¹' S) = p⁻¹ * volume.real S := by
  have he : outside D p v i = fun z => p * z + edge D v i := funext fun _ => add_comm ..
  rw [he, ← Set.preimage_preimage (g := fun z => z + edge D v i) (f := fun z => p * z),
    measureReal_def, Real.volume_preimage_mul_left hp.ne', measure_preimage_add_right,
    ENNReal.toReal_mul, abs_of_pos (inv_pos.mpr hp), ENNReal.toReal_ofReal (by positivity)]
  rfl

theorem bill_bound (V : Finset ℕ) (c D ℓ : ℝ) {p : ℝ} (hp : 0 < p) (v i : ℕ) :
    volume.real (bill V c D p v i) ≤
      (D / v - min (D / v) ℓ) + (p⁻¹ * volume.real (uncovered V c ∩ wing V D p v i) +
      ∑ u ∈ V.erase v, ∑ j ∈ range (u + 1),
        volume.real (slice p (D / v) (D / u) (gap v u (i, j)) ∩ Iic ℓ)) := by
  let A := outside D p v i ⁻¹' (uncovered V c ∩ wing V D p v i)
  let B := ⋃ u ∈ V.erase v, ⋃ j ∈ range (u + 1),
    slice p (D / v) (D / u) (gap v u (i, j)) ∩ Iic ℓ
  have hf : volume A < ⊤ := by
    have h : volume (uncovered V c ∩ wing V D p v i) ≠ ⊤ :=
      measure_ne_top_of_subset Set.inter_subset_left (uncovered_fin V c)
    unfold A outside
    simp_rw [add_comm (edge D v i)]
    rw [← Set.preimage_preimage (g := fun z => z + edge D v i) (f := fun z => p * z),
      Real.volume_preimage_mul_left hp.ne', measure_preimage_add_right]
    exact ENNReal.mul_lt_top ENNReal.ofReal_lt_top h.lt_top
  have hb : B ⊆ Set.Icc 0 (D / v) := by
    intro z hz
    obtain ⟨u, _, hu⟩ := Set.mem_iUnion₂.mp hz
    obtain ⟨j, _, hj⟩ := Set.mem_iUnion₂.mp hu
    exact hj.1.1
  have hfin : volume (({0} ∪ A) ∪ B) < ⊤ :=
    measure_union_lt_top (measure_union_lt_top (by simp) hf)
      (measure_ne_top_of_subset hb (by finiteness)).lt_top
  let E := Set.Icc (min (D / v) ℓ) (D / v)
  have hsub : bill V c D p v i ⊆ E ∪ (({0} ∪ A) ∪ B) := by
    rintro z ⟨hz, h⟩
    rcases le_total ℓ z with hℓ | hℓ
    · exact Or.inl ⟨(min_le_right ..).trans hℓ, hz.2⟩
    refine Or.inr ?_
    rcases h with h | h
    · exact Or.inl h
    obtain ⟨u, hu, hj⟩ := Set.mem_iUnion₂.mp h
    obtain ⟨j, hj, h⟩ := Set.mem_iUnion₂.mp hj
    exact Or.inr (Set.mem_iUnion₂.mpr ⟨u, hu, Set.mem_iUnion₂.mpr ⟨j, hj, h, hℓ⟩⟩)
  have he : volume E < ⊤ := by unfold E; finiteness
  refine (measureReal_mono hsub (measure_union_lt_top he hfin).ne).trans
    ((measureReal_union_le _ _).trans (add_le_add ?_ ((measureReal_union_le _ _).trans ?_)))
  · exact (Real.volume_real_Icc_of_le (min_le_left ..)).le
  apply add_le_add
  · refine (measureReal_union_le _ _).trans ?_
    rw [show volume.real ({0} : Set ℝ) = 0 by simp [measureReal_def], zero_add]
    exact (outside_volume D hp v i _).le
  · unfold B
    refine (measureReal_biUnion_finset_le _ _).trans ?_
    exact sum_le_sum fun u _ => measureReal_biUnion_finset_le _ _

end CoprimeClearance
