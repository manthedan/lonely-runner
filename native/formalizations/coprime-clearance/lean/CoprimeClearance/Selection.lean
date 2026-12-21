module

public import CoprimeClearance.Wings
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Select a covering interval with maximal right endpoint. Shift the last center to zero
if necessary. Any such selection uses only the slowest speed at a repeated center. -/

@[expose] public section
noncomputable section
namespace CoprimeClearance
open MeasureTheory Set Finset
open scoped Classical

theorem distance_round (x : ℝ) : distToInt x = |x - round x| := by
  unfold distToInt
  apply le_antisymm
  · simpa only [Real.dist_eq] using
      (Metric.infDist_le_dist_of_mem (x := x)
        (Set.mem_range_self (f := ((↑) : ℤ → ℝ)) (round x)))
  · rw [Metric.le_infDist (Set.range_nonempty _)]
    rintro _ ⟨z, rfl⟩
    rw [Real.dist_eq]
    exact round_le x z

theorem uncovered_meas (V : Finset ℕ) (c : ℝ) : MeasurableSet (uncovered V c) := by
  have hc : Continuous distToInt := Metric.continuous_infDist_pt _
  have he : uncovered V c = Set.Icc 0 1 ∩
      ⋂ v ∈ V, {t : ℝ | c / V.card < distToInt (v * t)} := by
    ext t; simp [uncovered]
  rw [he]
  exact measurableSet_Icc.inter (isOpen_biInter_finset fun v _ =>
    isOpen_lt continuous_const (hc.comp (continuous_const.mul continuous_id))).measurableSet

theorem uncovered_fin (V : Finset ℕ) (c : ℝ) : volume (uncovered V c) ≠ ⊤ :=
  measure_ne_top_of_subset (show uncovered V c ⊆ Set.Icc 0 1 from fun _ h => h.1) (by finiteness)

def hit (D : ℝ) (v i : ℕ) (t : ℝ) :=
  (i : ℝ) / v - D / v / 2 ≤ t ∧ t ≤ edge D v i

def lastHit (V : Finset ℕ) (D : ℝ) (v i : ℕ) (t : ℝ) :=
  hit D v i t ∧ ∀ u ∈ V, ∀ j : ℕ, hit D u j t → edge D u j ≤ edge D v i

theorem hit_iff {D t : ℝ} {v : ℕ} (hv : 0 < v) (i : ℕ) :
    hit D v i t ↔ |(v : ℝ) * t - i| ≤ D / 2 := by
  unfold hit edge
  rw [abs_le]
  have hp : 0 < (v : ℝ) := by positivity
  constructor
  · rintro ⟨h₁, h₂⟩
    constructor <;> field_simp at h₁ h₂ ⊢ <;> linarith
  · rintro ⟨h₁, h₂⟩
    constructor <;> field_simp at h₁ h₂ ⊢ <;> linarith

theorem hit_bound {D t : ℝ} {v i : ℕ} (hv : 0 < v) (hD : D < 1)
    (ht : t ≤ 1) (h : hit D v i t) : i ≤ v := by
  have h₁ := (abs_le.mp ((hit_iff hv i).mp h)).1
  by_contra! hlt
  have h₂ : (v : ℝ) + 1 ≤ i := by exact_mod_cast hlt
  nlinarith [(show (0 : ℝ) < v by positivity)]

