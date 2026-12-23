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

/-! ### Theorem 1.4 -/

-- `v₂, …, v_k` is an arithmetic progression.
example {k : ℕ} [NeZero k] (v : Fin k → ℝ) :
    IsProgression v ↔ ∃ a d : ℝ, ∀ i : Fin k, i ≠ 0 → v i = a + i * d := Iff.rfl

-- If `k ≥ 10`, there is a good time within `min (k / (k + 1)) (1 / 2 + 5 / k)` laps.
example {k : ℕ} [NeZero k] {v : Fin k → ℝ} (hk : 10 ≤ k) (hv : 0 < v 0 ∧ StrictMono v)
    (hp : ∃ a d : ℝ, ∀ i : Fin k, i ≠ 0 → v i = a + i * d) :
    tau v ≤ ((min ((k : ℝ) / (k + 1)) (1 / 2 + 5 / k) : ℝ) : EReal) := ap_barrier hk hv hp
example {k : ℕ} [NeZero k] {v : Fin k → ℝ} (hk : 10 ≤ k) (hv : 0 < v 0 ∧ StrictMono v)
    (hp : ∃ a d : ℝ, ∀ i : Fin k, i ≠ 0 → v i = a + i * d) :
    ∃ x ∈ goodLaps k v, x ≤ k / (k + 1) ∧ x ≤ 1 / 2 + 5 / k := by
  have h := ap_barrier hk hv hp
  have hne : (arrivals v).Nonempty := by
    by_contra he
    simp [tau, Set.not_nonempty_iff_eq_empty.mp he] at h
  rw [tau_eq_sInf hv.1 hne, EReal.coe_le_coe_iff] at h
  exact ⟨_, arrivals_unfold v ▸ (isLeast_arrivals hv.1 hne).1, le_min_iff.mp h⟩

-- The supremum `P_k` over this class, for real and for integer speeds.
example (k : ℕ) [NeZero k] : P k = ⨆ (v : Fin k → ℝ) (_ : 0 < v 0 ∧ StrictMono v)
    (_ : ∃ a d : ℝ, ∀ i : Fin k, i ≠ 0 → v i = a + i * d), tau v := rfl
example (k : ℕ) [NeZero k] : PInt k =
    ⨆ (v : Fin k → ℕ) (_ : 0 < (v 0 : ℝ) ∧ StrictMono fun i => (v i : ℝ))
      (_ : ∃ a d : ℝ, ∀ i : Fin k, i ≠ 0 → (v i : ℝ) = a + i * d), tau fun i => (v i : ℝ) := rfl
example (k : ℕ) [NeZero k] : (((k : ℝ) / (2 * (k + 1)) : ℝ) : EReal) < P k := lt_P k
example (k : ℕ) [NeZero k] : (((k : ℝ) / (2 * (k + 1)) : ℝ) : EReal) < PInt k := lt_PInt k
example : Filter.Tendsto (fun n : ℕ => P (n + 1)) Filter.atTop (nhds ((1 / 2 : ℝ) : EReal)) :=
  tendsto_P
example : Filter.Tendsto (fun n : ℕ => PInt (n + 1)) Filter.atTop (nhds ((1 / 2 : ℝ) : EReal)) :=
  tendsto_PInt

/-! ### Lemma 4.7, Theorem 4.8 and Proposition 4.9 -/

example {a p : ℤ → ℝ} (ha : ∀ j, 0 ≤ a j ∧ a j ≤ 1) (h0 : ∀ j < 0, a j = 0)
    (hp : ∀ j, a j * (1 - a (j - 1)) ≤ p j) {J : ℤ} (hJ : a J = 1) :
    ∃ i, 1 ≤ p i + p (i + 1) + p (i + 2) + p (i + 3) :=
  four_budget (fun j => (ha j).1) (fun j => (ha j).2) h0 hp hJ

