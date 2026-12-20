module

public import ReplacementRigidity.Pigeon
import Mathlib.MeasureTheory.Measure.Haar.Unique

/-! Remove all integral phases and both threshold endpoints at every
positive integer speed. This discards a null set before reflection. -/

@[expose] public section
open Finset MeasureTheory Filter
namespace ReplacementRigidity
noncomputable section
variable {n q p : ℕ} {x t : ℝ} {D : Finset ℕ}

def Regular (n : ℕ) (t : ℝ) : Prop :=
  ∀ m : ℕ, 0 < m → ∀ z : ℤ, |(m : ℝ) * t - z| ≠ 0 ∧ |(m : ℝ) * t - z| ≠ 1 / (n : ℝ)

theorem regular_ae (n : ℕ) : ∀ᵐ t : ℝ ∂volume, Regular n t := by
  unfold Regular
  refine ae_all_iff.mpr fun m ↦ ae_all_iff.mpr fun hm ↦ ae_all_iff.mpr fun z ↦ ?_
  let a := 1 / (n : ℝ)
  have hp : (m : ℝ) ≠ 0 := by positivity
  apply ae_iff.mpr
  apply measure_mono_null (t := {(z : ℝ) / m, (z + a) / m, (z - a) / m}) _
    ((Set.toFinite _).measure_zero volume)
  intro t ht
  simp only [Set.mem_ofPred_eq, not_and_or, not_not] at ht
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff, eq_div_iff hp]
  rcases ht with h|h
  · left
    linarith [abs_eq_zero.mp h]
  · change |_ - _| = a at h
    rcases le_total 0 ((m : ℝ) * t - z) with hl|hl
    · rw [abs_of_nonneg hl] at h
      exact Or.inr (Or.inl (by linarith))
    · rw [abs_of_nonpos hl] at h
      exact Or.inr (Or.inr (by linarith))

theorem Regular.flip (ht : Regular n t) : Regular n (1 - t) := by
  intro m hm z
  rw [show (m : ℝ) * (1 - t) - z = -(m * t - (↑((m : ℤ) - z) : ℝ)) by push_cast; ring, abs_neg]
  exact ht m hm _

theorem Regular.free (hr : Regular n t) (h : Clear n (grid n D) t) :
    Free n (grid n D) t := by
  intro m hm
  exact lt_of_le_of_ne (h m hm) (hr m (mem_grid.mp hm).1.1 (round (m * t))).2.symm

theorem Regular.interior (hr : Regular n t) (hn : 4 ≤ n) (hq : 0 < q)
    (hx : 0 ≤ x) (hx1 : x ≤ 1) (he : Phase n q p x t) : 0 < x ∧ x < 1 := by
  have hn0 : (0 : ℝ) < n := by exact_mod_cast (by omega : 0 < n)
  obtain ⟨h0, h1⟩ := hr q hq p
  rw [Int.cast_natCast, abs_sub_comm] at h0 h1
  unfold Phase at he
  have hl : 0 ≤ (p : ℝ) - q * t := (mul_nonneg_iff_of_pos_left hn0).mp (he.symm ▸ hx)
  rw [abs_of_nonneg hl] at h0 h1
  refine ⟨lt_of_le_of_ne hx ?_, lt_of_le_of_ne hx1 ?_⟩
  · intro h
    exact h0 ((mul_eq_zero.mp (he.trans h.symm)).resolve_left hn0.ne')
  · intro h
    exact h1 ((eq_div_iff hn0.ne').mpr (by linarith))

theorem free_orient (hn : 4 ≤ n) (ht : t ∈ Set.Ioo (0 : ℝ) 1)
    (hr : Regular n t) (hc : Clear n (grid n D) t) :
    ∃ u : ℝ, (u = t ∨ u = 1 - t) ∧ Free n (grid n D) u ∧
      ∃ q ∈ D, 0 < q ∧ q < n ∧ ∃ p ∈ Icc 1 q, ∃ F ∈ units n q, p * F ≡ 1 [MOD q] ∧
      ∃ x : ℝ, 0 < x ∧ x < 1 ∧ Phase n q p x u := by
  obtain ⟨u, hu, hs, q, hd, hq, hqn, p, hp, F, hf, hi, x, hx, hx1, he⟩ :=
    orient hn (hr.free hc) (Set.Ioo_subset_Icc_self ht)
  have hru : Regular n u := hu.elim (fun h ↦ h.symm ▸ hr) (fun h ↦ h.symm ▸ hr.flip)
  obtain ⟨hx',hx1'⟩ := hru.interior hn hq hx hx1 he
  have hpu : 0 < u := by rcases hu with rfl|rfl; exact ht.1; linarith [ht.2]
  have hp' : 0 < p := by
    by_contra! h
    rw [show p = 0 by omega] at he
    unfold Phase at he
    simp only [Nat.cast_zero, zero_sub, mul_neg] at he
    linarith [mul_nonneg (Nat.cast_nonneg (α := ℝ) n)
      (mul_nonneg (Nat.cast_nonneg (α := ℝ) q) hpu.le)]
  exact ⟨u, hu, hs, q, hd, hq, hqn, p, mem_Icc.mpr ⟨hp',hp⟩, F, hf, hi, x, hx',hx1',he⟩

def mirror (A : Set ℝ) := (fun t : ℝ ↦ 1 - t) ⁻¹' A

theorem mirror_volume {A : Set ℝ} (h : MeasurableSet A) :
    volume.real (mirror A) = volume.real A :=
  congrArg ENNReal.toReal ((volume.measurePreserving_sub_left (1 : ℝ)).measure_preimage
    h.nullMeasurableSet)

theorem mirror_meas {A : Set ℝ} (h : MeasurableSet A) : MeasurableSet (mirror A) :=
  h.preimage (measurable_const.sub measurable_id)
