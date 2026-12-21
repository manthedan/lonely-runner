module

import Challenge

/-! Check the public statements with expanded predicates and test boundary cases. -/

open MissingReplacements MeasureTheory

#check (distToInt_eq_infDist : ∀ x : ℝ,
  |x - (round x : ℤ)| = Metric.infDist x (Set.range (fun z : ℤ => (z : ℝ))))

#check (distToInt_eq_min : ∀ x : ℝ,
  |x - (round x : ℤ)| = min (Int.fract x) (1 - Int.fract x))

#check (clear_dilate : ∀ (n g : ℕ) (s : Finset ℕ) (x : ℝ), 0 < g →
  (Clear n (s.image (fun v => g * v)) (x / g) ↔ Clear n s x))

#check (clear_exact : ∀ (n : ℕ) (s : Finset ℕ) (x : ℝ), Clear n s x →
  ∀ v ∈ s, 1 / ((n : ℝ) + 1) ≤ distToInt (v * x))

#check (clear_measure : ∀ (n : ℕ) (s : Finset ℕ) (x : ℝ),
  x ∈ Set.Ioo (0 : ℝ) 1 → Clear n s x →
  0 < volume {y ∈ Set.Ioo (0 : ℝ) 1 | Clear n s y})

#check (mesh_measure : ∀ (n d D p i H : ℕ) (s : Finset ℕ),
  p < d → 0 < i → i < D → 0 < H → (∀ v ∈ s, v ≤ H) →
  Clear n s (meshTime n d D p i) →
  ENNReal.ofReal (2 / ((d : ℝ) * D * (n + 1) * H)) ≤
    volume {y ∈ Set.Ioo (0 : ℝ) 1 | Clear n s y})

#check (missing_one_rational : ∀ (n k : ℕ) (s : Finset ℕ),
  (∀ v ∈ s, 0 < v) → 1 ∉ s → 4 * (extras n s).card ≤ n →
  (∑ r ∈ extras n s, r) + (n + 1) < k →
  ∃ i : ℕ, k < i ∧ i < 2 * k ∧ Clear n s (meshTime n 1 (2 * k) 0 i))

#check (missing_d_rational : ∀ (n d k : ℕ) (s : Finset ℕ),
  (∀ v ∈ s, 0 < v) → 0 < d → 5 * d ≤ 2 * n → d ∉ s →
  20 * d * (extras n s).card ≤ n * Nat.totient d →
  (∑ r ∈ extras n s, r) + (n + 1) * Nat.totient d < k →
  ∃ p i : ℕ, p < d ∧ d.Coprime p ∧ 5 * k < i ∧ i < 6 * k ∧
    Clear n s (meshTime n d (10 * k) p i))

#check (missing_one_strict : ∀ (n : ℕ) (s : Finset ℕ),
  (∀ v ∈ s, 0 < v) → 1 ∉ s → 4 * (s.filter (fun v => n < v)).card ≤ n →
  ∃ t ∈ Set.Ioo (0 : ℝ) 1, ∀ v ∈ s, 1 / ((n : ℝ) + 1) < |v * t - (round (v * t) : ℤ)|)

#check (missing_d_strict : ∀ (n d : ℕ) (s : Finset ℕ),
  (∀ v ∈ s, 0 < v) → 0 < d → 5 * d ≤ 2 * n → d ∉ s →
  20 * d * (s.filter (fun v => n < v)).card ≤ n * Nat.totient d →
  ∃ t ∈ Set.Ioo (0 : ℝ) 1, ∀ v ∈ s, 1 / ((n : ℝ) + 1) < |v * t - (round (v * t) : ℤ)|)

#check (missing_one_measure : ∀ (n : ℕ) (s : Finset ℕ),
  (∀ v ∈ s, 0 < v) → 1 ∉ s → 4 * (extras n s).card ≤ n →
  0 < volume {y ∈ Set.Ioo (0 : ℝ) 1 | Clear n s y})

#check (missing_d_measure : ∀ (n d : ℕ) (s : Finset ℕ),
  (∀ v ∈ s, 0 < v) → 0 < d → 5 * d ≤ 2 * n → d ∉ s →
  20 * d * (extras n s).card ≤ n * Nat.totient d →
  0 < volume {y ∈ Set.Ioo (0 : ℝ) 1 | Clear n s y})

example (n d D p i : ℕ) : meshTime n d D p i =
    ((p : ℚ) + i / ((D : ℚ) * (n + 1))) / d := rfl

example : ∃ t ∈ Set.Ioo (0 : ℝ) 1, Clear 0 ∅ t :=
  missing_one_strict 0 ∅ (by simp) (by simp) (by decide)

-- Exactly one exception at N/4, with a free parameter for its height.
example (r : ℕ) (hr : 4 < r) : ∃ t ∈ Set.Ioo (0 : ℝ) 1, Clear 4 {2, 3, 4, r} t := by
  apply missing_one_strict
  · simp; omega
  · simp; omega
  · simp [extras, Finset.filter_insert, Finset.filter_singleton, hr]

-- Composite d, equality in the exception budget, and a non-coprime exception.
example : ∃ t ∈ Set.Ioo (0 : ℝ) 1, Clear 60 {1, 2, 3, 5, 12, 6000} t := by
  apply missing_d_strict 60 6
  · simp
  all_goals decide

-- Equality at the upper endpoint d = 2N/5.
example : 0 < volume {t ∈ Set.Ioo (0 : ℝ) 1 | Clear 5 {1, 3, 4, 5} t} := by
  apply missing_d_measure 5 2
  · simp
  all_goals decide
