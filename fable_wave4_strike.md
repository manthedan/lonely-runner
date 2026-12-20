# Wave 4B strike report (Claude Fable 5.2, 2026-12-20)

Scope: complete proofs with exact constants, each checked by exact or brute-force computation. Nothing in the workspace was edited. All scripts ran in `/tmp/w4b` and are reproduced verbatim in the appendix, because `/tmp` may be cleared.

## 0. Executive summary

**Target 1 is not solved.** Fixed-linear-height stability past `2.001N` remains open. What I can hand over for Target 1 is a set of exact, height-uniform lemmas and one new exact law that is special to heights below `3N`. Targets 2 and 3 each produced a complete theorem.

| # | Result | Target | Status |
| --- | --- | --- | --- |
| A | **Hybrid lcm-lifting theorem.** For `G ⊂ g[m]`, `m ≤ N−2`, and arbitrary `R`: `p_N(G ∪ R) ≥ c_*(m,N)·(1 − (2/N)·Σ_r (1 + η_r))` with `η_r = min{N·gcd(g,r)/(2g), N·m·gcd(g,r)/r}` and `c_*(m,N) = min{(N−m)/(4N), (N−m)²/(8Nm)}` | 2 | **Proved**, all `N ≥ 3`. 24 instances and 780 `(N,m)` pairs checked, 0 violations |
| A′ | Exact fibre-average law `(1/g)·Σ_j 1_{A_r}(t + j/g) = (1/L)·#{k : \|r′gt − k\| < L/N}` | 2 | **Proved**. 4000 exact rational tests, 0 mismatches |
| B | **Top-layer mediant law.** If `max V < 3N` and `q, q′` are coprime in `(max V/3, N)` with `q + q′ ≥ N` and `q, q′, q+q′ ∉ V`, then the Farey gap between them carries uncovered measure `≥ (2N − q − q′)/(2Nqq′)`, with equality iff `2q, 2q′ ∈ V` | 1 | **Proved**, all `N ≥ 2`. 542 gaps checked exactly, 0 violations, equality characterisation confirmed in all 42 equality cases |
| B0 | Gap localisation, quantitative skeleton forcing, robust residue criterion (all uniform in the height `C`) | 1 | **Proved**. 300 random sets, 0 violations |
| C | **First-lobe sign law.** For a 3-term relation with coefficients `a_1 ≤ a_2 ≤ a_3`, `a_1+a_2+a_3 ≤ N`: `K_3 = Q(a)/(N²a_1a_2a_3) − 8/N³` with `Q = 4a_1a_2 − ((a_1+a_2−a_3)_+)²`, and `K_3 > 0` unless `a_3 ≥ a_1 + a_2` and `a_3 ≥ N/2` | 3 | **Proved**. Exhaustive check for `N = 20, 50, 97, 200` (249,059 coefficient triples) |
| D | **Dedekind cover inequality.** Every closed cover chain satisfies `Σ d_i + N²λ′² ≤ 6m − 1 + Δ`, with `Δ ≥ 0` the tangency defect | 3 | **Proved modulo two imported classical facts** (the sum rule and `\|12·s(p,d)\| ≤ (d−1)(d−2)/d`). 16 real cover chains checked exactly |

**Diagnostic verdicts.**

1. **The signed triple kernel does not cancel on critical-line witnesses.** Below coefficient height `N/3` every relation has `K_3 > 0`, and `K_3 ≥ (1 − 8a_3/(3N))·w(a)` where `w` is the unsigned weight. On the shifted interval `100N + [N]` the exact signed triple sum is `1.374, 2.125, 2.716` at `N = 30, 60, 100` against unsigned `1.389, 2.136, 2.718`: the negative lobe carries `0.3–0.6%` of the mass. The signed sum grows like `(12/π²)·ln N`. Idea 2's "sign artefact" hypothesis is **false for `H < N/3`**; cancellation is only available at `H ≳ N/2`.
2. **The third cumulant does not see covering.** At `N = 100` the miss probability of `M + [N]` is `0.1187` for `M = 464, 703, 10000` while the signed triple sum takes the values `7.35, 5.36, 2.72`. The true cover `[N−1]` has `53.2`.
3. **The Rademacher–Dedekind rule gives no robust obstruction.** Theorem D exists, but it is the summed per-link cover condition rewritten through the identity. On real covers the bias is `0` (`[N−1]`, `2[N]`) or negligible (`3[N]`: `β = −1.33, 2.67, −5.33, 9.33` against `Δ ≈ m/3`). Idea 1 is demoted.
4. **Falsification search for Target 1** (`N`-subsets of `[3N]` and `[4N]` at distance `≥ 0.3N` from every `g[N]`): the smallest miss found is `0.0016, 0.0019, 0.00024, 0.0034, 0.0046` at `N = 16, 24, 32, 48, 64`. I see no decay to zero, but the search is heuristic and `N = 32` is an outlier. Every winner has zero "bad pairs" for Theorem B and at most one element above `2N`.

## 1. Conventions

`N ≥ 2` is an integer. `𝕋 = ℝ/ℤ` with Lebesgue measure `λ`. `‖x‖` is the distance to the nearest integer. For a positive integer `v`, `A_v = {t ∈ 𝕋 : ‖vt‖ < 1/N}` (open). For a finite set `V` of positive integers, `U_V = 𝕋 ∖ ⋃_{v∈V} A_v` and `p_N(V) = λ(U_V)`. `[m] = {1,…,m}` and `g[m] = {g, 2g, …, mg}`. `D(V)` is the set of divisors of elements of `V`, and `v_q = min{v ∈ V : q | v}` for `q ∈ D(V)`.

Every theorem below is an inequality valid for each individual `N`. None is asymptotic, so the exact small-`N` covers (`[N−1]`, `[N]`, the `N = 12` example of Wave 1A) cannot contradict them: on those sets the bounds are simply `≤ 0`.

---

## 2. Target 2: the hybrid lcm-lifting theorem

### 2.1 Statements

**Lemma A1 (fibre average).** Let `g, r ≥ 1`, `d = gcd(g,r)`, `L = g/d`, `r′ = r/d`. For every real `t`,

`h_{g,r}(t) := (1/g)·Σ_{j=0}^{g−1} 1_{A_r}(t + j/g) = (1/L)·#{k ∈ ℤ : |r′·g·t − k| < L/N}`.

Consequently `|h_{g,r}(t) − 2/N| ≤ 1/L` for every `t`.

**Lemma A2 (averaging).** If `f` is bounded, measurable and `1/g`-periodic on `𝕋`, then `∫ f·1_{A_r} = ∫ f·h_{g,r}`.

**Theorem A (general form).** Let `G, R` be finite sets of positive integers and let `g ≥ 1` divide every element of `G`. Let `E ⊂ U_G` be measurable and invariant under `t ↦ t + 1/g`. Then

`p_N(G ∪ R) ≥ λ(E) − Σ_{r∈R} ∫_E h_{g,r} ≥ λ(E)·(1 − Σ_{r∈R} (2/N + gcd(g,r)/g))`.

With `E = U_G`: `p_N(G ∪ R) ≥ p_N(G)·(1 − 2|R|/N − Σ_{r∈R} gcd(g,r)/g)`.

**Theorem A′ (two-regime form).** In the setting of Theorem A, let `E_0 ⊂ U_{G/g}` be a union of `J` pairwise disjoint arcs of total length `|E_0| > 0`, where `G/g = {v/g : v ∈ G}`. Then

`p_N(G ∪ R) ≥ |E_0|·(1 − (2/N)·Σ_{r∈R} (1 + η_r))`, `η_r = min{ N·gcd(g,r)/(2g), J·gcd(g,r)/(|E_0|·r) }`.

**Lemma A6.** `Σ_{q=1}^{Q} φ(q)/q ≥ (Q+1)/2` for every integer `Q ≥ 1`.

**Lemma A7 (explicit miss arcs of a grid).** Let `1 ≤ m < N`. For integers `1 ≤ q ≤ m` with `q < N − m` and `0 ≤ a < q`, `gcd(a,q) = 1`, put

`I_{a,q} = [a/q + 1/(Nq), a/q + (N−q)/(Nqm)]`, of length `(N − q − m)/(Nqm) > 0`.

Then `I_{a,q} ⊂ U_{[m]}`, and distinct pairs `(a,q)` give disjoint arcs of `𝕋`.

**Corollary A8 (explicit hybrid theorem).** Let `N ≥ 3`, `1 ≤ m ≤ N−2`, `g ≥ 1`, `G ⊂ g[m]` an arbitrary subset, and `R` an arbitrary finite set of positive integers. Put `η_r = min{N·gcd(g,r)/(2g), N·m·gcd(g,r)/r}` and `c_*(m,N) = min{(N−m)/(4N), (N−m)²/(8Nm)}`. If `Σ_{r∈R}(1 + η_r) ≤ N/2` then

`p_N(G ∪ R) ≥ c_*(m,N)·(1 − (2/N)·Σ_{r∈R} (1 + η_r))`.

With `θ = m/N`: `c_* = (1−θ)²/(8θ)` for `θ ≥ 1/3` and `(1−θ)/4` for `θ ≤ 1/3`.

**Corollary A9 (grid majority).** In the setting of A8 let `0 < κ ≤ 1/2` and `|R| ≤ (1/2 − κ)N`. Call `r` *κ-resonant* if both `g/gcd(g,r) < N/(2κ)` and `r/gcd(g,r) < Nm/κ`. If no element of `R` is κ-resonant, then

`p_N(G ∪ R) ≥ κ(1 + 2κ)·c_*(m,N)`.

There is no condition on the height, the additive structure or the multiplicative structure of `R` beyond non-resonance, and none on which subset of `g[m]` is taken. The resonant speeds are exactly those with `r/g = r′/L`, `L < N/(2κ)`, `r′ < Nm/κ`: fewer than `N²m/(2κ²)` rationals, whatever `g` is.

**Corollary A10 (chain rule).** For any ordering `v_1, …, v_k` of `V`, with `g_i = gcd(v_1,…,v_i)`:

`p_N(V) ≥ (1 − 2/N)·Π_{i=2}^{k} (1 − 2/N − g_i/g_{i−1})_+`.

