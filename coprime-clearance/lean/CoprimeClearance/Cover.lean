module

public import CoprimeClearance.Transport
public import CoprimeClearance.Tail
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Fold a primary interval across the seam once, preserving its measure budget.
Sum the costs of missed wings and paid pairs over one period. -/

@[expose] public section
noncomputable section
namespace CoprimeClearance
open MeasureTheory Set Finset

/-- Fold the part to the left of zero back into the period. -/
def foldBill (r : ℝ) (S : Set ℝ) : Set ℝ :=
  ((fun t => r - t) ⁻¹' (S ∩ Iic r)) ∪ ((fun t => (r + 1) - t) ⁻¹' (S \ Iic r))

theorem reflect_vol (r : ℝ) (S : Set ℝ) : volume ((fun t => r - t) ⁻¹' S) = volume S := by
  rw [show (fun t => r - t) = (fun t : ℝ => (-1) * t + r) by funext; ring,
    ← Set.preimage_preimage (g := fun t => t + r) (f := fun t => (-1) * t),
    Real.volume_preimage_mul_left (by norm_num : (-1 : ℝ) ≠ 0), measure_preimage_add_right]
  simp

theorem fold_le (r : ℝ) {S : Set ℝ} (hf : volume S ≠ ⊤) :
    volume.real (foldBill r S) ≤ volume.real S := by
  unfold foldBill
  refine (measureReal_union_le _ _).trans ?_
  simp only [measureReal_def, reflect_vol]
  exact (measureReal_inter_add_sdiff measurableSet_Iic hf).le

theorem fold_fin (r : ℝ) {S : Set ℝ} (hf : volume S ≠ ⊤) :
    volume (foldBill r S) < ⊤ := by
  apply measure_union_lt_top
  · rw [reflect_vol]
    exact (measure_ne_top_of_subset Set.inter_subset_left hf).lt_top
  · rw [reflect_vol]
    exact (measure_ne_top_of_subset Set.sdiff_subset hf).lt_top

theorem cover_of_last {V : Finset ℕ} (hv : ∀ v ∈ V, 0 < v) {c D : ℝ}
    (he : D / 2 = c / V.card) (hD : D < 1)
    (B : ℕ → ℕ → Set ℝ) (hf : ∀ v i, volume (B v i) ≠ ⊤)
    (pay : ∀ {v i : ℕ} {t : ℝ}, v ∈ V → i ∈ range v →
      lastHit V D v i t → edge D v i - t ∈ B v i) :
    1 ≤ volume.real (uncovered V c) + ∑ v ∈ V, ∑ i ∈ range v,
      volume.real (B v i) := by
  let F v i := foldBill (edge D v i) (B v i)
  have hc : Set.Ico (0 : ℝ) 1 ⊆ uncovered V c ∪ ⋃ v ∈ V, ⋃ i ∈ range v, F v i := by
    intro t ht
    by_cases hn : t ∈ uncovered V c
    · exact Or.inl hn
    obtain ⟨v, hv', i, hi, hl⟩ := choose_last hv he hD ht hn
    refine Or.inr (Set.mem_iUnion₂.mpr ⟨v, hv', Set.mem_iUnion₂.mpr ⟨i, hi, ?_⟩⟩)
    rcases hl with hl | hl
    · exact Or.inl ⟨pay hv' hi hl, sub_le_self _ ht.1⟩
    · have h := pay hv' hi hl
      rw [show edge D v i - (t - 1) = edge D v i + 1 - t by ring] at h
      exact Or.inr ⟨h, show ¬edge D v i + 1 - t ≤ edge D v i by linarith [ht.2]⟩
  have hfin : volume (uncovered V c ∪ ⋃ v ∈ V, ⋃ i ∈ range v, F v i) < ⊤ := by
    refine measure_union_lt_top (uncovered_fin V c).lt_top ?_
    exact measure_biUnion_lt_top V.finite_toSet (fun v _ =>
      measure_biUnion_lt_top (range v).finite_toSet (fun i _ => fold_fin _ (hf v i)))
  have hm := measureReal_mono hc hfin.ne
  rw [Real.volume_real_Ico_of_le zero_le_one, sub_zero] at hm
  refine hm.trans ((measureReal_union_le _ _).trans (add_le_add le_rfl ?_))
  refine (measureReal_biUnion_finset_le _ _).trans (sum_le_sum fun v _ => ?_)
  refine (measureReal_biUnion_finset_le _ _).trans (sum_le_sum fun i _ => ?_)
  exact fold_le _ (hf v i)

theorem cover_bills {V : Finset ℕ} (hv : ∀ v ∈ V, 0 < v) {c D p : ℝ}
    (he : D / 2 = c / V.card) (hD : 0 < D) (hp : 0 < p) (hs : D * (1 + p) < 1) :
    1 ≤ volume.real (uncovered V c) + ∑ v ∈ V, ∑ i ∈ range v,
      volume.real (bill V c D p v i) := by
  have hf (v i) : volume (bill V c D p v i) ≠ ⊤ :=
    measure_ne_top_of_subset (show bill V c D p v i ⊆ Set.Icc 0 (D / v) from
      Set.inter_subset_left) (by finiteness)
  exact cover_of_last hv he (by nlinarith) _ hf (fun hv' hi hl =>
    pay_last hv he hD hp hs hv' hi hl)

/-- Length retained at speed v after cutting every primary at distance ℓ. -/
def kept (D ℓ : ℝ) (v : ℕ) := min (D / v) ℓ

/-- Total retained length over the v centers. -/
def mass (D ℓ : ℝ) (v : ℕ) := (v : ℝ) * kept D ℓ v

def cutCost (D p ℓ : ℝ) (v u : ℕ) :=
  ∑ q ∈ centers v u, volume.real (slice p (D / v) (D / u) (gap v u q) ∩ Iic ℓ)

def total (V : Finset ℕ) (D p ℓ : ℝ) :=
  ∑ v ∈ V, ∑ u ∈ V.erase v, cutCost D p ℓ v u

theorem pairing (ℓ : ℝ) {V : Finset ℕ} (hv : ∀ v ∈ V, 0 < v) {c D p : ℝ}
    (he : D / 2 = c / V.card) (hD : 0 < D) (hp : 0 < p) (hs : D * (1 + p) < 1) :
    1 ≤ volume.real (uncovered V c) +
      ((V.card * D - ∑ v ∈ V, mass D ℓ v) +
        (p⁻¹ * (∑ v ∈ V, ∑ i ∈ range v, volume.real (uncovered V c ∩ wing V D p v i)) +
          total V D p ℓ)) := by
  refine (cover_bills hv he hD hp hs).trans (add_le_add le_rfl ?_)
  refine (sum_le_sum fun v _ => sum_le_sum fun i _ => bill_bound V c D ℓ hp v i).trans ?_
  simp only [sum_add_distrib, ← mul_sum]
  apply add_le_add
  · rw [← nsmul_eq_mul, ← sum_const, ← sum_sub_distrib]
    apply sum_le_sum
    intro v h
    have hv' := hv v h
    rw [sum_const, card_range, nsmul_eq_mul, mul_sub, mul_div_cancel₀ _ (by positivity)]
    exact le_rfl
  apply add_le_add le_rfl
  apply sum_le_sum
  intro v _
  rw [sum_comm]
  apply sum_le_sum
  intro u _
  unfold cutCost centers
  rw [sum_product]

end CoprimeClearance
