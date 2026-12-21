# Lonely Runner: six reframings from outside the third-moment toolkit (Fable, 2026-12-20)

Scope: ideas only, no repo edits. I read `FRONTIER_INDEX.md` and the headings of `helium_ideas_2026_12_20.md` and avoided its eight ideas (cavity ratio, boundary handover, shift disintegration, Farey-conditioned measure, coprime-inverse net, wing matching, LP dual, fibre lift).

Notation: `δ = 1/N`, arcs `A_v = {t : ‖vt‖ < δ}`, `X = Σ_v 1_{A_v}`, `p = meas{X = 0}`. `D(V)` is the set of all divisors of elements of `V`, and `v_q = min{v ∈ V : q | v}`.

**What I actually checked** (exact arithmetic or brute force; the two throwaway scripts are `/private/tmp/claude-501/-Users-macthedan--t3-scratch-2026-12-15-can-you-examine-the-recent-89ae3468/f7809536-4b4f-4a88-a593-f11a0cc192cd/scratchpad/rad.py` and `/private/tmp/claude-501/-Users-macthedan--t3-scratch-2026-12-15-can-you-examine-the-recent-89ae3468/f7809536-4b4f-4a88-a593-f11a0cc192cd/scratchpad/chk.py`, in a session scratchpad that may be cleared):

| Claim | Check | Result |
| --- | --- | --- |
| Rademacher–Dedekind chain sum rule (Idea 1) | 6 random chains of reduced fractions, plus Farey `F_29` | exact equality every time (e.g. `809 = 3·270 − 1`) |
| Pair covariance formula with `B_2` (Idea 2) | 4 pairs against a 400k-point grid | agree to 3·10⁻⁶ |
| Triple kernel `K_3` (Idea 2) | one case by hand (`a = (1,1,1)`: `3δ² − 8δ³`) | agrees with direct hexagon-area computation |
| Primitive mass of `[N−1]` → `12/π²` (Idea 3) | `N = 200, 800` | `1.21552` vs `1.21585` |
| Rédei criterion (Idea 5) | 2303 random `(q, m, V)`, 1030 of them covers | cover ⇔ divisibility in all 2303 |

Everything else below is argument, not computation. Nothing here has been tested against your Lean exports or drafts.

## Ranking by upside × plausibility

| Rank | Idea | Wall | Upside | Plausibility | One-line status |
| ---: | --- | --- | --- | --- | --- |
| 1 | **3.** Primitive (Ramanujan) decomposition, effective runner count `k_eff`, `6/π²` barrier | D (asymptotic), A | High | High | Gives `gap ≥ 1/(2·k_eff(V))` in three lines and a hard ceiling `0.6079/k` for every nesting-blind method |
| 2 | **2.** Bernoulli kernels and the lobe sign law | A (quadratic height) | High | Medium-high | Exact signed weights depend on coefficients only mod `N`; raw mass at `H ≈ N` has mean-zero sign |
| 3 | **1.** Rademacher–Dedekind sum rule on cover chains | A | Very high | Medium-low | Exact topological identity; forces bounded height for exact tilings; robust version is open |
| 4 | **4.** Farey-gap renormalisation on the BCZ triangle | B(i) rank 1, C | High | Medium | Exact gap localisation and a limit formula; the arithmetic coupling between gaps is the unsolved part |
| 5 | **6.** Periodicity filtration, lcm-lifting, lopsided local lemma | B(ii) | Medium | High | Pointwise exact conditional law; only bites when dilations exceed `N` |
| 6 | **5.** Rédei polynomial of the discrete problem | D (exact `k = 10`) | Medium, long tail | Low-medium | Exact algebraic criterion; LRC threshold is exactly degree `2(q−1)`; no non-vanishing argument yet |

**A discrepancy to resolve first.** The brief describes Wall C as open past `O(1)` replacements, but `FRONTIER_INDEX.md` (rows "Near one grid" and `bounded-height/replacement.md`) records a Lean-verified result for `cN` arbitrary insertions. If that row is right, Wall C is closed for small fixed `c` and the live question is dense subsets of `g[KN]` for `K > 2.001`, which is where Idea 4 aims. I did not write a separate Wall C idea for that reason.

