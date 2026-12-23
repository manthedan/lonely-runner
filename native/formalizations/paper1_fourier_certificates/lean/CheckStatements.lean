module

import Paper1FourierCertificates

/-! The main results restated with the package definitions unfolded, so that they can be compared
with the manuscript without reading the library. `Paper1.dStar`, `Paper1.sqm`, `Paper1.Lam`,
`Paper1.lambda1` and the certificate functions do not occur below, except where a value of them is the
statement. -/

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

-- `d*(226, 1/227) ≤ 111`: a test of degree at most `111` exists on `𝕋²²⁶` for the radius `1/227`.
example : ∃ P : UnitAddTorus (Fin 226) → ℝ,
    (fun x => (P x : ℂ)) ∈ Submodule.span ℂ
      ((fun n : Fin 226 → ℤ => ⇑(mFourier n)) '' {n | ∑ i, (n i).natAbs ≤ 111}) ∧
    0 < ∫ x, P x ∂(μ 226) ∧ ∀ x, (∃ i, ‖x i‖ ≤ 1 / 227) → P x ≤ 0 := by
  obtain ⟨P, h, ht⟩ := dStar_le_iff.mp dStar_226_le_111
  exact ⟨P, h, ht.mean_pos, fun x ⟨i, hi⟩ => ht.nonpos x ⟨i, by simpa using hi⟩⟩

-- Theorem 1.3 (iii): this test may be taken of the form `|A|² - ∑ᵢ Qᵢ` with `2 deg A ≤ 111`,
-- `deg Qᵢ ≤ 111`, `∫ |A|² = 1`, `Qᵢ ≥ 0` everywhere and `Qᵢ ≥ |A|²` on the `i`th slab.
example : ∃ (A : UnitAddTorus (Fin 226) → ℂ) (Q : Fin 226 → UnitAddTorus (Fin 226) → ℝ),
    (∃ e, 2 * e ≤ 111 ∧ A ∈ Submodule.span ℂ
      ((fun n : Fin 226 → ℤ => ⇑(mFourier n)) '' {n | ∑ i, (n i).natAbs ≤ e})) ∧
    (∀ i, (fun x => (Q i x : ℂ)) ∈ Submodule.span ℂ
      ((fun n : Fin 226 → ℤ => ⇑(mFourier n)) '' {n | ∑ i, (n i).natAbs ≤ 111})) ∧
    ∫ x, ‖A x‖ ^ 2 ∂(μ 226) = 1 ∧ (∀ i x, 0 ≤ Q i x) ∧
    (∀ i x, ‖x i‖ ≤ 1 / 227 → ‖A x‖ ^ 2 ≤ Q i x) ∧
    0 < ∫ x, (‖A x‖ ^ 2 - ∑ i, Q i x) ∂(μ 226) := by
  obtain ⟨A, Q, h⟩ := sqm_le_iff.mp Taper.sqm_226_le_111
  exact ⟨A, Q, h.trig_square, h.trig_majorant, h.normalized, h.nonneg,
    fun i x hx => h.majorant i x (by simpa using hx), h.gap⟩

-- The taper (5.2) with `ω₀ = 1` and `ω_{±j} = -1 / (2 j H_D)`, and the polynomial `P` of
-- Proposition 5.3 for equal radii `r`.
example (m D B : ℕ) (x : UnitAddTorus (Fin m)) : Taper.T D B x =
    ∑ n ∈ Fintype.piFinset fun _ : Fin m => Finset.Icc (-(D : ℤ)) D,
      (max ((B : ℝ) - (∑ i, (n i).natAbs : ℕ)) 0 *
        ∏ i, if n i = 0 then (1 : ℝ) else -((1 / ((n i).natAbs * Taper.H D) : ℚ) : ℝ) / 2) *
      (mFourier n x).re := rfl
example (m D B M : ℕ) (r : Fin m → ℝ) (x : UnitAddTorus (Fin m)) : Taper.test D B M r x =
    Taper.T D B x ^ 2 - ∑ i, (‖∑ a ∈ Finset.range M, AddCircle.fourier (a : ℤ) (x i)‖ ^ 2 / M ^ 2) *
      Taper.R D B (r i) i x / (1 - 4 * ((M : ℝ) ^ 2 - 1) * r i ^ 2) := rfl

