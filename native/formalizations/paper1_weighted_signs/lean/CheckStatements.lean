module

import Paper1WeightedSigns

/-! The main results restated with the package definitions unfolded, so that they can be compared
with the manuscript without reading the library. Only Mathlib notions occur in the statements. -/

open MeasureTheory UnitAddTorus Paper1Signs
open scoped BigOperators

/-- The sign `σ x` as a real number. -/
local notation "ε" σ:max x:max => ((σ x : ℤ) : ℝ)

/-- The continuous binomial weight of equation (3.7). -/
local notation "bw" N:max x:max =>
  ∫ u in (-(1 / 2) : ℝ)..(1 / 2), Real.cos (Real.pi * u) ^ (2 * N) * Real.cos (2 * Real.pi * u * x)

local notation "μ" m:max =>
  Measure.pi fun _ : Fin m => (AddCircle.haarAddCircle : Measure UnitAddCircle)

/-! ### The weighted sign inequality for every nonnegative function (Theorem 1.2) -/

-- Scales `1, 2, 4, …, J = 2ᵃ` and `C₀ = 2^17`. `F` is any nonnegative function on the cube whose
-- nonzero multilinear coefficients `c I` belong to monomials of weight `∑_{(j,i) ∈ I} 2ʲ ≤ Δ`.
example (a : ℕ) (n : Fin (a + 1) → ℕ) (Δ : ℝ) (c : Finset (Σ j, Fin (n j)) → ℝ)
    (hc : ∀ I, c I ≠ 0 → ∑ x ∈ I, (2 : ℝ) ^ (x.1 : ℕ) ≤ Δ) (F : ((Σ j, Fin (n j)) → ℤˣ) → ℝ)
    (hF : ∀ σ, F σ = ∑ I, c I * ∏ x ∈ I, ε σ x) (hnn : ∀ σ, 0 ≤ F σ) :
    𝔼 σ, F σ * ∑ j : Fin (a + 1), 2 ^ (j : ℕ) * (∑ i : Fin (n j), ε σ ⟨j, i⟩) ^ 2 / n j ≤
      2 ^ 17 * (Δ + 2 ^ a) * 𝔼 σ, F σ :=
  weighted_sign_inequality a n ⟨c, hc, hF⟩ hnn

-- The constants that the proof gives.
example (a : ℕ) (n : Fin (a + 1) → ℕ) (Δ : ℝ) (c : Finset (Σ j, Fin (n j)) → ℝ)
    (hc : ∀ I, c I ≠ 0 → ∑ x ∈ I, (2 : ℝ) ^ (x.1 : ℕ) ≤ Δ) (F : ((Σ j, Fin (n j)) → ℤˣ) → ℝ)
    (hF : ∀ σ, F σ = ∑ I, c I * ∏ x ∈ I, ε σ x) (hnn : ∀ σ, 0 ≤ F σ) :
    𝔼 σ, F σ * ∑ j : Fin (a + 1), 2 ^ (j : ℕ) * (∑ i : Fin (n j), ε σ ⟨j, i⟩) ^ 2 / n j ≤
      (4102 * Δ + 8208 * 2 ^ a) * 𝔼 σ, F σ :=
  weighted_sign_inequality_explicit a n ⟨c, hc, hF⟩ hnn

-- `F` given by a polynomial in the signs that is nonnegative on the cube.
example (a : ℕ) (n : Fin (a + 1) → ℕ) (D : ℕ) (p : MvPolynomial (Σ j, Fin (n j)) ℝ)
    (hp : p.weightedTotalDegree (fun x => 2 ^ (x.1 : ℕ)) ≤ D)
    (hnn : ∀ σ : (Σ j, Fin (n j)) → ℤˣ, 0 ≤ p.eval (fun x => ε σ x)) :
    𝔼 σ : (Σ j, Fin (n j)) → ℤˣ, p.eval (fun x => ε σ x) *
        ∑ j : Fin (a + 1), 2 ^ (j : ℕ) * (∑ i : Fin (n j), ε σ ⟨j, i⟩) ^ 2 / n j ≤
      2 ^ 17 * (D + 2 ^ a) * 𝔼 σ : (Σ j, Fin (n j)) → ℤˣ, p.eval (fun x => ε σ x) :=
  weighted_sign_inequality_polynomial a n D p hp hnn

/-! ### The lower bound for all radii (Theorem 1.1 (i) and (iii)), with `c₀ = 10⁻¹⁸` -/