---

## 0. Shared setup: a cover is a fan of lattice vectors

Each arc centre `n/v` is a vector `(v, n) ∈ Z²`. Reduce it to a primitive vector `u = (q, a)` and record the cofactor `j = v/q`. A closed-arc cover of the circle is the same thing as a slope-ordered chain `u_0, …, u_m` with `u_m = u_0 + (0, q_0)` and

`N · d_i ≤ q_{i+1}/j_i + q_i/j_{i+1}`, where `d_i = det(u_i, u_{i+1}) ≥ 1`.

Three consecutive vectors satisfy `d_i·u_{i−1} + d_{i−1}·u_{i+1} = e_i·u_i` with `e_i = det(u_{i−1}, u_{i+1})`. At speed height `N^μ` the coefficients `d_i` are at most `2N^{μ−1}`. So **the chain's own relations sit exactly on your critical line `μ = 1 + α`**. If I read your `μ > 1 + α` theorems correctly, they say that links with determinants much smaller than the maximum are rare, which would make a cover at the critical line a near-tangent chain. That reading is mine and is untested against the drafts.

The dual statement (Helly in dimension one) is that a lonely time is a choice of one half-integer point `(v, m_v)` per speed with all pairwise determinants at most `(v + w)(1/2 − δ)`. Cover is a chain; loneliness is a clique. I use only the chain side below.

---

## Idea 1 (Wall A). The Rademacher–Dedekind sum rule on cover chains

**1. Core insight.** A closed chain carries an exact global identity that no count of relations can see, because it is a signature-type invariant of the fan. For any increasing chain of reduced fractions from `0/1` to `1/1`, with `d_i` as above and the type `p_i` defined by `u_{i+1} ≡ p_i·u_i (mod d_i)`:

`Σ_i [ (q_i/q_{i+1} + q_{i+1}/q_i)/d_i − 12·s(p_i, d_i) ] = 3m − 1`

Here `s` is the Dedekind sum. For `d_i ≡ 1` this is the Hall–Shiu index identity for Farey sequences, and the summand is the Rademacher function of the step matrix. I expect the identity is classical in that form; I have not seen it used for this problem. When `gcd(q_i, d_i) = 1`, the type is `p_i ≡ q_{i+1}/q_i (mod d_i)`: the ratio of consecutive speeds modulo their determinant.

**Why it captures tiling.** If link `i` is exactly tangent with cofactors 1, then `N·d_i = q_i + q_{i+1}`, so `u_i + u_{i+1} ≡ 0 (mod d_i)` and `p_i = −1`. Then `−12·s(−1, d) = (d−1)(d−2)/d`, which grows linearly in `d`. Substituting:

*Corollary (exact tangent tilings, primitive centres, cofactors 1, `gcd(q_i, d_i) = 1`).* `Σ_i d_i = 6m − 1 − N²`, equivalently `(2/N)·Σ q_i = 6m − 1 − N²`, together with `Σ 1/q_i = N/2`. Cauchy–Schwarz then puts `m` between `N(3N − √(5N² − 4))/4` and `N(3N + √(5N² − 4))/4`, asymptotically `0.19N²` and `1.31N²`, and the mean speed along the chain is below `3N`. Hand checks: `V = {1}, N = 2` gives `1 = 1`; `V = {1,2}, N = 3` gives `2 = 2`.

So an exact tiling cannot live at height `N^{1+α}`. That is single-grid height concentration, obtained from a topological identity and not from a moment.

**2. Sharp target lemma (robust version).** Let `V ⊂ [M, cM]` with `c < φ² ≈ 2.618`, so that `r + 1/r < 3` on every link. If the arcs cover, then along a minimal chain the mean of `−12·s(p_i, d_i)` is at least `3 − (c + 1/c)/d_min > 0`. *Target:* show that for `V` satisfying your sparse hypotheses (bounded hit scores, opposite divisor bounds), link types `p_i mod d_i` along any chain of length `≥ N^{1+c'}` are unbiased enough that this mean is `o(1)`. That would exclude covers at `μ = 1 + α` using a signed first-moment statistic over links.

