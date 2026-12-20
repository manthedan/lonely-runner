module

public import MediantHybrid.Count
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

@[expose] public section
namespace MediantHybrid
open Finset

variable {N g r L R d : ℕ}

lemma blocks (f : ℕ → ℝ) (h : ∀ i j : ℕ, f (i * L + j) = f j) (n : ℕ) :
    ∑ j ∈ range (n * L), f j = n * ∑ j ∈ range L, f j := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.succ_mul, sum_range_add, ih]
    simp [h, add_mul]

lemma exact_fibre_aux (hn : 2 ≤ N) (hd : 0 < d) (hl : 0 < L) (hc : L.Coprime R) (t : ℝ) :
    fibre N (d * L) (d * R) t = (window N L (L * ((d * R : ℕ) * t))).card / (L : ℝ) := by
  let f (j : ℕ) := hit N (d * R) (t + j / ((d * L : ℕ) : ℝ))
  have eq (j : ℕ) : f j =
      if distToInt ((d * R : ℕ) * t + R * (j : ℝ) / L) < 1 / (N : ℝ) then 1 else 0 := by
    unfold f
    rw [hit_ite, show ((d * R : ℕ) : ℝ) * (t + j / ((d * L : ℕ) : ℝ)) = (d * R : ℕ) * t + R * (j : ℝ) / L by
      push_cast; field_simp]
  have he (i j : ℕ) : f (i * L + j) = f j := by
    rw [eq, eq, show ((d * R : ℕ) : ℝ) * t + R * ((i * L + j : ℕ) : ℝ) / L =
      ((d * R : ℕ) : ℝ) * t + R * (j : ℝ) / L + ((R * i : ℕ) : ℤ) by push_cast; field_simp; ring, dist_shift]
  change (∑ j ∈ range (d * L), f j) / ((d * L : ℕ) : ℝ) = _
  rw [blocks f he, sum_congr rfl (fun j _ => eq j), residue_count hn hl hc]
  rw [Nat.cast_mul d L, mul_div_mul_left _ _ (by positivity)]

lemma factors (hg : 0 < g) (hr : 0 < r) :
    0 < g.gcd r ∧ 0 < g / g.gcd r ∧ 0 < r / g.gcd r ∧
    g.gcd r * (g / g.gcd r) = g ∧ g.gcd r * (r / g.gcd r) = r := by
  have e := Nat.mul_div_cancel' (Nat.gcd_dvd_left g r)
  have f := Nat.mul_div_cancel' (Nat.gcd_dvd_right g r)
  exact ⟨Nat.gcd_pos_of_pos_left _ hg, Nat.pos_of_ne_zero (by intro h; simp [h] at e; omega),
    Nat.pos_of_ne_zero (by intro h; simp [h] at f; omega), e, f⟩

lemma exact_fibre (hn : 2 ≤ N) (hg : 0 < g) (hr : 0 < r) (t : ℝ) :
    fibre N g r t =
      (window N (g / g.gcd r) (((g / g.gcd r : ℕ) : ℝ) * (r * t))).card / ((g / g.gcd r : ℕ) : ℝ) := by
  obtain ⟨hd, hl, _, eg, er⟩ := factors hg hr
  have h := exact_fibre_aux hn hd hl (Nat.coprime_div_gcd_div_gcd hd) t
  rwa [eg, er] at h

lemma discrepancy (hn : 2 ≤ N) (hl : 0 < L) (y : ℝ) :
    |(window N L y).card / (L : ℝ) - 2 / N| ≤ 1 / L := by
  have h : (0 : ℝ) < L / N := by positivity
  have h1 := Int.floor_le (y - L / (N : ℝ))
  have h2 := Int.le_ceil (y + L / (N : ℝ))
  have h3 := Int.lt_floor_add_one (y - L / (N : ℝ))
  have h4 := Int.ceil_lt_add_one (y + L / (N : ℝ))
  have h5 : ⌊y - L / (N : ℝ)⌋ < ⌈y + L / (N : ℝ)⌉ := Int.floor_lt.mpr (by linarith)
  have e : ((window N L y).card : ℝ) =
      (⌈y + L / (N : ℝ)⌉ : ℝ) - ⌊y - L / (N : ℝ)⌋ - 1 := by
    rw [window, Int.card_Ioo, ← Int.cast_natCast, Int.toNat_of_nonneg (by omega)]
    push_cast
    rfl
  rw [e, abs_le, ← neg_div, le_sub_iff_add_le, sub_le_iff_le_add]
  constructor
  · rw [le_div_iff₀ (by positivity), add_mul, div_mul_cancel₀ _ (by positivity)]
    linarith [show (2 : ℝ) / N * L = 2 * (L / (N : ℝ)) by ring]
  · rw [div_le_iff₀ (by positivity), add_mul, div_mul_cancel₀ _ (by positivity)]
    linarith [show (2 : ℝ) / N * L = 2 * (L / (N : ℝ)) by ring]

lemma fibre_error (hn : 2 ≤ N) (hg : 0 < g) (hr : 0 < r) (t : ℝ) :
    |fibre N g r t - 2 / N| ≤ (g.gcd r : ℝ) / g := by
  obtain ⟨hd, hl, _, eg, _⟩ := factors hg hr
  have e : ((g.gcd r) : ℝ) * ((g / g.gcd r : ℕ) : ℝ) = g := by exact_mod_cast eg
  rw [exact_fibre hn hg hr, show ((g.gcd r) : ℝ) / g = 1 / ((g / g.gcd r : ℕ) : ℝ) by
    rw [div_eq_div_iff (by positivity) (by positivity), one_mul, e]]
  exact discrepancy hn hl _