-- Theorem 1.1 (i): for all `m ≥ 2` and `r ≥ 0`, a trigonometric polynomial of degree at most `d` with
-- positive mean that is nonpositive on every slab `‖xᵢ‖ ≤ rᵢ` has `d > c₀ m / log m`.
example (m : ℕ) (hm : 2 ≤ m) (r : Fin m → ℝ) (hr : ∀ i, 0 ≤ r i) (d : ℕ)
    (P : UnitAddTorus (Fin m) → ℝ)
    (hP : (fun x => (P x : ℂ)) ∈ Submodule.span ℂ
      ((fun n : Fin m → ℤ => ⇑(mFourier n)) '' {n | ∑ i, (n i).natAbs ≤ d}))
    (hmean : 0 < ∫ x, P x ∂(μ m)) (hneg : ∀ x, (∃ i, ‖x i‖ ≤ r i) → P x ≤ 0) :
    1 / 10 ^ 18 * m / Real.log m < d :=
  degree_gt_of_isTest hm hr hP ⟨hmean, hneg⟩

-- The same for `d*(m, r)`, the infimum of the degrees of such polynomials in `[0, ∞]`.
-- `IsTest r P` is the pair of conditions `hmean` and `hneg` of the preceding statement.
example (m : ℕ) (hm : 2 ≤ m) (r : Fin m → ℝ) (hr : ∀ i, 0 ≤ r i) :
    ENNReal.ofReal (1 / 10 ^ 18 * m / Real.log m) ≤
      ((⨅ (d : ℕ) (_ : ∃ P : UnitAddTorus (Fin m) → ℝ,
        (fun x => (P x : ℂ)) ∈ Submodule.span ℂ
          ((fun n : Fin m → ℤ => ⇑(mFourier n)) '' {n | ∑ i, (n i).natAbs ≤ d}) ∧ IsTest r P),
        (d : ℕ∞) : ℕ∞) : ENNReal) :=
  dStar_lower_bound hm hr

-- Theorem 1.1 (iii).
example (m : ℕ) (hm : 2 ≤ m) (d : ℕ) (hd : 1 ≤ d) (h : (d : ℝ) ≤ 1 / 10 ^ 18 * m / Real.log m) :
    ∃ ν : Measure (UnitAddTorus (Fin m)), IsProbabilityMeasure ν ∧ ν {x | ∃ i, x i = 0} = 1 ∧
      ∀ n : Fin m → ℤ, n ≠ 0 → ∑ i, (n i).natAbs ≤ d → ∫ x, mFourier n x ∂ν = 0 :=
  hyperplane_cubature hm hd h

-- Proposition 2.2, (c) ⇒ (b): if every polynomial of degree at most `d` that is nonpositive on the
-- hyperplanes has nonpositive mean, there is a finite positive cubature formula on them.
example (m d : ℕ) (h : ∀ P : UnitAddTorus (Fin m) → ℝ,
      (fun x => (P x : ℂ)) ∈ Submodule.span ℂ
        ((fun n : Fin m → ℤ => ⇑(mFourier n)) '' {n | ∑ i, (n i).natAbs ≤ d}) →
      (∀ x, (∃ i, x i = 0) → P x ≤ 0) → ∫ x, P x ∂(μ m) ≤ 0) :
    ∃ (N : ℕ) (x : Fin N → UnitAddTorus (Fin m)) (w : Fin N → ℝ), (∀ i, 0 < w i) ∧
      ∑ i, w i = 1 ∧ (∀ i, ∃ j, x i j = 0) ∧
      ∀ n : Fin m → ℤ, n ≠ 0 → ∑ j, (n j).natAbs ≤ d →
        ∑ i, (w i : ℂ) * mFourier n (x i) = 0 :=
  exists_cubature <| succ_le_dStar_iff.mpr fun ⟨P, hP, ht⟩ =>
    absurd ht.mean_pos <| not_lt.mpr <| h P hP fun x ⟨i, hi⟩ => ht.nonpos x ⟨i, by simp [hi]⟩

/-! ### Quantitative positivity of the support functional (Proposition 4.7) -/