**3. Self-falsification.** The identity holds for every chain, covering or not, so it cannot exclude a true cover by itself. On `[N−1]` at `1/N` every primitive arc is essential, the chain is all of `F_{N−1}`, every `d_i = 1`, and the rule reduces to Hall–Shiu (verified, `N = 30`). On `M + [N]` there is no closed chain, so the lemma's hypothesis fails and nothing is claimed; the prediction to test is that link types in its maximal runs do **not** average `−1/4 + O(1/H)`. For two unaligned grids the identity again holds trivially; I have no prediction there.

**4. 30-minute test.** For `N ≈ 60`, build the handover graph for (a) `M + [N]`, (b) your random sparse lists with `N²` relation mass, (c) a near-cover such as `[N−1]` with a few replacements. Extract maximal runs, compute `p_i`, `d_i`, and the empirical mean of `12·s(p_i, d_i)` per link. *Kill* if non-covering families show the same mean as the required `−3 + Σ(r + 1/r)/d` to within noise: then the rule does not discriminate.

**5. Honest risk.** Dedekind sums of random types are heavy-tailed (Cauchy-like at scale `log d`), so a required bias of size 3 per link is small against typical fluctuation. The corollary is rigid only for exactly tangent links; with integer slack `σ_i ≥ 1` the type becomes `−1 + σ_i/q_i`, which is arithmetically generic. I could not find a robust inequality and that is the most likely place this dies.

---

## Idea 2 (Wall A, the quadratic-height question). Bernoulli kernels and the lobe sign law

**1. Core insight.** Write `1_{A_v}(t) = 2δ + Σ_{m≠0} c_m·e(mvt)` with `c_m = sin(2πmδ)/(πm)`. The sign of `c_m` is `(−1)^{⌊2|m|/N⌋}` and `c_m = 0` when `N | 2m`. The miss probability is a signed sum over the relation lattice `R_V = {m ∈ Z^V : m·v = 0}`:

`p = Σ_{m ∈ R_V} Π_v γ(m_v)`, with `γ(0) = 1 − 2δ` and `γ(m) = −c_m` (conditionally convergent; smooth the arc edge to make it absolute).

The sign of a term is `(−1)^{|supp m| + #{coefficients in an odd lobe}}`. A weight built from `|c_m|`, or from a positive majorant, discards that sign. Summing a primitive relation over its multiples gives closed forms that depend on the coefficients **only through signed sums mod `N`**:

- Pairs (`v = ga`, `w = gb`, `gcd(a,b) = 1`): `Cov(A_v, A_w) = [B_2({(b−a)/N}) − B_2({(b+a)/N})]/(ab)`, `B_2(x) = x² − x + 1/6`.
- Triples (primitive `a_1v_1 ± a_2v_2 ± a_3v_3 = 0`, `a_i > 0`): the centred triple correlation is
  `K_3 = [B_3({(a_1+a_2−a_3)/N}) + B_3({(a_1−a_2+a_3)/N}) + B_3({(−a_1+a_2+a_3)/N}) − B_3({(a_1+a_2+a_3)/N})]/(3·a_1a_2a_3)`, `B_3(x) = x³ − 3x²/2 + x/2`.

Three consequences.

1. **Repulsion criterion.** Since `B_2` decreases in `‖x‖`, a pair repels (negative covariance) exactly when `‖(w+v)/(gN)‖ < ‖(w−v)/(gN)‖`: the *sum* is nearer to `gN·Z` than the *difference*. In `[N−1]` the strongest repellers are the tangent pairs `v + w = N`.
2. **A grid shorter than `N/2` never repels itself.** For `g[m]` with `m ≤ N/2`, every reduced pair has `a + b ≤ N` and `b ≤ N/2`, so `Cov = 2δ/b − 4δ² ≥ 0`. This is why `7[50] ∪ 11[50]` at `N = 100` misses more than Poisson.
3. **At coefficient height `H ≈ N` the kernel has mean zero.** `∫B_3 = 0` and `K_3` vanishes when all `a_i ≡ 0 (mod N)`. A family of full-size relations whose coefficient sums are equidistributed mod `N` contributes nothing after signs, whatever its absolute mass.

