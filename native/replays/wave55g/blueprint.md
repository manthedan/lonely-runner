# Wave 55G · Coprime inputs and the second Wave 52A review

## Scope of the Opus reviews

Claude Opus 5.6 (xhigh, 54G and 54G2) reviewed the following local inputs.

1. THM_SHORT_SPAN_INPUT uses the one-label inverse theorem in short-span §1 and its slopes, dilate and paths arguments. THM_CUBIC_CONDITIONING uses polynomial-height/conditioning.md §§2–3. The reviewer reports that Conditioning.lean checked under Lean 4.34.0 with only standard axioms. The prose interfaces remain AI-audited. Both cards have empty dependency lists.
2. THM_TORUS_THIN uses THM_VOLUME_ANCHOR in the thin-line argument. The common-start corollary THM_TORUS_COMMON uses both, plus THM_GAIN55 and THM_W55G_SCALE_MASS. The Lean-verified measure exceeds 10^−14 at clearance 0.5275/k > 0.51/k. The packing argument deletes negligible retained mass by scale-mass §§1–2 and uses §3 equation (6) with gcd marks indicating retained centers. The new card covers only §§1–3.
3. Wave 38B Steps 10–12 checked the polynomial-height proof and its interfaces. Step 10 covers pivot recursion and denominators, Step 11 concentration, truncation and CRT transfer, Step 12 cubic algebra and Fejér smoothing. Its dependency note predates Wave 51's edge restoration. THM_DISPLACEMENT was reviewed in Wave 36A. With the present promotions no unaudited local file input remains on that route. For zero rational mass use the direct alternative in remainder.md with W=V and conditioning event of probability one, bypassing the optional short-relations corollary. Koukoulopoulos–Maynard–Yang Theorem 2 remains an external input. Wave 38B checked its use and did not reprove it.

## Green–Walker Lemma 2.1 in the form used by scale-mass §1

1. **Kernel bound.** Put q=5/2, p=5/3 and let x,y be nonnegative unit ℓᵖ vectors of finite support, extended by zero. Suppose a probability array satisfies μ(i,j) ≤ C λ^|i−j| x_i y_j, with C ≤ 1 and 0 < λ ≤ 4/5. Each shifted product sum is ≤ 1 by Hölder and ||y||_q ≤ ||y||_p. Thus 1 ≤ C(1+λ)/(1−λ) ≤ 9C. The penalty C=1000^(−1/q) is impossible since 9⁵ < 1000². For the prime kernel, θ/q=9/25 and (5/4)^25 ≤ 2^9. If y in the paper's cutoff notation is positive and the exponential correction applies, the prime exceeds 20 and division by e still leaves a base greater than two.

2. **Concentration.** Take C=1 and k maximizing x_k y_k. Put δ=1−(x_k y_k)^(1/6). The diagonal sum is ≤ (1−δ) times the sum of (x_i y_i)^(5/6), hence ≤ 1−δ by Cauchy. Each vector has p-mass off k at most 1−(1−δ)^10 ≤ 10δ. Each nonzero shift has at least one index off k, so Hölder bounds its sum by twice T=(10δ)^(3/5). Thus δ ≤ 4λT/(1−λ). For λ ≤ 1/6250 this gives δ² ≤ 5⁵·10³ λ⁵ (also valid at δ=0), whence δ ≤ 1/6250 and T=O(λ^(3/2)).

3. **Two-step tail.** In |i−k|+|j−k| ≥ 2, pairs with both indices off k have total mass ≤ 9T² by the shifted bound on the two tails. Pairs touching k require a shift of at least two, costing ≤ 4λ²T/(1−λ). This gives O(λ³), extending to larger λ by the trivial mass bound one. With x_i=α_i^(3/5) and y_j=β_j^(3/5), the error is O(prime^(−27/25)), summable as required.

## Wave 52A

Claude Sonnet 5.6 (xhigh) independently conducted a blind second audit after the Opus review in Wave 53A. All five cards become DOUBLE_AUDITED. In the window test all stationary starts are zero and mover starts are strictly within 1/q of their E1–E4 centers. In E4 the residue signs η, η′ give ηq/3 and η′q/6, and ρ is the common orientation giving centers ρη/3 and −ρη′/6.

The replay checks the frozen Wave 52A manifest, reruns the finite grids and checks the reported groups (2,7,4,7), four second-digit cases, both exact directions and all four half-grid templates. It also checks the rational inequalities above. The historical Lean run is recorded separately from this Python replay.
