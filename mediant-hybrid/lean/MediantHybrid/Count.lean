module

public import MediantHybrid.Local
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

@[expose] public section
namespace MediantHybrid
open Finset

lemma mem_window {N L : ℕ} {y : ℝ} {k : ℤ} :
    k ∈ window N L y ↔ |y - k| < L / (N : ℝ) := by
  rw [window, mem_Ioo, Int.floor_lt, Int.lt_ceil, abs_lt]
  constructor <;> rintro ⟨a, b⟩ <;> constructor <;> linarith

lemma dist_shift (x : ℝ) (z : ℤ) : distToInt (x + z) = distToInt x := by
  simp [distToInt, round_add_intCast]

lemma hit_ite (N r : ℕ) (t : ℝ) :
    hit N r t = if distToInt (r * t) < 1 / (N : ℝ) then 1 else 0 := by
  classical
  simp [hit, Set.indicator, free]

variable {N L R : ℕ}

lemma residue_exists (hL : 0 < L) (hc : L.Coprime R) (k : ℤ) :
    ∃ j ∈ range L, (L : ℤ) ∣ k + R * j := by
  obtain ⟨a, b, e⟩ := hc.isCoprime
  let z := -b * k
  have h0 := Int.emod_nonneg z (show (L : ℤ) ≠ 0 by omega)
  have h1 := Int.emod_lt_of_pos z (show (0 : ℤ) < L by omega)
  refine ⟨(z%L).toNat, mem_range.mpr (by omega), ?_⟩
  rw [Int.toNat_of_nonneg h0]
  refine ⟨a * k - R * (z / L), ?_⟩
  have hu := Int.emod_add_mul_ediv z L
  unfold z at *
  linear_combination (R : ℤ) * hu - k * e

lemma residue_unique (hc : L.Coprime R) {i j : ℕ} (hi : i ∈ range L) (hj : j ∈ range L)
    {k : ℤ} (h : (L : ℤ) ∣ k + R * i) (h' : (L : ℤ) ∣ k + R * j) : i = j := by
  have hd := hc.isCoprime.dvd_of_dvd_mul_left
    (show (L : ℤ) ∣ (R : ℤ) * ((i : ℤ) - j) by
      rw [show (R : ℤ) * ((i : ℤ) - j) = (k + R * i) - (k + R * j) by ring]; exact dvd_sub h h')
  rw [mem_range] at hi hj
  have he := Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr (Int.emod_eq_zero_of_dvd hd)
  rw [Int.emod_eq_of_lt (by omega) (by omega), Int.emod_eq_of_lt (by omega) (by omega)] at he
  omega

lemma window_unique (hn : 2 ≤ N) (_hL : 0 < L) {y : ℝ} {i k z : ℤ}
    (hi : i ∈ window N L y) (hk : k ∈ window N L y)
    (h : (L : ℤ) ∣ i + z) (h' : (L : ℤ) ∣ k + z) : i = k := by
  have ht : 2 * ((L : ℝ) / N) ≤ L := by
    rw [← mul_div_assoc, div_le_iff₀ (by positivity)]
    nlinarith [show (2 : ℝ) ≤ N by exact_mod_cast hn]
  rw [mem_window, abs_lt] at hi hk
  have hu : |(i : ℝ) - k| < L := abs_lt.mpr ⟨by linarith, by linarith⟩
  have hu' : |i - k| < (L : ℤ) := by exact_mod_cast hu
  have hd : (L : ℤ) ∣ i - k := by simpa using dvd_sub h h'
  by_contra he
  exact (not_le.mpr hu') (Int.le_of_dvd (abs_pos.mpr (sub_ne_zero.mpr he))
    (by rcases abs_choice (i - k) with e|e <;> rw [e] <;> simp only [dvd_neg, hd]))

lemma residue_count (hn : 2 ≤ N) (hL : 0 < L) (hc : L.Coprime R) (x : ℝ) :
    ∑ j ∈ range L, (if distToInt (x + R * (j : ℝ) / L) < 1 / (N : ℝ) then (1 : ℝ) else 0) =
      (window N L (L * x)).card := by
  let f (j : ℕ) := x + R * (j : ℝ) / L
  let key (j : ℕ) := round (f j) * L - (R : ℤ) * j
  have hd (j) : (L : ℤ) ∣ key j + R * j := by simp [key]
  have eq (j : ℕ) (z : ℤ) :
      z * L - (R : ℤ) * j ∈ window N L (L * x) ↔ |f j - z| < 1 / (N : ℝ) := by
    rw [mem_window]
    push_cast
    rw [show (L : ℝ) * x - (z * L - R * (j : ℝ)) = L * (f j - z) by unfold f; field_simp; ring,
      abs_mul, abs_of_pos (show (0 : ℝ) < L by positivity),
      show (L : ℝ) / N = L * (1 / (N : ℝ)) by ring, mul_lt_mul_iff_right₀ (by positivity)]
  rw [sum_boole]
  congr 1
  apply card_bij (fun j _ => key j)
  · exact fun j hj => (eq j _).mpr (mem_filter.mp hj).2
  · intro i hi j hj he
    exact residue_unique hc (mem_filter.mp hi).1 (mem_filter.mp hj).1 (hd i) (he ▸ hd j)
  · intro k hk
    obtain ⟨j, hj, h⟩ := residue_exists hL hc k
    obtain ⟨z, hz⟩ := h
    have he : z * L - (R : ℤ) * j = k := by linarith
    have hu := (eq j z).mp (he ▸ hk)
    have hv := (round_le (f j) z).trans_lt hu
    exact ⟨j, mem_filter.mpr ⟨hj, hv⟩, window_unique hn hL ((eq j _).mpr hv) hk (hd j)
      ⟨z, hz⟩⟩