**2. Sharp target lemma.** *(Signed quadratic-height lemma.)* Let `F` be a family of primitive 3-term relations with `H = N^{1+o(1)}`, `D = N^{2+o(1)}`, of absolute weight `≍ N²` in your normalisation. Then `Σ_F K_3 = o(Σ_F |K_3|)` unless the map `a ↦ ({(±a_1 ± a_2 ± a_3)/N})` fails to equidistribute on `F`. Failure means a second-level congruence `a_1 ± a_2 ± a_3 ≡ small (mod N)` on a positive proportion of `F`, which is a relation among the *coefficients* and should feed a descent.

This is aimed at the open item "exclude the full-size relation alternative in critical-triples without short coefficient prediction lists". I have not read `critical-triples`, so I do not know whether its weight is already signed. If it is, this idea reduces to the equidistribution statement alone.

**3. Self-falsification.** The formulas are exact, so nothing true is excluded. On `[N−1]` at `1/N`: coprime `a < b` with `a + b < N` give `Cov = 2δ/b − 4δ²`, negative iff `b > N/2`, as it must be for a cover. On `M + [N]`, `M = NH`: reduced pairs have `ab ≈ M²`, so pair kernels are `O(1/(16H²))` of the independent value, matching the near-Poisson variance in helium's table (`2.137`). The triples `(M+i) − 2(M+j) + (M+l) = 0` have small positive `K_3`, entering `p` with sign `−1`, which is consistent with `p = 0.117 < e^{−2}`. On two unaligned half-length grids: consequence 2 above, no repulsion, positive miss.

**4. 30-minute test.** Take the relation families behind your critical-line counterexample lists (the ones reaching `N²` raw mass while missing half the circle). Recompute their total with `K_3` in place of the absolute weight and histogram `(a_1 ± a_2 ± a_3) mod N`. *Validate* if the signed total collapses by a power of `N`. *Kill* if your weights were already exact and signed, or if signed mass stays `≍ N²` on a non-covering list.

**5. Honest risk.** Covering does not force negative correlation at any fixed order: `X ≥ 1` is compatible with `S_2` above or below its independent value. So the kernels diagnose where cancellation *can* come from but do not by themselves prove a cover needs it. The lemma only removes a false alternative; it does not replace the all-order argument.

---

## Idea 3 (Wall D asymptotic, and Wall A). Primitive decomposition, effective runner count, and the `6/π²` barrier

**1. Core insight.** Group arcs by reduced centre. The centre `a/q` is a centre of `v` iff `q | v`, and the largest arc there has radius `δ/v_q`. Every other arc at that centre is nested and contributes nothing to the union. Hence the union of all arcs equals the union of the **primitive system** `{B(a/q, δ/v_q) : q ∈ D(V), gcd(a,q) = 1}`, and the mass splits exactly:

`2kδ = λ′ + W`, with `λ′ = 2δ·k_eff(V)`, `k_eff(V) = Σ_{q ∈ D(V)} φ(q)/v_q`, and `W` the nested waste.

Immediate consequences:

