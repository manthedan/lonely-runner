module

import Paper2UniformShift

/-! The main results restated with the package definitions unfolded, so that they can be compared
with the manuscript without reading the library. The constants `Paper2.L1`, `Paper2.freeSep`,
`Paper2.Gamma`, `Paper2.GammaRank` and `Paper2.aConst` do not occur in the statements below. -/

open Paper2 Set

/-- The circle `ℝ/ℤ`. -/
local notation "𝕋" => UnitAddCircle

-- The norm on `ℝ/ℤ` is the distance to the nearest integer.
example (x : ℝ) : ‖(x : 𝕋)‖ = |x - round x| := UnitAddCircle.norm_eq

/-! ### Theorem 1.4 (ii): the first unit window -/

-- The weight, its integral, and the tangency identity with `s = 1/√2`.
example : ∫ t in (0 : ℝ)..1, min 1 (2 * (1 / √2) - 1 + 2 * min t (1 - t)) = 2 * (√2 - 1) :=
  integral_weight
example (d : ℝ) :
    1 - (1 - d) * (4 * (1 / √2) - 2 + 2 * d) = 2 * (1 - d - 1 / √2) ^ 2 := tangency d

-- `k L₁(v; α) ≥ √2 - 1` for all `k ≥ 1`, all real `v_i ≥ 1` and all real phases.
example (k : ℕ) (hk : 1 ≤ k) (v α : Fin k → ℝ) (hv : ∀ i, 1 ≤ v i) :
    √2 - 1 ≤ k * ⨆ t : Icc (0 : ℝ) 1, ⨅ i, ‖((v i * t + α i : ℝ) : 𝕋)‖ := by
  have : Nonempty (Fin k) := ⟨⟨0, hk⟩⟩
  have h := window_lower_bound v α hv
  rw [Fintype.card_fin] at h
  exact h

-- The same with an explicit time.
example (k : ℕ) (hk : 1 ≤ k) (v α : Fin k → ℝ) (hv : ∀ i, 1 ≤ v i) :
    ∃ t : ℝ, 0 ≤ t ∧ t ≤ 1 ∧ ∀ i, (√2 - 1) / k ≤ ‖((v i * t + α i : ℝ) : 𝕋)‖ := by
  have : Nonempty (Fin k) := ⟨⟨0, hk⟩⟩
  obtain ⟨t, ht, h⟩ := window_exists v α hv
  exact ⟨t, ht.1, ht.2, by simpa using h⟩

-- Sharpness: for even `k = 2m` the infimum over distinct speeds is `√2 - 1`.
example (m : ℕ) (hm : 0 < m) :
    IsGLB {x : ℝ | ∃ v α : Fin (2 * m) → ℝ, Function.Injective v ∧ (∀ i, 1 ≤ v i) ∧
      x = ((2 * m : ℕ) : ℝ) * ⨆ t : Icc (0 : ℝ) 1, ⨅ i, ‖((v i * t + α i : ℝ) : 𝕋)‖}
      (√2 - 1) := window_sharp_even hm

/-! ### Proposition 2.3 and its strict form -/

-- `k Γ(V) ≥ 1` for `k = |V| ≥ 2`, and `k Γ(V) > 1` for `k ≥ 3`.
example (V : Finset ℤ) (hV : 2 ≤ V.card) :
    1 ≤ V.card * ⨅ α : V → 𝕋, ⨆ p : 𝕋 × 𝕋, ⨅ v : V, ‖p.1 + α v + v.1 • p.2‖ :=
  one_le_card_mul_Gamma V hV
example (V : Finset ℤ) (hV : 3 ≤ V.card) :
    1 < V.card * ⨅ α : V → 𝕋, ⨆ p : 𝕋 × 𝕋, ⨅ v : V, ‖p.1 + α v + v.1 • p.2‖ :=
  one_lt_card_mul_Gamma V hV

-- Without infima and suprema: for `k ≥ 3` distinct speeds and all starting points there are a point
-- and a time at which every runner is further than `1/k` from the point.
example (k : ℕ) (hk : 3 ≤ k) (v : Fin k → ℤ) (hv : Function.Injective v) (α : Fin k → ℝ) :
    ∃ z t : ℝ, ∀ i, 1 / (k : ℝ) < ‖((z - (α i + v i * t) : ℝ) : 𝕋)‖ := by
  have h := not_covered (α := α) hv (by simpa using hk)
  simp only [Covered, pos, Fintype.card_fin] at h
  push Not at h
  exact h