-- Proposition 5.3 for arbitrary real radii.
example (m D B M : ℕ) (r : Fin m → ℝ) (hD : 1 ≤ D) (hB : 1 ≤ B) (hM : 1 ≤ M)
    (hG : 0 < Taper.Gam m D B) (hr : ∀ i, 0 < 1 - 4 * ((M : ℝ) ^ 2 - 1) * r i ^ 2)
    (hc : ∑ i, (∑ j ∈ Finset.Icc 1 D, (Taper.p D j : ℝ) * (j + B * (20 * j ^ 2 * r i ^ 2))) ^ 2 /
      (M * (1 - 4 * ((M : ℝ) ^ 2 - 1) * r i ^ 2)) < Taper.Omega D * (Taper.Gam m D B : ℝ) ^ 2) :
    IsTrigPoly (2 * B + M - 3) (Taper.test D B M r) ∧ 0 < ∫ x, Taper.test D B M r x ∂(μ m) ∧
      ∀ x, (∃ i, ‖x i‖ ≤ r i) → Taper.test D B M r x ≤ 0 :=
  have h := Taper.test_isTest hD hB hM hG hr hc
  ⟨h.1, h.2.mean_pos, h.2.nonpos⟩

-- Theorem 1.1 (ii): for `C ≥ 0` and `ε > 0` there is `m₀ > 2C` such that for `m ≥ m₀` and all radii
-- `0 ≤ rᵢ ≤ C / m` a test of some degree `d ≤ (1 + ε) m / log m` exists.
example (C ε : ℝ) (_ : 0 ≤ C) (hε : 0 < ε) : ∃ m₀ : ℕ, 2 * C < m₀ ∧ ∀ m : ℕ, m₀ ≤ m →
    ∀ r : Fin m → ℝ, (∀ i, 0 ≤ r i ∧ r i ≤ C / m) →
      ∃ d : ℕ, (d : ℝ) ≤ (1 + ε) * (m / Real.log m) ∧ ∃ P : UnitAddTorus (Fin m) → ℝ,
        (fun x => (P x : ℂ)) ∈ Submodule.span ℂ
          ((fun n : Fin m → ℤ => ⇑(mFourier n)) '' {n | ∑ i, (n i).natAbs ≤ d}) ∧
        0 < ∫ x, P x ∂(μ m) ∧ ∀ x, (∃ i, ‖x i‖ ≤ r i) → P x ≤ 0 := by
  obtain ⟨m₀, h₀, h⟩ := sqm_upper_nat C hε
  refine ⟨m₀, h₀, fun m hm r hr => ?_⟩
  obtain ⟨d, h₁, h₂⟩ := h m hm r hr
  obtain ⟨P, hP, ht⟩ := dStar_le_iff.mp ((dStar_le_sqm m r).trans h₁)
  exact ⟨d, h₂, P, hP, ht.mean_pos, ht.nonpos⟩

-- Theorem 1.3 (i): the same with a square-minus-majorant test of cost at most `d`.
example (C ε : ℝ) (_ : 0 ≤ C) (hε : 0 < ε) : ∃ m₀ : ℕ, 2 * C < m₀ ∧ ∀ m : ℕ, m₀ ≤ m →
    ∀ r : Fin m → ℝ, (∀ i, 0 ≤ r i ∧ r i ≤ C / m) →
      ∃ d : ℕ, (d : ℝ) ≤ (1 + ε) * (m / Real.log m) ∧
        ∃ (A : UnitAddTorus (Fin m) → ℂ) (Q : Fin m → UnitAddTorus (Fin m) → ℝ),
        (∃ e, 2 * e ≤ d ∧ A ∈ Submodule.span ℂ
          ((fun n : Fin m → ℤ => ⇑(mFourier n)) '' {n | ∑ i, (n i).natAbs ≤ e})) ∧
        (∀ i, (fun x => (Q i x : ℂ)) ∈ Submodule.span ℂ
          ((fun n : Fin m → ℤ => ⇑(mFourier n)) '' {n | ∑ i, (n i).natAbs ≤ d})) ∧
        ∫ x, ‖A x‖ ^ 2 ∂(μ m) = 1 ∧ (∀ i x, 0 ≤ Q i x) ∧
        (∀ i x, ‖x i‖ ≤ r i → ‖A x‖ ^ 2 ≤ Q i x) ∧
        0 < ∫ x, (‖A x‖ ^ 2 - ∑ i, Q i x) ∂(μ m) := by
  obtain ⟨m₀, h₀, h⟩ := sqm_upper_nat C hε
  refine ⟨m₀, h₀, fun m hm r hr => ?_⟩
  obtain ⟨d, h₁, h₂⟩ := h m hm r hr
  obtain ⟨A, Q, h⟩ := sqm_le_iff.mp h₁
  exact ⟨d, h₂, A, Q, h.trig_square, h.trig_majorant, h.normalized, h.nonneg, h.majorant, h.gap⟩

