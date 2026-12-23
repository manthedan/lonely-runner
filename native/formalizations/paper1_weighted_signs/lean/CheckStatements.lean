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
