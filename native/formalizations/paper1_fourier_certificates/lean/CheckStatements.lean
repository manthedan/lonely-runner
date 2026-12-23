module

import Paper1FourierCertificates

/-! The main results restated with the package definitions unfolded, so that they can be compared
with the manuscript without reading the library. `Paper1.dStar`, `Paper1.Lam` and the certificate
functions do not occur below, except where a value of them is the statement. -/

open MeasureTheory UnitAddTorus Paper1

/-- `cos 2πx` on `ℝ/ℤ`. -/
local notation "c" x => Complex.re (AddCircle.fourier 1 x)

local notation "μ" m => Measure.pi fun _ : Fin m => (AddCircle.haarAddCircle : Measure UnitAddCircle)

-- `u` is `cos 2πx`, and the norm on `ℝ/ℤ` is the distance to the nearest integer.
example (x : ℝ) : u (x : UnitAddCircle) = Real.cos (2 * Real.pi * x) := u_coe x
example (x : ℝ) : ‖(x : UnitAddCircle)‖ = |x - round x| := UnitAddCircle.norm_eq

-- `d*(7, 0) ≤ 4`: a test of degree at most four exists on `𝕋⁷`.
example : ∃ P : UnitAddTorus (Fin 7) → ℝ,
    (fun x => (P x : ℂ)) ∈ Submodule.span ℂ
      ((fun n : Fin 7 → ℤ => ⇑(mFourier n)) '' {n | ∑ i, (n i).natAbs ≤ 4}) ∧
    0 < ∫ x, P x ∂(μ 7) ∧ ∀ x, (∃ i, x i = 0) → P x ≤ 0 := by
  obtain ⟨P, h, ht⟩ := dStar_le_iff.mp dStar_seven_le
  exact ⟨P, h, ht.mean_pos, fun x ⟨i, hi⟩ => ht.nonpos x ⟨i, by simp [hi]⟩⟩

-- `d*(5, 0) ≤ 3`.
example : ∃ P : UnitAddTorus (Fin 5) → ℝ,
    (fun x => (P x : ℂ)) ∈ Submodule.span ℂ
      ((fun n : Fin 5 → ℤ => ⇑(mFourier n)) '' {n | ∑ i, (n i).natAbs ≤ 3}) ∧
    0 < ∫ x, P x ∂(μ 5) ∧ ∀ x, (∃ i, x i = 0) → P x ≤ 0 := by
  obtain ⟨P, h, ht⟩ := dStar_le_iff.mp dStar_five_le
  exact ⟨P, h, ht.mean_pos, fun x ⟨i, hi⟩ => ht.nonpos x ⟨i, by simp [hi]⟩⟩

-- `d*(6, r) ≥ 4` for all radii: no test of degree at most three exists.
example (r : Fin 6 → ℝ) (hr : ∀ i, 0 ≤ r i) : ¬ ∃ P : UnitAddTorus (Fin 6) → ℝ,
    (fun x => (P x : ℂ)) ∈ Submodule.span ℂ
      ((fun n : Fin 6 → ℤ => ⇑(mFourier n)) '' {n | ∑ i, (n i).natAbs ≤ 3}) ∧
    0 < ∫ x, P x ∂(μ 6) ∧ ∀ x, (∃ i, ‖x i‖ ≤ r i) → P x ≤ 0 := by
  rintro ⟨P, h, h1, h2⟩
  have := (four_le_dStar_six r hr).trans (dStar_le_iff (d := 3).mpr ⟨P, h, h1, h2⟩)
  exact absurd this (by decide)

-- The certificate for `m = 7`.
example (x : UnitAddTorus (Fin 6)) : f7 x = ((c (x 0)) - (c (x 1))) ^ 2 *
    (1 + 4 * ((c (x 0)) + (c (x 1))) -
      2 * ((c (x 2)) + (c (x 3)) + (c (x 4)) + (c (x 5)))) ^ 2 := rfl
example : ∫ x, f7 x ∂(μ 6) = 13 := f7_integral
example : ∑ᶠ n : Fin 6 → ℤ, mFourierCoeff (fun x => (f7 x : ℂ)) n *
    (((-1) ^ (Finset.univ.filter fun i => n i ≠ 0).card /
      ((6).choose (Finset.univ.filter fun i => n i ≠ 0).card : ℚ) : ℚ) : ℂ) = -35 / 6 := f7_Lam

-- The certificate for `m = 5`.
example (x : UnitAddTorus (Fin 4)) : f5 x = (1 + (c (x 0))) *
    (1 - 2 * (c (x 0)) + (c (x 1)) + (c (x 2)) + (c (x 3))) ^ 2 := rfl
example : ∫ x, f5 x ∂(μ 4) = 5 / 2 := f5_integral
example : ∑ᶠ n : Fin 4 → ℤ, mFourierCoeff (fun x => (f5 x : ℂ)) n *
    (((-1) ^ (Finset.univ.filter fun i => n i ≠ 0).card /
      ((4).choose (Finset.univ.filter fun i => n i ≠ 0).card : ℚ) : ℚ) : ℂ) = -3 / 4 := f5_Lam

-- The separator for `m = 3`.
example : IsTrigPoly 2 P3 ∧ ∫ x, P3 x ∂(μ 3) = 3 / 2 ∧ ∀ x, (∃ i, x i = 0) → P3 x ≤ 0 :=
  ⟨P3_trig, P3_integral, fun x ⟨i, hi⟩ => P3_isTest.nonpos x ⟨i, by simp [hi]⟩⟩

-- Proposition 5.4.
example : dStar 2 (fun _ => 0) = 2 ∧ dStar 3 (fun _ => 0) = 2 ∧ dStar 6 (fun _ => 0) = 4 ∧
    dStar 7 (fun _ => 0) = 4 := ⟨dStar_two, dStar_three, dStar_six, dStar_seven⟩

-- The pinning recurrence, for every `m` and `1 ≤ s ≤ m - 1`.
example (m s : ℕ) (h₁ : 1 ≤ s) (h₂ : s ≤ m - 1) :
    ((m : ℚ) - s) * ((-1) ^ s / ((m - 1).choose s : ℚ))
      + s * ((-1) ^ (s - 1) / ((m - 1).choose (s - 1) : ℚ)) = 0 := gamma_recurrence h₁ h₂

-- The taper inequality at `m = 226`, with every number of the manuscript written out.
example : (226 : ℚ) * (2520 / 7129 * (9 + 45000 / 51529)) ^ 2 / (14 * (50749 / 51529)) <
    111423423 / 101645282 * (50 - 226 / (2 * (7129 / 2520) * (111423423 / 101645282))) ^ 2 := by
  have h := Taper.lhs_bounds.2.trans (by norm_num : (1996516 / 10000 : ℚ) < 2016050 / 10000)
    |>.trans Taper.rhs_bounds.1
  rwa [Taper.slabC_val, Taper.slabMin_val, Taper.Gam, Taper.Omega_nine, Taper.H_nine] at h
