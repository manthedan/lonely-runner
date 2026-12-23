module

import Paper3RiffordArrival

/-! The main results restated with the package definitions unfolded, so that they can be compared
with the manuscript without reading the library. Runners are numbered from `0`, so `v 0` is `v₁`. -/

open Paper3

/-- The distance from `x` to the nearest integer. -/
local notation "dist₁ " x:max => |(x : ℝ) - round (x : ℝ)|

/-- The good times of `k` speeds, in laps of the slowest runner. -/
def goodLaps (k : ℕ) [NeZero k] (v : Fin k → ℝ) : Set ℝ :=
  {x | ∃ t : ℝ, (0 < t ∧ ∀ i, 1 / ((k : ℝ) + 1) ≤ dist₁ (v i * t)) ∧ x = v 0 * t}

theorem arrivals_unfold {k : ℕ} [NeZero k] (v : Fin k → ℝ) : arrivals v = goodLaps k v := by
  simp only [arrivals, IsGood, Clear, UnitAddCircle.norm_eq, goodLaps]

theorem unfold_isLeast {k : ℕ} [NeZero k] {v : Fin k → ℝ} {x : ℝ} (h : IsLeast (arrivals v) x) :
    IsLeast (goodLaps k v) x := arrivals_unfold v ▸ h

/-! ### The first arrival time (1.1) -/

-- `τ(v)` is the infimum of the good times in laps of the slowest runner, and `⊤` if there is none.
example {k : ℕ} [NeZero k] (v : Fin k → ℝ) : tau v = ⨅ x ∈ goodLaps k v, (x : EReal) := by
  rw [tau, arrivals_unfold]

-- If there is a good time, `τ(v)` is the real number `v₁ · inf {t > 0 : …}`, and the infimum is a
-- minimum.
example {k : ℕ} [NeZero k] (v : Fin k → ℝ) (hv : 0 < v 0)
    (h : ∃ t : ℝ, 0 < t ∧ ∀ i, 1 / ((k : ℝ) + 1) ≤ dist₁ (v i * t)) :
    tau v = ((v 0 * sInf {t : ℝ | 0 < t ∧ ∀ i, 1 / ((k : ℝ) + 1) ≤ dist₁ (v i * t)} : ℝ) : EReal) ∧
      ∃ x, IsLeast (goodLaps k v) x := by
  simp only [← UnitAddCircle.norm_eq] at h ⊢
  refine ⟨tau_eq_mul_sInf hv h, ?_⟩
  obtain ⟨t, ht⟩ := h
  exact ⟨_, unfold_isLeast (isLeast_arrivals hv ⟨v 0 * t, t, ht, rfl⟩)⟩

-- `S_k` is the supremum over all vectors of `k` distinct positive reals, in increasing order.
example (k : ℕ) [NeZero k] :
    S k = ⨆ (v : Fin k → ℝ) (_ : 0 < v 0 ∧ StrictMono v), tau v := rfl

/-! ### The lower bounds for `S_k` -/

example : ((95 / 66 : ℝ) : EReal) ≤ S 5 := S_five_ge
example : ((55 / 42 : ℝ) : EReal) ≤ S 6 := S_six_ge
example : ((26433 / 17672 : ℝ) : EReal) ≤ S 7 := S_seven_ge
example : ((5050 / 3077 : ℝ) : EReal) ≤ S 9 := S_nine_ge

-- The three families: every member has increasing positive integer speeds, and its first good time is
-- given exactly.
example (n : ℕ) : fam5 n = ![n * 38, n * 90, n * 110 + 1, n * 145 + 1, n * 190 + 1] := by
  funext i; fin_cases i <;> simp [fam5, fam]
example (n : ℕ) : fam6 n =
    ![n * 3509, n * 8580 + 1, n * 11310 + 1, n * 14520 + 1, n * 19140 + 1, n * 21054 + 1] := by
  funext i; fin_cases i <;> simp [fam6, fam]
example (n : ℕ) : fam7 n = ![n * 297, n * 698 + 2, n * 931 + 1, n * 1243 + 2, n * 1551 + 1,
    n * 1719 + 2, n * 2209 + 2] := by
  funext i; fin_cases i <;> simp [fam7, fam]

example {n : ℕ} (hn : 1 ≤ n) : (0 < (fam5 n 0 : ℝ) ∧ StrictMono fun i => (fam5 n i : ℝ)) ∧
    IsLeast (goodLaps 5 (fun i => (fam5 n i : ℝ))) (475 * n / (3 * (110 * n + 1))) :=
  ⟨isSpeeds_fam5 hn, unfold_isLeast (isLeast_fam5 hn)⟩