-- Theorem 1.3 (ii): for `ε > 0`, all large `m` and all radii `rᵢ ≥ 0`, a square-minus-majorant
-- test with `2 deg A ≤ d` and `deg Qᵢ ≤ d` has `d ≥ (1 - ε) m / log m`.
example (ε : ℝ) (hε : 0 < ε) : ∃ m₁ : ℕ, ∀ m : ℕ, m₁ ≤ m →
    ∀ r : Fin m → ℝ, (∀ i, 0 ≤ r i) →
      ∀ (d e : ℕ) (A : UnitAddTorus (Fin m) → ℂ) (Q : Fin m → UnitAddTorus (Fin m) → ℝ),
        2 * e ≤ d →
        A ∈ Submodule.span ℂ
          ((fun n : Fin m → ℤ => ⇑(mFourier n)) '' {n | ∑ i, (n i).natAbs ≤ e}) →
        (∀ i, (fun x => (Q i x : ℂ)) ∈ Submodule.span ℂ
          ((fun n : Fin m → ℤ => ⇑(mFourier n)) '' {n | ∑ i, (n i).natAbs ≤ d})) →
        ∫ x, ‖A x‖ ^ 2 ∂(μ m) = 1 → (∀ i x, 0 ≤ Q i x) →
        (∀ i x, ‖x i‖ ≤ r i → ‖A x‖ ^ 2 ≤ Q i x) →
        0 < ∫ x, (‖A x‖ ^ 2 - ∑ i, Q i x) ∂(μ m) → (1 - ε) * (m / Real.log m) ≤ d := by
  obtain ⟨m₁, h⟩ := isSqm_cost_ge hε
  exact ⟨m₁, fun m hm r hr d e A Q he hA hQ h1 h0 hs hg =>
    h m hm r hr d A Q ⟨h1, ⟨e, he, hA⟩, hQ, h0, hs, hg⟩⟩

-- Inequality (5.7), with `H_e = ∑_{j ≤ e} 1 / j`.
example (m d e : ℕ) (r : Fin m → ℝ) (hr : ∀ i, 0 ≤ r i) (A : UnitAddTorus (Fin m) → ℂ)
    (Q : Fin m → UnitAddTorus (Fin m) → ℝ) (h : IsSqm d r A Q) (hA : A ∈ trigSpan m e) :
    √((m : ℝ) - e) ≤
      √(2 * d + 1) + √(2 * ((∑ j ∈ Finset.Icc 1 e, 1 / (j : ℚ) : ℚ) : ℝ) * e) := h.sqrt_le hr hA

-- The same three theorems for the least degree `dStar` and the least cost `sqm`, which are extended
-- natural numbers. The inequalities with a real side are between extended reals.
example (C ε : ℝ) (_ : 0 ≤ C) (hε : 0 < ε) : ∃ m₀ : ℕ, 2 * C < m₀ ∧ ∀ m : ℕ, m₀ ≤ m →
    ∀ r : Fin m → ℝ, (∀ i, 0 ≤ r i ∧ r i ≤ C / m) →
      ((dStar m r : ENNReal) : EReal) ≤ (((1 + ε) * (m / Real.log m) : ℝ) : EReal) :=
  dStar_upper_asymptotic C hε
example (C ε : ℝ) (_ : 0 ≤ C) (hε : 0 < ε) : ∃ m₀ : ℕ, 2 * C < m₀ ∧ ∀ m : ℕ, m₀ ≤ m →
    ∀ r : Fin m → ℝ, (∀ i, 0 ≤ r i ∧ r i ≤ C / m) → dStar m r ≤ sqm m r ∧
      ((sqm m r : ENNReal) : EReal) ≤ (((1 + ε) * (m / Real.log m) : ℝ) : EReal) :=
  sqm_upper_asymptotic C hε
