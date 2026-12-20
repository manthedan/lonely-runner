module

public import CoprimeClearance.Slices
public import CoprimeClearance.Moment
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Use only right wings in the diagonal and count only nonzero differences in cross terms. -/

@[expose] public section
noncomputable section
namespace CoprimeClearance
open MeasureTheory Set Finset
open scoped Classical

def edge (D : ℝ) (v i : ℕ) := (i : ℝ) / v + D / v / 2

def retained (V : Finset ℕ) (v i : ℕ) :=
  ∀ u ∈ V, ∀ j : ℕ, (j : ℝ) / u = (i : ℝ) / v → v ≤ u

/-- Only the right wing of the slowest representative contributes. -/
def wing (V : Finset ℕ) (D p : ℝ) (v i : ℕ) : Set ℝ :=
  Icc (edge D v i) (edge D v i + p * (D / v)) ∩ { _t : ℝ | retained V v i }

theorem wing_meas (V : Finset ℕ) (D p : ℝ) (v i : ℕ) :
    MeasurableSet (wing V D p v i) :=
  measurableSet_Icc.inter (MeasurableSet.const _)

theorem wing_fin (V : Finset ℕ) (D p : ℝ) (v i : ℕ) :
    volume (wing V D p v i) ≠ ⊤ :=
  measure_ne_top_of_subset Set.inter_subset_left (by finiteness)

theorem wing_length (V : Finset ℕ) {D p : ℝ} (hD : 0 < D) (hp : 0 < p) (v i : ℕ) :
    volume.real (wing V D p v i) ≤ p * (D / v) := by
  have h : wing V D p v i ⊆ Set.Icc (edge D v i) (edge D v i + p * (D / v)) :=
    Set.inter_subset_left
  refine (measureReal_mono h).trans ?_
  rw [Real.volume_real_Icc_of_le (by exact le_add_of_nonneg_right (by positivity))]
  linarith

def cross (V : Finset ℕ) (D p : ℝ) (v u : ℕ) (q : ℕ × ℕ) :=
  (wing V D p v q.1 ∩ wing V D p u q.2) ∩ { _t : ℝ | gap v u q ≠ 0 }