example {n : ℕ} (hn : 1 ≤ n) : (0 < (fam6 n 0 : ℝ) ∧ StrictMono fun i => (fam6 n i : ℝ)) ∧
    IsLeast (goodLaps 6 (fun i => (fam6 n i : ℝ))) (50 * 3509 * n / (7 * (19140 * n + 1))) :=
  ⟨isSpeeds_fam6 hn, unfold_isLeast (isLeast_fam6 hn)⟩
example {n : ℕ} (hn : 1 ≤ n) : (0 < (fam7 n 0 : ℝ) ∧ StrictMono fun i => (fam7 n i : ℝ)) ∧
    IsLeast (goodLaps 7 (fun i => (fam7 n i : ℝ))) (26433 * n / (8 * (2209 * n + 2))) :=
  ⟨isSpeeds_fam7 hn, unfold_isLeast (isLeast_fam7 hn)⟩

-- The nine speeds.
example : witness9 = ![2000, 4596, 5642, 6479, 8056, 10239, 12308, 15043, 18006] := rfl
example : IsLeast (goodLaps 9 (fun i => (witness9 i : ℝ))) (5050 / 3077) :=
  unfold_isLeast isLeast_witness9

/-! ### Bonfioli's family of eight speeds -/

example (j : ℕ) : bonfioli j =
    ![100000, 283329, 369499, 462079, 514224, 642780, 803475, 5785020 * j] := rfl

-- No good time in the first lap, for any `j`; the exact first arrival; the ratio `v₈ / v₁`.
example (j : ℕ) : ((8 / 9 : ℝ) : EReal) < tau (fun i => (bonfioli j i : ℝ)) :=
  (EReal.coe_lt_coe_iff.mpr (by norm_num)).trans_le (bonfioli_late j)
example (j : ℕ) : ((1.133 : ℝ) : EReal) < tau (fun i => (bonfioli j i : ℝ)) :=
  (EReal.coe_lt_coe_iff.mpr (by norm_num)).trans_le (bonfioli_late j)
example {j : ℕ} (hj : 1 ≤ j) : IsLeast (goodLaps 8 (fun i => (bonfioli j i : ℝ)))
    (if 5 ∣ j then 1000 * (2952 * j + 5) / (2603259 * j) else 328000 / 289251) :=
  unfold_isLeast (isLeast_bonfioli hj)
example : Filter.Tendsto (fun j : ℕ => (bonfioli j 7 : ℝ) / bonfioli j 0) Filter.atTop
    Filter.atTop := tendsto_bonfioli_ratio
example (Λ : ℝ) : ∃ v : Fin 8 → ℕ, (0 < (v 0 : ℝ) ∧ StrictMono fun i => (v i : ℝ)) ∧
    Λ < (v 7 : ℝ) / v 0 ∧ ((8 / 9 : ℝ) : EReal) < tau (fun i => (v i : ℝ)) ∧
    tau (fun i => (v i : ℝ)) < ⊤ := no_ratio_cutoff_eight Λ

/-! ### Lemma 4.1 -/

example (u : ℝ) : phi u = if 0 ≤ u ∧ u ≤ 1 then 60 * u ^ 2 * (1 - u) ^ 3 else 0 := rfl
example (u : ℝ) : psi u = if 0 ≤ u ∧ u ≤ 1 then (1 - u) ^ 4 * (1 + 8 * u) else 0 := rfl

-- `2 y⁵ Δ` with `a` summands for `e = x` and `b` summands for `e = -x`: the terms are
-- `y⁵ φ(t / y)` and `y⁵ t² ψ(t / y)` with `t = j + 1 ± x`.
example (y x : ℝ) (a b : ℕ) : defect1 y x a b = 2 * y ^ 6
    - ∑ j ∈ Finset.range a, 60 * (j + 1 + x) ^ 2 * (y - (j + 1 + x)) ^ 3
    - ∑ j ∈ Finset.range b, 60 * (j + 1 + -x) ^ 2 * (y - (j + 1 + -x)) ^ 3 := defect1_eq y x a b
example (y x : ℝ) (a b : ℕ) : defect2 y x a b =
    ∑ j ∈ Finset.range a, (j + 1 + x) ^ 2 * ((y - (j + 1 + x)) ^ 4 * (y + 8 * (j + 1 + x)))
    + ∑ j ∈ Finset.range b, (j + 1 + -x) ^ 2 * ((y - (j + 1 + -x)) ^ 4 * (y + 8 * (j + 1 + -x)))
    - 2 * (4 / 105 * y ^ 8 - x ^ 2 * y ^ 5) := defect2_eq y x a b

-- The six certificates: `x = q / 8` and `y = y₀ + N + θ` with `θ` as in (4.4).
section
variable {N q s : ℝ} (hN : 0 ≤ N) (hq : 0 ≤ q) (hq' : q ≤ 1) (hs : 0 ≤ s) (hs' : s ≤ 1)
include hN hq hq' hs hs'
example : 0 ≤ defect1 (1 + N + q / 8 * s) (q / 8) N (N + 1) := cert1A hN hq hq' hs hs'
example : 0 ≤ defect1 (1 + N + (q / 8 + (1 - 2 * (q / 8)) * s)) (q / 8) (N + 1) (N + 1) :=
  cert1B hN hq hq' hs hs'