- **Waste-aware trivial bound.** `meas(∪ arcs) ≤ 2δ·k_eff`, so the lonely gap is at least `1/(2·k_eff(V))`. It is tight for `{1}` and `{1,2}`. For `[k]`, `k_eff ≈ (6/π²)k`, giving `0.82/k`. Because `k_eff` is dilation-invariant and subadditive, any union of dilated full grids also gets about `0.82/k`.
- **The barrier.** `[N−1]` at `1/N` is a cover whose primitive hit count takes only the values 1 and 2 and has `λ′ → 12/π² ≈ 1.2159`. So any method that proves "no cover" from the primitive system alone must stop at `λ′ < 12/π²`, which is clearance `(6/π²)/k ≈ 0.6079/k`. **To reach `2/(3k)` a proof must use nesting**: the fact that the divisor structure which makes a cover efficient also wastes mass.
- **Why the constant is 2.** The sharp cover is efficient on primitives (overlap only `12/π² − 1 = 0.216`) and pays `2 − 12/π² = 0.784` in waste. LRC says these two cannot both be small.
- **Ramanujan sum rules.** The primitive count has Fourier coefficients `X̂′(m) = Σ_{q ∈ D(V)} c_q(m)·sin(2πmδ/v_q)/(πm)` with `c_q` the Ramanujan sum, and for a cover `|X̂′(m)| ≤ λ′ − 1` for all `m ≠ 0`. At `m = 1` this reads `2δ·|Σ_{q ∈ D(V)} μ(q)/v_q| ≲ λ′ − 1`: a near-tiling needs a Möbius-balanced divisor set, as `[N−1]` has by the prime number theorem.

**2. Sharp target lemma.** *(Efficiency forces waste.)* There are absolute `η, c_0 > 0` such that if the primitive system covers with overlap `E[(X′ − 1)_+] ≤ η`, then `k_eff(V) ≤ (1 − c_0)·k`. Combined with the waste-aware bound this is a dichotomy for a cover at `δ = c/k`: if the overlap is at most `η` then `1 ≤ λ′ ≤ 2c(1 − c_0)`, and if it exceeds `η` then `2c ≥ λ′ ≥ 1 + η`. So a cover needs `c ≥ min{1/(2(1 − c_0)), (1 + η)/2}`. Either branch beats `1/(2k)` by a constant, and the two constants are separately optimisable against your `0.5355`.