**Corollary A11 (resonance weight, the rigorous form of helium's `α_G(r) = 1 + O(N²/r)`).** Let `U = U_{[m]}`, a union of `J_m` arcs, where `J_m ≤ m²` is the number of ordered coprime pairs `(q,q′)` with `q, q′ ≤ m < q + q′ < N`. For every `r ≥ 1`:

`| λ(A_r ∩ U) − (2/N)·p_N([m]) | ≤ 2J_m/(N·r)`, that is `|α_{[m]}(r) − 1| ≤ J_m/(p_N([m])·r)`.

**Corollary A12 (arbitrary `G ⊂ gℤ`, conditional on an imported bound).** `FRONTIER_INDEX.md` records as Lean-verified (`gain55`) that every set `W` of `k ≥ 2` positive integers has `λ{t : ‖wt‖ ≥ 211/(400k) for all w ∈ W} > 10⁻¹⁴`. I have not re-audited that export. Granting it: if `G ⊂ gℤ` with `2 ≤ |G| ≤ 211N/400`, then `p_N(G ∪ R) ≥ 10⁻¹⁴·(1 − 2|R|/N − Σ_{r∈R} gcd(g,r)/g)` for every finite `R`. Here `G` has no height or structure restriction at all.

### 2.2 Proofs

**Proof of Lemma A1.** `r(t + j/g) = rt + r′j/L`. The map `ℤ/g → ℤ/L`, `j ↦ r′j mod L`, is a surjective homomorphism because `gcd(r′, L) = 1`, so each residue is attained exactly `d` times. Hence `h_{g,r}(t) = (1/L)·Σ_{i=0}^{L−1} 1[‖rt + i/L‖ < 1/N]`.

For real `x`, `‖x‖ < 1/N` holds iff some integer `n` has `|x − n| < 1/N`, and `n` is then unique: two such integers would be less than `2/N ≤ 1` apart. So the sum counts pairs `(i,n) ∈ {0,…,L−1} × ℤ` with `|rt + i/L − n| < 1/N`, that is `|Lrt − (nL − i)| < L/N`. The map `(i,n) ↦ nL − i` is a bijection onto `ℤ`, and `Lr = r′g`. This gives the formula.

An open interval of length `ℓ` contains at least `⌈ℓ⌉ − 1 ≥ ℓ − 1` and at most `⌈ℓ⌉ ≤ ℓ + 1` integers. With `ℓ = 2L/N` the count divided by `L` lies in `[2/N − 1/L, 2/N + 1/L]`. ∎

**Proof of Lemma A2.** For each `j`, translation invariance of `λ` and periodicity of `f` give `∫ f(t)·1_{A_r}(t) dt = ∫ f(t + j/g)·1_{A_r}(t + j/g) dt = ∫ f(t)·1_{A_r}(t + j/g) dt`. Average over `j = 0,…,g−1`. ∎

**Proof of Theorem A.** Pointwise, `1_{U_{G∪R}} = 1_{U_G}·Π_{r∈R}(1 − 1_{A_r})`. The product `P` takes values in `{0,1}` and `P ≥ 1 − Σ_r 1_{A_r}`. Since `1_{U_G} ≥ 1_E ≥ 0` and `P ≥ 0`: `1_{U_G}·P ≥ 1_E·P ≥ 1_E·(1 − Σ_r 1_{A_r})`. Integrate and apply Lemma A2 with `f = 1_E` to each term. The second inequality is `h_{g,r} ≤ 2/N + 1/L = 2/N + gcd(g,r)/g` from Lemma A1. Finally `U_G` is itself `1/g`-periodic, because `g | v` makes `A_v` invariant under `t ↦ t + 1/g`. ∎

**Proof of Theorem A′.** Put `Φ_L(y) = (1/L)·#{k ∈ ℤ : |y − k| < L/N}`. It is non-negative, 1-periodic, bounded by `2/N + 1/L`, and `∫_0^1 Φ_L = (1/L)·λ{y ∈ ℝ : |y| < L/N} = 2/N`. By Lemma A1, `h_{g,r}(t) = Φ_L(r′·gt)`.

Let `E = {t : gt mod 1 ∈ E_0}`. It is `1/g`-periodic, and `E ⊂ U_G` because `vt = (v/g)(gt)` for `v ∈ G`. The map `t ↦ gt mod 1` preserves `λ`, so `λ(E) = |E_0|` and `∫_E h_{g,r} = ∫_{E_0} Φ_L(r′s) ds`.

*First bound.* `∫_{E_0} Φ_L(r′s) ds ≤ |E_0|·(2/N + 1/L)`.

*Second bound.* For an arc `I` of length `ℓ ≤ 1`, the substitution `y = r′s` gives `∫_I Φ_L(r′s) ds = (1/r′)·∫_{r′I} Φ_L`, and `r′I` is an interval of length `r′ℓ`, contained in an interval of integer length `⌈r′ℓ⌉ ≤ r′ℓ + 1`. A 1-periodic non-negative function integrates to `n·(2/N)` over an interval of integer length `n`. So `∫_I Φ_L(r′s) ds ≤ (2/N)(ℓ + 1/r′)`. Summing over the `J` arcs: `∫_{E_0} Φ_L(r′s) ds ≤ (2/N)(|E_0| + J/r′)`.

Taking the smaller bound, `∫_E h_{g,r} ≤ (2/N)·|E_0|·(1 + min{N/(2L), J/(|E_0| r′)})`, and `1/L = gcd(g,r)/g`, `1/r′ = gcd(g,r)/r`. Insert into Theorem A. ∎

**Proof of Lemma A6.** `Σ_{q≤Q} φ(q)·⌊Q/q⌋ = Σ_{n≤Q} Σ_{q|n} φ(q) = Σ_{n≤Q} n = Q(Q+1)/2`. Since `⌊Q/q⌋ ≤ Q/q`, `Q·Σ_{q≤Q} φ(q)/q ≥ Q(Q+1)/2`. ∎

**Proof of Lemma A7.** *Membership.* Let `t = a/q + s` with `1/(Nq) ≤ s ≤ (N−q)/(Nqm)` and let `1 ≤ j ≤ m`.

If `q | j`, write `j = iq` with `1 ≤ i ≤ m/q`. Then `jt ≡ iqs (mod 1)`, and `1/N ≤ qs ≤ iqs ≤ (m/q)·q·(N−q)/(Nqm) = 1/q − 1/N ≤ 1 − 1/N`. So `‖jt‖ ≥ 1/N`.

If `q ∤ j`, then `ja/q ∉ ℤ` because `gcd(a,q) = 1`, so `‖ja/q‖ ≥ 1/q`. Also `0 ≤ js ≤ ms ≤ (N−q)/(Nq) = 1/q − 1/N`. So `‖jt‖ ≥ 1/q − (1/q − 1/N) = 1/N`.

*Disjointness.* Each `I_{a,q}` lies in the open arc `(a/q, a/q + 1/(qm))`, because `(N−q)/(Nqm) < 1/(qm)`. Suppose `t` lies in `I_{a,q} ∩ I_{b,r}` with `(a,q) ≠ (b,r)`. Lift to `ℝ`: `a/q < t < a/q + 1/(qm)` and `β < t < β + 1/(rm)` where `β = b/r + n` for an integer `n`. The two reduced fractions are different points of `𝕋`, so `β ≠ a/q`; by symmetry assume `a/q < β`. Then `0 < β − a/q < 1/(qm)`. But `β − a/q` is a non-zero integer multiple of `1/(qr)`, hence at least `1/(qr) ≥ 1/(qm)`. Contradiction. ∎

**Proof of Corollary A8.** Let `Q = min(m, ⌊(N−m)/2⌋)`; `Q ≥ 1` because `m ≥ 1` and `N − m ≥ 2`. Let `E_0 = ⊔_{q≤Q} ⊔_a I_{a,q}`. Every `q ≤ Q` has `q ≤ (N−m)/2 < N − m`, so Lemma A7 applies: `E_0 ⊂ U_{[m]} ⊂ U_{G/g}` (the last inclusion because `G/g ⊂ [m]`), and `E_0` is a disjoint union of `J = Σ_{q≤Q} φ(q)` arcs.

For `q ≤ Q`, `N − q − m ≥ (N−m)/2`, so by Lemma A6
`|E_0| = Σ_{q≤Q} φ(q)(N−q−m)/(Nqm) ≥ ((N−m)/(2Nm))·(Q+1)/2 = (N−m)(Q+1)/(4Nm)`.
Since `Q + 1 > min(m, (N−m)/2)`, `|E_0| > c_*(m,N)`.

Also `J ≤ Q(Q+1)/2`, hence `J/|E_0| ≤ 2NmQ/(N−m) ≤ Nm`. So the `η` of Theorem A′ is at most the `η_r` of the statement, the bracket of Theorem A′ is at least the bracket of the statement, which is `≥ 0` by hypothesis, and `|E_0| ≥ c_*`. ∎

**Proof of Corollary A9.** Non-resonance means `η_r ≤ κ`. Then `1 − (2/N)·|R|·(1+κ) ≥ 1 − (1 − 2κ)(1 + κ) = κ + 2κ²`. ∎

**Proof of Corollary A10.** `p_N({v_1}) = 1 − 2/N`: the `v_1` arcs have length `2/(Nv_1) ≤ 1/v_1` and are disjoint. For `i ≥ 2` apply Theorem A with `G = {v_1,…,v_{i−1}}`, `g = g_{i−1}`, `R = {v_i}`, `E = U_G`, noting `gcd(g_{i−1}, v_i) = g_i`. ∎

**Proof of Corollary A11.** Take `g = 1` in the proof of Theorem A′, so `L = 1`, `r′ = r`, and `Φ_1(rs) = 1_{A_r}(s)`. The upper bound is the second bound there. The same argument with `⌊rℓ⌋ ≥ rℓ − 1` gives `∫_I 1_{A_r} ≥ (2/N)(ℓ − 1/r)`. The components of `U_{[m]}` are the arcs `[a/q + 1/(Nq), a′/q′ − 1/(Nq′)]` over consecutive pairs of the Farey sequence `F_m` with `q + q′ < N`, by Lemma B1 below applied to `V = [m]`; consecutive pairs of `F_m` correspond bijectively to ordered coprime pairs with `q, q′ ≤ m < q + q′`. ∎

### 2.3 What the theorem does and does not say

- **The dilation restriction is removed at relative height `≥ Nm/κ`.** With `g = 1` the theorem covers `[m] ∪ R` for every `R ⊂ [Nm/κ, ∞)` with `|R| ≤ (1/2 − κ)N`. Round 1's Idea 6 needed `g/gcd(g,r) ≥ N`.
- **Some low-height restriction is necessary.** `G = [m]`, `R = {m+1,…,N−1}` with `m > N/2` has `|R| < N/2` and `p_N = 0`. All of `R` is resonant, as it must be.
- **The gap `N ≲ r′ ≲ Nm` is not closed.** Helium's numerics suggest the true threshold for `α_G(r) ≈ 1` is `r ≥ CN` away from small multiples of denominators in `(m, N]`. In grid coordinates `λ(A_r ∩ U_{[m]}) ≤ (2/(Nr))·T(r)`, where `T(r)` counts solutions of `xq + yq′ = r` with `(q,q′)` consecutive in `F_m`, `q + q′ < N`, `x,y ≥ 1`, `Ny > r − q`, `Nx > r − q′`. Per gap the count is `r(N−q−q′)/(Nqq′) + 2/N + θ` with `|θ| ≤ 1`, and the theorem uses only `|θ| ≤ 1`. Cancellation in `Σθ` is a Kloosterman-type statement in the range `r ≈ N²`; for `CN ≤ r ≤ cN²` an elementary lattice count over `(x,y)` should do it. I have not written either.
- **At the 50/50 split** the first-order bound is exactly zero. A second-order (Bonferroni) term under `F_g` is needed. Not done.
- **Two unaligned grids** `7[50] ∪ 11[50]` at `N = 100`: `L = 7`, `|R| = N/2`, all of `R` resonant. The theorem is silent, correctly (it is not a grid-majority set).

### 2.4 Verification (`verA.py`)

```
Lemma1 fibre-average identity: tests 4000 mismatches 0
Lemma5 sum_{q<=Q} phi(q)/q >= (Q+1)/2 for Q<=3000: True
Lemma4: (N,m) pairs checked 780 ; exact p_N([m]) == Farey formula; min exact/c(m,N) = (1.0, 3, 1)
```

The script's labels predate the numbering used here: its `Lemma1`, `Lemma5`, `Lemma4` are Lemmas A1, A6, A7. The third line checks, in exact rational arithmetic for all `2 ≤ N ≤ 40`, `1 ≤ m < N`: every endpoint and midpoint of every `I_{a,q}` is in `U_{[m]}`, the arcs are disjoint, the sweep value of `p_N([m])` equals `Σ (N−q−q′)/(Nqq′)` over coprime `q,q′ ≤ m < q+q′ < N`, and `p_N([m]) ≥ |E_0| ≥ (N−m)(Q+1)/(4Nm)`. The bound is attained at `(N,m) = (3,1)`.

Hybrid instances (exact `p` by sweep; columns are `p_N(G∪R)`, the `E = U_G` bound, the Corollary A8 bound). In each block the first row has random `R`, the second has `R` sharing a large factor with `g` at relative height `≥ 20Nm`, the third has `G` a random subset of the grid.

| `N, g, m, |G|, |R|` | exact `p` | `p(G)(1 − Σ(2/N + d/g))` | A8 bound |
| --- | ---: | ---: | ---: |
| 24, 997, 14, 14, 10 | 0.11172 | 0.04192 | 0.01150 |
| 24, 997, 14, 14, 10 (shared factor, high) | 0.11213 | −1.29 | 0.01150 |
| 24, 997, 14, 11, 10 | 0.17068 | 0.06365 | 0.01150 |
| 30, 3607, 20, 20, 8 | 0.10492 | 0.08448 | 0.01909 |
| 30, 3607, 20, 20, 8 (shared factor, high) | 0.10488 | −0.64 | 0.01898 |
| 24, 1, 14, 14, 8 (`g = 1`, `R ⊂ [2, 40N²m]`) | 0.13338 | −2.05 | 0.02403 |
| 24, 6, 12, 12, 6 | 0.22414 | −0.50 | 0.05821 |
| 30, 2310, 18, 18, 9 | 0.14046 | 0.09972 | 0.02373 |

All 24 instances satisfy both bounds. The rows with a negative middle column are the cases the Round 1 lemma could not reach and the two-regime form does.

---

## 3. Target 1: exact gap laws at fixed linear height

**Not achieved:** stability for `V ⊂ [CN]` at any `C > 2.001`. **Achieved:** three exact lemmas valid at every height, and one exact law that exists only below `3N` and explains why `3` is a natural threshold. The barrier is stated in 3.5.

### 3.1 Statements

**Lemma B1 (gap localisation).** Let `V` be a finite set of positive integers and let `a/q < a′/q′` be reduced fractions with `a′q − aq′ = 1` and `q, q′ < N`. Let `v ∈ V`, `k ∈ ℤ`, `c = k/v`, and suppose the real interval `(c − 1/(Nv), c + 1/(Nv))` meets `(a/q, a′/q′)`. Then `a/q ≤ c ≤ a′/q′`, and exactly one of the following holds:

1. `c = a/q`, and `q | v`;
2. `c = a′/q′`, and `q′ | v`;
3. `c = (xa + ya′)/(xq + yq′)` in lowest terms for coprime integers `x, y ≥ 1`, and `(xq + yq′) | v`.

So `U_V ∩ (a/q, a′/q′)` depends only on the multiples in `V` of `q`, of `q′`, and of the numbers `xq + yq′`.

**Lemma B2 (quantitative skeleton forcing).** Let `H = max(max V, N−1)`. Then

`p_N(V) ≥ (2/N)·Σ_{q=1}^{N−1} (φ(q)/q)·[ (N−q)/H − q/v_q ]_+`,

where the term `q/v_q` is read as `0` when `q ∉ D(V)`. In particular each `q < N` with no multiple in `V` costs `2φ(q)(N−q)/(NqH)`.

**Theorem B (top-layer mediant law).** Let `V` be a finite set of positive integers with `H := max V < 3N`. Let `q, q′` be coprime integers with `H/3 < q, q′ < N` and `q + q′ ≥ N`, and let `a/q < a′/q′` be the unique pair in `[0,1]` with `0 ≤ a < q` and `a′q − aq′ = 1`. If `q ∉ V`, `q′ ∉ V` and `q + q′ ∉ V`, then

`λ(U_V ∩ (a/q, a′/q′)) ≥ (2N − q − q′)/(2Nqq′) > 0`,

with equality if and only if `2q ∈ V` and `2q′ ∈ V`.

**Corollary B3 (sum-closure inequality).** Let `max V = H < 3N` and let `𝒫_N(V)` be the set of ordered coprime pairs `(q,q′)` with `H/3 < q,q′ < N`, `q + q′ ≥ N` and `q, q′, q+q′ ∉ V`. Then

`p_N(V) ≥ Σ_{(q,q′) ∈ 𝒫_N(V)} (2N − q − q′)/(2Nqq′)`.

If `H ≥ 3N/2` the condition `q + q′ ≥ N` is automatic.

**Corollary B4 (robust form).** Let `max V ≤ H < 3N`, `p_N(V) ≤ ε`, `0 < η < 1`, and `A = {q ∈ ℤ : H/3 < q ≤ (1−η)N} ∖ V`. Then:

1. at most `εN²/η` ordered coprime pairs `(q,q′) ∈ A²` with `q + q′ ≥ N` have `q + q′ ∉ V`;
2. for every `K ≥ 1`, all but `εN²/(ηK)` of the integers having at least `K` such representations lie in `V`. With `K = κN` the exceptional set has at most `εN/(ηκ)` elements.

In words: the part of the top layer missing from `V` is closed under coprime sums into `V`.

**Proposition B5 (robust residue criterion, every height).** Let `max V ≤ CN`.

1. *(Exact.)* For `N < M < 2N` and `b` coprime to `M`: `b/M ∈ ⋃_v A_v` iff some `v ∈ V` has `v ≡ 0` or `v ≡ ±b⁻¹ (mod M)`.
2. *(Robust.)* Let `ℬ` be the set of pairs `(M,b)` with `N < M < 2N/(1 + C/8)`, `b ∈ (ℤ/M)^×`, such that no `v ∈ V` is `≡ 0, ±b⁻¹ (mod M)`. Then `p_N(V) ≥ |ℬ|/(4N²)`.

Theorem B is the case `M = q + q′` of part 1 with the sharp constant: there `q ≡ b⁻¹` and `q′ ≡ −b⁻¹ (mod M)` for `b = a + a′`.

### 3.2 Proofs

**Proof of Lemma B1.** Write `c = b/r` in lowest terms; `r | v`. Suppose `c < a/q`. The arc meets the gap only if `c + 1/(Nv) > a/q`, so `a/q − c < 1/(Nv) ≤ 1/(Nr)`. But `a/q − b/r = (ar − bq)/(qr) ≥ 1/(qr) > 1/(Nr)` because `q < N`. Contradiction. The case `c > a′/q′` is symmetric, using `q′ < N`. So `a/q ≤ c ≤ a′/q′`.

If `c = a/q` then `r = q` divides `v`; likewise for `a′/q′`. Otherwise `c` is strictly inside. Because `a′q − aq′ = 1`, the vectors `(q,a)`, `(q′,a′)` form a basis of `ℤ²`, so `(r,b) = x(q,a) + y(q′,a′)` with integers `x, y`. Then `qb − ar = y(qa′ − aq′) = y` and `ra′ − bq′ = x`. Both are positive because `a/q < b/r < a′/q′`. `gcd(x,y) = 1` because `(r,b)` is primitive, and `r = xq + yq′` divides `v`. ∎

**Proof of Lemma B2.** Fix `q < N` and reduced `a/q`, and let `a′/q′` be its successor in the Farey sequence `F_{N−1}` (cyclically). Then `a′q − aq′ = 1` and `q′ ≤ N−1`. Let `ρ = 1/(Nv_q)` if `q ∈ D(V)` and `ρ = 0` otherwise. I claim every `t = a/q + s` with `ρ ≤ s < (N−q)/(NqH)` is uncovered.

First, `t` is in the gap: `(N−q)/(NqH) ≤ 1/(qq′)` is `q′(N−q) ≤ NH`, true since `q′(N−q) ≤ (N−1)² ≤ N(N−1) ≤ NH`.

By Lemma B1 an arc containing `t` has centre `c` in the closed gap. If `c = a/q` its radius is `1/(Nv)` for a multiple `v ∈ V` of `q`, so at most `ρ`, and `s ≥ ρ` puts `t` outside the open arc. Otherwise `c = b/r` with `r = xq + yq′`, `x ≥ 0`, `y ≥ 1` (the right endpoint is `x = 0, y = 1`), `c − a/q = y/(qr) ≥ 1/(qr)`, radius `1/(Nv) ≤ 1/(Nr)`, and `r ≤ v ≤ H`. Covering `t` needs `c − t < 1/(Nr)`, that is `s > (1/r)(1/q − 1/N) ≥ (N−q)/(NqH)`. Contradiction.

The mirror statement holds to the left of `a/q`. For each `a/q` this gives two sets of length `[(N−q)/(NqH) − ρ]_+`. Sets in different gaps are disjoint. Within one gap `(a/q, a′/q′)` the right set of `a/q` and the left set of `a′/q′` have total length at most `(N−q)/(NqH) + (N−q′)/(Nq′H)`, which is `≤ 1/(qq′)` iff `N(q+q′) − 2qq′ ≤ NH`. On `1 ≤ q,q′ ≤ N−1` the left side is bilinear with maximum `N² − 2N + 2` at the corners `(1, N−1)` and `(N−1, 1)`, and `N² − 2N + 2 ≤ N(N−1) ≤ NH` for `N ≥ 2`. So they do not overlap. Summing over the `φ(q)` values of `a` and over `q` gives the bound, since `ρ·Nq = q/v_q`. ∎

**Proof of Theorem B.** *The gap.* `a ≡ −q′⁻¹ (mod q)` and `a′ = (1 + aq′)/q` are the unique solution with `0 ≤ a < q`, and `0 < a′ ≤ q′`. Any reduced fraction strictly between has denominator `xq + yq′ ≥ q + q′ ≥ N`, so `a/q, a′/q′` are consecutive in `F_{N−1}`. Distinct ordered pairs give distinct, hence disjoint, gaps.

*Which arcs meet the gap.* By Lemma B1 there are three kinds.

- Centre `a/q`: `q | v` and `v ≤ H < 3q`, so `v ∈ {q, 2q}`. Since `q ∉ V`, only `v = 2q` is possible, with radius `1/(2Nq)`.
- Centre `a′/q′`: likewise only `v = 2q′`, radius `1/(2Nq′)`.
- Interior centre with `(x,y)`: if `(x,y) ≠ (1,1)` then `xq + yq′ ≥ min(2q + q′, q + 2q′) > H`, but `xq + yq′` divides `v ≤ H`. Impossible. If `(x,y) = (1,1)` then `(q+q′) | v` and `v ≤ H < (3/2)(q+q′)` because `q + q′ > 2H/3`; so `v = q + q′`, which is not in `V`.

*Measure.* The covered part of the gap lies in `(a/q, a/q + 1/(2Nq)) ∪ (a′/q′ − 1/(2Nq′), a′/q′)`, of total length at most `(q+q′)/(2Nqq′)`. The gap has length `1/(qq′)` and `q + q′ < 2N`. So the uncovered length is at least `1/(qq′) − (q+q′)/(2Nqq′) = (2N − q − q′)/(2Nqq′) > 0`. The two possible arcs are disjoint (their total length is less than the gap), so equality holds iff both are present. ∎

**Proof of Corollary B3.** Sum Theorem B over `𝒫_N(V)`; the gaps are pairwise disjoint. If `H ≥ 3N/2` then `q + q′ > 2H/3 ≥ N`. ∎

**Proof of Corollary B4.** For `q, q′ ≤ (1−η)N`: `(2N − q − q′)/(2Nqq′) ≥ 2ηN/(2N·N²) = η/N²`. Part 1 follows from B3 applied with `H` replaced by `max V ≤ H` (the layer `(H/3, N)` only shrinks). For part 2, an integer `n ∉ V` with `K` representations contributes `K` pairs to part 1. ∎

**Proof of Proposition B5.** *Part 1.* `‖vb/M‖ = |k|/M` where `k ≡ vb (mod M)`, `|k| ≤ M/2`. This is `< 1/N` iff `|k| < M/N < 2`, i.e. `k ∈ {0, ±1}`, i.e. `v ≡ 0, ±b⁻¹`.

*Part 2.* Let `(M,b) ∈ ℬ` and `|s| ≤ 1/(8N²)`. If some `v ∈ V` had `‖v(b/M + s)‖ < 1/N`, then `‖vb/M‖ < 1/N + CN/(8N²) = (1 + C/8)/N`, so `|k| < M(1 + C/8)/N < 2` and `v ≡ 0, ±b⁻¹`. Contradiction. So the window `[b/M − 1/(8N²), b/M + 1/(8N²)]` is uncovered. Two distinct reduced fractions with denominators below `2N` are more than `1/(4N²)` apart, so the windows are disjoint, each of length `1/(4N²)`. ∎

### 3.3 Verification

`verB.py` (exact rationals; `8 ≤ N ≤ 22`; `H ∈ {⌊3N/2⌋, 2N, ⌊5N/2⌋, 3N−4, 3N−1}`; random sets, perturbed `2[N]`, perturbed `[N−1]`, and sets inside `[N, H]`):

```
sets 444 with nonempty bad-pair family 118 ; gaps checked 542 ; equality cases 42 ; violations 0 ; global-sum violations 0
```

Each of the 542 gaps was measured exactly; the inequality held, and equality occurred exactly when `2q, 2q′ ∈ V`. The global bound of B3 held on all 118 sets where it is non-trivial.

`verF.py` (exact rationals; `4 ≤ N ≤ 18`; `C ∈ {1.5, 2, 3, 4.5}`):

```
random sets: 300 | LemmaB2 nontrivial 259 violations 0 | B5 pointwise mismatches 0 | B5 robust nontrivial 179 violations 0
```

### 3.4 Falsification search

`search2.py` runs simulated annealing over `N`-subsets of `[CN]` constrained to stay at edit distance `≥ 0.3N` from each of `[N], 2[N], …, ⌊C⌋[N]`, minimising the miss measure (14 seeds per row; winners re-evaluated in exact arithmetic by `verE.py`).

| `N` | `C` | distance | best exact miss | elements in `(N, 2N]` | elements `> 2N` | Theorem B bad pairs |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 16 | 3 | 7 | `659/404800 = 0.001628` | 7 | 0 | 0 |
| 24 | 3 and 4 | 7 | `0.001928` | 6 | 1 | 0 |
| 32 | 3 | 11 | `2879/12019968 = 0.000240` | 11 | 0 | 0 |
| 36 | 4 | 12 | `151738924696133/78765548178988440 = 0.001926` | 12 | 0 | 0 |
| 48 | 3 | 15 | `0.003433` | 15 | 0 | 0 |
| 64 | 3 | 21 | `0.004641` | 20 | 1 | 0 |

What this shows and does not show:

- No sign that the constrained minimum tends to zero, which is what stability predicts. This is weak evidence only: the search is heuristic, its quality drops as `N` grows, and `N = 32` is a sharp outlier (`{1,4,5,6,7,9,11,13,16,17,19,…,31,35,37,41,43,47,49,52,53,54,59,61}`). I would not rule out a sporadic family on this evidence.
- Every winner is "`[N]` thinned by `≈ 0.3N` mostly composite elements, plus as many odd numbers in `(N, 2N)`". Allowing `C = 4` changed nothing: the optimiser did not use heights above `2N`. At `N = 36`, `C = 4` one seed returned the exact double of the `g = 1` winner, as it should.
- **Every winner satisfies the mediant law exactly.** For example at `N = 32` the only missing top-layer coprime pair is `(26, 27)`, and `53 ∈ V`. The law is an active constraint at the optimum, not a slack one.

### 3.5 Honest barrier for Target 1

1. **Theorem B has no analogue at `C ≥ 3`.** Its proof needs a positive-measure family of Farey gaps whose only possible interior centre is the mediant. A gap `(q,q′)` admits the centre `(2,1)` as soon as `2q + q′ ≤ CN`, and `2q + q′ < 3N` always. So for `C ≥ 3` every gap has a menu of at least three interior centres, and the top-layer law becomes a boolean condition on at least `{q, 2q, …, q′, 2q′, …, q+q′, 2q+q′, q+2q′}` with real inequalities in `(q/N, q′/N)`. Lemma B1 still gives the menu exactly; what is missing is a way to organise the growing case tree.
2. **Below `3N` the lower layers are untreated.** For `q ≤ H/3` the endpoint cofactor can be `3` and the centres `(2,1)`, `(1,2)` appear. For an exact cover with `3N/2 ≤ H < 3N`, Theorem B plus skeleton forcing gives `|V ∩ (H/3, 2N)| ≥ (1 − C/3)N − |A| + |2A ∪ (A ⊕ A)|`, where `A` is the missing part of the top layer and `⊕` is the coprime sumset. Since `|2A ∪ (A ⊕ A)|` is about `2|A|` for both `A = ∅`-like and `A = ` odd numbers, this is compatible with `|V| ≤ N` for `[N−1]`, for `2[N]`, and for many mixtures. So counting on the top layer alone cannot force structure; rigidity has to come from the lower layers.
3. **No dual certificate in the obvious family.** Averaging the point masses at `b/M` uniformly over `M ∈ ((2−η)N, 2N)` gives `ψ(A_v) ≈ κ(v)/N` with `κ(v) = (ζ(2)ζ(3)/ζ(6))·Π_{p|v} (1 − 1/p)/(1 + 1/(p(p−1)))`. Numerically (window `(1.9N, 2N)`, `N = 20000`) `κ = 1.9436, 0.6480, 1.1107, 0.3700` for `v = 1, 2, 3, 6`, matching the product. So odd `v` get weight above `1/N` and this `ψ` certifies nothing. Since `[N]`, `2[N]`, `3[N]`, … are simultaneously extremal I do not expect a single LP-dual proof.
4. **The lcm-lifting of Section 2 does not help at bounded height.** It needs `g/gcd(g,r) ≳ N`, and at height `CN` any such `g` has `O(C)` multiples.
5. **What I would try next.** Proposition B5 says that for almost every modulus `M ∈ (N, 2N)` with no multiple in `V`, the folding map `v ↦ dist(v, Mℤ)` sends `V` onto almost all units of `[1, M/2]`. Moving `M` to `M + d` shifts the image of `V ∩ (kM, kM + M/2)` by `−kd` and of `V ∩ (kM − M/2, kM)` by `+kd`. So the sheets of `V` move with distinct integer velocities and must keep tiling the units. A collision between sheets of velocities `a ≠ b` at modulus `M′` is allowed only when the colliding residue is a non-unit, which forces `gcd(v, v′, M′) > 1` for almost all pairs `v ± v′ = kM′`. For `k = 1` this reads: almost all pairs in `V` with `v + v′ ∈ ((2−η)N, 2N)` share a prime factor up to a budget of order `(ηN)²`. This is uniform in `C` and is where I think a proof for every `C` lives. It needs a `W`-trick to pass to residue classes and I have not carried it out. **This paragraph is a plan, not a result.**

---

## 4. Target 3: the signed triple kernel and the Dedekind rule

### 4.1 The triple kernel and the first-lobe sign law

Put `c_m = sin(2πm/N)/(πm)` for `m ≠ 0`, the non-constant Fourier coefficients of `1_{(−1/N, 1/N)}` on `𝕋`. For positive integers `a = (a_1, a_2, a_3)` define

`K_3(a; N) = Σ_{k ∈ ℤ∖{0}} c_{ka_1}·c_{ka_2}·c_{ka_3}`.

The series converges absolutely, since `|c_m| ≤ 1/(π|m|)`. `K_3(a;N)` is the contribution of the primitive relation `±a_1v_1 ± a_2v_2 ± a_3v_3 = 0` and all its multiples to the centred triple correlation (Proposition C4). Write `B_3(y) = y³ − (3/2)y² + y/2` and `B̃_3(x) = B_3({x})`.

**Theorem C1 (closed form).** `K_3(a;N) = [ B̃_3((a_1+a_2−a_3)/N) + B̃_3((a_1−a_2+a_3)/N) + B̃_3((−a_1+a_2+a_3)/N) − B̃_3((a_1+a_2+a_3)/N) ] / (3a_1a_2a_3)`.

**Theorem C2 (first lobe).** Let `a_1 ≤ a_2 ≤ a_3` and `a_1 + a_2 + a_3 ≤ N`. Then

`K_3(a;N) = Q(a)/(N²·a_1a_2a_3) − 8/N³`, where `Q(a) = 4a_1a_2 − ((a_1 + a_2 − a_3)_+)²`.

So `K_3 = w(a) − (2/N)³` with `w(a) := Q(a)/(N²a_1a_2a_3)` the unsigned weight and `(2/N)³` the independent baseline. Moreover `3/(N²a_3) ≤ w(a) ≤ 4/(N²a_3)`.

**Theorem C3 (sign law).** Under the hypotheses of C2:

1. *(triangle case, `a_3 < a_1 + a_2`)* `K_3 ≥ x(2a_1 − x)(2a_2 − x)/(N²·a_1a_2a_3·(a_1+a_2+a_3)) > 0`, where `x = a_1 + a_2 − a_3`.
2. *(non-triangle case, `a_3 ≥ a_1 + a_2`)* `K_3 = (4/(N²a_3))·(1 − 2a_3/N)`: positive iff `a_3 < N/2`, zero iff `a_3 = N/2`, negative iff `a_3 > N/2`.

Consequently, **if `max a_i < N/3` then `K_3 > 0`**, and in general `K_3 ≥ (1 − 8a_3/(3N))·w(a)` in the first lobe.

**Proposition C4 (what `K_3` computes).** For distinct positive integers `v_1, v_2, v_3`, `κ(v) := ∫ Π_i (1_{A_{v_i}} − 2/N) dt = Σ_a K_3(|a_1|,|a_2|,|a_3|; N)`, the sum over primitive `a ∈ ℤ³` up to sign with `a·v = 0` and `a_1a_2a_3 ≠ 0`.

**Proof of C1.** `c_m` is even in `m`, so `K_3 = 2·Σ_{k≥1} Π_i sin(2πka_i/N) / (π³k³a_1a_2a_3)`. Use `4·sin A·sin B·sin C = sin(A+B−C) + sin(A−B+C) + sin(−A+B+C) − sin(A+B+C)` and the classical Fourier series `Σ_{k≥1} sin(2πkx)/k³ = (2π³/3)·B̃_3(x)`, valid for all real `x` (both sides are continuous, odd and 1-periodic). The constants combine to `2·(1/4)·(2π³/3)/π³ = 1/3`. ∎

**Proof of C2.** Let `δ = 1/N`, `s = a_1+a_2+a_3`, `σ_0 = s`, `σ_i = s − 2a_i`. All `|σ_i δ| ≤ 1`, and on `[−1,1]`, `B̃_3(x) = sgn(x)·B_3(|x|)`. Here `σ_0, σ_1, σ_2 > 0` and only `σ_3 = a_1+a_2−a_3` can be negative.

*Case `σ_3 ≥ 0`.* Then `F := Σ_{i=1}^3 B_3(σ_iδ) − B_3(σ_0δ)`. The linear part is `(δ/2)(σ_1+σ_2+σ_3−σ_0) = 0`. Since `Σ_{i=1}^3 σ_i² = 4Σa_i² − s²`, the quadratic part is `−(3/2)δ²(4Σa_i² − 2s²) = 3δ²(2Σ_{i<j}a_ia_j − Σa_i²) = 3δ²(4a_1a_2 − σ_3²)`. The cubic part is `δ³(Σ_i (s−2a_i)³ − s³) = δ³(−4s³ + 12sΣa_i² − 8Σa_i³) = −24δ³a_1a_2a_3`. Divide by `3a_1a_2a_3`.

*Case `σ_3 < 0`.* `B̃_3(σ_3δ) = −B_3(|σ_3|δ)`, which equals the polynomial `B_3(σ_3δ)` plus `3σ_3²δ²`. So `F` is the previous expression plus `3δ²σ_3²`, namely `12δ²a_1a_2 − 24δ³a_1a_2a_3`.

*Bounds on `w`.* `Q ≤ 4a_1a_2`. In the triangle case `0 < x ≤ a_1`, so `x² ≤ a_1a_2` and `Q ≥ 3a_1a_2`. ∎

**Proof of C3.** *Triangle case.* With `a_3 = a_1+a_2−x` and `s = 2(a_1+a_2) − x`, direct expansion gives `Q·s − 8a_1a_2a_3 = x(2a_1−x)(2a_2−x)`, positive because `0 < x ≤ a_1 ≤ a_2`. Since `1/N ≤ 1/s`, `K_3 = (Q − 8a_1a_2a_3/N)/(N²a_1a_2a_3) ≥ (Q − 8a_1a_2a_3/s)/(N²a_1a_2a_3)`. *Non-triangle case.* `Q = 4a_1a_2`. If `max a_i < N/3` then `s < N` and `a_3 < N/2`. The last inequality is `8/N³ = (8a_3/(3N))·3/(N²a_3) ≤ (8a_3/(3N))·w`. ∎

**Proof sketch of C4.** `f_i = 1_{A_{v_i}} − 2/N` has `L²` Fourier series `Σ_{m≠0} c_m e(mv_it)`. The coefficients of `f_1f_2` are the convolution of two `ℓ²` sequences, and Parseval with `f_3` gives `κ(v) = Σ c_{m_1}c_{m_2}c_{m_3}` over `m` with `m·v = 0` and all `m_i ≠ 0`. Grouping by primitive direction needs absolute convergence of `Σ 1/|m_1m_2m_3|` over this rank-2 lattice, which holds (the lattice has `O(A)` points in each dyadic shell `|m| ≍ A`, and the points near a coordinate plane lie on `O(1)` lines per fixed small coordinate). **I have not written the convergence argument in audit-ready detail.** C1–C3 do not depend on it, and it agrees with exact computation: see table below. ∎

**Verification (`verC.py`).** Series (20000 terms) against the Bernoulli form against the polynomial, for example `a = (3,5,11)`, `N = 60`: `6.3973063973e−05` three times. Exhaustive check of C2 and C3:

```
N=20  triples in first lobe 204,    poly mismatches 0, smallest max-coefficient with K_3<=0: (10, 1, 1)
N=50  triples in first lobe 3364,   poly mismatches 0, smallest max-coefficient with K_3<=0: (25, 1, 1)
N=97  triples in first lobe 24952,  poly mismatches 0, smallest max-coefficient with K_3<=0: (49, 1, 1)
N=200 triples in first lobe 220539, poly mismatches 0, smallest max-coefficient with K_3<=0: (100, 1, 1)
```

The first non-positive value occurs exactly at `a_3 = ⌈N/2⌉` in the non-triangle case `(1, 1, a_3)`, as C3 says.

Proposition C4, exact `κ` by rational sweep against the lattice sum truncated at `|a| ≤ B`:

| `v`, `N` | exact `κ` | `B = 150` | `B = 600` |
| --- | ---: | ---: | ---: |
| `(5,7,11)`, 20 | `7.84416e−3` | `7.84292e−3` | `7.84417e−3` |
| `(6,10,15)`, 20 | `1.33333e−3` | `1.33467e−3` | `1.33330e−3` |
| `(12,13,25)`, 20 | `6.19487e−3` | `6.19835e−3` | `6.19476e−3` |
| `(21,22,23)`, 30 | `2.51701e−3` | `2.52556e−3` | `2.51614e−3` |
| `(101,102,103)`, 12 | `9.29486e−3` | `9.29412e−3` | `9.29469e−3` |

### 4.2 Diagnostic on critical-line witnesses

I do not have the team's witness lists (they are on Yukon), so I ran the check on reconstructions: the shifted interval at three heights including `M = N^{4/3}`, and random sparse lists. The theorem above covers every witness with coefficient height below `N/3` regardless of construction.

**Shifted interval, exact formula.** For `V = M + [N]` and `i < j < l` with `d_1 = j−i`, `d_2 = l−j`, `g = gcd(d_1,d_2)`, the translation-invariant primitive relation has coefficients `(d_2, d_1+d_2, d_1)/g`. It is of non-triangle type with `a_3 = e := (d_1+d_2)/g`, so for `2e ≤ N`:

`K_3 = 4/(N²e) − 8/N³`.

Summing over triples (there are `φ(e)` coprime splittings of `e` and `N − ge` positions): `S_N := Σ K_3 = (12/π²)·ln N + O(1)`. The signed triple mass of a shifted interval **diverges logarithmically and is positive**; only relations with `g = 1` and `e > N/2` are negative.

**Numbers (`verC2.py`; hit-count law by exact sweep).** `Σκ` is the exact signed centred triple sum over all `C(N,3)` triples, extracted from the third factorial moment. `S`, `U` are the signed and unsigned sums of `K_3` over the translation-invariant relations.

| `V` | `p_0` | `f_3` | `Σκ` exact | `S` signed | `U` unsigned | negative-lobe mass |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `3000 + [30]` | 0.1181 | 15.46 | 1.3740 | 1.3731 | 1.3893 | 0.0081 |
| `6000 + [60]` | 0.1185 | 20.35 | 2.1247 | 2.1203 | 2.1357 | 0.0077 |
| `10000 + [100]` | 0.1186 | 24.06 | 2.7159 | 2.7022 | 2.7178 | 0.0078 |
| `464 + [100]` (`M = N^{4/3}`) | 0.1187 | 53.36 | 7.3450 | 2.7022 | 2.7178 | 0.0078 |
| `703 + [100]` | 0.1187 | 40.71 | 5.3621 | 2.7022 | 2.7178 | 0.0078 |
| `235 + [60]` (`M = N^{4/3}`) | 0.1186 | 36.69 | 4.6414 | 2.1203 | 2.1357 | 0.0077 |
| random in `[1, N^{4/3}]`, `N = 100` | 0.1177 | 93.34 | 13.03 | | | |
| random in `[1, N^{1.5}]`, `N = 100` | 0.1236 | 44.16 | 5.50 | | | |
| `[N−1]`, `N = 100` (a cover) | 0.0000 | 358.36 | 53.17 | | | |

Readings:

1. **Signed equals unsigned to within `1.2%`.** At `M = 100N` the exact `Σκ` agrees with `S` to `0.5%` (`2.7159` against `2.7022`), and `S/U` is `0.988, 0.993, 0.994` at `N = 30, 60, 100`. There is no sign cancellation to find.
2. **At the critical height the extra relations add, they do not cancel.** Going from `M = 100N` to `M = N^{4/3}` raises `Σκ` from `2.72` to `7.35` at `N = 100`. The additional mass comes from relations with non-zero coefficient sum, and it is positive.
3. **The triple sum is blind to covering.** `p_0` is `0.1187` at `M = 464, 703, 10000` while `Σκ` is `7.35, 5.36, 2.72`. The cover `[N−1]` has `Σκ = 53.2`, also positive.
4. A discrepancy with helium's calibration table: my exact sweep gives `f_2 = 3.961`, `f_3 = 24.06`, `p_0 = 0.1186` for `100N + [N]` at `N = 100`, where that table has `4.15`, `38.18`, `0.1167`. The table was a 15,000-sample Monte Carlo estimate, so I attribute the gap to sampling error, but I have not rerun that script. The independent agreement of `Σκ` with `S` supports the exact value of `f_3`.

**Verdict on Round 1 Idea 2.** The "signed quadratic-height lemma" cannot remove the `N²` raw-mass alternative on the line `μ = 1 + α` with `α < 1`: there `H = N^{α+o(1)} < N/3` and Theorem C3 makes every term positive, with `K_3 ≥ (1 − o(1))·w`. The raw mass is real positive triple clustering. The sign law is only live at coefficient height `H ≥ N/2`, which is the "quadratic height" alternative (`H = N^{1+o(1)}`, `D = N^{2+o(1)}`). There the kernel changes sign and the equidistribution question of Idea 2 is still open and still meaningful.

### 4.3 The Rademacher–Dedekind rule on overlapping covers

**Setting.** A *chain* is `0/1 = f_0 < f_1 < … < f_m = 1/1`, `f_i = a_i/q_i` reduced. Put `ℓ_i = f_{i+1} − f_i`, `d_i = a_{i+1}q_i − a_iq_{i+1} ≥ 1` (so `ℓ_i = d_i/(q_iq_{i+1})`), and let `p_i ∈ (ℤ/d_i)^×` be defined by `(q_{i+1}, a_{i+1}) ≡ p_i·(q_i, a_i) (mod d_i)`. `s(p,d)` is the Dedekind sum. A *cover chain at scale `N`* also carries radii `0 < ρ_i ≤ 1/(Nq_i)` with `ρ_0 = ρ_m` and `ρ_i + ρ_{i+1} ≥ ℓ_i`. Its mass is `λ′ = Σ_{i<m} (ρ_i + ρ_{i+1}) ≥ 1`.

**Imported facts.**

- (R) *Sum rule.* `Σ_{i<m} [ (q_i² + q_{i+1}²)/(q_iq_{i+1}d_i) − 12·s(p_i, d_i) ] = 3m − 1`. This is the composition law of Rademacher's `Φ` function. I verified it in exact arithmetic on 40 random chains (`verD.py`), and the sign convention is the one stated: it holds with `s(p,d)` in 40/40 and with `s(−p,d)` in 14/40. I did not reprove it.
- (S) `|12·s(p,d)| ≤ (d−1)(d−2)/d`, with equality at `p ≡ ±1` (classical).

**Theorem D (Dedekind cover inequality).** For every cover chain at scale `N`, with `β := −12·Σ_i s(p_i,d_i)` and `Δ := Σ_i (d_i−1)(d_i−2)/d_i − β ≥ 0`:

`N² ≤ N²λ′² ≤ Σ_i (q_i + q_{i+1})²/(q_iq_{i+1}d_i) = 3m − 1 + 2·Σ_i 1/d_i − β = 6m − 1 − Σ_i d_i + Δ`.

Equivalently `Σ_i d_i + N²λ′² ≤ 6m − 1 + Δ`. Equality throughout holds iff the chain is an exact tangent tiling with full radii and all types `p_i ≡ −1`; that recovers the Round 1 corollary `Σ d_i = 6m − 1 − N²`.

**Proof.** `ρ_i + ρ_{i+1} ≤ (q_i + q_{i+1})/(Nq_iq_{i+1})`, so `(q_i+q_{i+1})²/(q_iq_{i+1}d_i) ≥ N²(ρ_i+ρ_{i+1})²/ℓ_i`. By Cauchy–Schwarz and `Σℓ_i = 1`, `Σ_i (ρ_i+ρ_{i+1})²/ℓ_i ≥ λ′²`. The first equality is (R) plus `2Σ1/d_i`. The second is `(d−1)(d−2)/d = d − 3 + 2/d`. `Δ ≥ 0` is (S). ∎

**Verification (`verD.py`, exact rationals).** Minimal cover chains extracted greedily from real covers:

| cover | `m` | `N²λ′²` | `Σ(q+q′)²/(qq′d)` | `β` | `Δ` | `Σd` | `max d` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `[N−1]`, `N = 40` | 474 | 2304.65 | 2369.00 | 0 | 0 | 474 | 1 |
| `2[N]`, `N = 40` | 948 | 2304.65 | 4425.00 | 0 | 0 | 1262 | 2 |
| `3[N]`, `N = 40` | 1422 | 2304.65 | 6121.00 | 9.33 | 480.00 | 2890 | 3 |
| `3[N]`, `N = 24` | 516 | 835.86 | 2248.33 | −5.33 | 173.33 | 1020 | 3 |
| `{1..14, 30, 31}`, `N = 16` | 74 | 334.82 | 367.00 | 0 | 0 | 76 | 2 |
| `{1..14, 30, 47}`, `N = 16` | 74 | 333.22 | 363.00 | 1.33 | 0 | 80 | 3 |

All 16 chains tested satisfy every link of the displayed chain of (in)equalities.

**Verdict on Round 1 Idea 1.** The requested overlapping-cover inequality exists, but it carries no information beyond the per-link cover condition:

1. Link by link, `(q_i+q_{i+1})²/(q_iq_{i+1}d_i) ≥ N²ℓ_i` is exactly `Nd_i ≤ q_i + q_{i+1}`. Theorem D is that condition summed, then rewritten with (R).
2. By (R), the bias is not an independent statistic: `β = 3m − 1 − Σ_i (q_i/q_{i+1} + q_{i+1}/q_i)/d_i` exactly. Any bound on `β` is a bound on ratio statistics and conversely.
3. The slack `Δ` absorbs everything. With integer slack `σ_i = q_i + q_{i+1} − Nd_i ≥ 1` the type is `p_i ≡ −1 + σ_i·q_i⁻¹ (mod d_i)`, which is arithmetically generic. On the real cover `3[N]` the bias is `−5.3` to `9.3` against `Δ` between `43` and `480`: no tangent bias at all.
4. At the critical line `m ≍ N^{2+α}` and the inequality `N² ≤ 6m − 1 − Σd_i + Δ` is vacuous.

The sum rule remains a correct and rigid identity for exact tangent tilings. It does not discriminate covers from non-covers, which is the kill criterion I set in Round 1.

---

## 5. Remaining barriers, in one place

| Item | What resisted | Why |
| --- | --- | --- |
| Target 1, every fixed `C` | Not proved | For `C ≥ 3` every Farey gap has at least three admissible interior centres, so no gap has a one-centre menu. Lemma B1 gives the menu exactly, but I have no way to control the case tree. Section 3.5 item 5 is the uniform-in-`C` route I would pursue |
| Target 1, `2.001 < C < 3` | Not proved | Theorem B settles the layer `(CN/3, N)` exactly. The layers below it are untreated, and the top-layer count is compatible with mixtures |
| Target 2, mid-height resonance | `N ≲ r/gcd(g,r) ≲ Nm` left as "resonant" | Needs cancellation in the per-gap rounding errors (Kloosterman-type at `r ≈ N²`). Theorem A uses only the trivial `±1` per gap |
| Target 2, the 50/50 split | Not treated | First-order bound vanishes at `|R| = N/2`; needs a second-order term |
| Proposition C4 | Convergence step is a sketch | Not needed for C1–C3; numerically confirmed to 5 digits |
| Theorem D | Depends on (R) and (S), which I did not reprove | (R) verified exactly on 40 chains plus 16 cover chains |
| Corollary A12 | Depends on the `gain55` export | Stated as conditional |

## 6. Suggested order for the audit

1. Theorem A, Lemmas A1, A6, A7 and Corollaries A8, A9. These are short, elementary and self-contained, and A6 and A7 are purely finite statements.
2. Lemma B1 and Theorem B. Each is under fifteen lines and uses only `det = 1` and `q < N`.
3. Theorems C1–C3. Pure identities in three integers and `N`.
4. Lemma B2 and Proposition B5.
5. Theorem D last, after settling a reference for (R).

---

## Appendix: verification scripts (verbatim)

Pure Python 3, no dependencies. Put all files in one directory; every `ver*.py` imports `cov.py`. Commands used:

```
python3 verA.py; python3 verB.py; python3 verC.py; python3 verC2.py; python3 verD.py; python3 verE.py; python3 verF.py
python3 search2.py <N> <C> <steps> 0.3 14 <T0>      # e.g. 32 3 400000 0.3 14 0.008
```

Run times on this machine: `verA` about 1 minute, `verC` and `verC2` a few minutes each, the rest under 30 seconds; searches 1 to 10 minutes on 14 cores.

### `cov.py`

Uncovered-measure evaluator: float sweep on a half circle (`miss`) and exact rational sweep (`miss_exact`).

```python
import math, random, sys
from fractions import Fraction as F

_cache={}
def arcs(v,N):
    key=(v,N)
    r=_cache.get(key)
    if r is None:
        w=1.0/(N*v)
        r=[(k/v-w,k/v+w) for k in range(0,v//2+2)]
        _cache[key]=r
    return r

def miss(V,N):
    """uncovered measure of circle by open arcs ||vt||<1/N (float sweep on [0,1/2], doubled)."""
    iv=[]
    for v in V: iv+=arcs(v,N)
    iv.sort()
    tot=0.0; cur=0.0
    for a,b in iv:
        if a>=0.5: break
        if a>cur: tot+=a-cur
        if b>cur: cur=b
    if cur<0.5: tot+=0.5-cur
    return 2*tot

def miss_exact(V,N):
    iv=[]
    for v in V:
        for k in range(0,v+1):
            iv.append((F(k*N-1,N*v),F(k*N+1,N*v)))
    iv.sort()
    tot=F(0); cur=F(0)
    for a,b in iv:
        if a>=1: break
        if a>cur: tot+=a-cur
        if b>cur: cur=b
    if cur<1: tot+=1-cur
    return tot

if __name__=="__main__":
    N=20
    for V in [range(1,N),range(1,N+1),[2*j for j in range(1,N+1)],[3*j for j in range(1,N)],list(range(N+1,2*N+1)),[7*j for j in range(1,11)]+[11*j for j in range(1,11)]]:
        V=list(V); print(len(V),V[:4],round(miss(V,N),6),float(miss_exact(V,N)))
```

### `verA.py`

Lemma A1 (4000 exact tests), Lemma A6, Lemma A7 and the exact Farey formula for `p_N([m])` (780 pairs), Theorem A and Corollary A8 on 24 hybrid instances.

```python
# Verification for Theorem A (lcm-lifting hybrid bound) and Lemmas 1,4,5
import random, math
from fractions import Fraction as F
from math import gcd
from cov import miss, miss_exact
rnd=random.Random(7)

def phi(n):
    r=n; p=2; m=n
    while p*p<=m:
        if m%p==0:
            while m%p==0: m//=p
            r-=r//p
        p+=1
    if m>1: r-=r//m
    return r

# ---- Lemma 1: exact fibre average
bad=0; tests=0
for _ in range(4000):
    N=rnd.randint(2,40); g=rnd.randint(1,60); r=rnd.randint(1,400)
    t=F(rnd.randint(0,10**6),1000003)
    d=gcd(g,r); L=g//d; rp=r//d
    lhs=F(sum(1 for j in range(g) if min((r*(t+F(j,g)))%1,1-(r*(t+F(j,g)))%1)<F(1,N)),g)
    y=rp*g*t
    # integers n with |y-n|<L/N
    lo=y-F(L,N); hi=y+F(L,N)
    cnt=0
    n=math.floor(lo)-1
    while n<=math.floor(hi)+1:
        if lo<n<hi: cnt+=1
        n+=1
    rhs=F(cnt,L)
    tests+=1
    if lhs!=rhs: bad+=1
    assert abs(rhs-F(2,N))<=F(1,L)
print("Lemma1 fibre-average identity: tests",tests,"mismatches",bad)

# ---- Lemma 5
S=F(0); ok=True
for Q in range(1,3001):
    S+=F(phi(Q),Q)
    if S<F(Q+1,2): ok=False
print("Lemma5 sum_{q<=Q} phi(q)/q >= (Q+1)/2 for Q<=3000:",ok)

# ---- Lemma 4: E0 inside U_[m], disjoint, exact p_N([m]) >= c(m,N)
def farey_exact(m,N):
    tot=F(0)
    for q in range(1,m+1):
        for q2 in range(1,m+1):
            if q+q2>m and q+q2<N and gcd(q,q2)==1:
                tot+=F(N-q-q2,N*q*q2)
    return tot
worst=None; cntchk=0
for N in range(2,41):
    for m in range(1,N):
        Q=min(m,(N-m)//2)
        E0=sum(F(phi(q)*(N-q-m),N*q*m) for q in range(1,Q+1))
        cmN=F((N-m)*(Q+1),4*N*m)
        clean=min(F(N-m,4*N),F((N-m)**2,8*N*m))
        pe=miss_exact(range(1,m+1),N)
        fe=farey_exact(m,N)
        assert pe==fe,(N,m,pe,fe)
        assert E0<=pe and (Q==0 or E0>=cmN) and cmN>clean or Q==0,(N,m)
        # explicit membership / disjointness check of the arcs I_{a,q}
        ivs=[]
        for q in range(1,Q+1):
            for a in range(q):
                if gcd(a,q)==1 and N-q-m>0:
                    lo=F(a,q)+F(1,N*q); hi=F(a,q)+F(N-q,N*q*m)
                    ivs.append((lo,hi))
                    for t in (lo,hi,(lo+hi)/2):
                        for j in range(1,m+1):
                            x=(j*t)%1
                            assert min(x,1-x)>=F(1,N),(N,m,q,a,j)
        ivs.sort()
        for i in range(len(ivs)-1): assert ivs[i][1]<ivs[i+1][0]
        cntchk+=1
        if Q>0:
            ratio=float(pe/cmN)
            if worst is None or ratio<worst[0]: worst=(ratio,N,m)
print("Lemma4: (N,m) pairs checked",cntchk,"; exact p_N([m]) == Farey formula; min exact/c(m,N) =",worst)

# ---- Theorem A: random hybrids
def boundA(N,g,m,R):
    Q=min(m,(N-m)//2)
    E0=sum(phi(q)*(N-q-m)/(N*q*m) for q in range(1,Q+1))
    J=sum(phi(q) for q in range(1,Q+1))
    tot=0.0; tot_simple=0.0
    for r in R:
        d=gcd(g,r); L=g//d; rp=r//d
        eta=min(N/(2*L), J/(E0*rp))
        eta_clean=min(N*d/(2*g), N*m*d/r)
        assert eta<=eta_clean+1e-12
        tot+=1+eta; tot_simple+=2/N+d/g
    return E0*(1-2/N*tot), tot_simple
print("Theorem A instances: N,g,m,|G|,|R| : exact p(G u R) | p(G)(1-sum(2/N+d/g)) | E0-bound(A1) ")
viol=0
cases=[(24,997,14,10),(24,997,14,6),(30,3607,20,8),(24,101,14,8),(20,10007,12,7),(24,1,14,8),(24,6,12,6),(30,2*3*5*7*11,18,9)]
for (N,g,m,nR) in cases:
    for rep in range(3):
        G=[g*j for j in range(1,m+1)]
        if rep==2: G=rnd.sample(G,max(2,m-3))
        hi = 40*N*N*m if g<=10 else 6*g
        R=[rnd.randint(2,hi) for _ in range(nR)]
        if rep==1 and g>10: R=[g*rnd.randint(20*N*m,60*N*m)//rnd.choice([1,2,3]) for _ in range(nR)]  # sharing big gcd with g but very high
        pG=miss(G,N); pV=miss(G+R,N)
        b1,ts=boundA(N,g,m,R)
        bsimple=pG*(1-ts)
        ok = pV>=bsimple-1e-9 and pV>=b1-1e-9
        if not ok: viol+=1
        print(f"  N={N} g={g} m={m} |G|={len(G)} |R|={nR}: p={pV:.5f} | {bsimple:.5f} | {b1:.5f}  {'OK' if ok else 'VIOLATION'}")
print("violations:",viol)
```

### `verB.py`

Theorem B and Corollary B3, exact, 444 sets and 542 gaps.

```python
# Verification of Theorem B (top-layer mediant law): max V <= H < 3N, coprime q,q' in (H/3,N), q+q'>=N,
# q,q',q+q' not in V  =>  uncovered measure inside Farey gap (a/q,a'/q') >= (2N-q-q')/(2N q q'), equality iff 2q,2q' in V.
import random
from fractions import Fraction as F
from math import gcd
rnd=random.Random(11)

def unc_in(V,N,x,y):
    iv=[]
    for v in V:
        w=F(1,N*v)
        k0=int(x*v)-1; k1=int(y*v)+2
        for k in range(k0,k1+1):
            a=F(k,v)-w; b=F(k,v)+w
            if b>x and a<y: iv.append((max(a,x),min(b,y)))
    iv.sort(); tot=F(0); cur=x
    for a,b in iv:
        if a>cur: tot+=a-cur
        if b>cur: cur=b
    if cur<y: tot+=y-cur
    return tot

def total_unc(V,N): return unc_in(V,N,F(0),F(1))

checked=0; eqc=0; viol=0; sumviol=0; nsets=0; nontrivial=0
for N in list(range(8,23)):
    for H in sorted(set([ (3*N)//2, 2*N, (5*N)//2, 3*N-1, 3*N-4])):
        if H<N: continue
        for rep in range(6):
            if rep==0: V=sorted(rnd.sample(range(1,H+1),N))
            elif rep==1: V=sorted(set(2*j for j in range(1,N+1) if 2*j<=H)|set(rnd.sample(range(1,H+1),3)))
            elif rep==2: V=sorted(set(range(1,N))-set(rnd.sample(range(H//3+1,N),min(3,max(0,N-H//3-1))))|set(rnd.sample(range(N,H+1),2)))
            elif rep==3: V=sorted(rnd.sample(range(N,H+1),min(N,H-N+1)))
            else: V=sorted(rnd.sample(range(1,H+1),N))
            S=set(V); nsets+=1
            lower=F(0)
            for q in range(H//3+1,N):
                for q2 in range(H//3+1,N):
                    if gcd(q,q2)!=1 or q+q2<N: continue
                    if q in S or q2 in S or (q+q2) in S: continue
                    # gap (a/q, a2/q2) with a2*q - a*q2 = 1
                    a=(-pow(q2,-1,q))%q if q>1 else 0
                    a2=(1+a*q2)//q
                    assert a2*q-a*q2==1
                    x=F(a,q); y=F(a2,q2)
                    u=unc_in(V,N,x,y)
                    pred=F(2*N-q-q2,2*N*q*q2)
                    checked+=1
                    if u<pred: viol+=1
                    both=(2*q in S) and (2*q2 in S)
                    if (u==pred)!=both: viol+=1
                    if u==pred: eqc+=1
                    lower+=pred
            if lower>0:
                nontrivial+=1
                if total_unc(V,N)<lower: sumviol+=1
print("sets",nsets,"with nonempty bad-pair family",nontrivial,"; gaps checked",checked,"; equality cases",eqc,"; violations",viol,"; global-sum violations",sumviol)
```

### `verC.py`

Theorems C1 to C3 (series, Bernoulli form, polynomial; exhaustive sign law) and Proposition C4.

```python
# Verification for Theorem C: exact triple kernel K_3, first-lobe positivity law, shifted-interval diagnostics
import math, random
from fractions import Fraction as F
from math import gcd
rnd=random.Random(5)
def B3(x): x=x%1.0; return x**3-1.5*x*x+0.5*x
def K3(a,N):
    a1,a2,a3=a; d=1.0/N
    return (B3((a1+a2-a3)*d)+B3((a1-a2+a3)*d)+B3((-a1+a2+a3)*d)-B3((a1+a2+a3)*d))/(3*a1*a2*a3)
def K3_poly(a,N):  # first-lobe closed form, valid for a1+a2+a3<N
    a1,a2,a3=sorted(a); d=1.0/N
    Q=4*a1*a2-max(a1+a2-a3,0)**2
    return d*d*Q/(a1*a2*a3)-8*d**3
def K3_series(a,N,K=200000):
    a1,a2,a3=a; d=1.0/N; s=0.0
    for k in range(1,K+1):
        s+=math.sin(2*math.pi*k*a1*d)*math.sin(2*math.pi*k*a2*d)*math.sin(2*math.pi*k*a3*d)/k**3
    return 2*s/(math.pi**3*a1*a2*a3)
print("(1) K_3: Fourier series vs Bernoulli form vs first-lobe polynomial")
for (a,N) in [((1,1,1),10),((1,1,2),10),((2,3,4),40),((3,5,11),60),((7,9,13),100),((5,6,40),100),((30,31,45),100)]:
    print("   a=%s N=%d  series=%.10e  B3=%.10e  poly=%s"%(a,N,K3_series(a,N,20000),K3(a,N),("%.10e"%K3_poly(a,N)) if sum(a)<N else "n/a (beyond first lobe)"))
print("(2) first-lobe sign law: exhaustive")
for N in (20,50,97,200):
    neg_small=None; cnt=0; mism=0
    for a3 in range(1,N):
        for a2 in range(1,a3+1):
            for a1 in range(1,a2+1):
                if a1+a2+a3>=N: break
                k=K3((a1,a2,a3),N); cnt+=1
                if abs(k-K3_poly((a1,a2,a3),N))>1e-12: mism+=1
                if k<=1e-15 and (neg_small is None or a3<neg_small[0]): neg_small=(a3,a1,a2,k)
    print("   N=%d triples in first lobe %d, poly mismatches %d, smallest max-coefficient with K_3<=0: %s  (3N/8=%.2f)"%(N,cnt,mism,neg_small,3*N/8))

# (3) exact triple correlation of integer triples vs relation-lattice sum of K_3
def meas_inter(vs,N):
    # exact measure of intersection of arcs ||v t||<1/N for v in vs
    pts=set([F(0),F(1)])
    for v in vs:
        for k in range(0,v+1):
            for e in (F(k*N-1,N*v),F(k*N+1,N*v)):
                if 0<e<1: pts.add(e)
    pts=sorted(pts); tot=F(0)
    for x,y in zip(pts,pts[1:]):
        t=(x+y)/2
        if all(min((v*t)%1,1-(v*t)%1)<F(1,N) for v in vs): tot+=y-x
    return tot
def kappa_exact(v,N):
    c=F(2,N)
    P123=meas_inter(v,N); P=[meas_inter([v[i],v[j]],N) for i,j in ((0,1),(0,2),(1,2))]
    return P123-c*sum(P)+2*c**3
def kappa_lattice(v,N,B):
    v1,v2,v3=v; tot=0.0
    for m1 in range(1,B+1):
        for m2 in range(-B,B+1):
            if m2==0: continue
            num=-(m1*v1+m2*v2)
            if num%v3: continue
            m3=num//v3
            if m3==0 or abs(m3)>B: continue
            if gcd(gcd(m1,abs(m2)),abs(m3))!=1: continue
            tot+=K3((m1,abs(m2),abs(m3)),N)
    return tot
print("(3) exact centred triple correlation vs sum of K_3 over primitive relations (|a|<=B)")
for v,N in [((5,7,11),20),((6,10,15),20),((12,13,25),20),((21,22,23),30),((101,102,103),12)]:
    ke=float(kappa_exact(v,N))
    print("   v=%s N=%d exact=%.8e  lattice(B=150)=%.8e  lattice(B=600)=%.8e"%(v,N,ke,kappa_lattice(v,N,150),kappa_lattice(v,N,600)))
```

### `verC2.py`

Exact hit-count law of shifted intervals, random lists and `[N-1]`; signed and unsigned triple mass.

```python
# Target 3 diagnostics: exact hit-count law of shifted intervals / sparse lists; signed vs unsigned triple mass
import math, random
from math import gcd
rnd=random.Random(3)
def B3(x): x=x%1.0; return x**3-1.5*x*x+0.5*x
def K3(a,N):
    a1,a2,a3=a; d=1.0/N
    return (B3((a1+a2-a3)*d)+B3((a1-a2+a3)*d)+B3((-a1+a2+a3)*d)-B3((a1+a2+a3)*d))/(3*a1*a2*a3)
def law(V,N):
    ev=[]
    for v in V:
        w=1.0/(N*v)
        for k in range(0,v//2+2):
            a=k/v-w; b=k/v+w
            if b<=0 or a>=0.5: continue
            ev.append((max(a,0.0),1)); ev.append((min(b,0.5),-1))
    ev.sort()
    dist={}; cur=0; last=0.0
    for x,s in ev:
        if x>last: dist[cur]=dist.get(cur,0.0)+(x-last); last=x
        cur+=s
    if last<0.5: dist[cur]=dist.get(cur,0.0)+0.5-last
    return {k:2*m for k,m in dist.items()}
def stats(V,N):
    D=law(V,N); k=len(V)
    p0=D.get(0,0.0)
    f1=sum(x*m for x,m in D.items()); f2=sum(x*(x-1)*m for x,m in D.items()); f3=sum(x*(x-1)*(x-2)*m for x,m in D.items())
    c=2.0/N
    scov=(f2-k*(k-1)*c*c)/2
    skap=(f3-k*(k-1)*(k-2)*c**3-6*c*(k-2)*scov)/6
    return p0,f1,f2,f3,scov,skap
def shifted_rel_mass(N):
    # translation-invariant relation of (M+i,M+j,M+l): coefficients (l-j,l-i,j-i)/g
    S=0.0;U=0.0;neg=0.0;W=0.0
    for d1 in range(1,N):
        for d2 in range(1,N-d1):
            g=gcd(d1,d2); a=(d1//g,d2//g,(d1+d2)//g)
            k=K3(a,N); mult=N-d1-d2
            S+=mult*k; U+=mult*abs(k); W+=mult*(k+8.0/N**3)
            if k<0: neg+=mult*(-k)
    return S,U,neg,W
print("V | p0 | f2 | f3 | sum_pairs cov | sum_triples kappa (exact, signed) | shortest-relation signed S | unsigned U | negative-lobe mass | (12/pi^2)ln N")
for N in (30,60,100):
    for M in (100*N, int(round(N**(4/3)))*1, 7*N+3):
        V=[M+i for i in range(1,N+1)]
        p0,f1,f2,f3,scov,skap=stats(V,N)
        S,U,neg,W=shifted_rel_mass(N)
        print("M+[N], N=%d M=%d | %.4f | %.3f | %.2f | %.4f | %.4f | %.4f | %.4f | %.5f | %.3f"%(N,M,p0,f2,f3,scov,skap,S,U,neg,12/math.pi**2*math.log(N)))
for N in (30,60,100):
    for expo in (4/3,1.5):
        V=sorted(rnd.sample(range(1,int(N**expo)+1),N))
        p0,f1,f2,f3,scov,skap=stats(V,N)
        print("rand[1,N^%.2f], N=%d | %.4f | %.3f | %.2f | %.4f | %.4f | - | - | - | -"%(expo,N,p0,f2,f3,scov,skap))
for N in (30,60,100):
    V=list(range(1,N))
    p0,f1,f2,f3,scov,skap=stats(V,N)
    print("[N-1], N=%d | %.4f | %.3f | %.2f | %.4f | %.4f | - | - | - | -"%(N,p0,f2,f3,scov,skap))
```

### `verD.py`

Sum rule (R) with its sign convention, and Theorem D on 16 cover chains.

```python
# Rademacher-Dedekind chain sum rule + overlapping-cover (Cauchy-Schwarz) inequality on real cover chains
import random
from fractions import Fraction as F
from math import gcd
rnd=random.Random(2)
def saw(x):
    x=x-x.__floor__()
    return F(0) if x==0 else x-F(1,2)
def ded(h,k):
    return sum(saw(F(i,k))*saw(F(h*i,k)) for i in range(1,k))
def chain_data(ch):
    # ch: list of (a,q) reduced, increasing, from (0,1) to (1,1)
    out=[]
    for (a,q),(a2,q2) in zip(ch,ch[1:]):
        d=a2*q-a*q2; assert d>=1
        p=None
        for x in range(d):
            if (q2-x*q)%d==0 and (a2-x*a)%d==0: p=x;break
        assert p is not None and gcd(p,d)==1
        out.append((q,q2,d,p))
    return out
def identity(ch,sign):
    tot=F(0)
    for q,q2,d,p in chain_data(ch):
        tot+=F(q*q+q2*q2,q*q2*d)-12*ded(sign*p,d)
    return tot
def rand_chain(maxq,keep):
    fr=sorted(set(F(a,q) for q in range(1,maxq+1) for a in range(0,q+1)))
    inner=[f for f in fr[1:-1] if rnd.random()<keep]
    return [(0,1)]+[(f.numerator,f.denominator) for f in inner]+[(1,1)]
print("(1) sum rule  sum[(q/q'+q'/q)/d - 12 s(p,d)] = 3m-1 :")
okp=okm=0;T=0
for _ in range(40):
    ch=rand_chain(rnd.randint(5,40),rnd.choice([0.05,0.2,0.5,1.0])); m=len(ch)-1; T+=1
    if identity(ch,+1)==3*m-1: okp+=1
    if identity(ch,-1)==3*m-1: okm+=1
print("   random chains",T,": holds with s(+p,d):",okp," with s(-p,d):",okm)

def cover_chain(V,N):
    # primitive centres with best radius; greedy minimal subcover from 0 to 1; returns chain or None
    best={}
    for v in sorted(V):
        for k in range(0,v+1):
            c=F(k,v)
            if c not in best: best[c]=F(1,N*v)
    arcs=sorted((c-r,c+r,c) for c,r in best.items())
    ch=[F(0)]; reach=best[F(0)]; i=0; n=len(arcs)
    while True:
        if reach>=1-best[F(1)]:
            ch.append(F(1)); break
        cand=None
        while i<n and arcs[i][0]<=reach:   # closed-arc chains: touching allowed
            if cand is None or arcs[i][1]>cand[1]: cand=arcs[i]
            i+=1
        if cand is None or cand[1]<=reach: return None
        ch.append(cand[2]); reach=cand[1]
    return [(f.numerator,f.denominator) for f in ch],best
print("(2) cover chains:  N | V | m | N^2*lam'^2 | N^2*sum c_i^2/l_i | sum (q+q')^2/(qq'd) | 3m-1+2sum(1/d)+12sum s | sum(d+4/d)-1 | max d")
def report(name,V,N):
    r=cover_chain(V,N)
    if r is None: print("   ",name,"not a (closed-arc) cover"); return
    ch,best=r; cd=chain_data(ch); m=len(cd)
    rho=[best[F(a,q)] for a,q in ch]
    lam=sum(rho[i]+rho[i+1] for i in range(m))
    cs=sum((rho[i]+rho[i+1])**2/ (F(cd[i][2],cd[i][0]*cd[i][1])) for i in range(m))
    A=sum(F((q+q2)**2,q*q2*d) for q,q2,d,p in cd)
    Bq=3*m-1+2*sum(F(1,d) for q,q2,d,p in cd)+12*sum(ded(p,d) for q,q2,d,p in cd)
    Cq=sum(F(d*d+4,d) for q,q2,d,p in cd)-1
    beta=-12*sum(ded(p,d) for q,q2,d,p in cd)
    Delta=sum(F((d-1)*(d-2),d) for q,q2,d,p in cd)-beta
    sumd=sum(d for q,q2,d,p in cd)
    assert N*N*lam*lam<=6*m-1-sumd+Delta and Delta>=0
    name=name+" [beta=%.2f Delta=%.2f sum d=%d]"%(float(beta),float(Delta),sumd)
    ok = (N*N*lam*lam<=N*N*cs<=A) and A==Bq and Bq<=Cq
    print("    N=%d %s | m=%d | %.2f | %.2f | %.2f | %.2f | %.2f | %d | %s"%(N,name,m,float(N*N*lam*lam),float(N*N*cs),float(A),float(Bq),float(Cq),max(d for q,q2,d,p in cd),"OK" if ok else "FAIL"))
for N in (12,16,24,40):
    report("[N-1]",list(range(1,N)),N)
    report("2[N]",[2*j for j in range(1,N+1)],N)
    report("3[N]",[3*j for j in range(1,N+1)],N)
report("{1..14,30,31}",list(range(1,15))+[30,31],16)
report("{1..13,15,17,28}",list(range(1,14))+[15,17,28],16)
report("2[15]+{46}",[2*j for j in range(1,16)]+[46],16)
report("{1..14,30,47}",list(range(1,15))+[30,47],16)
```

### `verE.py`

Exact re-evaluation of the search winners; Theorem B and Lemma B2 bounds on them.

```python
# exact re-evaluation of far-from-grid search winners + how much Theorem B / robust skeleton explain
from fractions import Fraction as F
from math import gcd
from cov import miss_exact
W={16:[1,4,5,6,9,11,13,14,15,19,20,23,24,25,27,29],
24:[1,2,3,5,7,8,9,11,12,13,14,17,19,20,21,22,23,29,30,31,32,41,43,54],
32:[1,4,5,6,7,9,11,13,16,17,19,20,21,22,23,24,25,28,29,30,31,35,37,41,43,47,49,52,53,54,59,61],
48:[1,4,5,6,7,8,9,11,13,15,17,19,20,23,24,25,26,27,28,29,31,32,33,35,36,37,38,39,41,42,43,44,47,49,53,55,59,61,65,67,68,71,73,79,80,90,91,92],
64:[1,3,4,5,7,9,11,12,13,15,16,17,19,20,21,23,25,28,29,31,33,34,35,36,37,39,40,41,43,44,46,47,48,49,51,52,53,54,55,58,59,61,64,65,67,71,73,77,79,83,85,89,90,95,97,100,101,107,109,113,114,119,125,168]}
def phi(n):
    return sum(1 for a in range(1,n+1) if gcd(a,n)==1)
for N,V in W.items():
    S=set(V); H=max(V); p=miss_exact(V,N)
    dist=min(N-len(S&set(g*j for j in range(1,N+1))) for g in (1,2,3))
    # Theorem B lower bound (needs H<3N)
    tb=F(0); nb=0
    if H<3*N:
        for q in range(H//3+1,N):
            for q2 in range(H//3+1,N):
                if gcd(q,q2)==1 and q+q2>=N and q not in S and q2 not in S and (q+q2) not in S:
                    tb+=F(2*N-q-q2,2*N*q*q2); nb+=1
    # robust skeleton lower bound
    sk=F(0)
    for q in range(1,N):
        mult=[v for v in V if v%q==0]
        vq=min(mult) if mult else None
        term=F(N-q,H)-(F(q,vq) if vq else 0)
        if term>0: sk+=F(2*phi(q),N*q)*term
    print("N=%d |V|=%d dist=%d (%.2fN) max=%d (#>2N: %d, #in(N,2N]: %d)  exact miss=%s=%.6f | ThmB bound=%.6f (bad pairs %d) | skeleton bound=%.6f"%(N,len(V),dist,dist/N,H,sum(1 for v in V if v>2*N),sum(1 for v in V if N<v<=2*N),p,float(p),float(tb),nb,float(sk)))
```

### `verF.py`

Lemma B2 and Proposition B5 on 300 random sets, exact.

```python
# Lemma B2 (quantitative skeleton forcing) and Proposition B5 (robust residue criterion): exact random tests
import random
from fractions import Fraction as F
from math import gcd
from cov import miss_exact
rnd=random.Random(21)
def phi(n): return sum(1 for a in range(1,n+1) if gcd(a,n)==1)
tests=0; v1=v2=v3=0; nz1=nz2=0
for N in range(4,19):
    for C in (1.5,2,3,4.5):
        for rep in range(5):
            top=int(C*N)
            k=N if rep<3 else rnd.randint(max(2,N//2),N)
            V=sorted(rnd.sample(range(1,top+1),min(k,top)))
            if rep==1: V=sorted(set(V)|set(range(1,N//2)))
            S=set(V); p=miss_exact(V,N); H=max(max(V),N-1); tests+=1
            # Lemma B2
            sk=F(0)
            for q in range(1,N):
                mult=[v for v in V if v%q==0]
                term=F(N-q,H)-(F(q,min(mult)) if mult else 0)
                if term>0: sk+=F(2*phi(q),N*q)*term
            if sk>0: nz1+=1
            if p<sk: v1+=1
            # Prop B5 pointwise + robust bound with c=1/8
            Ct=F(max(V),N); c=F(1,8); cnt=0
            for M in range(N+1,2*N):
                for b in range(1,M):
                    if gcd(b,M)!=1: continue
                    binv=pow(b,-1,M)
                    hit=any(v%M in (0,binv,M-binv) for v in V)
                    x=F(b,M)
                    cov=any(min((v*x)%1,1-(v*x)%1)<F(1,N) for v in V)
                    if hit!=cov: v2+=1
                    if (not hit) and M*(1+c*Ct)<2*N: cnt+=1
            b5=2*c*cnt/F(N*N)
            if b5>0: nz2+=1
            if p<b5: v3+=1
print("random sets:",tests,"| LemmaB2 nontrivial",nz1,"violations",v1,"| B5 pointwise mismatches",v2,"| B5 robust nontrivial",nz2,"violations",v3)
```

### `search2.py`

Constrained simulated annealing used in Section 3.4.

```python
import random, math, sys
from multiprocessing import Pool
from cov import miss

def anneal(args):
    N,C,seed,steps,Dmin,T0=args
    rnd=random.Random(seed)
    top=int(C*N)
    U=list(range(1,top+1))
    gs=list(range(1,int(C)+1))
    def ing(v,g): return v%g==0 and v<=g*N
    while True:
        V=set(rnd.sample(U,N))
        cnt={g:sum(1 for v in V if ing(v,g)) for g in gs}
        if all(N-cnt[g]>=Dmin for g in gs): break
    cur=miss(V,N); best=(cur,sorted(V))
    Vl=list(V)
    for s in range(steps):
        T=T0*(1-s/steps)**2+2e-5
        i=rnd.randrange(N); a=Vl[i]; b=rnd.randint(1,top)
        if b in V: continue
        ok=True
        for g in gs:
            c=cnt[g]-(1 if ing(a,g) else 0)+(1 if ing(b,g) else 0)
            if N-c<Dmin: ok=False;break
        if not ok: continue
        V.remove(a); V.add(b)
        m=miss(V,N)
        if m<=cur or rnd.random()<math.exp((cur-m)/T):
            cur=m; Vl[i]=b
            for g in gs: cnt[g]+=(1 if ing(b,g) else 0)-(1 if ing(a,g) else 0)
            if cur<best[0]: best=(cur,sorted(V))
        else:
            V.remove(b); V.add(a)
    d=min((N-sum(1 for v in best[1] if ing(v,g)),g) for g in gs)
    return (best[0],best[1],d,seed)

if __name__=="__main__":
    N=int(sys.argv[1]); C=float(sys.argv[2]); steps=int(sys.argv[3]); Dfrac=float(sys.argv[4]); nseed=int(sys.argv[5]); T0=float(sys.argv[6]) if len(sys.argv)>6 else 0.01
    Dmin=int(round(Dfrac*N))
    with Pool(min(nseed,14)) as p:
        res=p.map(anneal,[(N,C,1000+i,steps,Dmin,T0) for i in range(nseed)])
    res.sort()
    for m,V,d,seed in res[:4]:
        print(f"N={N} C={C} Dmin={Dmin} seed={seed} miss={m:.6f} dist={d} V={V}",flush=True)
    print("all misses:",[round(r[0],5) for r in res])
```
