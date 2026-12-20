module

import Challenge

/-! Check the interface using only the challenge, including the strict
inequality, exact thresholds, ordered pair count and both kernel scales. -/

open CoprimeClearance Filter Topology MeasureTheory Set

#check (low_ratio_clearance : ∀ c : ℝ, c < 3 / 4 →
  ∃ T e d : ℝ, 0 < T ∧ 0 < e ∧ 0 < d ∧
    ∀ S : Finset ℕ, 2 ≤ S.card → (∀ a ∈ S, 0 < a) →
      smallRatioDensity S c T ≤ e →
      d ≤ volume.real {x ∈ Icc (0 : ℝ) 1 | ∀ a ∈ S, c / S.card < distToInt (a * x)} ∧
      ∃ x ∈ Icc (0 : ℝ) 1, ∀ a ∈ S, c / S.card < distToInt (a * x))

#check (low_ratio_nonempty : ∀ c : ℝ, c < 3 / 4 →
  ∃ T e d : ℝ, 0 < T ∧ 0 < e ∧ 0 < d ∧
    ∀ S : Finset ℕ, S.Nonempty → (S.card = 1 → c < 1 / 2) → (∀ a ∈ S, 0 < a) →
      smallRatioDensity S c T ≤ e → d ≤ volume.real (uncovered S c) ∧
      ∃ x ∈ Icc (0 : ℝ) 1, ∀ a ∈ S, c / S.card < distToInt (a * x))

#check (singleton_obstruction : ∀ (a : ℕ) (c T : ℝ), 1 / 2 ≤ c →
  smallRatioDensity {a} c T = 0 ∧ uncovered {a} c = ∅)

#check (pairwise_coprime_clearance : ∀ c : ℝ, c < 3 / 4 →
  ∃ n : ℕ, ∃ d : ℝ, 2 ≤ n ∧ 0 < d ∧ ∀ S : Finset ℕ, n ≤ S.card →
    (∀ a ∈ S, 0 < a) → (∀ a ∈ S, ∀ b ∈ S, a ≠ b → Nat.Coprime a b) →
      d ≤ volume.real (uncovered S c) ∧
      ∃ x ∈ Icc (0 : ℝ) 1, ∀ a ∈ S, c / S.card < distToInt (a * x))

#check (prime_speeds_clearance : ∀ c : ℝ, c < 3 / 4 →
  ∃ n : ℕ, ∃ d : ℝ, 2 ≤ n ∧ 0 < d ∧ ∀ S : Finset ℕ, n ≤ S.card →
    (∀ a ∈ S, Nat.Prime a) → d ≤ volume.real (uncovered S c) ∧
      ∃ x ∈ Icc (0 : ℝ) 1, ∀ a ∈ S, c / S.card < distToInt (a * x))

#check (concrete_070_clearance : ∃ n : ℕ, 2 ≤ n ∧ ∀ S : Finset ℕ, n ≤ S.card →
  (∀ a ∈ S, 0 < a) → (∀ a ∈ S, ∀ b ∈ S, a ≠ b → Nat.Coprime a b) →
    (1 : ℝ) / 20000000 ≤ volume.real (uncovered S (7 / 10)) ∧
    ∃ x ∈ Icc (0 : ℝ) 1, ∀ a ∈ S, (7 / 10 : ℝ) / S.card < distToInt (a * x))

#check (concrete_070_density : ∀ S : Finset ℕ, 2 ≤ S.card → (∀ a ∈ S, 0 < a) →
  smallRatioDensity S (7 / 10) 25000 ≤ 1 / 100000 →
    (1 : ℝ) / 20000000 ≤ volume.real (uncovered S (7 / 10)))