-- `k = m - 1`, `δ = 5 · 10⁻¹⁸`, and `Nat.clog 2 d + 1 = 1 + log₂ J` for the least power of two `J ≥ d`.
-- The left side of the conclusion is `(2/5) ∫ f`, the right side is
-- `Λ_m(f) = ∑ₙ f̂(n) (-1)^s / C(m - 1, s)` with `s = |supp n|`.
example (k d : ℕ) (hd : 1 ≤ d) (hdL : (d : ℝ) * (Nat.clog 2 d + 1) ≤ 5 / 10 ^ 18 * (k + 1))
    (f : UnitAddTorus (Fin k) → ℝ)
    (hf : (fun x => (f x : ℂ)) ∈ Submodule.span ℂ
      ((fun n : Fin k → ℤ => ⇑(mFourier n)) '' {n | ∑ i, (n i).natAbs ≤ d}))
    (hnn : ∀ x, 0 ≤ f x) :
    2 / 5 * ∫ x, f x ∂(μ k) ≤
      (∑' n : Fin k → ℤ, (∫ x, mFourier (-n) x * (f x : ℂ) ∂(μ k)) *
        (((-1) ^ (Finset.univ.filter fun i => n i ≠ 0).card /
          (k.choose (Finset.univ.filter fun i => n i ≠ 0).card : ℝ) : ℝ) : ℂ)).re :=
  supportFunctional_ge hd hdL hf hnn

/-! ### Two facts on the circle (Lemmas 3.1 and 3.2) -/

-- Lemma 3.1.
example {D : ℕ} {c : ℤ → ℂ} {ρ : ℝ → ℝ}
    (hρ : ∀ θ : ℝ, (ρ θ : ℂ) =
      ∑ l ∈ Finset.Icc (-(D : ℤ)) D, c l * Complex.exp (l * θ * Complex.I))
    (heven : ∀ θ, ρ (-θ) = ρ θ) (hpos : ∀ θ, 0 < ρ θ) :
    IntervalIntegrable (fun θ : ℝ => (Real.log (ρ 0) - Real.log (ρ θ)) / (1 - Real.cos θ))
        volume (-Real.pi) Real.pi ∧
      (2 * Real.pi)⁻¹ * ∫ θ in (-Real.pi)..Real.pi,
        (Real.log (ρ 0) - Real.log (ρ θ)) / (1 - Real.cos θ) ≤ D := log_drop hρ heven hpos

-- The limit of the divided Poisson kernel under the integral sign.
example {f : ℝ → ℝ} (hf : Measurable f) (hint : IntervalIntegrable
      (fun θ : ℝ => f θ / (1 - Real.cos θ)) volume (-Real.pi) Real.pi) :
    Filter.Tendsto (fun y : ℝ => ∫ θ in (-Real.pi)..Real.pi,
        f θ * ((1 + y) / (1 - 2 * y * Real.cos θ + y ^ 2)))
      (nhdsWithin 1 (Set.Iio 1))
      (nhds (∫ θ in (-Real.pi)..Real.pi, f θ / (1 - Real.cos θ))) := tendsto_divided_poisson hf hint

-- Lemma 3.2.
example {j : ℕ} (hj : j ≠ 0) :
    (2 * Real.pi)⁻¹ * ∫ θ in (-Real.pi)..Real.pi,
        Real.sin (j * θ) ^ 2 / (1 - Real.cos θ) = j ∧
      (2 * Real.pi)⁻¹ * ∫ θ in (-Real.pi)..Real.pi,
        -Real.log |Real.cos (j * θ)| / (1 - Real.cos θ) = j :=
  ⟨integral_sin_sq_div j, integral_log_cos_div hj⟩

/-! ### Simultaneous dilation (Proposition 3.3) -/

-- `κ` is the finite index set, `w j ≥ 1` the integer attached to the coordinate `j`.
example {κ : Type*} [Fintype κ] {w : κ → ℕ} (hw : ∀ j, 1 ≤ w j) {N : κ → ℝ} {β : κ → ℝ → ℝ}
    {G : MvPolynomial κ ℝ} {D : ℕ} (hG : G.weightedTotalDegree w ≤ D)
    (hβ : ∀ j, ContinuousOn (β j) (Set.Icc (-(N j / 2)) (N j / 2)))
    (hβ0 : ∀ j x, |x| ≤ N j / 2 → 0 < β j x)
    (hlog : ∀ j x y, |x| ≤ N j / 2 → |y| ≤ 1 →
      (1 - y ^ 2) * x ^ 2 / (2 * N j) ≤ Real.log (β j (y * x)) - Real.log (β j x))
    (hnn : ∀ x : κ → ℝ, (∀ j, |x j| ≤ N j / 2) → 0 ≤ MvPolynomial.eval x G) :
    ∫ x in Set.pi Set.univ fun j => Set.Icc (-(N j / 2)) (N j / 2),
        MvPolynomial.eval x G * (∏ j, β j (x j)) * ∑ j, w j * x j ^ 2 / (2 * N j) ≤
      (D + ∑ j, (w j : ℝ)) * ∫ x in Set.pi Set.univ fun j => Set.Icc (-(N j / 2)) (N j / 2),
        MvPolynomial.eval x G * ∏ j, β j (x j) := dilation_proposition hw hG hβ hβ0 hlog hnn