-- The statement of the manuscript, in which `β i = 0` for all `v i < Q²`.
example {k M : ℕ} [NeZero k] {v β : Fin k → ℝ} (hk : 3 ≤ k) (_ : 1 ≤ M) (hM : M ≤ k / 2) :
    let D : ℝ := k + 1
    let h : ℝ := D - 2 * M
    let r : ℕ := ⌈6 * k / h⌉₊
    let Q : ℝ := 2 * D * r ^ 2
    let Θ : ℝ := 2 / (h + 3)
    v 0 = 1 → StrictMono v → (∀ i, v i < Q ^ 2 → β i = 0) →
    (∀ b : ℝ, 1 ≤ b → (Finset.univ.filter fun i => b ≤ v i ∧ v i ≤ Q ^ 4 * b).card ≤ M) →
    ∃ t : ℝ, 0 < t ∧ t < Θ ∧ ∀ i, 1 / D ≤ dist₁ (v i * t + β i) := by
  intro D h r Q Θ hv0 hv hβ hwin
  have hQ : ((2 * (k + 1) * r ^ 2 : ℕ) : ℝ) = Q := by simp only [Q, D]; push_cast; ring
  simp only [← UnitAddCircle.norm_eq]
  refine shifted_dispersion hk hM rfl rfl rfl rfl hv hv0 (fun i hi => hβ i ?_) (by rwa [hQ])
  rw [hQ] at hi
  rcases Nat.eq_zero_or_pos r with h0 | h0
  · have : (1 : ℝ) ≤ v i := hv0 ▸ hv.monotone (Fin.zero_le i)
    simp only [Q, h0] at hi
    norm_num at hi
    linarith
  · have h1 : (1 : ℝ) ≤ Q := by
      rw [← hQ]
      exact_mod_cast Nat.mul_pos (by omega) (Nat.pow_pos h0)
    exact hi.trans_le (le_self_pow₀ h1 two_ne_zero)

example {k : ℕ} [NeZero k] {v : Fin k → ℝ} (hk : 3 ≤ k) (hv : 0 < v 0 ∧ StrictMono v)
    (h : ∀ x ∈ goodLaps k v, 1 / 2 ≤ x) :
    ∃ b : ℝ, 0 < b ∧ k < 2 * (Finset.univ.filter fun i =>
      b ≤ v i ∧ v i ≤ (72 * ((k : ℝ) + 1) * k ^ 2) ^ 4 * b).card :=
  half_lap_majority hk hv (le_tau fun x hx => h x (arrivals_unfold v ▸ hx))

example {k : ℕ} [NeZero k] (hk : 5 ≤ k) {B H V : ℝ} (_ : 2 ≤ B) (_ : 0 < H) (_ : 0 < V) :
    ∃ v β : Fin k → ℚ, v 0 = 1 ∧ StrictMono v ∧ (∀ i, (v i : ℝ) < V → β i = 0) ∧
      (∀ b : ℝ, 0 < b → (Finset.univ.filter fun i => b ≤ (v i : ℝ) ∧ (v i : ℝ) ≤ B * b).card ≤
        (k + 1) / 2 + 1) ∧
      ¬ ∃ t ∈ Set.Icc 0 H, ∀ i, 1 / ((k : ℝ) + 1) ≤ dist₁ (v i * t + β i) := by
  obtain ⟨v, β, h0, hv, hβ, hwin, h⟩ := half_sharp hk B H V
  refine ⟨v, β, h0, hv, hβ, hwin, ?_⟩
  rintro ⟨t, ⟨ht0, htH⟩, ht⟩
  obtain ⟨i, hi⟩ := h t ht0 htH
  rw [UnitAddCircle.norm_eq] at hi
  exact absurd (ht i) (not_le.mpr hi)
example : Filter.Tendsto (fun k : ℕ => (((k + 1) / 2 + 1 : ℕ) : ℝ) / k) Filter.atTop
    (nhds (1 / 2)) := tendsto_half_sharp

/-! ### Proposition 4.11 -/

-- There are infinitely many such pairs, and in every such case the supremum under the hypothesis on
-- the slow runners is larger than `B / (k + 1)`.
example (N : ℕ) : ∃ k m : ℕ, N < k ∧ m < k ∧
    2 + 1 / (k : ℝ) < (1 + 2 / (k : ℝ)) ^ m ∧ (1 + 2 / (k : ℝ)) ^ m < 2 + 3 / k := by
  obtain ⟨k, m, _, hmk, hN, h1, h2, -⟩ := infinite_overruns N
  exact ⟨k, m, hN, hmk, h1, h2⟩
example {k m : ℕ} [NeZero k] (hmk : m < k) (hL : 2 + 1 / (k : ℝ) < (1 + 2 / (k : ℝ)) ^ m)
    (hU : (1 + 2 / (k : ℝ)) ^ m < 2 + 3 / k) : (((1 + 2 / (k : ℝ)) ^ m / (k + 1) : ℝ) : EReal) <
    ⨆ (v : Fin k → ℝ) (_ : 0 < v 0 ∧ StrictMono v)
      (_ : v ⟨k - m - 1, by omega⟩ ≤ k / (1 + 2 / (k : ℝ)) ^ m * v 0), tau v :=
  lt_iSup_tau_overrun hmk hL hU
