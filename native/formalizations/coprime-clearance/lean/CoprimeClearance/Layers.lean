module

public import CoprimeClearance.Slices
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

/-! Translate each slice by its lower endpoint. At fixed depth the admissible displacements
form one interval, even when one of the speeds is very small compared with the other. -/

@[expose] public section
noncomputable section
namespace CoprimeClearance
open MeasureTheory Set

def depth (p a b : ℝ) := min a (b / p)
def leftEnd (p a b t : ℝ) := (a + b) / 2 + max (t - a) ((p * t - b) / (1 + p))
def rightEnd (p a b t : ℝ) := (a + b) / 2 + p * (a - t)
def breadth (p a b t : ℝ) := rightEnd p a b t - leftEnd p a b t

def layer (p a b d : ℝ) : Set ℝ :=
  Icc 0 (depth p a b) ∩ {t | leftEnd p a b t ≤ d ∧ d ≤ rightEnd p a b t}

theorem depth_pos {p a b : ℝ} (hp : 0 < p) (ha : 0 < a) (hb : 0 < b) :
    0 < depth p a b := by unfold depth; positivity

theorem layer_meas (p a b d : ℝ) : MeasurableSet (layer p a b d) := by
  unfold layer leftEnd rightEnd
  rw [Set.ofPred_and]
  exact measurableSet_Icc.inter ((measurableSet_le (by fun_prop) (by fun_prop)).inter
    (measurableSet_le (by fun_prop) (by fun_prop)))

theorem layer_bounds {p a b t : ℝ} (hp : 0 < p) (ha : 0 < a)
    (ht : t ∈ Icc 0 (depth p a b)) :
    0 < leftEnd p a b t ∧ leftEnd p a b t ≤ rightEnd p a b t ∧
    rightEnd p a b t ≤ (a + b) / 2 + p * a := by
  obtain ⟨hta, htb⟩ := le_min_iff.mp ht.2
  rw [le_div_iff₀' hp] at htb
  have hk : 0 < 1 + p := by positivity
  unfold leftEnd rightEnd
  refine ⟨?_, add_le_add le_rfl (max_le ?_ ?_), by nlinarith [ht.1]⟩
  · rcases lt_or_ge a b with hab | hab
    · linarith [le_max_left (t - a) ((p * t - b) / (1 + p)), ht.1]
    · have h : -(a + b) / 2 < (p * t - b) / (1 + p) := by
        rw [lt_div_iff₀ hk]
        nlinarith [ht.1, mul_pos hp ha, mul_nonneg hp.le (show 0 ≤ b by nlinarith [ht.1])]
      linarith [le_max_right (t - a) ((p * t - b) / (1 + p))]
  · nlinarith
  · exact (div_nonpos_of_nonpos_of_nonneg (by linarith) hk.le).trans
      (mul_nonneg hp.le (sub_nonneg.mpr hta))

theorem layer_iff {p a b d z : ℝ} (hp : 0 < p) (ha : 0 < a) :
    z ∈ slice p a b d ↔
      z - max (-(d - (a + b) / 2)) ((d - (a + b) / 2) / p) ∈ layer p a b d := by
  let r := d - (a + b) / 2
  let m := max (-r) (r / p)
  let t := z - m
  have hk : 0 < 1 + p := by positivity
  have hm : 0 ≤ m := by
    rcases le_total r 0 with h | h
    · exact le_max_of_le_left (neg_nonneg.mpr h)
    · exact le_max_of_le_right (div_nonneg h hp.le)
  have he : p * m = max (-(p * r)) r := by
    unfold m
    rw [mul_max_of_nonneg _ _ hp.le, mul_neg, mul_div_cancel₀ _ hp.ne']
  have hz : z = t + m := by unfold t; ring
  have h₁ : (0 ≤ t) ↔ -z ≤ r ∧ r ≤ p * z := by
    unfold t m
    rw [sub_nonneg, max_le_iff, div_le_iff₀' hp]
    constructor <;> rintro ⟨h, h'⟩ <;> constructor <;> linarith
  have h₂ : z ≤ a ↔ t - a ≤ r ∧ r ≤ p * (a - t) := by
    rw [hz, ← le_sub_iff_add_le', show m = max (-r) (r / p) from rfl,
      max_le_iff, div_le_iff₀' hp]
    constructor <;> rintro ⟨h, h'⟩ <;> constructor <;> linarith
  have h₃ : p * z - b ≤ r ↔ t ≤ b / p ∧ (p * t - b) / (1 + p) ≤ r := by
    rw [hz, mul_add, he, le_div_iff₀' hp, div_le_iff₀ hk,
      sub_le_iff_le_add, ← le_sub_iff_add_le', max_le_iff]
    constructor <;> rintro ⟨h, h'⟩ <;> constructor <;> linarith
  have h₄ : t ∈ layer p a b d ↔
      (0 ≤ t ∧ t ≤ a ∧ t ≤ b / p) ∧ (t - a ≤ r ∧ (p * t - b) / (1 + p) ≤ r) ∧ r ≤ p * (a - t) := by
    simp only [layer, mem_inter_iff, mem_Icc, depth, le_min_iff, Set.mem_ofPred, leftEnd,
      rightEnd, ← le_sub_iff_add_le', ← sub_le_iff_le_add', max_le_iff, r]
  change (z ∈ Icc 0 a ∧ d ≠ 0 ∧ -z ≤ r ∧ p * z - b ≤ r ∧ r ≤ p * z) ↔ t ∈ layer p a b d
  constructor
  · rintro ⟨h, _, hu, hw, hv⟩
    exact h₄.mpr ⟨⟨h₁.mpr ⟨hu, hv⟩, by linarith [h.2], (h₃.mp hw).1⟩,
      ⟨(h₂.mp h.2).1, (h₃.mp hw).2⟩, (h₂.mp h.2).2⟩
  · intro ht
    have hn := (layer_bounds hp ha ht.1).1.trans_le ht.2.1
    obtain ⟨⟨hu, _, hv⟩, ⟨hw, hx⟩, hy⟩ := h₄.mp ht
    exact ⟨⟨by linarith, h₂.mpr ⟨hw, hy⟩⟩, hn.ne', (h₁.mp hu).1, h₃.mpr ⟨hv, hx⟩, (h₁.mp hu).2⟩

theorem slice_layer {p a : ℝ} (hp : 0 < p) (ha : 0 < a) (b d : ℝ) :
    volume.real (slice p a b d) = volume.real (layer p a b d) := by
  let m := max (-(d - (a + b) / 2)) ((d - (a + b) / 2) / p)
  have he : slice p a b d = (fun z => z + (-m)) ⁻¹' layer p a b d := by
    ext z
    rw [Set.mem_preimage, ← sub_eq_add_neg]
    exact layer_iff hp ha
  rw [he, measureReal_def, measure_preimage_add_right]
  rfl

end CoprimeClearance