/-! ### The square case of the weighted sign inequality (Theorem 1.2) -/

-- Scales `1, 2, 4, …, J = 2ᵃ`; `p` is a polynomial in the signs with `2 wdeg p ≤ D`.
example (a : ℕ) (n : Fin (a + 1) → ℕ) (D : ℕ) (p : MvPolynomial (Σ j, Fin (n j)) ℝ)
    (hp : 2 * p.weightedTotalDegree (fun x => 2 ^ (x.1 : ℕ)) ≤ D) :
    𝔼 σ : (Σ j, Fin (n j)) → ℤˣ, p.eval (fun x => ε σ x) ^ 2 *
        ∑ j : Fin (a + 1), 2 ^ (j : ℕ) * (∑ i : Fin (n j), ε σ ⟨j, i⟩) ^ 2 / n j ≤
      (2 * D + 4 * 2 ^ a - 2) * 𝔼 σ : (Σ j, Fin (n j)) → ℤˣ, p.eval (fun x => ε σ x) ^ 2 :=
  weighted_sign_inequality_sq a n D p hp

-- Any finite set of groups `κ` with any natural number weights `w`: the constant is `2 D + 2 ∑ w`.
example {κ : Type*} [Fintype κ] [DecidableEq κ] (n w : κ → ℕ) (D : ℕ)
    (p : MvPolynomial (Σ j, Fin (n j)) ℝ) (hp : 2 * p.weightedTotalDegree (fun x => w x.1) ≤ D) :
    𝔼 σ : (Σ j, Fin (n j)) → ℤˣ, p.eval (fun x => ε σ x) ^ 2 *
        ∑ j, w j * (∑ i : Fin (n j), ε σ ⟨j, i⟩) ^ 2 / n j ≤
      (2 * D + 2 * ∑ j, (w j : ℝ)) *
        𝔼 σ : (Σ j, Fin (n j)) → ℤˣ, p.eval (fun x => ε σ x) ^ 2 :=
  weighted_sq_le_polynomial n w D p hp

-- Scales `1, 2, 3, …, J`: the constant `2 D + 4 J - 2` fails for every `J ≥ 7`.
example (J : ℕ) (hJ : 7 ≤ J) : ∃ (n : Fin J → ℕ) (p : MvPolynomial (Σ j, Fin (n j)) ℝ),
    2 * p.weightedTotalDegree (fun x => (x.1 : ℕ) + 1) ≤ 0 ∧
    (2 * (0 : ℕ) + 4 * J - 2 : ℝ) *
        𝔼 σ : (Σ j, Fin (n j)) → ℤˣ, p.eval (fun x => ε σ x) ^ 2 <
      𝔼 σ : (Σ j, Fin (n j)) → ℤˣ, p.eval (fun x => ε σ x) ^ 2 *
        ∑ j : Fin J, ((j : ℕ) + 1 : ℝ) * (∑ i : Fin (n j), ε σ ⟨j, i⟩) ^ 2 / n j :=
  consecutive_scales_counterexample J hJ

/-! ### The binomial weight (Lemmas 3.4 and 3.5) -/

-- `bw N x` is the integral of `cos^{2N}(πu) e(-ux)`.
example (N : ℕ) (x : ℝ) : ((bw N x : ℝ) : ℂ) = ∫ u in (-(1 / 2) : ℝ)..(1 / 2),
    ((Real.cos (Real.pi * u) ^ (2 * N) : ℝ) : ℂ) *
      Complex.exp (-(2 * Real.pi * u * x * Complex.I)) := b_eq_fourier N x

-- `(l² - x²) b_l(x) = ½ l (2l - 1) b_{l-1}(x)` with `l = N + 1`.
example (N : ℕ) (x : ℝ) : (((N + 1 : ℕ) : ℝ) ^ 2 - x ^ 2) * (bw (N + 1) x) =
    1 / 2 * ((N + 1 : ℕ) : ℝ) * (2 * ((N + 1 : ℕ) : ℝ) - 1) * (bw N x) := b_recursion N x