example : 0 ≤ defect1 (1 + N + (1 - q / 8 * s)) (q / 8) (N + 1) (N + 2) := cert1C hN hq hq' hs hs'
example : 0 ≤ defect2 (8 + N + q / 8 * s) (q / 8) (N + 7) (N + 8) := cert2A hN hq hq' hs hs'
example : 0 ≤ defect2 (8 + N + (q / 8 + (1 - 2 * (q / 8)) * s)) (q / 8) (N + 8) (N + 8) :=
  cert2B hN hq hq' hs hs'
example : 0 ≤ defect2 (8 + N + (1 - q / 8 * s)) (q / 8) (N + 8) (N + 9) := cert2C hN hq hq' hs hs'
end

-- The two quadrature inequalities. The index `j` of the manuscript is `j + 1` here.
example {x y : ℝ} (hx : 0 ≤ x) (hx' : x ≤ 1 / 8) (hy : 0 < y) :
    1 / 2 * (∑' j : ℕ, phi ((j + 1 + x) / y) + ∑' j : ℕ, phi ((j + 1 + -x) / y)) ≤ y :=
  quadrature_upper hx hx' hy
example {x y : ℝ} (hx : 0 ≤ x) (hx' : x ≤ 1 / 8) (hy : 8 ≤ y) :
    4 / 105 * y ^ 3 - x ^ 2 ≤ 1 / 2 * (∑' j : ℕ, (j + 1 + x) ^ 2 * psi ((j + 1 + x) / y) +
      ∑' j : ℕ, (j + 1 + -x) ^ 2 * psi ((j + 1 + -x) / y)) := quadrature_lower hx hx' hy
example : ∫ u in (0 : ℝ)..1, phi u = 1 := integral_phi
example : ∫ u in (0 : ℝ)..1, u ^ 2 * psi u = 4 / 105 := integral_sq_psi

/-! ### Theorem 1.7 -/

-- The time that a runner of speed `y` spends on return visits, if the time has density `g`.
example (δ : ℝ) (g : ℝ → ℝ) (y : ℝ) : J δ g y = 1 / (2 * δ) *
    ∫ u in Set.Icc 0 1 ∩ {u : ℝ | ∃ j : ℤ, 1 ≤ j ∧ |y * u - j| < δ}, g u := rfl

example {δ : ℝ} (hδ : 0 < δ) (hδ' : δ ≤ 1 / 8) : (∀ y, 0 < y → J δ phi y ≤ 1) ∧
    ∫ u in (0 : ℝ)..δ / (10 * δ ^ 2) ^ (1 / 3 : ℝ), phi u ≤ 2 * δ := barrier_attained hδ hδ'
example {δ Θ : ℝ} (hδ : 0 < δ) (hδ' : δ < 1 / 2560) (hΘ : 0 < Θ) {g : ℝ → ℝ}
    (hg : ∀ u ∈ Set.Icc (0 : ℝ) 1, 0 ≤ g u) (hgi : MeasureTheory.IntegrableOn g (Set.Icc 0 1))
    (hg1 : ∫ u in (0 : ℝ)..1, g u = 1) (hJ : ∀ y, 0 < y → J δ g y ≤ 1)
    (hinit : ∫ u in (0 : ℝ)..min 1 (δ / Θ), g u ≤ 2 * δ) : (δ ^ 2 / 320) ^ (1 / 3 : ℝ) < Θ :=
  barrier_converse hδ hδ' hΘ hg hgi hg1 hJ hinit

/-! ### Theorem 1.5 and Corollary 1.6 -/

/-- `τ(v) < x` means that there is a good time before `x`. -/
theorem tau_lt_iff {k : ℕ} [NeZero k] {v : Fin k → ℝ} {x : ℝ} :
    tau v < (x : EReal) ↔ ∃ y ∈ goodLaps k v, y < x := by
  simp only [tau, arrivals_unfold, iInf_lt_iff, EReal.coe_lt_coe_iff, exists_prop]

example {k m : ℕ} [NeZero k] {v : Fin k → ℝ} (hk : 7 ≤ k) (hv : 0 < v 0 ∧ StrictMono v)
    (hm : m ≤ k / 2) :
    let δ : ℝ := 1 / ((k : ℝ) + 1)
    let η : ℝ := 1 - 2 * m * δ
    let H : ℝ := 10 / δ
    let R : ℝ := 8 * H ^ 2 / max δ (η ^ 2 / 16)
    let Θ : ℝ := min ((40 * δ ^ 2) ^ (1 / 3 : ℝ)) (32 * δ / η)
    (∀ a : ℝ, 0 < a → (Finset.univ.filter fun i =>
      (1 - δ) * v 0 / Θ < v i ∧ a ≤ v i ∧ v i ≤ R ^ 2 * a).card ≤ m) →
    ∃ x ∈ goodLaps k v, x < Θ := by
  intro δ η H R Θ h
  exact tau_lt_iff.mp (dispersion hk hv hm rfl rfl rfl rfl h)

-- If there is no good time before `(40 / (k + 1)²)^(1/3)`, more than half of the speeds are large and
-- lie in one window of ratio `640000 (k + 1)⁶`.
example {k : ℕ} [NeZero k] {v : Fin k → ℝ} (hk : 7 ≤ k) (hv : 0 < v 0 ∧ StrictMono v)
    (h : ∀ x ∈ goodLaps k v, (40 / ((k : ℝ) + 1) ^ 2) ^ (1 / 3 : ℝ) ≤ x) :
    ∃ a : ℝ, 0 < a ∧ k < 2 * (Finset.univ.filter fun i =>
      (1 - 1 / ((k : ℝ) + 1)) * v 0 / (40 / ((k : ℝ) + 1) ^ 2) ^ (1 / 3 : ℝ) < v i ∧
        a ≤ v i ∧ v i ≤ 640000 * ((k : ℝ) + 1) ^ 6 * a).card :=
  late_majority hk hv (le_tau fun x hx => h x (arrivals_unfold v ▸ hx))

example {k : ℕ} [NeZero k] {v : Fin k → ℝ} {c : ℝ} (hc : 0 < c) (hc' : c < 1 / 2) (hk : 7 ≤ k)
    (hv : 0 < v 0 ∧ StrictMono v) (h : ∀ a : ℝ, 0 < a → ((Finset.univ.filter fun i =>
      a ≤ v i ∧ v i ≤ 12800 ^ 2 / (1 - 2 * c) ^ 4 * ((k : ℝ) + 1) ^ 4 * a).card : ℝ) ≤ c * k) :
    ∃ x ∈ goodLaps k v, x < 32 / ((1 - 2 * c) * ((k : ℝ) + 1)) :=
  tau_lt_iff.mp (early_of_dispersed hc hc' hk hv h)

/-! ### Lemma 4.10 and Theorem 1.8 -/

example {δ y a B : ℝ} (hδ : 0 < δ) (hδ' : δ ≤ 1 / 2) (hy : 0 < y) (ha : 0 < a) (hB : 1 ≤ B)
    (hB' : B ≤ (2 - δ) / (1 - δ)) :
    ∫ s in a..B * a, {s : ℝ | ∃ j : ℤ, 1 ≤ j ∧ |y * s - j| < δ}.indicator (fun s => s⁻¹) s ≤
      Real.log ((1 + δ) / (1 - δ)) := log_length_le hδ hδ' hy ha hB hB'

section
variable {k m : ℕ} [NeZero k] (hk : 3 ≤ k) (hm : 1 ≤ m) (hmk : m < k)
  (hB : (1 + 2 / (k : ℝ)) ^ m ≤ 2 + 1 / k)
include hk hm hmk hB

-- `v ⟨k - m - 1, _⟩` is `v_{k-m}`. The supremum over real speeds, over integer speeds, and that it is
-- not attained.
example : ⨆ (v : Fin k → ℝ) (_ : 0 < v 0 ∧ StrictMono v)
    (_ : v ⟨k - m - 1, by omega⟩ ≤ k / (1 + 2 / (k : ℝ)) ^ m * v 0), tau v =
      (((1 + 2 / (k : ℝ)) ^ m / (k + 1) : ℝ) : EReal) := iSup_tau_outliers hk hm hmk hB
example : ⨆ (v : Fin k → ℕ) (_ : 0 < (v 0 : ℝ) ∧ StrictMono fun i => (v i : ℝ))
    (_ : (v ⟨k - m - 1, by omega⟩ : ℝ) ≤ k / (1 + 2 / (k : ℝ)) ^ m * v 0),
      tau (fun i => (v i : ℝ)) =
      (((1 + 2 / (k : ℝ)) ^ m / (k + 1) : ℝ) : EReal) := iSup_tau_outliers_nat hk hm hmk hB
omit hk in
example {v : Fin k → ℝ} (hv : 0 < v 0 ∧ StrictMono v)
    (hs : v ⟨k - m - 1, by omega⟩ ≤ k / (1 + 2 / (k : ℝ)) ^ m * v 0) :
    ∃ x ∈ goodLaps k v, x < (1 + 2 / (k : ℝ)) ^ m / (k + 1) :=
  tau_lt_iff.mp (tau_lt_of_outliers hv hm hmk hB hs)
end
