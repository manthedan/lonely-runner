module

import Paper2UniformShift

/-! The main results restated with the package definitions unfolded, so that they can be compared
with the manuscript without reading the library. The constants `Paper2.L1`, `Paper2.freeSep`,
`Paper2.Gamma`, `Paper2.GammaRank`, `Paper2.aConst` and `Paper2.LTime` do not occur in the statements
below. -/

open Paper2 Set

/-- The circle `ℝ/ℤ`. -/
local notation "𝕋" => UnitAddCircle

-- The norm on `ℝ/ℤ` is the distance to the nearest integer.
example (x : ℝ) : ‖(x : 𝕋)‖ = |x - round x| := UnitAddCircle.norm_eq

/-! ### Theorem 1.1: uniform separation -/

-- `a_k ≥ 1 + 10⁻³⁰⁰⁰⁰⁰⁰⁰⁰ / 2` for every `k ≥ 3`, as in the manuscript.
example (k : ℕ) (hk : 3 ≤ k) : 1 + 1 / 2 * (10 : ℝ) ^ (-300000000 : ℤ) ≤
    ⨅ V : {V : Finset ℤ // V.card = k},
      (k : ℝ) * ⨅ α : V.1 → 𝕋, ⨆ p : 𝕋 × 𝕋, ⨅ v : V.1, ‖p.1 + α v + v.1 • p.2‖ :=
  uniform_separation_paper hk

-- `inf_{k ≥ 3} a_k > 1`.
example : 1 < ⨅ k : {k : ℕ // 3 ≤ k}, ⨅ V : {V : Finset ℤ // V.card = k.1},
    (k.1 : ℝ) * ⨅ α : V.1 → 𝕋, ⨆ p : 𝕋 × 𝕋, ⨅ v : V.1, ‖p.1 + α v + v.1 • p.2‖ :=
  one_lt_iInf_aConst

-- The constant proved here, for one set of speeds, in every rank, and for real speeds and real time.
example (V : Finset ℤ) (hV : 3 ≤ V.card) : 1 + 1 / (2 * 10 ^ 600) ≤
    V.card * ⨅ α : V → 𝕋, ⨆ p : 𝕋 × 𝕋, ⨅ v : V, ‖p.1 + α v + v.1 • p.2‖ := separation V hV
example (r : ℕ) (V : Finset (Fin r → ℤ)) (hV : 3 ≤ V.card) : 1 + 1 / (2 * 10 ^ 600) ≤
    V.card * ⨅ α : V → 𝕋, ⨆ p : 𝕋 × (Fin r → 𝕋), ⨅ v : V,
      ‖p.1 + α v + ∑ j, v.1 j • p.2 j‖ := uniform_separation_rank V hV
example (k : ℕ) (hk : 3 ≤ k) (v : Fin k → ℝ) (hv : Function.Injective v) :
    1 + 1 / (2 * 10 ^ 600) ≤ k * ⨅ α : Fin k → 𝕋, ⨆ p : 𝕋 × ℝ, ⨅ i,
      ‖p.1 + α i + ((v i * p.2 : ℝ) : 𝕋)‖ := uniform_separation_real hk hv

-- Without infima and suprema: at some time `t` the arc from some runner `i` to the next runner `j` is
-- longer than `(2 + 10⁻⁶⁰⁰) / k`. The other runners are further from `i` in the positive direction.
example (k : ℕ) (hk : 3 ≤ k) (v : Fin k → ℤ) (hv : Function.Injective v) (α : Fin k → ℝ) :
    ∃ i j t, i ≠ j ∧
      (∀ m, m ≠ i → m ≠ j → Int.fract (α j + v j * t - (α i + v i * t)) <
        Int.fract (α m + v m * t - (α i + v i * t))) ∧
      (2 + 1 / 10 ^ 600) / k < Int.fract (α j + v j * t - (α i + v i * t)) :=
  exists_large_gap hv hk α

/-! ### Theorem 1.2 (ii) and (iii) -/

-- The ordinary shifted problem: positive integer speeds, all phases, no free shift.
example (V : Finset ℤ) (hV : V.Nonempty) (hpos : ∀ u ∈ V, 0 < u) (α : V → 𝕋) :
    (⨅ W : {W : Finset ℤ // W.card = V.card},
        (V.card : ℝ) * ⨅ β : W.1 → 𝕋, ⨆ p : 𝕋 × 𝕋, ⨅ w : W.1, ‖p.1 + β w + w.1 • p.2‖) -
      V.card * ((V.max' hV - V.min' hV : ℤ) : ℝ) / (4 * (((V.min' hV + V.max' hV : ℤ) : ℝ) / 2))
      ≤ V.card * ⨆ t : 𝕋, ⨅ u : V, ‖α u + u.1 • t‖ := shifted_lower_bound V hV hpos α

-- The grid `{0,1} × {0,…,n-1}`.
example (n : ℕ) (hn : 2 ≤ n) (V : Finset (Fin 2 → ℤ))
    (hV : ∀ u, u ∈ V ↔ (u 0 = 0 ∨ u 0 = 1) ∧ 0 ≤ u 1 ∧ u 1 < n) :
    1 + (n : ℝ) / (4 * (n - 1)) ≤ 2 * n * ⨅ α : V → 𝕋, ⨆ p : 𝕋 × (Fin 2 → 𝕋), ⨅ v : V,
      ‖p.1 + α v + ∑ j, v.1 j • p.2 j‖ := by
  obtain rfl : V = grid n := by
    ext u; rw [hV]; simp [grid, Fintype.mem_piFinset, Fin.forall_fin_two]
  exact grid_lower hn

/-! ### Theorem 1.3: six runners -/

-- `a_6 = 48/35`.
example : (⨅ V : {V : Finset ℤ // V.card = 6}, ((6 : ℕ) : ℝ) *
    ⨅ α : V.1 → 𝕋, ⨆ p : 𝕋 × 𝕋, ⨅ v : V.1, ‖p.1 + α v + v.1 • p.2‖) = 48 / 35 := aConst_six_eq

-- Six distinct integer vectors of any length, with equality exactly for the progressions
-- `a, a + d, …, a + 5 d`, `d ≠ 0`.
example (r : ℕ) (V : Finset (Fin r → ℤ)) (hV : V.card = 6) :
    48 / 35 ≤ 6 * ⨅ α : V → 𝕋, ⨆ p : 𝕋 × (Fin r → 𝕋), ⨅ v : V,
      ‖p.1 + α v + ∑ j, v.1 j • p.2 j‖ := six_le_rank hV
example (r : ℕ) (V : Finset (Fin r → ℤ)) (hV : V.card = 6) :
    6 * (⨅ α : V → 𝕋, ⨆ p : 𝕋 × (Fin r → 𝕋), ⨅ v : V, ‖p.1 + α v + ∑ j, v.1 j • p.2 j‖) = 48 / 35 ↔
      ∃ a d : Fin r → ℤ, d ≠ 0 ∧ V = ({0, 1, 2, 3, 4, 5} : Finset ℤ).image fun i => a + i • d :=
  six_eq_iff_rank hV

-- Six distinct real speeds, with the supremum over real time.
example (v : Fin 6 → ℝ) (hv : Function.Injective v) :
    48 / 35 ≤ 6 * ⨅ α : Fin 6 → 𝕋, ⨆ p : 𝕋 × ℝ, ⨅ i, ‖p.1 + α i + ((v i * p.2 : ℝ) : 𝕋)‖ :=
  six_le_real hv
example (v : Fin 6 → ℝ) (hv : Function.Injective v) :
    6 * (⨅ α : Fin 6 → 𝕋, ⨆ p : 𝕋 × ℝ, ⨅ i, ‖p.1 + α i + ((v i * p.2 : ℝ) : 𝕋)‖) = 48 / 35 ↔
      ∃ a d : ℝ, d ≠ 0 ∧
        Finset.univ.image v = ({0, 1, 2, 3, 4, 5} : Finset ℤ).image fun i : ℤ => a + i * d :=
  six_eq_iff_real hv

-- The complete list of six-element sets of integers below `24/17`, up to translation and nonzero
-- dilation.
example (V : Finset ℤ) (hV : V.card = 6) :
    6 * (⨅ α : V → 𝕋, ⨆ p : 𝕋 × 𝕋, ⨅ v : V, ‖p.1 + α v + v.1 • p.2‖) < 24 / 17 ↔
      (∃ a b : ℤ, b ≠ 0 ∧ V = ({0, 1, 2, 3, 4, 5} : Finset ℤ).image fun x => a + b * x) ∨
      (∃ a b : ℤ, b ≠ 0 ∧ V = ({0, 1, 2, 4, 5, 6} : Finset ℤ).image fun x => a + b * x) ∨
      (∃ a b : ℤ, b ≠ 0 ∧ V = ({0, 1, 2, 3, 4, 6} : Finset ℤ).image fun x => a + b * x) ∨
      (∃ a b : ℤ, b ≠ 0 ∧ V = ({0, 1, 2, 3, 4, 7} : Finset ℤ).image fun x => a + b * x) :=
  six_lt_iff hV

-- The values of the list, invariance under translation and dilation, and the boundary example.
example (V : Finset ℤ) (a b : ℤ) (hb : b ≠ 0) :
    (⨅ α : (V.image fun x => a + b * x) → 𝕋, ⨆ p : 𝕋 × 𝕋, ⨅ v : (V.image fun x => a + b * x),
      ‖p.1 + α v + v.1 • p.2‖) = ⨅ α : V → 𝕋, ⨆ p : 𝕋 × 𝕋, ⨅ v : V, ‖p.1 + α v + v.1 • p.2‖ :=
  Gamma_image V a hb
example : 6 * (⨅ α : ({0, 1, 2, 3, 4, 5} : Finset ℤ) → 𝕋, ⨆ p : 𝕋 × 𝕋,
    ⨅ v : ({0, 1, 2, 3, 4, 5} : Finset ℤ), ‖p.1 + α v + v.1 • p.2‖) = 48 / 35 := six_012345
example : 6 * (⨅ α : ({0, 1, 2, 4, 5, 6} : Finset ℤ) → 𝕋, ⨆ p : 𝕋 × 𝕋,
    ⨅ v : ({0, 1, 2, 4, 5, 6} : Finset ℤ), ‖p.1 + α v + v.1 • p.2‖) = 18 / 13 := six_012456
example : 6 * (⨅ α : ({0, 1, 2, 3, 4, 6} : Finset ℤ) → 𝕋, ⨆ p : 𝕋 × 𝕋,
    ⨅ v : ({0, 1, 2, 3, 4, 6} : Finset ℤ), ‖p.1 + α v + v.1 • p.2‖) = 7 / 5 := six_012346
example : 6 * (⨅ α : ({0, 1, 2, 3, 4, 7} : Finset ℤ) → 𝕋, ⨆ p : 𝕋 × 𝕋,
    ⨅ v : ({0, 1, 2, 3, 4, 7} : Finset ℤ), ‖p.1 + α v + v.1 • p.2‖) = 7 / 5 := six_012347
example : 6 * (⨅ α : ({0, 1, 2, 5, 6, 7} : Finset ℤ) → 𝕋, ⨆ p : 𝕋 × 𝕋,
    ⨅ v : ({0, 1, 2, 5, 6, 7} : Finset ℤ), ‖p.1 + α v + v.1 • p.2‖) = 24 / 17 := six_012567

-- Without infima and suprema: six runners with distinct integer speeds and any starting points are
-- at some time all within `9/34` of one point, unless the speeds are, in some order, an affine image
-- of one of the four lists.
example (v : Fin 6 → ℤ) (hv : Function.Injective v) :
    (∀ α : Fin 6 → 𝕋, ∃ t c : 𝕋, ∀ i, ‖α i + v i • t - c‖ ≤ 9 / 34) ∨
      ∃ P ∈ ({![0, 1, 2, 3, 4, 5], ![0, 1, 2, 4, 5, 6], ![0, 1, 2, 3, 4, 6], ![0, 1, 2, 3, 4, 7]} :
        Set (Fin 6 → ℤ)), ∃ σ : Equiv.Perm (Fin 6), ∃ a b : ℤ, ∀ i, v (σ i) = a + b * P i := by
  refine (classify hv).imp id ?_
  rintro ⟨P, hP, σ, a, b, h⟩
  refine ⟨fun i => nth P i, ?_, σ, a, b, h⟩
  simp only [specials, List.mem_cons, List.not_mem_nil, or_false] at hP
  simp only [mem_insert_iff, mem_singleton_iff]
  rcases hP with rfl | rfl | rfl | rfl
  · left; decide
  · right; left; decide
  · right; right; left; decide
  · right; right; right; decide

/-! ### Theorem 1.3: non-collinear sets -/

-- The minima of `k Γ` over the non-collinear sets of `k` integer vectors of any length.
example : IsLeast {x : ℝ | ∃ (r : ℕ) (V : Finset (Fin r → ℤ)), V.card = 3 ∧
    ¬Collinear ℝ ((fun (u : Fin r → ℤ) j => (u j : ℝ)) '' (V : Set (Fin r → ℤ))) ∧
    x = ((3 : ℕ) : ℝ) * ⨅ α : V → 𝕋, ⨆ p : 𝕋 × (Fin r → 𝕋), ⨅ v : V,
      ‖p.1 + α v + ∑ j, v.1 j • p.2 j‖} (3 / 2) := isLeast_noncollinear_three
example : IsLeast {x : ℝ | ∃ (r : ℕ) (V : Finset (Fin r → ℤ)), V.card = 4 ∧
    ¬Collinear ℝ ((fun (u : Fin r → ℤ) j => (u j : ℝ)) '' (V : Set (Fin r → ℤ))) ∧
    x = ((4 : ℕ) : ℝ) * ⨅ α : V → 𝕋, ⨆ p : 𝕋 × (Fin r → 𝕋), ⨅ v : V,
      ‖p.1 + α v + ∑ j, v.1 j • p.2 j‖} (3 / 2) := isLeast_noncollinear_four
example : IsLeast {x : ℝ | ∃ (r : ℕ) (V : Finset (Fin r → ℤ)), V.card = 5 ∧
    ¬Collinear ℝ ((fun (u : Fin r → ℤ) j => (u j : ℝ)) '' (V : Set (Fin r → ℤ))) ∧
    x = ((5 : ℕ) : ℝ) * ⨅ α : V → 𝕋, ⨆ p : 𝕋 × (Fin r → 𝕋), ⨅ v : V,
      ‖p.1 + α v + ∑ j, v.1 j • p.2 j‖} (25 / 16) := isLeast_noncollinear_five
example : IsLeast {x : ℝ | ∃ (r : ℕ) (V : Finset (Fin r → ℤ)), V.card = 6 ∧
    ¬Collinear ℝ ((fun (u : Fin r → ℤ) j => (u j : ℝ)) '' (V : Set (Fin r → ℤ))) ∧
    x = ((6 : ℕ) : ℝ) * ⨅ α : V → 𝕋, ⨆ p : 𝕋 × (Fin r → 𝕋), ⨅ v : V,
      ‖p.1 + α v + ∑ j, v.1 j • p.2 j‖} (3 / 2) := isLeast_noncollinear_six

-- Every non-collinear triple has the value `3/2`.

example (r : ℕ) (V : Finset (Fin r → ℤ)) (hV : V.card = 3)
    (h : ¬Collinear ℝ ((fun (u : Fin r → ℤ) j => (u j : ℝ)) '' (V : Set (Fin r → ℤ)))) :
    3 * (⨅ α : V → 𝕋, ⨆ p : 𝕋 × (Fin r → 𝕋), ⨅ v : V, ‖p.1 + α v + ∑ j, v.1 j • p.2 j‖) = 3 / 2 :=
  noncollinear_three hV h

/-! ### Theorem 1.4 (i): real and integer speeds -/

-- For fixed phases, with the supremum over all times `t ≥ 0`.
example (k : ℕ) (α : Fin k → 𝕋) :
    sInf {x : ℝ | ∃ v : Fin k → ℝ, (∀ i, 0 < v i) ∧ Function.Injective v ∧
        x = ⨆ t : Ici (0 : ℝ), ⨅ i, ‖((v i * t : ℝ) : 𝕋) + α i‖} =
      sInf {x : ℝ | ∃ w : Fin k → ℕ, (∀ i, 0 < w i) ∧ Function.Injective w ∧
        x = ⨆ t : Ici (0 : ℝ), ⨅ i, ‖(((w i : ℝ) * t : ℝ) : 𝕋) + α i‖} :=
  sInf_real_eq_sInf_nat α

-- With a free shift: `a_k` is also the infimum over distinct real speeds and real time.
example (k : ℕ) (hk : 1 ≤ k) :
    IsGLB {x : ℝ | ∃ v : Fin k → ℝ, Function.Injective v ∧
        x = k * ⨅ α : Fin k → 𝕋, ⨆ p : 𝕋 × ℝ, ⨅ i, ‖p.1 + α i + ((v i * p.2 : ℝ) : 𝕋)‖}
      (⨅ V : {V : Finset ℤ // V.card = k},
        (k : ℝ) * ⨅ α : V.1 → 𝕋, ⨆ p : 𝕋 × 𝕋, ⨅ v : V.1, ‖p.1 + α v + v.1 • p.2‖) :=
  isGLB_real hk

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

/-! ### Explicit phases and grids -/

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
        ‖p.1 + α v + ∑ j, v.1 j • p.2 j‖) = 3 / 2 := by
  have h := grid23
  rw [grid_three_eq] at h
  exact h