-- The constants `a_k`, and all ranks.
example (k : ℕ) (hk : 2 ≤ k) : 1 ≤ ⨅ V : {V : Finset ℤ // V.card = k},
    (k : ℝ) * ⨅ α : V.1 → 𝕋, ⨆ p : 𝕋 × 𝕋, ⨅ v : V.1, ‖p.1 + α v + v.1 • p.2‖ := one_le_aConst hk
example (r : ℕ) (V : Finset (Fin r → ℤ)) (hV : 3 ≤ V.card) :
    1 < V.card * ⨅ α : V → 𝕋, ⨆ p : 𝕋 × (Fin r → 𝕋), ⨅ v : V,
      ‖p.1 + α v + ∑ j, v.1 j • p.2 j‖ := one_lt_card_mul_GammaRank V hV

/-! ### Lemma 2.2, as used: a window with `n` runners contains at most `(n - 1)₊` joins -/

-- `fract (z - x_i)` is the backward distance from `z` to runner `i`, so the runners counted on the
-- right are those in `(z - ℓ, z]`. A pair `(i, j)` counted on the left lies in this window, and `j`
-- is the successor of `i` at the time when their displacement is `b`.
example (k : ℕ) (v : Fin k → ℤ) (hv : Function.Injective v) (α : Fin k → ℝ) (ℓ b z t : ℝ)
    (hℓb : ℓ < b) (hb : b < 1)
    (hreg : ∀ i j, i ≠ j → Int.fract (α j + v j * t - (α i + v i * t)) ≠ 0 ∧
      Int.fract (α j + v j * t - (α i + v i * t)) ≠ ℓ)
    (E : Finset (Fin k × Fin k)) (hE : ∀ e ∈ E, e.1 ≠ e.2 ∧
      Int.fract (z - (α e.2 + v e.2 * t)) +
        Int.fract (α e.2 + v e.2 * t - (α e.1 + v e.1 * t)) < ℓ ∧
      ∀ m, m ≠ e.1 → m ≠ e.2 →
        ∀ s, s = t + (b - Int.fract (α e.2 + v e.2 * t - (α e.1 + v e.1 * t))) / (v e.2 - v e.1) →
        Int.fract (α e.2 + v e.2 * s - (α e.1 + v e.1 * s)) <
          Int.fract (α m + v m * s - (α e.1 + v e.1 * s))) :
    E.card ≤ (Finset.univ.filter fun i => Int.fract (z - (α i + v i * t)) < ℓ).card - 1 := by
  classical
  have h := joins_card_le (α := α) hv hℓb hb hreg z
  have h1 : E ⊆ joins v α ℓ b z t := fun e he => by
    obtain ⟨h1, h2, h3⟩ := hE e he
    refine mem_joins.2 ⟨h2, h1, ?_, fun m hm hm' => h3 m hm hm' _ rfl⟩
    exact lt_of_le_of_lt (le_add_of_nonneg_left (Int.fract_nonneg _)) h2
  have h2 : win v α ℓ z t = Finset.univ.filter fun i => Int.fract (z - (α i + v i * t)) < ℓ := by
    ext i; rw [mem_win]; simp [back, pos]
  rw [← h2]
  exact (Finset.card_le_card h1).trans h

/-! ### Explicit upper bounds -/

-- `Γ({0,…,5}) ≤ 8/35`, by the phases `(0, 2, 5, 19, 9, 0)/35`.
example (s t : 𝕋) : ∃ i : Fin 6,
    ‖s + (((![0, 2, 5, 19, 9, 0] : Fin 6 → ℝ) i / 35 : ℝ) : 𝕋) + (i : ℕ) • t‖ ≤ 8 / 35 := by
  obtain ⟨i, hi, h⟩ := six_witness s t
  simp only [Finset.mem_insert, Finset.mem_singleton] at hi
  rcases hi with rfl | rfl | rfl | rfl | rfl | rfl
  · exact ⟨0, by simpa [phase6] using h⟩
  · exact ⟨1, by simpa [phase6] using h⟩
  · exact ⟨2, by simpa [phase6, ← natCast_zsmul] using h⟩
  · exact ⟨3, by simpa [phase6, ← natCast_zsmul] using h⟩
  · exact ⟨4, by simpa [phase6, ← natCast_zsmul] using h⟩
  · exact ⟨5, by simpa [phase6, ← natCast_zsmul] using h⟩

example : 6 * (⨅ α : ({0, 1, 2, 3, 4, 5} : Finset ℤ) → 𝕋, ⨆ p : 𝕋 × 𝕋,
    ⨅ v : ({0, 1, 2, 3, 4, 5} : Finset ℤ), ‖p.1 + α v + v.1 • p.2‖) ≤ 48 / 35 := six_upper

-- The grids `{0,1}²` and `{0,1} × {0,1,2}`.
example : 4 * (⨅ α : ({![0, 0], ![0, 1], ![1, 0], ![1, 1]} : Finset (Fin 2 → ℤ)) → 𝕋,
    ⨆ p : 𝕋 × (Fin 2 → 𝕋), ⨅ v : ({![0, 0], ![0, 1], ![1, 0], ![1, 1]} : Finset (Fin 2 → ℤ)),
      ‖p.1 + α v + ∑ j, v.1 j • p.2 j‖) = 3 / 2 := by
  have h := grid22
  rw [grid_two_eq] at h
  exact h
example : 6 * (⨅ α : ({![0, 0], ![0, 1], ![0, 2], ![1, 0], ![1, 1], ![1, 2]} :
      Finset (Fin 2 → ℤ)) → 𝕋,
    ⨆ p : 𝕋 × (Fin 2 → 𝕋),
      ⨅ v : ({![0, 0], ![0, 1], ![0, 2], ![1, 0], ![1, 1], ![1, 2]} : Finset (Fin 2 → ℤ)),
        ‖p.1 + α v + ∑ j, v.1 j • p.2 j‖) ≤ 3 / 2 := by
  have h := grid23_upper
  rw [grid_three_eq] at h
  exact h