example (ε : ℝ) (hε : 0 < ε) : ∃ m₁ : ℕ, ∀ m : ℕ, m₁ ≤ m → ∀ r : Fin m → ℝ, (∀ i, 0 ≤ r i) →
    (((1 - ε) * (m / Real.log m) : ℝ) : EReal) ≤ ((sqm m r : ENNReal) : EReal) :=
  sqm_lower_asymptotic hε
example (ε : ℝ) (hε : 0 < ε) : ∃ m₁ : ℕ, ∀ m : ℕ, m₁ ≤ m →
    (((1 - ε) * (m / Real.log m) : ℝ) : EReal) ≤ ((sqm m fun _ => 0 : ENNReal) : EReal) :=
  sqm_zero_lower_asymptotic hε

-- Transfer lemma of Section 1.1: a test `P` of degree at most `d` for the radii `r`, and real speeds
-- `v` with no integer relation `n · v = 0`, `0 < |n|₁ ≤ d`, give for every shift `α` a time `t` with
-- `‖vᵢ t - αᵢ‖ > rᵢ` for all `i`.
example (m d : ℕ) (r : Fin m → ℝ) (P : UnitAddTorus (Fin m) → ℝ)
    (hP : (fun x => (P x : ℂ)) ∈ Submodule.span ℂ
      ((fun n : Fin m → ℤ => ⇑(mFourier n)) '' {n | ∑ i, (n i).natAbs ≤ d}))
    (h0 : 0 < ∫ x, P x ∂(μ m)) (h1 : ∀ x, (∃ i, ‖x i‖ ≤ r i) → P x ≤ 0) (v : Fin m → ℝ)
    (hv : ∀ n : Fin m → ℤ, n ≠ 0 → ∑ i, (n i).natAbs ≤ d → ∑ i, n i * v i ≠ 0) (α : Fin m → ℝ) :
    ∃ t : ℝ, ∀ i, r i < ‖((v i * t - α i : ℝ) : UnitAddCircle)‖ :=
  IsTest.exists_clear_sub ⟨h0, h1⟩ hP hv α

-- The transfer lemma composed with Theorem 1.1 (ii), for real speeds.
example (C ε : ℝ) (hε : 0 < ε) : ∃ m₀ : ℕ, 2 * C < m₀ ∧ ∀ m : ℕ, m₀ ≤ m →
    ∀ r : Fin m → ℝ, (∀ i, 0 ≤ r i ∧ r i ≤ C / m) → ∀ v : Fin m → ℝ,
      (∀ n : Fin m → ℤ, n ≠ 0 → ((∑ i, (n i).natAbs : ℕ) : ℝ) ≤ (1 + ε) * (m / Real.log m) →
        ∑ i, n i * v i ≠ 0) →
      ∀ φ : Fin m → ℝ, ∃ t : ℝ, ∀ i, r i < ‖((v i * t + φ i : ℝ) : UnitAddCircle)‖ :=
  exists_clear_asymptotic C hε

-- Equation (1.2): `λ₁(v)` is the least length of a nonzero relation, and `λ₁(v) > y` says that every
-- nonzero relation is longer than `y`.
example (m : ℕ) (v : Fin m → ℤ) : lambda1 v =
    ⨅ (w : Fin m → ℤ) (_ : w ≠ 0 ∧ ∑ i, w i * v i = 0), ((∑ i, (w i).natAbs : ℕ) : ℕ∞) := rfl
example (m : ℕ) (v : Fin m → ℤ) (y : ℝ) : (y : EReal) < ((lambda1 v : ENNReal) : EReal) ↔
    ∀ w : Fin m → ℤ, w ≠ 0 → ∑ i, w i * v i = 0 → y < (∑ i, (w i).natAbs : ℕ) := lt_lambda1_real_iff