example {k m : ℕ} [NeZero k] (hmk : m < k) (hL : 2 + 1 / (k : ℝ) < (1 + 2 / (k : ℝ)) ^ m)
    (hU : (1 + 2 / (k : ℝ)) ^ m < 2 + 3 / k) :
    ∃ v : Fin k → ℕ, (0 < (v 0 : ℝ) ∧ StrictMono fun i => (v i : ℝ)) ∧
      (v ⟨k - m - 1, by omega⟩ : ℝ) ≤ k / (1 + 2 / (k : ℝ)) ^ m * v 0 ∧
      ∀ x ∈ goodLaps k (fun i => (v i : ℝ)), (1 + 2 / (k : ℝ)) ^ m / (k + 1) < x := by
  obtain ⟨v, hv, hs, h⟩ := exists_overrun hmk hL hU
  refine ⟨v, hv, hs, fun x hx => EReal.coe_lt_coe_iff.mp (h.trans_le ?_)⟩
  exact iInf₂_le x (arrivals_unfold (fun i => (v i : ℝ)) ▸ hx)

/-! ### Proposition 5.2 -/

-- `v ⟨k - 1, _⟩` is `v_k`.
example {k : ℕ} [NeZero k] [NeZero (k - 1)] {v : Fin k → ℝ} (hv : 0 < v 0 ∧ StrictMono v)
    (hratio : ((k : ℝ) * (k + 1) / 2) ^ (k - 1) ≤
      v ⟨k - 1, Nat.sub_one_lt (NeZero.ne k)⟩ / v 0) :
    tau v ≤ S (k - 1) + ((1 / ((k : ℝ) * (k + 1)) : ℝ) : EReal) :=
  merging hv ((le_div_iff₀ hv.1).mp hratio)

/-! ### Exact values of `S₁`, `S₂`, `S₃`, `S₄` and `S₅` -/

example : ⨆ (v : Fin 1 → ℝ) (_ : 0 < v 0 ∧ StrictMono v), tau v = ((1 / 2 : ℝ) : EReal) := S_one
example : ⨆ (v : Fin 2 → ℝ) (_ : 0 < v 0 ∧ StrictMono v), tau v = ((2 / 3 : ℝ) : EReal) := S_two
example : ⨆ (v : Fin 3 → ℝ) (_ : 0 < v 0 ∧ StrictMono v), tau v = ((3 / 4 : ℝ) : EReal) := S_three
example : ⨆ (v : Fin 4 → ℝ) (_ : 0 < v 0 ∧ StrictMono v), tau v = ((31 / 45 : ℝ) : EReal) := S_four
example : ⨆ (v : Fin 5 → ℝ) (_ : 0 < v 0 ∧ StrictMono v), tau v = ((95 / 66 : ℝ) : EReal) := S_five

-- The same suprema over integer speeds.
example (k : ℕ) [NeZero k] : SInt k =
    ⨆ (v : Fin k → ℕ) (_ : 0 < (v 0 : ℝ) ∧ StrictMono fun i => (v i : ℝ)), tau fun i => (v i : ℝ) :=
  rfl
example : SInt 1 = ((1 / 2 : ℝ) : EReal) ∧ SInt 2 = ((2 / 3 : ℝ) : EReal) ∧
    SInt 3 = ((3 / 4 : ℝ) : EReal) ∧ SInt 4 = ((31 / 45 : ℝ) : EReal) ∧
    SInt 5 = ((95 / 66 : ℝ) : EReal) := ⟨SInt_one, SInt_two, SInt_three, SInt_four, SInt_five⟩

-- One speed has its first good time after half a lap. For two to five speeds the supremum is
-- not attained: there is a good time strictly before it.
example {v : Fin 1 → ℝ} (hv : 0 < v 0) : IsLeast (goodLaps 1 v) (1 / 2) :=
  unfold_isLeast (isLeast_one hv)
example {v : Fin 2 → ℝ} (hv : 0 < v 0 ∧ StrictMono v) : ∃ x ∈ goodLaps 2 v, x < 2 / 3 :=
  tau_lt_iff.mp (tau_two_lt hv)
example {v : Fin 3 → ℝ} (hv : 0 < v 0 ∧ StrictMono v) : ∃ x ∈ goodLaps 3 v, x < 3 / 4 :=
  tau_lt_iff.mp (tau_three_lt hv)
example {v : Fin 4 → ℝ} (hv : 0 < v 0 ∧ StrictMono v) : ∃ x ∈ goodLaps 4 v, x < 31 / 45 :=
  tau_lt_iff.mp (tau_four_lt hv)
example {v : Fin 5 → ℝ} (hv : 0 < v 0 ∧ StrictMono v) : ∃ x ∈ goodLaps 5 v, x < 95 / 66 :=
  tau_lt_iff.mp (tau_five_lt hv)