theorem wing_cross (V : Finset ℕ) {v u : ℕ} (hv : 0 < v) (hu : 0 < u)
    {D p : ℝ} (hD : 0 < D) (hp : 0 < p) (hp' : p ≤ 1 / 2) :
    ∑ q ∈ range v ×ˢ range u, volume.real (cross V D p v u q) ≤ 2 * p * D ^ 2 := by
  let a := D / v
  let b := D / u
  have ha : 0 < a := by unfold a; positivity
  have hb : 0 < b := by unfold b; positivity
  have hs : range v ×ˢ range u ⊆ centers v u :=
    product_subset_product (by rfl) (range_mono (Nat.le_succ _))
  have hlen (q : ℕ × ℕ) (_ : q ∈ range v ×ˢ range u) :
      volume.real (cross V D p v u q) ≤ p * min a b := by
    rw [mul_min_of_nonneg _ _ hp.le]
    apply le_min
    · have h : cross V D p v u q ⊆ wing V D p v q.1 := fun _ h => h.1.1
      exact (measureReal_mono h (wing_fin _ _ _ _ _)).trans (wing_length V hD hp v q.1)
    · have h : cross V D p v u q ⊆ wing V D p u q.2 := fun _ h => h.1.2
      exact (measureReal_mono h (wing_fin _ _ _ _ _)).trans (wing_length V hD hp u q.2)
  refine (sum_support _ _ _ hlen).trans ?_
  have hc := count_away hv hu (Finset.Subset.trans
    (filter_subset (fun q => (cross V D p v u q).Nonempty) _) hs)
    (show 0 ≤ max a b by positivity)
  have hw : ∀ q ∈ (range v ×ˢ range u).filter (fun q => (cross V D p v u q).Nonempty),
      gap v u q ≠ 0 ∧ |gap v u q| ≤ max a b := by
    intro q hq
    obtain ⟨t, ⟨⟨h₁, _⟩, ⟨h₂, _⟩⟩, hn⟩ := (mem_filter.mp hq).2
    change (q.1 : ℝ) / v + a / 2 ≤ t ∧ t ≤ (q.1 : ℝ) / v + a / 2 + p * a at h₁
    change (q.2 : ℝ) / u + b / 2 ≤ t ∧ t ≤ (q.2 : ℝ) / u + b / 2 + p * b at h₂
    refine ⟨hn, abs_le.mpr ?_⟩
    unfold gap
    constructor <;> nlinarith [le_max_left a b, le_max_right a b]
  refine (mul_le_mul_of_nonneg_right (hc hw) (by positivity : 0 ≤ p * min a b)).trans ?_
  have he : a * b * (v * (u : ℝ)) = D ^ 2 := by unfold a b; field_simp
  rw [← he, ← max_mul_min a b]
  exact le_of_eq (by ring)

theorem wing_pair {V : Finset ℕ} {v u : ℕ} (hv : 0 < v) (hu : 0 < u)
    (hv' : v ∈ V) (hu' : u ∈ V) {D p : ℝ} (hD : 0 < D) (hp : 0 < p) (hp' : p ≤ 1 / 2) :
    (∑ i ∈ range v, ∑ j ∈ range u,
      volume.real (wing V D p v i ∩ wing V D p u j)) ≤
      2 * p * D ^ 2 + if v = u then p * D else 0 := by
  have h : ∀ i j : ℕ, volume.real (wing V D p v i ∩ wing V D p u j) ≤
      volume.real (cross V D p v u (i, j)) +
      if v = u then (if i = j then p * (D / v) else 0) else 0 := by
    intro i j
    by_cases hn : gap v u (i, j) ≠ 0
    · have he : cross V D p v u (i, j) = wing V D p v i ∩ wing V D p u j :=
        Set.Subset.antisymm Set.inter_subset_left (fun _ hx => ⟨hx, hn⟩)
      rw [he]
      apply le_add_of_nonneg_right
      split_ifs <;> positivity
    by_cases he : (wing V D p v i ∩ wing V D p u j).Nonempty
    · obtain ⟨t, ⟨_, hv₁⟩, ⟨_, hu₁⟩⟩ := he
      have hg : (j : ℝ) / u = (i : ℝ) / v := sub_eq_zero.mp (not_ne_iff.mp hn)
      have hvu := le_antisymm (hv₁ u hu' j hg) (hu₁ v hv' i hg.symm)
      subst u
      have hij : j = i := by
        exact_mod_cast (div_left_inj₀ (by positivity : (v : ℝ) ≠ 0)).mp hg
      subst j
      rw [Set.inter_self, ite_eq_left rfl, ite_eq_left rfl]
      exact (wing_length V hD hp v i).trans (le_add_of_nonneg_left measureReal_nonneg)
    · rw [Set.not_nonempty_iff_eq_empty.mp he, measureReal_empty]
      exact add_nonneg measureReal_nonneg (by split_ifs <;> positivity)
  refine (sum_le_sum (s := range v) fun i _ =>
    sum_le_sum (s := range u) fun j _ => h i j).trans ?_
  simp only [sum_add_distrib]
  apply add_le_add
  · rw [← sum_product']
    exact wing_cross V hv hu hD hp hp'
  · by_cases he : v = u
    · subst u
      simp only [sum_ite_eq, ite_true]
      rw [sum_congr rfl (fun i hi => ite_eq_left hi), sum_const, card_range, nsmul_eq_mul]
      exact le_of_eq (by field_simp)
    · simp [he]

theorem wing_moment {V : Finset ℕ} (hv : ∀ v ∈ V, 0 < v)
    {D p : ℝ} (hD : 0 < D) (hp : 0 < p) (hp' : p ≤ 1 / 2)
    {U : Set ℝ} (hu : MeasurableSet U) (hU : volume U ≠ ⊤) (L : ℝ) :
    2 * L * (∑ v ∈ V, ∑ i ∈ range v, volume.real (U ∩ wing V D p v i)) ≤
      L ^ 2 * volume.real U + (2 * p * (V.card * D) ^ 2 + p * (V.card * D)) := by
  have h := moment (V.sigma (fun v => range v)) (fun q => wing V D p q.1 q.2) U
    (fun _ _ => wing_meas ..) (fun _ _ => wing_fin _ _ _ _ _) hu hU L
  simp only [sum_sigma] at h
  refine h.trans (add_le_add le_rfl ?_)
  calc
    _ ≤ ∑ v ∈ V, ∑ u ∈ V, (2 * p * D ^ 2 + if v = u then p * D else 0) := by
      apply sum_le_sum
      intro v hv'
      rw [sum_comm]
      exact sum_le_sum fun u hu' => wing_pair (hv v hv') (hv u hu') hv' hu' hD hp hp'
    _ = _ := by
      simp only [sum_add_distrib, sum_const, nsmul_eq_mul, sum_ite_eq]
      rw [sum_congr (s₁ := V) rfl (fun v hv' => ite_eq_left hv'), sum_const, nsmul_eq_mul]
      ring

end CoprimeClearance