-- `b_N(x) = b_N(0) ∏_{l > N} (1 - x² / l²)`.
example (N : ℕ) (x : ℝ) : HasProd (fun k : ℕ => 1 - x ^ 2 / ((N + 1 + k : ℕ) : ℝ) ^ 2)
    ((bw N x) / (bw N (0 : ℝ))) := hasProd_bbar N x

-- The hypothesis (3.4) of the log-drop lemma.
example {N : ℕ} (hN : 1 ≤ N) {x y : ℝ} (hx : |x| ≤ N / 2) (hy : |y| ≤ 1) :
    (1 - y ^ 2) * x ^ 2 / (2 * N) ≤ Real.log (bw N (y * x)) - Real.log (bw N x) :=
  b_log_drop' hN hx hy

-- `∫ b_N q = E q(X_N)`, `X_N` half the sum of `2N` fair signs, as in the manuscript.
example {N : ℕ} (hN : 1 ≤ N) {q : Polynomial ℝ} (hq : q.natDegree ≤ 2 * N - 2) :
    Integrable (fun x : ℝ => (bw N x) * q.eval x) ∧
      ∫ x : ℝ, (bw N x) * q.eval x =
        𝔼 σ : Fin (2 * N) → ℤˣ, q.eval ((∑ i, ε σ i) / 2) := moment_matching_signs hN hq

-- The same through degree `2N - 1`, with the binomial law written out.
example {N : ℕ} {q : Polynomial ℝ} (hq : q.natDegree < 2 * N) :
    Integrable (fun x : ℝ => (bw N x) * q.eval x) ∧
      ∫ x : ℝ, (bw N x) * q.eval x =
        ∑ k ∈ Finset.range (2 * N + 1), ((2 * N).choose k : ℝ) / 4 ^ N * q.eval ((k : ℝ) - N) :=
  moment_matching hq

-- The decay bound (3.8), for the even exponents `s = 2k` with `2 ≤ s ≤ 2N`.
example {N k : ℕ} (hk : 1 ≤ k) (hkN : 2 * k ≤ 2 * N) {x : ℝ} (hx : x ≠ 0) :
    |bw N x| ≤ (∑ i ∈ Finset.range (2 * N + 1),
        ((2 * N).choose i : ℝ) / 4 ^ N * ((i : ℝ) - N) ^ (2 * k)) / |x| ^ (2 * k) ∧
      (∑ i ∈ Finset.range (2 * N + 1),
        ((2 * N).choose i : ℝ) / 4 ^ N * ((i : ℝ) - N) ^ (2 * k)) / |x| ^ (2 * k) ≤
          (√(N * (2 * k : ℕ)) / |x|) ^ (2 * k) := abs_b_le_moment hk hkN hx

/-! ### Pattern polynomials (Lemma 3.6) -/

/-- `Θ_{h,a}(x)` of equation (3.9). -/
local notation "Θ" N:max h:max a:max x:max =>
  (2 : ℝ) ^ h * (∏ i ∈ Finset.range a, (((N : ℕ) : ℝ) + x - i)) *
    (∏ i ∈ Finset.range (h - a), (((N : ℕ) : ℝ) - x - i)) / (Nat.descFactorial (2 * N) h : ℝ)

-- (i) Among the sign vectors of length `2N` with half-sum `x`, the proportion that has the pattern
-- `s` on the set `I` is `2^{-|I|} Θ`.
example {N : ℕ} (I : Finset (Fin (2 * N))) (s : Fin (2 * N) → ℤˣ) {x : ℤ} (hx : |x| ≤ N) :
    ((Finset.univ.filter fun σ : Fin (2 * N) → ℤˣ =>
        (∀ i ∈ I, σ i = s i) ∧ (∑ i, ε σ i) / 2 = (x : ℝ)).card : ℝ) =
      (1 / 2) ^ I.card * (Θ N (I.card) ((I.filter fun i => s i = 1).card) (x : ℝ)) *
        (Finset.univ.filter fun σ : Fin (2 * N) → ℤˣ => (∑ i, ε σ i) / 2 = (x : ℝ)).card := by
  have h := pattern_conditional (Fintype.card_fin (2 * N)) I s hx
  rw [eval_patternPoly (Finset.card_le_card (Finset.filter_subset _ _))] at h
  convert h <;> rfl

-- (ii) to (iv), for `N = 1024 H` and `H ≥ max(h, 1)`; the manuscript has `H = h`.
example {H h a : ℕ} (hH : 1 ≤ H) (hh : h ≤ H) (ha : a ≤ h) {x : ℝ}
    (hx : |x| ≤ ((1024 * H : ℕ) : ℝ) / 2) : 0 < Θ (1024 * H) h a x := by
  rw [← eval_patternPoly ha]
  exact patternPoly_pos hH hh ha hx

