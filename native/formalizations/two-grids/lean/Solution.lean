module

public import TwoGrids

public section

namespace TwoGrids

/-- The usual nearest-integer distance in fractional-part coordinates. -/
theorem distToInt_eq_min (x : ℝ) :
    distToInt x = min (Int.fract x) (1 - Int.fract x) := by
  exact fract_formula x

/-- Complete grids at coprime steps meet exactly along multiples of the product. -/
theorem coprime_grid_intersection (a b m n : ℕ) (ha : 0 < a) (hb : 0 < b)
    (hc : a.Coprime b) :
    grid a m ∩ grid b n = grid (a * b) (min (m / b) (n / a)) := by
  exact common_grid ha hb hc m n

/-- Count common speeds only once. -/
theorem coprime_grid_card (a b m n : ℕ) (ha : 0 < a) (hb : 0 < b)
    (hc : a.Coprime b) :
    (grid a m ∪ grid b n).card + min (m / b) (n / a) = m + n := by
  exact count_union ha hb hc m n

/-- Dividing both steps by their gcd preserves the number of speeds. -/
theorem reduce_steps (g₁ g₂ m₁ m₂ : ℕ) (hg₁ : 0 < g₁) (hg₂ : 0 < g₂) :
    let d := g₁.gcd g₂
    0 < g₁ / d ∧ 0 < g₂ / d ∧ (g₁ / d).Coprime (g₂ / d) ∧
      (grid g₁ m₁ ∪ grid g₂ m₂).card = (grid (g₁ / d) m₁ ∪ grid (g₂ / d) m₂).card := by
  intro d
  have hd : 0 < d := Nat.gcd_pos_of_pos_left g₂ hg₁
  have e := scale_card hd (g₁ / d) (g₂ / d) m₁ m₂
  have h₁ : d ∣ g₁ := Nat.gcd_dvd_left _ _
  have h₂ : d ∣ g₂ := Nat.gcd_dvd_right _ _
  refine ⟨Nat.div_pos (Nat.le_of_dvd hg₁ h₁) hd, Nat.div_pos (Nat.le_of_dvd hg₂ h₂) hd,
    Nat.coprime_div_gcd_div_gcd hd, ?_⟩
  rwa [Nat.mul_div_cancel' h₁, Nat.mul_div_cancel' h₂] at e

/-- A finite family of rational times contains a witness. -/
theorem two_grids_rational (g₁ g₂ m₁ m₂ : ℕ)
    (hg₁ : 0 < g₁) (hg₂ : 0 < g₂) (hm₁ : 0 < m₁) (hm₂ : 0 < m₂) :
    let V := grid g₁ m₁ ∪ grid g₂ m₂
    let D := V.card + 1
    ∃ v ∈ V, ∃ k : ℕ, k < v ∧ ∀ w ∈ V,
      1 / (D : ℝ) ≤ distToInt (w * ((k * (D : ℝ) + 1) / (v * (D : ℝ)))) := by
  exact grid_rational hg₁ hg₂ hm₁ hm₂

/-- Exact Lonely Runner bound for the union of two complete integer grids. -/
theorem two_grids_lonely_runner (g₁ g₂ m₁ m₂ : ℕ)
    (hg₁ : 0 < g₁) (hg₂ : 0 < g₂) (hm₁ : 0 < m₁) (hm₂ : 0 < m₂) :
    let V := grid g₁ m₁ ∪ grid g₂ m₂
    ∃ t : ℝ, ∀ v ∈ V, 1 / (V.card + 1 : ℝ) ≤ distToInt ((v : ℝ) * t) := by
  exact real_time hg₁ hg₂ hm₁ hm₂

/-- Uniform positive measure above 1 / N for sufficiently large N with proportional slack.
The scale N can be independent of the cardinality of the union. -/
theorem two_grids_measure (g₁ g₂ m₁ m₂ N : ℕ) (e : ℝ)
    (hg₁ : 0 < g₁) (hg₂ : 0 < g₂) (he : 0 < e) (hu : e ≤ 1 / 2)
    (hm₁ : m₁ ≤ (1 - e) * N) (hm₂ : m₂ ≤ (1 - e) * N) :
    let B := 2 ^ 124 / e ^ 10
    let V := grid g₁ m₁ ∪ grid g₂ m₂
    (384 * B ^ 2 / e) ^ 2 ≤ N →
      ENNReal.ofReal (e ^ 4 / (2 ^ 19 * B ^ 3)) ≤
        MeasureTheory.volume {t ∈ Set.Icc (0 : ℝ) 1 |
          ∀ v ∈ V, (1 + e / 4) / N ≤ distToInt ((v : ℝ) * t)} := by
  exact fun hN => Mass.uniform he hu hN hg₁ hg₂ hm₁ hm₂

end TwoGrids
