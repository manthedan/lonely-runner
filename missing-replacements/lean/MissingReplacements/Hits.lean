module

public import MissingReplacements.Basic
public import MissingReplacements.Counting
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Lift

/-! Convert any failure of strict clearance into a counted hit. -/

@[expose] public section

namespace MissingReplacements

noncomputable def sample (n d D p i : ℕ) : ℝ :=
  ((p : ℝ) + i / ((D : ℝ) * n)) / d

/-- Integer inequalities for the signed offset from the unperturbed residue. -/
theorem offset {n d D r p i : ℕ} (hn : 0 < n) (hd : 0 < d) (hD : 0 < D)
    (hb : distToInt (r * sample n d D p i) ≤ 1 / (n : ℝ)) :
    ∃ a : ℤ, (d : ℤ) ∣ (r : ℤ) * p + a ∧
      (r : ℤ) * i ≤ D * (n : ℤ) * a + D * (d : ℤ) ∧
      (D : ℤ) * n * a ≤ r * (i : ℤ) + D * (d : ℤ) := by
  let z := round (r * sample n d D p i)
  refine ⟨(d : ℤ) * z - r * p, ⟨z, by ring⟩, ?_⟩
  change |(r : ℝ) * sample n d D p i - z| ≤ _ at hb
  rw [abs_le, sample] at hb
  obtain ⟨hl, hu⟩ := hb
  field_simp at hl hu
  constructor
  · suffices (r : ℝ) * i ≤ D * (n : ℝ) * ((d : ℝ) * z - r * p) + D * (d : ℝ) by
      exact_mod_cast this
    linarith only [hu]
  · suffices (D : ℝ) * n * ((d : ℝ) * z - r * p) ≤ r * (i : ℝ) + D * (d : ℝ) by
      exact_mod_cast this
    linarith only [hl]

theorem offset_pos {n d D r p i : ℕ} {a : ℤ}
    (hd : 0 < d) (hdn : d ≤ n) (hr : 0 < r) (hne : r ≠ d)
    (hc : d.Coprime p) (hi : D < 2 * i)
    (ha : (d : ℤ) ∣ (r : ℤ) * p + a)
    (hu : (r : ℤ) * i ≤ D * (n : ℤ) * a + D * (d : ℤ)) : 0 < a := by
  rcases lt_trichotomy a 0 with h | h | h
  · have h₁ := mul_le_mul_of_nonneg_left (show a ≤ -1 by omega)
      (show 0 ≤ (D : ℤ) * n by positivity)
    have h₂ := Nat.mul_le_mul_left D hdn
    have h₃ : 0 < r * i := Nat.mul_pos hr (by omega)
    zify at h₂ h₃
    linarith only [hu, h₁, h₂, h₃]
  · subst a
    rw [add_zero, ← Nat.cast_mul, Int.natCast_dvd_natCast] at ha
    obtain ⟨k, hk⟩ := hc.dvd_of_dvd_mul_right ha
    have hk₂ : 2 ≤ k := by
      by_contra! h
      interval_cases k <;> simp_all
    have h₁ : 2 * d ≤ r := by rw [hk, mul_comm]; exact Nat.mul_le_mul_left d hk₂
    have h₂ := (Nat.mul_lt_mul_of_pos_right hi hd).trans_le
      (show 2 * i * d ≤ r * i by nlinarith only [Nat.mul_le_mul_right i h₁])
    simp only [mul_zero, zero_add] at hu
    exact False.elim ((not_le.mpr h₂) (by exact_mod_cast hu))
  · exact h

/-- A single upper bound handles retained and exceptional speeds together. -/
theorem upper {N d D r i : ℕ} (hD : 0 < D) (hr : 0 < r) (hi : i < D)
    (hw : d = 1 ∨ (5 * d ≤ 2 * N ∧ 5 * i < 3 * D)) :
    r * i + D * d < D * (max r N + 1) := by
  rcases hw with rfl | ⟨hd, hi'⟩
  · have h := Nat.mul_lt_mul_of_pos_left hi hr
    nlinarith only [h, Nat.mul_le_mul_left D (le_max_left r N)]
  · nlinarith only [Nat.mul_le_mul_left r hi'.le, Nat.mul_le_mul_left D hd,
      Nat.mul_le_mul_left D (le_max_left r N), Nat.mul_le_mul_left D (le_max_right r N), hD]

theorem bad_hit {N d D r p i : ℕ} (hd : 0 < d) (hD : 0 < D)
    (hr : 0 < r) (hne : r ≠ d) (hc : d.Coprime p) (hi : D < 2 * i) (hi' : i < D)
    (hw : d = 1 ∨ (5 * d ≤ 2 * N ∧ 5 * i < 3 * D))
    (hb : distToInt (r * sample (N + 1) d D p i) ≤ 1 / ((N : ℝ) + 1)) :
    N < r ∧ ∃ e, Hit (N + 1) d D r p i e := by
  rw [← Nat.cast_one (R := ℝ), ← Nat.cast_add, Nat.cast_one] at hb
  obtain ⟨a, ha, hu, hl⟩ := offset (Nat.succ_pos N) hd hD hb
  have hpos := offset_pos hd (by omega) hr hne hc hi ha hu
  lift a to ℕ using hpos.le
  have he : 0 < a := by exact_mod_cast hpos
  have hl' : D * (N + 1) * a ≤ r * i + D * d := by exact_mod_cast hl
  have hlt := hl'.trans_lt (upper (N := N) hD hr hi' hw)
  rw [mul_assoc, mul_lt_mul_iff_right₀ hD] at hlt
  have := Nat.le_mul_of_pos_right (N + 1) he
  exact ⟨by omega, a, he, by omega, by exact_mod_cast ha, by exact_mod_cast hu, hl'⟩

end MissingReplacements