theorem find_hit {V : Finset ℕ} (hv : ∀ v ∈ V, 0 < v) {c D t : ℝ}
    (he : D / 2 = c / V.card) (hD : D < 1) (ht : t ∈ Set.Icc (0 : ℝ) 1)
    (hn : t ∉ uncovered V c) : ∃ v ∈ V, ∃ i ∈ range (v + 1), hit D v i t := by
  have h : ¬ ∀ v ∈ V, c / V.card < distToInt (v * t) := fun h => hn ⟨ht, h⟩
  push Not at h
  obtain ⟨v, hv', h⟩ := h
  rw [distance_round, ← he] at h
  let z := round (v * t)
  have hz : 0 ≤ z := by
    by_contra! hneg
    have hz' : (z : ℝ) ≤ -1 := by exact_mod_cast (show z ≤ -1 by omega)
    have hx : |(v : ℝ) * t - z| ≤ D / 2 := h
    linarith [(abs_le.mp hx).2, mul_nonneg (Nat.cast_nonneg (α := ℝ) v) ht.1]
  have hi : hit D v z.toNat t := by
    rw [hit_iff (hv v hv'), ← Int.cast_natCast z.toNat, Int.toNat_of_nonneg hz]
    exact h
  exact ⟨v, hv', z.toNat, mem_range.mpr (Nat.lt_succ_of_le
    (hit_bound (hv v hv') hD ht.2 hi)), hi⟩

theorem shift_hit {D t : ℝ} {v : ℕ} (hv : 0 < v) (i : ℕ) :
    hit D v (i + v) t ↔ hit D v i (t - 1) := by
  rw [hit_iff hv, hit_iff hv, Nat.cast_add]
  ring_nf

theorem shift_edge (D : ℝ) {v : ℕ} (hv : 0 < v) (i : ℕ) :
    edge D v (i + v) = edge D v i + 1 := by
  unfold edge
  rw [Nat.cast_add, add_div, div_self (by positivity : (v : ℝ) ≠ 0)]
  ring

theorem choose_last {V : Finset ℕ} (hv : ∀ v ∈ V, 0 < v) {c D t : ℝ}
    (he : D / 2 = c / V.card) (hD : D < 1) (ht : t ∈ Set.Ico (0 : ℝ) 1)
    (hn : t ∉ uncovered V c) :
    ∃ v ∈ V, ∃ i ∈ range v, lastHit V D v i t ∨ lastHit V D v i (t - 1) := by
  let S := (V.sigma (fun v => range (v + 1))).filter fun q => hit D q.1 q.2 t
  obtain ⟨v, hv', i, hi, h⟩ := find_hit hv he hD ⟨ht.1, ht.2.le⟩ hn
  have hs : S.Nonempty := ⟨⟨v, i⟩, mem_filter.mpr ⟨mem_sigma.mpr ⟨hv', hi⟩, h⟩⟩
  obtain ⟨⟨a, b⟩, hm, hmax⟩ := exists_max_image S (fun q => edge D q.1 q.2) hs
  obtain ⟨hm, hh⟩ := mem_filter.mp hm
  obtain ⟨ha, hb⟩ := mem_sigma.mp hm
  change a ∈ V at ha
  have hlast : lastHit V D a b t := by
    refine ⟨hh, fun u hu j hj => hmax ⟨u, j⟩ (mem_filter.mpr ⟨mem_sigma.mpr ⟨hu, ?_⟩, hj⟩)⟩
    exact mem_range.mpr (Nat.lt_succ_of_le (hit_bound (hv u hu) hD ht.2.le hj))
  rcases lt_or_eq_of_le (Nat.le_of_lt_succ (mem_range.mp hb) : b ≤ a) with hlt | heq
  · exact ⟨a, ha, b, mem_range.mpr hlt, Or.inl hlast⟩
  subst b
  refine ⟨a, ha, 0, mem_range.mpr (hv a ha), Or.inr ⟨?_, ?_⟩⟩
  · rw [← shift_hit (hv a ha), zero_add]; exact hlast.1
  · intro u hu j hj
    have h₁ := hlast.2 u hu (j + u) ((shift_hit (hv u hu) j).mpr hj)
    rw [shift_edge D (hv u hu)] at h₁
    have h₂ := shift_edge D (hv a ha) 0
    rw [zero_add] at h₂
    linarith

theorem last_retained {V : Finset ℕ} (hv : ∀ v ∈ V, 0 < v) {D t : ℝ}
    (hD : 0 < D) {v i : ℕ} (hl : lastHit V D v i t) : retained V v i := by
  intro u hu j he
  by_contra! hlt
  have hd := div_lt_div_of_pos_left hD (by exact_mod_cast hv u hu : (0 : ℝ) < u)
    (by exact_mod_cast hlt : (u : ℝ) < v)
  have h₁ := hl.1
  unfold hit edge at h₁
  have h₂ : hit D u j t := by
    unfold hit edge
    rw [he]
    constructor <;> linarith
  have h₃ := hl.2 u hu j h₂
  unfold edge at h₃
  linarith

end CoprimeClearance