-- The families that approach the suprema: `(n, 2n + 1)`, `(m, 2m, 3m + 1)` with `m = n + 3`, and
-- `(11m, 24m + 1, 36m + 1, 99m + 1)` with `m = n + 1`.
example (n : ℕ) : fam ![1, 2] ![0, 1] n = ![n, 2 * n + 1] := by
  funext i; fin_cases i <;> simp [fam, mul_comm]
example (n : ℕ) : fam ![1, 2, 3] ![3, 6, 10] n = ![n + 3, 2 * (n + 3), 3 * (n + 3) + 1] := by
  funext i; fin_cases i <;> simp [fam] <;> ring
example (n : ℕ) : fam ![11, 24, 36, 99] ![11, 25, 37, 100] n =
    ![11 * (n + 1), 24 * (n + 1) + 1, 36 * (n + 1) + 1, 99 * (n + 1) + 1] := by
  funext i; fin_cases i <;> simp [fam] <;> ring
example {n : ℕ} (hn : 1 ≤ n) :
    IsLeast (goodLaps 2 (fun i => (fam ![1, 2] ![0, 1] n i : ℝ))) (4 * n / (3 * (2 * n + 1))) :=
  unfold_isLeast (isLeast_fam2 hn)
example {n : ℕ} (hn : 1 ≤ n) : IsLeast (goodLaps 3 (fun i => (fam ![1, 2, 3] ![3, 6, 10] n i : ℝ)))
    (9 * (n + 3) / (4 * (3 * (n + 3) + 1))) := unfold_isLeast (isLeast_fam3 hn)
example {n : ℕ} (hn : 1 ≤ n) :
    IsLeast (goodLaps 4 (fun i => (fam ![11, 24, 36, 99] ![11, 25, 37, 100] n i : ℝ)))
      (341 * (n + 1) / (5 * (99 * (n + 1) + 1))) := unfold_isLeast (isLeast_fam4 hn)

-- Up to four speeds there is a good time, and one within `k / (k + 1)` laps.
example {k : ℕ} [NeZero k] (hk : k ≤ 4) {v : Fin k → ℝ} (hv : 0 < v 0 ∧ StrictMono v) :
    ∃ t : ℝ, 0 < t ∧ v 0 * t ≤ k / (k + 1) ∧ ∀ i, 1 / ((k : ℝ) + 1) ≤ dist₁ (v i * t) := by
  have h := not_late_of_le_four hk hv
  have hne : (arrivals v).Nonempty := by
    obtain ⟨t, ht⟩ := exists_isGood_of_le_four hk hv
    exact ⟨_, t, ht, rfl⟩
  rw [tau_eq_sInf hv.1 hne, EReal.coe_le_coe_iff] at h
  obtain ⟨t, ⟨ht, hc⟩, hx⟩ := (isLeast_arrivals hv.1 hne).1
  refine ⟨t, ht, hx ▸ h, fun i => ?_⟩
  rw [← UnitAddCircle.norm_eq]
  exact hc i

example : S 4 < S 3 := S_four_lt_S_three
example : S 4 < S 5 := S_four_lt_S_five

/-! ### Theorem 1.1: the range of `v₅ / v₁` and the profile -/

-- A vector with `τ(v) > 5/6` and `v₅ / v₁ = ρ` exists if and only if `5 < ρ < 1235/187`.
example (ρ : ℝ) : (∃ v : Fin 5 → ℝ, (0 < v 0 ∧ StrictMono v) ∧ v 4 / v 0 = ρ ∧
    ((5 / 6 : ℝ) : EReal) < tau v) ↔ 5 < ρ ∧ ρ < 1235 / 187 := exists_late_iff

-- The function `Φ` of (1.3).
example (ρ : ℝ) : fiveProfile ρ =
    if ρ ≤ 725 / 133 then 475 / (11 * ρ)
    else if ρ ≤ 7163 / 1309 then 2527 / 319
    else if ρ ≤ 89167 / 14399 then 89167 / (2057 * ρ)
    else if 85 / 13 < ρ ∧ ρ < 361 / 55 then 49 / ρ
    else 7 := rfl

-- For every such `ρ` the supremum of `τ` over the vectors with `v₅ / v₁ = ρ` is `Φ(ρ) / 6`, and it is
-- attained if and only if `ρ ≥ 89167/14399`.
example {ρ : ℝ} (h1 : 5 < ρ) (h2 : ρ < 1235 / 187) :
    ⨆ (v : Fin 5 → ℝ) (_ : (0 < v 0 ∧ StrictMono v) ∧ v 4 / v 0 = ρ), tau v =
      ((fiveProfile ρ / 6 : ℝ) : EReal) := iSup_tau_eq_profile h1 h2
