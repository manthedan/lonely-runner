module

public import MediantHybrid.Local
public import Mathlib.MeasureTheory.Measure.Real
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

@[expose] public section
namespace MediantHybrid
open MeasureTheory Set

variable {N a q b r : ℕ} {V : Finset ℕ}

noncomputable def trim (N : ℕ) (V : Finset ℕ) (q : ℕ) : ℝ :=
  if 2 * q ∈ V then 1 / (2 * (N : ℝ) * q) else 0

lemma trim_bounds (hn : 0 < N) (hq : 0 < q) (V : Finset ℕ) :
    0 ≤ trim N V q ∧ trim N V q ≤ 1 / (2 * (N : ℝ) * q) ∧
    (trim N V q = 1 / (2 * (N : ℝ) * q) ↔ 2 * q ∈ V) := by
  have h : (0 : ℝ) < 1 / (2 * (N : ℝ) * q) := by positivity
  unfold trim
  split <;> simp_all [hq.ne', hn.ne']

lemma cost_pos (h : top N V q r) : 0 < cost N q r := by
  obtain ⟨hq, hr, hqn, hrn, _⟩ := h
  have hn := hq.trans hqn
  apply div_pos _ (by positivity)
  linarith [(show (q : ℝ) < N by exact_mod_cast hqn), (show (r : ℝ) < N by exact_mod_cast hrn)]

lemma length_eq (h : top N V q r) (hd : b * q = a * r + 1) :
    (b : ℝ) / r - a / q = cost N q r + 1 / (2 * (N : ℝ) * q) + 1 / (2 * (N : ℝ) * r) := by
  obtain ⟨hq, hr, hqn, _⟩ := h
  have hn := hq.trans hqn
  have e : (b : ℝ) * q = a * r + 1 := by exact_mod_cast hd
  unfold cost
  field_simp
  linear_combination 2 * (N : ℝ) * e

lemma exact_gap (h : top N V q r) (hd : b * q = a * r + 1) :
    gap N V a q b r = (b : ℝ) / r - a / q - trim N V q - trim N V r := by
  have hq := h.1
  have hr := h.2.1
  have hn := hq.trans h.2.2.1
  obtain ⟨ql, qu, _⟩ := trim_bounds hn hq V
  obtain ⟨rl, ru, _⟩ := trim_bounds hn hr V
  let l := (a : ℝ) / q + trim N V q
  let u := (b : ℝ) / r - trim N V r
  have hu : 0 ≤ u - l := by
    unfold u l
    linarith [length_eq h hd, cost_pos h]
  have inner : Ioo l u ⊆ Ioo ((a : ℝ) / q) ((b : ℝ) / r) ∩ free N V := by
    rintro t ⟨hl, ht⟩
    unfold l at hl
    unfold u at ht
    have e : t ∈ Ioo ((a : ℝ) / q) ((b : ℝ) / r) := ⟨by linarith, by linarith⟩
    refine ⟨e, (clear_iff ..).mpr ?_⟩
    intro v hv k
    by_contra! hk
    rcases only_double h hv hd e k hk with ⟨rfl, rfl⟩|⟨rfl, rfl⟩
    · rw [trim, ite_eq_left hv] at hl
      push_cast at hk
      have he := (abs_lt.mp hk).2
      field_simp at he hl
      linarith
    · rw [trim, ite_eq_left hv] at ht
      push_cast at hk
      have he := (abs_lt.mp hk).1
      field_simp at he ht
      linarith
  have outer : Ioo ((a : ℝ) / q) ((b : ℝ) / r) ∩ free N V ⊆ Icc l u := by
    rintro t ⟨⟨hl, ht⟩, he⟩
    rw [clear_iff] at he
    constructor
    · unfold l trim
      split
      next hv =>
        have e := he _ hv (2 * (a : ℤ))
        push_cast at e
        field_simp at hl
        rw [abs_of_nonneg (by linarith)] at e
        field_simp at e ⊢
        linarith
      next => linarith
    · unfold u trim
      split
      next hv =>
        have e := he _ hv (2 * (b : ℤ))
        push_cast at e
        field_simp at ht
        rw [abs_of_nonpos (by linarith)] at e
        field_simp at e ⊢
        linarith
      next => linarith
  have low := measureReal_mono (μ := volume) inner
    ((measure_mono outer).trans_lt measure_Icc_lt_top).ne
  have high := measureReal_mono (μ := volume) outer
  rw [Real.volume_real_Ioo, max_eq_left hu] at low
  rw [Real.volume_real_Icc, max_eq_left hu] at high
  unfold gap
  rw [le_antisymm high low]
  unfold u l
  ring

lemma gap_result (h : top N V q r) (hd : b * q = a * r + 1) :
    cost N q r ≤ gap N V a q b r ∧
    (gap N V a q b r = cost N q r ↔ 2 * q ∈ V ∧ 2 * r ∈ V) := by
  have hn := h.1.trans h.2.2.1
  obtain ⟨_, qu, qe⟩ := trim_bounds hn h.1 V
  obtain ⟨_, ru, re⟩ := trim_bounds hn h.2.1 V
  rw [exact_gap h hd, length_eq h hd, ← qe, ← re]
  exact ⟨by linarith, fun e => ⟨by linarith, by linarith⟩, fun ⟨e, f⟩ => by linarith⟩
