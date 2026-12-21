module

import Challenge

/-! Standalone statement and boundary tests. -/
open Finset TwoGrids

#check (distToInt_eq_min : ∀ x : ℝ, |x - (round x : ℤ)| =
  min (Int.fract x) (1 - Int.fract x))

#check (coprime_grid_intersection : ∀ a b m n : ℕ, 0 < a → 0 < b → a.Coprime b →
  grid a m ∩ grid b n = grid (a * b) (min (m / b) (n / a)))

#check (coprime_grid_card : ∀ a b m n : ℕ, 0 < a → 0 < b → a.Coprime b →
  (grid a m ∪ grid b n).card + min (m / b) (n / a) = m + n)

#check (reduce_steps : ∀ a b m n : ℕ, 0 < a → 0 < b →
  let d := Nat.gcd a b
  0 < a / d ∧ 0 < b / d ∧ (a / d).Coprime (b / d) ∧
    (grid a m ∪ grid b n).card = (grid (a / d) m ∪ grid (b / d) n).card)

#check (two_grids_rational : ∀ a b m n : ℕ, 0 < a → 0 < b → 0 < m → 0 < n →
  let V := grid a m ∪ grid b n
  let D := V.card + 1
  ∃ v ∈ V, ∃ k : ℕ, k < v ∧ ∀ w ∈ V,
    1 / (D : ℝ) ≤ distToInt (w * ((k * (D : ℝ) + 1) / (v * (D : ℝ)))))

#check (two_grids_lonely_runner : ∀ a b m n : ℕ, 0 < a → 0 < b → 0 < m → 0 < n →
  let V := (Icc 1 m).image (a * ·) ∪ (Icc 1 n).image (b * ·)
  ∃ t : ℝ, ∀ v ∈ V, 1 / (V.card + 1 : ℝ) ≤ |v * t - (round (v * t) : ℤ)|)

#check (two_grids_measure : ∀ (a b m n N : ℕ) (e : ℝ), 0 < a → 0 < b → 0 < e →
  e ≤ 1 / 2 → m ≤ (1 - e) * N → n ≤ (1 - e) * N →
  let B := 2 ^ 124 / e ^ 10
  (384 * B ^ 2 / e) ^ 2 ≤ N →
    ENNReal.ofReal (e ^ 4 / (2 ^ 19 * B ^ 3)) ≤ MeasureTheory.volume
      {t ∈ Set.Icc (0 : ℝ) 1 | ∀ v ∈ grid a m ∪ grid b n,
        (1 + e / 4) / N ≤ |v * t - (round (v * t) : ℤ)|})

example : grid 4 3 ∪ grid 6 2 = {4,6,8,12} := by decide
example : (grid 7 1 ∪ grid 7 1).card = 1 := by decide
example : (grid 2 2 ∪ grid 3 2).card = 4 := by decide
example : grid 1 6 ∪ grid 2 3 = grid 1 6 := by decide
example (z : ℤ) : distToInt (z : ℝ) = 0 := by simp [distToInt]

example : distToInt (1 / 2) = 1 / 2 := by
  unfold distToInt
  rw [show (1 : ℝ) / 2 = 2⁻¹ by norm_num, round_two_inv]
  norm_num

example : distToInt (-(1 / 2)) = 1 / 2 := by
  unfold distToInt
  rw [show (1 : ℝ) / 2 = 2⁻¹ by norm_num, round_neg_two_inv]
  norm_num

example : 1 / ((grid 4 3 ∪ grid 6 2).card + 1 : ℝ) = 1 / 5 := by
  rw [show (grid 4 3 ∪ grid 6 2).card = 4 by decide]
  norm_num