example {ρ : ℝ} (h1 : 5 < ρ) (h2 : ρ < 1235 / 187) :
    (∃ v : Fin 5 → ℝ, (0 < v 0 ∧ StrictMono v) ∧ v 4 / v 0 = ρ ∧
      tau v = ((fiveProfile ρ / 6 : ℝ) : EReal)) ↔ 89167 / 14399 ≤ ρ := profile_attained_iff h1 h2

/-! ### Section 2: trains -/

-- The train of parameter `p` and offset `ω`.
example (D : ℕ) (p ω : ℝ) : train D p ω =
    ⋃ j : ℤ, Set.Ioo (ω + p * (D * j - 1)) (ω + p * (D * j + 1)) := by
  ext s; simp [train]
example {D : ℕ} (hD : 0 < D) {v : ℝ} (hv : 0 < v) (s : ℝ) :
    dist₁ (v * (s / D)) < 1 / (D : ℝ) ↔ s ∈ train D (1 / v) 0 := by
  rw [← UnitAddCircle.norm_eq]; exact norm_lt_iff_mem_train hD hv s

-- With `v₁ = 1`: `τ(v) > X / (k + 1)` means that the trains cover `[1, X]`, and `v` is late when the
-- trains of the other runners cover `[1, k]`.
example {k : ℕ} [NeZero k] {v : Fin k → ℝ} (hv : 0 < v 0 ∧ StrictMono v) (h0 : v 0 = 1) (X : ℝ) :
    ((X / (k + 1) : ℝ) : EReal) < tau v ↔ ∀ s, 1 ≤ s → s ≤ X → ∃ i, s ∈ train (k + 1) (1 / v i) 0 := by
  rw [lt_tau_iff_cover hv h0]
  exact ⟨fun h s h1 h2 => Set.mem_iUnion.mp (h ⟨h1, h2⟩),
    fun h s hs => Set.mem_iUnion.mpr (h s hs.1 hs.2)⟩
example {k : ℕ} [NeZero k] {v : Fin k → ℝ} (hv : 0 < v 0 ∧ StrictMono v) (h0 : v 0 = 1) :
    ((k / (k + 1) : ℝ) : EReal) < tau v ↔
      ∀ s : ℝ, 1 ≤ s → s ≤ k → ∃ i, i ≠ 0 ∧ s ∈ train (k + 1) (1 / v i) 0 := by
  rw [late_iff_cover hv h0]
  refine ⟨fun h s h1 h2 => ?_, fun h s hs => ?_⟩
  · simpa using h ⟨h1, h2⟩
  · simpa using h s hs.1 hs.2

/-! ### Lemma 2.1 for real speeds -/

-- The good values of `s = (k + 1) t`; `T(v)` is the least of them.
example {k : ℕ} (v : Fin k → ℝ) : goodValues v = {s | 0 < s ∧ ∀ i, s ∉ train (k + 1) (1 / v i) 0} :=
  rfl
-- A chain is a list of endpoints `(i, u)` that starts at `(1, 1)`, with jumps (2.3).
example {k : ℕ} [NeZero k] (v : Fin k → ℝ) (l : List (Fin k × ℕ)) : IsRealChain v l ↔
    List.IsChain (fun p q : Fin k × ℕ => q.1 ≠ p.1 ∧ (∃ n : ℕ, 1 ≤ n ∧ q.2 = (k + 1) * n + 1) ∧
      ((q.2 : ℝ) - 2) / v q.1 < p.2 / v p.1 ∧ (p.2 : ℝ) / v p.1 < q.2 / v q.1) ((0, 1) :: l) := Iff.rfl

section
variable {k : ℕ} [NeZero k] {v : Fin k → ℝ}

-- (a)
example {l : List (Fin k × ℕ)} (h : IsRealChain v l) {s : ℝ} (hs : s ∈ goodValues v) :
    ((chainEnd l).2 : ℝ) / v (chainEnd l).1 ≤ s := chainEnd_value_le h hs
-- (b)
example (hv : 0 < v 0 ∧ StrictMono v) (h0 : v 0 = 1) {i : Fin k} {n : ℕ}
    (h1 : 1 ≤ (((k + 1) * n + 1 : ℕ) : ℝ) / v i)
    (hb : (((k + 1) * n + 1 : ℕ) : ℝ) / v i ∉ goodValues v) :
    ∃ q, RealJump v (i, (k + 1) * n + 1) q := exists_jump hv h0 ⟨n, rfl⟩ h1 hb