-- Theorem 5.5.
example (C ε ς : ℝ) (_ : 0 < C) (hε : 0 < ε) (hς : 0 < ς) (hς' : ς < 1 / 2) :
    ∃ m₃ : ℕ, 2 * C < m₃ ∧ ∀ m : ℕ, m₃ ≤ m → ∀ v : Fin m → ℤ, (∀ i, 0 < v i) →
      (∀ w : Fin m → ℤ, w ≠ 0 → ∑ i, w i * v i = 0 →
        (1 + ε) * (m / Real.log m) < (∑ i, (w i).natAbs : ℕ)) →
      ∀ r : Fin m → ℝ, (∀ i, 0 ≤ r i ∧ r i ≤ C / m) → ∀ φ : Fin m → ℝ,
      ∀ m' : ℕ, (m' : ℝ) ≤ C * m → ∀ u : Fin m' → ℤ, (∀ a, 0 < u a) →
      ∀ r' : Fin m' → ℝ, (∀ a, 0 ≤ r' a) → ∑ a, r' a ≤ 1 / 2 - ς → ∀ φ' : Fin m' → ℝ,
      ∃ t : ℝ, (∀ i, r i < ‖((v i * t + φ i : ℝ) : UnitAddCircle)‖) ∧
        ∀ a, r' a < ‖((u a * t + φ' a : ℝ) : UnitAddCircle)‖ := by
  obtain ⟨m₃, h₀, h⟩ := exists_clear_extension C hε hς hς'
  exact ⟨m₃, h₀, fun m hm v _ hv => h m hm v (lt_lambda1_real_iff.mpr hv)⟩

-- Corollary 1.4 (i) and (ii), with one `k₀(ξ)`.
example (ξ : ℝ) (hξ : 0 < ξ) (hξ' : ξ < 1 / 2) :
    ∃ k₀ : ℕ, ∀ k : ℕ, k₀ ≤ k → ∀ v : Fin k → ℤ, (∀ i, 0 < v i) →
      ((∀ w : Fin k → ℤ, w ≠ 0 → ∑ i, w i * v i = 0 →
          (1 / 2 + ξ) * (k / Real.log k) < (∑ i, (w i).natAbs : ℕ)) →
        ∀ φ : Fin k → ℝ, ∃ t : ℝ, ∀ i,
          1 / ((k : ℝ) + 1) < ‖((v i * t + φ i : ℝ) : UnitAddCircle)‖) ∧
      ((∃ φ : Fin k → ℝ, ¬ ∃ t : ℝ, ∀ i,
          1 / ((k : ℝ) + 1) < ‖((v i * t + φ i : ℝ) : UnitAddCircle)‖) →
        ∃ (N : ℕ) (w : Fin N → Fin k → ℤ), (1 / 2 - ξ) * k ≤ N ∧ LinearIndependent ℤ w ∧
          ∀ j, ∑ i, w j i * v i = 0 ∧
            ((∑ i, (w j i).natAbs : ℕ) : ℝ) ≤ (1 / 2 + ξ) * (k / Real.log k)) := by
  obtain ⟨k₀, h⟩ := shifted_lonely_runners hξ hξ'
  exact ⟨k₀, fun k hk v hv => ⟨fun hl => (h k hk v hv).1 (lt_lambda1_real_iff.mpr hl),
    (h k hk v hv).2⟩⟩

-- The five shifted runners: speeds `1, …, 5` and shifts `(0, 46, 38, 47, 72) / 94`, with the
-- distance to the nearest integer written as `|y - round y|`.
example (t : ℝ) : |1 * t + 0 / 94 - round (1 * t + 0 / 94)| ≤ 15 / 94 ∨
    |2 * t + 46 / 94 - round (2 * t + 46 / 94)| ≤ 15 / 94 ∨
    |3 * t + 38 / 94 - round (3 * t + 38 / 94)| ≤ 15 / 94 ∨
    |4 * t + 47 / 94 - round (4 * t + 47 / 94)| ≤ 15 / 94 ∨
    |5 * t + 72 / 94 - round (5 * t + 72 / 94)| ≤ 15 / 94 := by
  obtain ⟨i, hi⟩ := shifted_five_counterexample.1 t
  rw [UnitAddCircle.norm_eq] at hi
  fin_cases i
  exacts [.inl hi, .inr (.inl hi), .inr (.inr (.inl hi)), .inr (.inr (.inr (.inl hi))),
    .inr (.inr (.inr (.inr hi)))]
example : (15 / 94 : ℝ) < 1 / 6 := shifted_five_counterexample.2
example : IsGreatest (Set.range fun t : ℝ => ⨅ i : Fin 5,
    ‖((![1, 2, 3, 4, 5] i * t + ![0 / 94, 46 / 94, 38 / 94, 47 / 94, 72 / 94] i : ℝ) :
      UnitAddCircle)‖) (15 / 94) := shifted_five_max