example {H h a : ℕ} (hH : 1 ≤ H) (hh : h ≤ H) (ha : a ≤ h) :
    IntegrableOn (fun x : ℝ => |(bw (1024 * H) x) * (Θ (1024 * H) h a x)| * (1 + x ^ 2))
        {x | ((1024 * H : ℕ) : ℝ) / 2 < |x|} ∧
      ∫ x in {x : ℝ | ((1024 * H : ℕ) : ℝ) / 2 < |x|},
        |(bw (1024 * H) x) * (Θ (1024 * H) h a x)| * (1 + x ^ 2) ≤ (1 / 2) ^ (25 * H) := by
  simp only [← eval_patternPoly ha]
  exact patternPoly_tail hH hh ha

example {H h a : ℕ} (hH : 1 ≤ H) (hh : h ≤ H) (ha : a ≤ h) :
    |(∫ x in Set.Icc (-(((1024 * H : ℕ) : ℝ) / 2)) (((1024 * H : ℕ) : ℝ) / 2),
        (bw (1024 * H) x) * (Θ (1024 * H) h a x)) - 1| ≤ (1 / 2) ^ (25 * H) ∧
      (2 * a - h : ℝ) ^ 2 / 4 ≤
        ∫ x in Set.Icc (-(((1024 * H : ℕ) : ℝ) / 2)) (((1024 * H : ℕ) : ℝ) / 2),
          x ^ 2 * ((bw (1024 * H) x) * (Θ (1024 * H) h a x)) := by
  simp only [← eval_patternPoly ha]
  exact patternPoly_truncated hH hh ha

/-! ### The cubature on `𝕋⁶` (Proposition 5.4 (ii)) -/

-- A probability measure on the quarter grid inside `⋃ᵢ {xᵢ = 0}` with every Haar moment of length
-- `≤ 3`.
example : ∃ ν : Measure (UnitAddTorus (Fin 6)), IsProbabilityMeasure ν ∧
    (∀ᵐ x ∂ν, (∃ i, x i = 0) ∧ ∀ i, 4 • x i = 0) ∧
    ∀ n : Fin 6 → ℤ, ∑ i, (n i).natAbs ≤ 3 →
      ∫ x, mFourier n x ∂ν = ∫ x, mFourier n x ∂(μ 6) :=
  ⟨quarterLaw, inferInstance, quarterLaw_support, quarterLaw_moment⟩

-- The measure itself. In `freePt t π s`, entry `j` is `0`, `1/2` or `±1/4` according to the class
-- `classes t (π j)` and the sign `s j`.
example : quarterLaw = ∑ i : Fin 6, ∑ t : Fin 3, ∑ π : Equiv.Perm (Fin 5), ∑ s : Fin 5 → Bool,
    ENNReal.ofReal ((![2 / 3, 1 / 6, 1 / 6] : Fin 3 → ℝ) t / 23040) •
      Measure.dirac (Fin.insertNth (α := fun _ => UnitAddCircle) i 0 fun j =>
        (![0, ((1 / 2 : ℝ) : UnitAddCircle),
            if s j then ((1 / 4 : ℝ) : UnitAddCircle) else ((-1 / 4 : ℝ) : UnitAddCircle)] :
            Fin 3 → UnitAddCircle)
          ((![![1, 2, 2, 2, 2], ![1, 1, 1, 1, 2], ![0, 0, 0, 1, 2]] :
            Fin 3 → Fin 5 → Fin 3) t (π j))) := rfl

-- `d*(6, r) ≥ 4` for all radii: no test of degree at most three exists.
example (r : Fin 6 → ℝ) (hr : ∀ i, 0 ≤ r i) : ¬ ∃ P : UnitAddTorus (Fin 6) → ℝ,
    (fun x => (P x : ℂ)) ∈ Submodule.span ℂ
      ((fun n : Fin 6 → ℤ => ⇑(mFourier n)) '' {n | ∑ i, (n i).natAbs ≤ 3}) ∧
    0 < ∫ x, P x ∂(μ 6) ∧ ∀ x, (∃ i, ‖x i‖ ≤ r i) → P x ≤ 0 := by
  rintro ⟨P, h, h1, h2⟩
  have := (four_le_dStar_six r hr).trans (iInf₂_le 3 ⟨P, h, h1, h2⟩)
  exact absurd this (by decide)