-- (c)
example (hv : 0 < v 0 ∧ StrictMono v) (h0 : v 0 = 1) {N : ℕ}
    (hN : ∀ l, IsRealChain v l → l.length ≤ N) : ∃ l, IsRealChain v l ∧
      IsLeast (goodValues v) ((chainEnd l).2 / v (chainEnd l).1) ∧
      ∀ l', IsRealChain v l' →
        ((chainEnd l').2 : ℝ) / v (chainEnd l').1 ≤ (chainEnd l).2 / v (chainEnd l).1 :=
  exists_chain_isLeast hv h0 hN
-- (d)
example (hv : 0 < v 0 ∧ StrictMono v) (h0 : v 0 = 1) {X : ℝ} (hX : ∀ s ∈ goodValues v, X < s) :
    ∃ l, IsRealChain v l ∧ X < (chainEnd l).2 / v (chainEnd l).1 ∧
      (∀ l', IsRealChain v l' → X < (chainEnd l').2 / v (chainEnd l').1 → l.length ≤ l'.length) ∧
      ∀ (l₁ l₂ : List (Fin k × ℕ)) (g i j : Fin k) (z u w : ℕ),
        (0, 1) :: l = l₁ ++ (g, z) :: (i, u) :: (j, w) :: l₂ → (z : ℝ) / v g ≤ (w - 2) / v j := by
  obtain ⟨l, h1, h2, h3, h4⟩ := exists_shortest_chain hv h0 hX
  exact ⟨l, h1, h2, h3, fun l₁ l₂ g i j z u w => h4 l₁ l₂ (g, z) (i, u) (j, w)⟩
-- The first arrival is later than `X / (k + 1)` exactly when some chain passes `X`.
example (hv : 0 < v 0 ∧ StrictMono v) (h0 : v 0 = 1) (X : ℝ) : ((X / (k + 1) : ℝ) : EReal) < tau v ↔
    ∃ l, IsRealChain v l ∧ X < (chainEnd l).2 / v (chainEnd l).1 := lt_tau_iff_chain hv h0 X
end

/-! ### Lemma 2.2 and Definition 2.3 -/

section
variable {k : ℕ} {A : Fin k → Fin k → ℚ}

-- Condition (2.6).
example : IsClosedBounds A ↔ (∀ i j, 0 < A i j) ∧ (∀ i, A i i = 1) ∧
    (∀ i j l, A i l ≤ A i j * A j l) ∧ ∀ i j, i ≠ j → 1 < A i j * A j i :=
  ⟨fun h => ⟨h.pos, h.diag, h.tri, h.cyc⟩, fun ⟨h1, h2, h3, h4⟩ => ⟨h1, h2, h3, h4⟩⟩

-- (a) The admissible values of `v j`, given `v i` for `i ∈ K`, form the nonempty interval (2.7), and
-- partial solutions extend.
example (hA : IsClosedBounds A) {K : Finset (Fin k)} (hK : K.Nonempty) {v : Fin k → ℚ}
    (hv : ∀ i ∈ K, 0 < v i) (h : ∀ i ∈ K, ∀ l ∈ K, i ≠ l → v i / v l < A i l) {j : Fin k} (hj : j ∉ K) :
    K.sup' hK (fun i => v i / A i j) < K.inf' hK (fun l => A j l * v l) ∧
    (∀ x : ℚ, (0 < x ∧ ∀ i ∈ K, v i / x < A i j ∧ x / v i < A j i) ↔
      x ∈ Set.Ioo (K.sup' hK fun i => v i / A i j) (K.inf' hK fun l => A j l * v l)) ∧
    ∃ w : Fin k → ℚ, (∀ i ∈ K, w i = v i) ∧ (∀ i, 0 < w i) ∧ ∀ i j, i ≠ j → w i / w j < A i j :=
  ⟨extension_nonempty hA hK hv h hj, extension_iff hA hK hv, exists_extension hA hK hv h⟩

-- (b) One more constraint `v i / v j < Q`.
example (hA : IsClosedBounds A) {i j : Fin k} (hij : i ≠ j) {Q : ℚ} (hQ0 : 0 < Q) :
    (Q * A j i ≤ 1 → ¬ ∃ v : Fin k → ℚ, (∀ l, 0 < v l) ∧ (∀ l m, l ≠ m → v l / v m < A l m) ∧
      v i / v j < Q) ∧
    (1 < Q * A j i → IsClosedBounds (fun l m => min (A l m) (A l i * Q * A j m)) ∧
      ∀ v : Fin k → ℚ, (∀ l, 0 < v l) →
        ((∀ l m, l ≠ m → v l / v m < min (A l m) (A l i * Q * A j m)) ↔
          (∀ l m, l ≠ m → v l / v m < A l m) ∧ v i / v j < Q)) :=
  ⟨fun hQ ⟨_, hv, h, h'⟩ => update_unsolvable hij hQ hv h h',
    fun hQ => ⟨hA.update hQ0 hQ, fun _ hv => ratioBounds_update_iff hA hij hv hQ0⟩⟩
end

-- One step of the search.
example {k : ℕ} (i j : Fin k) (u w : ℕ) (A A' : Fin k → Fin k → ℚ) :
    SearchStep ((i, u), A) ((j, w), A') ↔ j ≠ i ∧ (∃ n : ℕ, 1 ≤ n ∧ w = (k + 1) * n + 1) ∧
      (w : ℚ) - 2 < u * A j i ∧ (u : ℚ) < w * A i j ∧
      A' = updateBounds (updateBounds A j i (w / u)) i j (u / (w - 2)) := Iff.rfl

section
variable {k : ℕ} [NeZero k] {Λ : ℚ}

-- Every chain of every `v` with `v_k < Λ v₁` appears, every node is realized by a rational vector, and
-- a finite search gives the first arrival.
example (hΛ : 1 < Λ) {v : Fin k → ℝ} (hv : 0 < v 0 ∧ StrictMono v) (hr : ∀ i, v i < Λ * v 0)
    {l : List (Fin k × ℕ)} (h : IsRealChain v l) : ∃ L, IsSearchPath Λ L ∧ L.map Prod.fst = l :=
  exists_searchPath hΛ hv hr h
example (hΛ : 1 < Λ) {L : List (SearchNode k)} (h : IsSearchPath Λ L) : ∃ v : Fin k → ℚ, v 0 = 1 ∧
    StrictMono v ∧ (∀ i, v i < Λ) ∧ IsRealChain (fun i => (v i : ℝ)) (L.map Prod.fst) :=
  searchPath_realized hΛ h
example (hΛ : 1 < Λ) {N : ℕ} (hN : ∀ L : List (SearchNode k), IsSearchPath Λ L → L.length ≤ N)
    {v : Fin k → ℝ} (hv : 0 < v 0 ∧ StrictMono v) (h0 : v 0 = 1) (hr : ∀ i, v i < Λ) :
    ∃ L, IsSearchPath Λ L ∧ tau v =
      ((((pathEnd Λ L).1.2 : ℝ) / v (pathEnd Λ L).1.1 / (k + 1) : ℝ) : EReal) :=
  tau_eq_of_finite_search hΛ hN hv h0 hr
end

/-! ### Lemma 2.5 -/

section
variable {D : ℕ} {p q r ω ω' ω'' : ℝ} (hD : 6 ≤ D)
include hD

example (hq : 0 < q) (hqp : q < p) {x : ℝ} (hx : x ∈ train D p ω ∪ train D q ω') :
    ∃ c d, connectedComponentIn (train D p ω ∪ train D q ω') x = Set.Ioo c d ∧ d - c < 4 * p :=
  component_two hD hq hqp hx
example (hr : 0 < r) (hrq : r < q) (hqp : q < p) {x : ℝ}
    (hx : x ∈ train D p ω ∪ (train D q ω' ∪ train D r ω'')) :
    ∃ c d, connectedComponentIn (train D p ω ∪ (train D q ω' ∪ train D r ω'')) x = Set.Ioo c d ∧
      d - c < 2 * p + 8 * q ∧ d - c < 10 * p := component_three hD hr hrq hqp hx
example (hr : 0 < r) (hrq : r < q) (hqp : q < p) (hp1 : p < 1) {c : ℝ}
    (h : Set.Icc c (c + (D - 2)) ⊆ train D p ω ∪ (train D q ω' ∪ train D r ω'')) :
    ((D : ℝ) - 2) / 10 < p ∧ ((D : ℝ) - 4) / 8 < q ∧
      (∃ s ∈ Set.Icc c (c + (D - 2)), s ∈ train D p ω) ∧
      (∃ s ∈ Set.Icc c (c + (D - 2)), s ∈ train D q ω') ∧
      ∃ s ∈ Set.Icc c (c + (D - 2)), s ∈ train D r ω'' := of_cover_three hD hr hrq hqp hp1 h
end

/-! ### Remark 2.11 -/

example {k : ℕ} (hk : 2 ≤ k) {N R t : ℝ} (hN : 0 < N) (hR : 2 * k * (k + 1) * R < N) (ht : 0 ≤ t)
    (ht' : N * t ≤ R) : ∃ j : Fin k, dist₁ ((N + j) * t + j / k) < 1 / ((k : ℝ) + 1) := by
  simp only [← UnitAddCircle.norm_eq]
  exact shifted_progression hk hN hR ht ht'
example {k : ℕ} [NeZero k] (hk : 6 ≤ k) {v : Fin k → ℝ} (hv : 0 < v 0 ∧ StrictMono v) (h0 : v 0 = 1)
    {l : List (Fin k × ℕ)} (hl : IsRealChain v l) (hu : ∀ q ∈ l, q.2 = k + 2) :
    ((chainEnd l).2 : ℝ) / v (chainEnd l).1 < k := first_intervals hk hv h0 hl hu

/-! ### Remarks in Sections 1, 4 and 6 -/

example {k : ℕ} [NeZero k] {v : Fin k → ℝ} (hv : 0 < v 0 ∧ StrictMono v) (h : ∀ i, v i ≤ k * v 0) :
    IsLeast (goodLaps k v) (1 / (k + 1)) := unfold_isLeast (isLeast_of_ratio_le hv h)

-- Lemma 4.7 fails for three budgets.
example : ¬ ∀ a p : ℤ → ℝ, (∀ j, 0 ≤ a j ∧ a j ≤ 1) → (∀ j < 0, a j = 0) →
    (∀ j, a j * (1 - a (j - 1)) ≤ p j) → (∃ J, a J = 1) → ∃ i, 1 ≤ p i + p (i + 1) + p (i + 2) := by
  intro H
  obtain ⟨a, p, h1, h2, h3, h4, h5, h6⟩ := three_budgets_fail
  obtain ⟨i, hi⟩ := H a p (fun j => ⟨h1 j, h2 j⟩) h3 h4 h5
  exact absurd hi (not_le.mpr (h6 i))

-- If the speeds grow geometrically, `τ(v) = O_ε(1 / k)`.
example {ε : ℝ} (hε : 0 < ε) : ∃ C : ℝ, ∃ K : ℕ, ∀ (k : ℕ) [NeZero k], K ≤ k →
    ∀ v : Fin k → ℝ, 0 < v 0 ∧ StrictMono v →
      (∀ i j : Fin k, (j : ℕ) = i + 1 → (k : ℝ) ^ ((8 + ε) / k) ≤ v j / v i) →
      ∃ x ∈ goodLaps k v, x < C / k := by
  obtain ⟨C, K, h⟩ := geometric_growth hε
  refine ⟨C, K, fun k _ hk v hv hr => tau_lt_iff.mp (h k hk v hv fun i j hij => ?_)⟩
  exact (le_div_iff₀ (IsSpeeds.pos hv i)).mp (hr i j hij)

-- The other rows of the table in Section 6.
example : IsLeast (goodLaps 8 fun i => ((![5000, 6308, 17164, 22899, 28603, 31513, 37144,
    40001] : Fin 8 → ℕ) i : ℝ)) (56875 / 41787) := unfold_isLeast isLeast_witness8
example : IsLeast (goodLaps 10 fun i => ((![10000, 16498, 26651, 37606, 44104, 57295, 61948, 71070,
    84070, 100269] : Fin 10 → ℕ) i : ℝ)) (277500 / 170357) := unfold_isLeast isLeast_witness10
example : IsLeast (goodLaps 11 fun i => ((![10000, 26925, 32128, 43240, 50070, 60320, 70209, 76685,
    90235, 102923, 111548] : Fin 11 → ℕ) i : ℝ)) (10625 / 6486) := unfold_isLeast isLeast_witness11
example : IsLeast (goodLaps 12 fun i => ((![10000, 36003, 44184, 50556, 56903, 62185, 69308, 79032,
    91042, 97546, 108360, 120009] : Fin 12 → ℕ) i : ℝ)) (236000 / 161681) :=
  unfold_isLeast isLeast_witness12
example : IsLeast (goodLaps 14 fun i => ((![1000, 4525, 5013, 5532, 5826, 6507, 7170, 7947, 8502,
    9406, 10315, 11287, 12253, 14002] : Fin 14 → ℕ) i : ℝ)) (728 / 543) :=
  unfold_isLeast isLeast_witness14
example : IsLeast (goodLaps 16 fun i => ((![10000, 15327, 35536, 42635, 49885, 55276, 65159, 78851,
    88705, 94315, 103945, 115275, 121827, 136365, 144626, 160027] : Fin 16 → ℕ) i : ℝ))
    (410000 / 301597) := unfold_isLeast isLeast_witness16
