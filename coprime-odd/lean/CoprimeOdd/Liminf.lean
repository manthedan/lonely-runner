module

public import CoprimeOdd.AltUpper

/-! # The odd lower limit from the covering formula

The tabulated values have a uniform lower bound with an additive error
of one. Odd multiples of fifteen attain the limiting slope.
-/

@[expose] public section
open Filter Finset

namespace CoprimeOdd

private theorem third_size_le {n : ℕ} (hn : Odd n) : 5 * thirdSize n ≤ 2 * n := by
  rw [thirdSize]
  split
  · rename_i h
    let p := (secondPrimes n).min' h
    obtain ⟨hp, hr⟩ := mem_filter.mp ((secondPrimes n).min'_mem h)
    obtain ⟨hpr, hd, _⟩ := Nat.mem_primeFactors.mp hp
    have htwo : p ≠ 2 := by
      intro he
      have : 2 ∣ n := he ▸ hd
      rw [Nat.odd_iff] at hn
      omega
    change p % 3 = 2 at hr
    have hlo : 2 ≤ p := hpr.two_le
    have hi : 5 * (p / 3 + 1) ≤ 2 * p := by omega
    calc
      5 * (n / p * (p / 3 + 1)) = n / p * (5 * (p / 3 + 1)) := by ring
      _ ≤ n / p * (2 * p) := Nat.mul_le_mul_left _ hi
      _ = 2 * (n / p * p) := by ring
      _ = 2 * n := by rw [Nat.div_mul_cancel hd]
  · omega

theorem coverSize_lower {n : ℕ} (hn : Odd n) : 4 * n ≤ 15 * coverSize n + 15 := by
  have ht := third_size_le hn
  rw [Nat.odd_iff] at hn
  dsimp only [coverSize]
  split_ifs with h15 h9 h3 hprime hs
  · omega
  · omega
  · omega
  · by_cases h1 : n / 3 = 1
    · omega
    have hp := Nat.minFac_prime h1
    have htwo := Nat.minFac_eq_two_iff (n/3)
    have hthree : (n / 3).minFac ≠ 3 := by
      intro he
      have hd := Nat.minFac_dvd (n/3)
      rw [he] at hd
      omega
    have hl : 5 ≤ (n / 3).minFac := by
      have := hp.eq_two_or_odd
      have := hp.two_le
      omega
    have hu := Nat.div_le_div_left (a := n / 3) hl (by decide)
    omega
  · omega
  · omega

private theorem tolerance {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ n : ℕ in atTop, 2 ≤ ε * n := by
  obtain ⟨k, hk⟩ := exists_nat_gt (2 / ε)
  filter_upwards [eventually_ge_atTop k] with n hn
  rw [mul_comm, ← div_le_iff₀ hε]
  exact hk.le.trans (Nat.cast_le.mpr hn)

theorem liminf_from_formula
    (formula : ∀ᶠ n : ℕ in atTop, Odd n → gamma n = coverSize n) :
    (∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, Odd n →
      (4 / 15 - ε) * (n : ℝ) ≤ gamma n) ∧
    (∀ ε : ℝ, 0 < ε → ∃ᶠ n : ℕ in atTop, Odd n ∧
      (gamma n : ℝ) ≤ (4 / 15 + ε) * n) := by
  constructor
  · intro ε hε
    filter_upwards [formula, tolerance hε] with n hf he hn
    rw [hf hn]
    have h : 4 * (n : ℝ) ≤ 15 * coverSize n + 15 := by exact_mod_cast coverSize_lower hn
    linarith
  · exact upper_liminf

end CoprimeOdd