#check (concrete_074_clearance : ∃ n : ℕ, 2 ≤ n ∧ ∀ S : Finset ℕ, n ≤ S.card →
  (∀ a ∈ S, 0 < a) → (∀ a ∈ S, ∀ b ∈ S, a ≠ b → Nat.Coprime a b) →
    (1 : ℝ) / 4000000 ≤ volume.real (uncovered S (37 / 50)) ∧
    ∃ x ∈ Icc (0 : ℝ) 1, ∀ a ∈ S, (37 / 50 : ℝ) / S.card < distToInt (a * x))

#check (concrete_074_density : ∀ S : Finset ℕ, 2 ≤ S.card → (∀ a ∈ S, 0 < a) →
  smallRatioDensity S (37 / 50) 100000 ≤ 1 / 100000 →
    (1 : ℝ) / 4000000 ≤ volume.real (uncovered S (37 / 50)))

#check (concrete_0749_clearance : ∃ n : ℕ, 2 ≤ n ∧ ∀ S : Finset ℕ, n ≤ S.card →
  (∀ a ∈ S, 0 < a) → (∀ a ∈ S, ∀ b ∈ S, a ≠ b → Nat.Coprime a b) →
    (1 : ℝ) / 4000000000 ≤ volume.real (uncovered S (749 / 1000)) ∧
    ∃ x ∈ Icc (0 : ℝ) 1, ∀ a ∈ S, (749 / 1000 : ℝ) / S.card < distToInt (a * x))

#check (concrete_0749_density : ∀ S : Finset ℕ, 2 ≤ S.card → (∀ a ∈ S, 0 < a) →
  smallRatioDensity S (749 / 1000) 10000000 ≤ 1 / 10000000 →
    (1 : ℝ) / 4000000000 ≤ volume.real (uncovered S (749 / 1000)))

#check (distToInt_eq_round : ∀ x : ℝ, Metric.infDist x (Set.range ((↑) : ℤ → ℝ)) =
  |x - round x|)

#check (kernel_uniform_error : ∀ {w s y : ℝ}, 0 < w → 0 < s → 0 < y →
  |gridKernel w s y - kernel w s| ≤ (1 + 2 / w) / (2 * y))

#check (kernel_global_bound : ∀ {w s y : ℝ}, 0 < w → w ≤ 2 → 0 < s → s ≤ 1 → 0 < y →
  gridKernel w s y ≤ 3 + 2 / w)

#check (master_fubini_limit : ∀ {w s : ℝ}, 0 < w → 0 < s →
  Tendsto (fun y => gridKernel w s y) atTop (𝓝 (kernel w s)))

#check (kernel_maximum : ∀ w : ℝ, 0 < w →
  IsGreatest (kernel w '' Ioc 0 1) ((1 + w) / (2 + w)))

#check (kernel_maximum_limit :
  Tendsto (fun w : ℝ => (1 + w) / (2 + w)) (𝓝[>] 0) (𝓝 (1 / 2)))

example (S : Finset ℕ) (c T : ℝ) :
    smallRatioDensity S c T = (2 * c / S.card)^2 *
      ((S ×ˢ S).filter fun q => q.1 ≠ q.2 ∧
        (max q.1 q.2 : ℕ) * (2 * c / S.card) ≤ T * Nat.gcd q.1 q.2).card := rfl

example (w s y : ℝ) :
    gridKernel w s y = (gridSum (w / 2) 1 s y + gridSum (w / 2) s 1 y) / (2 * s * y) := rfl

example (T : ℝ) : uncovered {1} (1 / 2) = ∅ :=
  (singleton_obstruction 1 _ T le_rfl).2

example (c : ℝ) (hc : c < 3 / 4) :
    ∃ N : ℕ, ∃ δ : ℝ, 0 < δ ∧ ∀ S : Finset ℕ, N ≤ S.card →
      (∀ a ∈ S, Nat.Prime a) → δ ≤ volume.real (uncovered S c) := by
  obtain ⟨n,d,_,hd,H⟩ := prime_speeds_clearance c hc
  exact ⟨n,d,hd,fun S h hp => (H S h hp).1⟩