A concrete sub-target: low waste means few pairs `(v, w)` with `w/v = a/b`, `b` bounded. Show that then the primitive pair overlaps are within `o(1)` of independent (use Idea 2's `B_2` formula), which forces overlap `≥ λ′²/2 − o(1)`.

**3. Self-falsification.** `[k]`: bound `0.82/k`, below the truth `1/(k+1)` for all `k` (`k = 3`: `0.2308 < 0.25`). `{1,2}`: `k_eff = 3/2`, bound `1/3`, exact. `M + [N]`: gcds divide differences below `N`, so `k_eff ≈ N − o(N)` and the bound is `≈ 1/(2N)`: no gain, correctly, since that set has no nesting. Two unaligned grids `g_1[m] ∪ g_2[m]`: `k_eff ≈ 2·(6/π²)m`, a real gain, consistent with their large miss measure.

**4. 30-minute test.** (a) Evaluate `k_eff/k` on the extremal or worst-case configurations in `gain71`. *Validate* if the configurations that limit `0.5355` have `k_eff/k < 0.93`, since then `1/(2k_eff)` already beats them. *Kill* the dichotomy if those configurations have `k_eff ≈ k`. (b) Small search (`k ≤ 9`, speeds `≤ 60`) for covers minimising `λ′`: is anything below `12/π²·k/(k+1)`? A cover with primitive mass near 1 would contradict the "efficiency forces waste" picture.

**5. Honest risk.** The waste-aware bound is elementary and may already be folklore or implicit in your distinct-centre moments. The target lemma is where the content is, and the low-waste branch is the same higher-order independence problem as Wall A; this idea reorganises the asymptotic problem but may not shorten it.

---

## Idea 4 (Wall B(i) in rank one, and what is left of Wall C). Farey-gap renormalisation on the BCZ triangle

**1. Core insight.** For a set `X` inside one grid at bounded height, the cover problem splits exactly into one finite problem per Farey gap, and the gap enters only through a point of the Boca–Cobeli–Zaharescu triangle `Ω = {α, α′ ≤ 1, α + α′ ≥ 1}`. Three exact lemmas:

- **S (skeleton forcing).** If the arcs cover and `q < N`, then `q ∈ D(X)`. The point `a/q` is at distance at least `1/(qr) > δ/r` from every other centre `b/r`, so only its own arc covers it.
- **P (no patches below `N`).** A speed `x < N` has all its centres in `F_{N−1}`. Only speeds `≥ N` can fill a hole between skeleton centres.
- **G (gap localisation).** Let `u = (q, a)`, `u′ = (q′, a′)` be neighbours in `F_{N−1}`, `α = q/N`, `α′ = q′/N`. Every centre strictly inside the gap is `w = xu + yu′` with coprime `x, y ≥ 1`. In units where the gap has length 1, `w` sits at `τ = yα′/(xα + yα′)` with radius `αα′/((xα + yα′)·j_w)`, and the endpoints have radii `α′/j_q` and `α/j_{q′}`. Here `j` is the cofactor of the least multiple in `X` (infinite if there is none). The skeleton alone closes the gap iff `α′/j_q + α/j_{q′} ≥ 1`.

Two consequences. First, a **limit formula**: Farey pairs equidistribute on `Ω`, and `Σ_gaps F(q/N, q′/N)/(qq′) → (6/π²)·∬_Ω F/(αα′)` (the normalisation is `∬_Ω dα dα′/(αα′) = π²/6`). So whenever the cofactor field depends on `(q, q′)` through `(α, α′)` and residues to a fixed modulus, `p_N(X)` converges to an explicit integral of a local miss function. Second, a **supply bound**: a speed `s ≥ N` supplies patch length at most `τ_W(s)·O(1/(Ns))` per exposed centre, where `τ_W` counts divisors of `s` in `[N, CN]`, and `τ_W(s)/s ≤ 1/N`. Insertions of height far above `N` are close to inert as patches, which suggests (I have only the length count, not a proof) that replacement problems reduce to `X ⊂ [KN]`.

The BCZ index `κ = ⌊(1 + α)/α′⌋` is the Hall–Shiu index of Idea 1, so the sum rule there is a Birkhoff sum over the periodic BCZ orbit. Athreya–Cheung identify BCZ as a cross-section of the horocycle flow, which is the same dynamics your Ratner argument uses, in symbolic form.

**2. Sharp target lemma.** *(Local rigidity.)* Fix `K`. If `X ⊂ [KN]`, `|X| ≤ N − 1`, and the local miss function vanishes for almost every `(α, α′) ∈ Ω`, then `j_q = 1` for all but `o(N)` of the `q < N` (or the dilated analogue `j_q = m` for `q` coprime to `m`). Proposed route: near the tangency edge `α + α′ ≤ 1 + η` the skeleton must be at full radius unless interior centres of denominator `≈ N` are present, and the supply bound caps how many of those `N − 1` speeds can provide.

**3. Self-falsification.** `[N−1]` at `1/N`: the field is the two endpoints with `j = 1`, every gap closes since `α + α′ ≥ 1`, the formula returns `p = 0`, and the primitive mass it computes is `(6/π²)·∬_Ω (α + α′)/(αα′) = 12/π²`, agreeing with Idea 3. `M + [N]`: Lemma G is still exact, but the local field has `x, y ≈ H` and the local problem becomes the three-distance problem; there is no finite renormalised picture, and the idea makes no claim. Two unaligned grids `g_1[N/2] ∪ g_2[N/2]`: Lemma S fails at any prime `q ∈ (N/2, N)` not dividing `g_1 g_2`, so an uncovered point is exhibited at once, correctly.

**4. 30-minute test.** Take a structured family, for example `X_N = ([N−1] minus the multiples of 3 in (2N/3, N)) ∪ {2q : those q}`. Compute `p_N` by brute force at `N = 60, 120, 240`, and separately by sampling Farey pairs and evaluating the local miss via Lemma G. *Validate* on agreement and convergence. *Kill* if the limit depends on the arithmetic of `(q, q′)` beyond residues to a small modulus, because then the local calculus does not close.

**5. Honest risk.** One speed supplies centres in many gaps at once (all or nothing). If that coupling is dropped, the cheapest zero-miss field costs only about `k_eff ≈ 0.61N` speeds, so the uncoupled problem cannot prove anything at budget `N − 1`. The coupling is exactly where the waste of Idea 3 lives and I have no clean way to carry it into the local picture. Your `height-mill` may already do this bookkeeping to `2.001N`.

---

## Idea 5 (Wall D, exact small `k`). The Rédei polynomial of the discrete problem

**1. Core insight.** Fix a prime `q` dividing no speed, and let `m` be the largest integer below `δq`. All times `a/q` are hit iff every unit of `F_q` is of the form `±v/j` with `j ≤ m`. Equivalently

`P_{V,m}(z) = Π_{v ∈ V} Π_{j=1}^{m} (v² − j²z²) ≡ 0 mod (z^{q−1} − 1)` in `F_q[z]`.

The degree is `2mk`. The trivial bound is the range `deg < q − 1`. At `δ = 1/(k+1)` one has `m(k+1) < q`, hence `2mk < 2(q−1)`: **the LRC threshold is exactly degree `2(q−1)`**. In that range `P = (1 − z^{q−1})·H` with `deg H = 2mk − (q−1) < q − 1`, which forces a block of at least `m − 1` middle coefficients of `P` to vanish mod `q`, plus the antisymmetry `[z^{2i}]P + [z^{2i+q−1}]P ≡ 0`. Over `Z` those coefficients are nonzero integers of alternating sign.

**2. Sharp target lemma.** None that I believe yet. The honest statement is a question: *is there a non-vanishing argument for products of dilates of the fixed polynomial `Φ_m(y) = Π_{j ≤ m}(1 − j²y²)` in the degree range `[q−1, 2(q−1))`?* A partial target for `k = 10`: use the vanishing block and the Wilson-type congruence `[z^{q−1}]P ≡ −Π v^{2m}` as algebraic constraints on residue patterns that survive your prime-ceiling certificate.

**3. Self-falsification.** The criterion is an equivalence, so it excludes nothing true. `V = [k]`, `q = k + 1` prime: `m = 0`, `P = 1`, not a cover, matching the lonely times `a/(k+1)`. For primes `q > k + 1`, `[k]` *is* strictly hit at every `a/q`, so the congruence holds; `k = 2`, `q = 5` gives `(1 − z²)(4 − z²) ≡ z⁴ − 1`. That is the weakness: the sharp set satisfies the whole family at every prime except where it has slack. `M + [N]` and two grids: the criterion simply reports non-cover at suitable `q`.

**4. 30-minute test.** For `k ≤ 6` and all `V` in a box, record the smallest prime at which `P ≢ 0` and the rank of the vanishing block over neighbouring primes. *Kill* if this reproduces residue enumeration with no shorter certificate, which is what I expect unless the block conditions interact across primes.

**5. Honest risk.** This is a restatement with one striking coincidence (the degree threshold) and no mechanism. Evaluating `P` is no cheaper than enumerating `a`. I list it because the coincidence is cheap to probe and polynomial-method arguments tend to work exactly at such thresholds, not because I see the proof.

---

## Idea 6 (Wall B(ii), hybrid sets). Periodicity filtration, lcm-lifting, and a lopsided local lemma

**1. Core insight.** Let `F_L` be the σ-algebra of sets invariant under `t ↦ t + 1/L`. Every event `A_w` with `L | w` lies in `F_L`. For any speed `v`, with `L′ = L/gcd(L, v)`:

`P(A_v | F_L)(t) = #{j mod L′ : ‖vt + j/L′‖ < δ}/L′`, so `|P(A_v | F_L) − 2δ| ≤ 1/L′` **pointwise**.

No Fourier analysis and no hypothesis on `v`. If `L′ < N/2` the conditional law equals `(1/L′)·1{‖L′vt‖ < L′δ}`: against anything `F_L`-measurable, `v` behaves exactly like the multiple `lcm(L, v)` with radius fattened by `L′` and weight `1/L′` (**lcm-lifting**). Three uses:

- **Hybrid sets.** For `V = g[m] ∪ S`, all grid events are in `F_g`, so `p ≥ |M_G|·(1 − Σ_{s ∈ S} (2/N + gcd(g, s)/g))`, where `M_G` is the grid's miss set.
- **Chain rule.** For any ordering, `p ≥ (1 − 2δ)·Π_{i ≥ 2} (1 − 2δ − gcd(v_1,…,v_i)/gcd(v_1,…,v_{i−1}))_+`. It is nontrivial only for divisibility towers with ratios above `N`.
- **Lopsided local lemma.** If each `v` has a modulus `L_v` with `L_v/gcd(L_v, v) ≥ N/η` and at most `D` speeds not divisible by `L_v`, where `e·(2 + η)(D + 1) ≤ N`, then `p > 0`. The dependency graph is directed; that is allowed.

**2. Sharp target lemma.** *(Grid-majority hybrids.)* If `V = g[θN] ∪ S` with `θ > 1/2`, `|S| = (1 − θ)N`, and `Σ_s gcd(g, s)/g ≤ (2θ − 1)/2`, then `p ≥ |M_G|·(2θ − 1)/2 ≥ c(θ) > 0`, with no condition on the height or additive structure of `S`. The complementary speeds, those sharing most of `g`, are lcm-lifted into the grid's own dilation class, which is the case helium's Idea 4 treats. At `θ = 1/2` the union bound is exactly 1 and one needs a relative overlap bound `E[(X_S − 1)_+ | M_G] > 0`; the same conditional law gives the pair term.

**3. Self-falsification.** `[N−1]`: in any ordering the running gcd reaches 1, the factor is `(1 − 2δ − 1)_+ = 0`, and nothing is claimed. `M + [N]`: the same. Two unaligned grids `7[50] ∪ 11[50]` at `N = 100`: `gcd(7, 11j)/7 ≥ 1/7` for each of 50 speeds, the sum exceeds 1, and nothing is claimed, although the true miss is `0.16`. The lemma needs dilations larger than `N`; with coprime dilations and `g_1 ≥ N²` the gcd sum is at most `1/8`, and it gives `p > 0` whenever the second grid is shorter than about `0.43N`.

**4. 30-minute test.** Brute-force `p` for `g[0.6N] ∪ (0.4N random speeds)` with `g` a prime near `N²`, `N = 60`, and compare with `|M_G|·(0.2 − Σ gcd/g)`. The lemma itself is a two-line proof and cannot fail; what can fail is usefulness. *Kill* if `many-grids` or `mixed-subcover` already contain it.

**5. Honest risk.** It bites only when `g/gcd(g, s) ≥ N`, and at the 50/50 split it needs a second-order relative estimate that I have not done. It is a lemma that removes a case, not a corridor.

---

## How the six fit together

- Ideas 1 and 4 are the same object seen twice: the cover chain is a periodic BCZ orbit, the sum rule is its Birkhoff sum, and the cofactor field is a cocycle over it.
- Idea 3 says what the cocycle must pay (waste) for the chain to be efficient, and gives the ceiling `0.6079/k` that tells you when a method has to start using it.
- Idea 2 is the Fourier shadow of tangency: repelling pairs are those with `v + w ≡ 0 (mod gN)`, which is the chain condition `N·d = q + q′` at `d = g`.
- Ideas 5 and 6 are independent of the rest.

## What I would run first

1. Idea 3 test (a): `k_eff/k` on the configurations that limit `gain71`. It is one function and decides whether the dichotomy is worth pursuing.
2. Idea 2 test: recompute your critical-line counterexample masses with `K_3`. If the signed mass collapses, the quadratic-height alternative is a sign artefact.
3. Idea 1 test: the Dedekind-bias histogram on handover runs. This is the cheapest way to learn whether the sum rule discriminates at all.
