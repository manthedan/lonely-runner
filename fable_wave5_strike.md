# Wave 5B strike report (Claude Fable 5.2, 2026-12-20)

Target: stability of almost-covers at linear height, `V ⊂ [1, CN]`, with the primary goal `C = 3`.

Status words used below. **PROVED** means a complete proof is in this file and the statement was checked by exact arithmetic with zero violations. **IMPORTED** means taken from the workspace and not re-audited here. **HEURISTIC** and **CONJECTURE** are labelled as such and nothing depends on them.

---

## 0. Headline verdict

**Full stability below `3N` is not proved.** I did not find a proof that `p_N(V) → 0` with `V ⊂ [1,(3−κ)N]` forces `V` to be close to `[N]` or `2[N]`, and I do not claim one. What follows is a set of exact laws that hold strictly past `2N` (most of them at every height), an explicit structural dichotomy below `5N/2`, and one precisely stated missing lemma.

### 0.1 What is proved

| # | Statement | Range |
|---|---|---|
| Thm 1 | **Band law.** `b/M` is a strict witness iff `s = b⁻¹` satisfies `js ∉ ±V (mod M)` for `0 ≤ j ≤ ⌊M/N⌋`. Confirms the brief's `K(M)` identity on `[N,2N)` and its `(kN,(k+1)N)` extension, with one endpoint correction. | all `M`, all heights |
| Cor 1.7 | **Four-set law.** For coprime `x,z` with `max(H,2N−1) < 2x+z < 3N`: `x⁻¹ mod (2x+z)` is a strict witness iff `V ∩ {x, 2x, z, x+z} = ∅`. | `H < 3N` |
| Cor 1.8 | **Extended mediant (Schur) law.** For coprime `x<y`, `N ≤ x+y < 2N`, `2x+y > H`: `x⁻¹ mod (x+y)` is a strict witness iff `x, y, x+y ∉ V`. Generalises Wave 4 Theorem B (no requirement `x,y < N`). | `H < 3N` |
| Thm 2 | **Robust transfer** with explicit weights: `p_N(V) ≥ 2 Σ_{M≤D} w_M K(M)`. Self-contained replacement for the lower half of the Wave 5A inequality. | all heights |
| Thm 3 | **Collision identity and walls**, including the correct parity dichotomy. | first band |
| Thm 4 | **Translation law** (new). For unblocked moduli `M_1, M_2, M_3` in arithmetic progression with difference `d`, every `z ∈ V` in the upper range with `z+2d ∉ V` is paid for by a collision at `M_1`, a collision at `M_2`, or a witness at `M_3`. | `H < 3N` only |
| Thm 5 | **Exact local law** at every Farey point and an exact Farey formula for `p_N(V)`. | all heights |
| Thm 6 | **Band forcing.** `#{uncovered a/q + y/q} ≥ φ(q) − W_q(y)`, with an integrated lower bound for `p_N(V)`. Helium's C1 prime-band forcing `Σ_k |V ∩ [kN−p, kN+p)| ≥ p−1` is re-derived as Corollary 6.1. | all heights |
| Thm 7 | **One-third law.** A missing low speed `u` costs `|V ∩ (N,H]| ≥ (1/3)·#{M ∈ (N+u,2N) coprime to u}` up to witnesses. Explicit inequality in Corollary 7.2. | `H+u ≤ 3N`; factor `3m_*` at any height |

Consequences worth stating in words:

1. **Exact covers below `3N` that omit speed 1 have at least `(N−2)/3` speeds above `N`** (Corollary 7.1).
2. **Explicit dichotomy below `5N/2`** (Corollary 7.2). With `τN = |V ∩ (N,H]|` and `δ = p_N(V)`: for every `θ > 0` and `0 < η ≤ 1/2`, the number of missing `u < N/2` with `#{M ∈ (N+u,(2−η)N] : gcd(M,u)=1} ≥ (3τ+θ)N` is at most `5δN/(4ηθ)`. So if `τ ≤ 1/3 − θ`, then `V` contains all but `5δN/(4ηθ)` of the speeds `u < N/2` that are coprime to at least `(1 − 2θ)N` moduli in `(N+u, (2−η)N]`, which are the small rough speeds.
3. **Near translation invariance** (Corollary 4.1). For primes `p_1 < p_2 < p_3` in arithmetic progression inside `(max(N, 2H/3), 2N)`, none of them in `V` and none with `2p_i ∈ V`: the number of `z ∈ V` with `z > H − p_3 − 2d` and `z + 2d ∉ V` is at most `(2N−p_1) + (2N−p_2) + 2 + K(p_1) + K(p_2) + 2K(p_3)`.

### 0.2 Corrections and flags for the audit

- **Band endpoints.** The band for `κ` is `κN ≤ M < (κ+1)N`, not the open interval. At `M = 2N` the forbidden residues are already `0, ±1, ±2`.
- **The parity shortcut is false as usually stated.** "Fewer than `(1/2−δ)N` odd elements, so even moduli give `K ≥ cN²`" fails for `2[N]`, which has no odd element and `K = 0`, because every even `M ≤ 2N` is blocked. The correct statement is Corollary 3.3: an even `M ∈ [N,2N)` either divides an element of `V` or has `K(M) ≥ φ(M) − 2|V_odd|`. Also, moduli `M = 2p` alone give at most order `N²/ln N` witnesses; a bound `cN²` needs all even unblocked moduli.
- **`3[N]` must be allowed as a target near `3N`.** `3[N−1] ∪ {x}` lies in `[1, 3N−3]` and is an exact cover. "Close to `[N]` or `2[N]`" is only plausible for `H ≤ (3−κ)N`, with constants that degenerate as `κ → 0` (Section 8.3 gives numbers).
- **The first band alone cannot prove stability.** The odd numbers below `2N` have `K(M) = 0` for every `M ∈ [N,2N)`, and miss about `0.11`. They are detected only by the zeroth band.
- **Helium's C1.** I did not find the source statement in the workspace. I re-derived it from Theorem 5 (Corollary 6.1), with half-open windows exactly as quoted in the brief, and verified it on exact covers.
- **Wave 1A's `N = 12` cover.** The original set is not in the workspace. I reconstructed two exact covers of that type by search and used them in every test (Section 7.2).
- **Wave 5A** (`s²/24 ≤ p_N(V) ≤ 4√s`) and **Wave 3B** are IMPORTED. Nothing here depends on them; Theorem 2 is proved from scratch.

### 0.3 The remaining gap

One lemma (Section 8, **Lemma G**, CONJECTURE): for fixed `κ, ε`, an almost-cover inside `[1,(3−κ)N]` has at most `εN` speeds above `(2+ε)N`. Together with the IMPORTED result through `2.001N` (bounded-height/height-mill in `FRONTIER_INDEX.md`) this would give stability below `(3−κ)N`. The tools in this report stop at Lemma G for a specific, identifiable reason, described in Section 8.2.

---

## 1. Conventions

`N ≥ 3` is an integer, `V` a finite set of positive integers, `H ≥ max V` an integer. `‖x‖` is the distance to the nearest integer.

- `A_v = {t ∈ 𝕋 : ‖vt‖ < 1/N}`, `U_V = 𝕋 ∖ ∪_{v∈V} A_v` (closed), `p_N(V) = λ(U_V)`. A point `t` is *uncovered* iff `‖vt‖ ≥ 1/N` for all `v ∈ V`.
- `D(V)` is the set of positive divisors of elements of `V`. A modulus `M` is *blocked* if `M ∈ D(V)`.
- For `q ∈ D(V)`, `v_q` is the smallest multiple of `q` in `V` and `k(q) = v_q/q`. For `q ∉ D(V)` put `k(q) = ∞` and `1/(Nk(q)) = 0`.
- A reduced fraction `b/M` is a **strict witness** if `N·dist(bv, Mℤ) > M` for all `v ∈ V`, that is `‖bv/M‖ > 1/N`. This is the Wave 5A convention. `K(M)` is the number of strict witnesses with denominator `M`.
- `κ_M = ⌊M/N⌋`. The *`κ`-th band* is `κN ≤ M < (κ+1)N`. `K_1 = Σ_{N ≤ M < 2N} K(M)`.
- For `M ≥ 3` a *fold class* is a pair `{s, −s} ⊂ (ℤ/M)^×`. Since `M ≥ 3`, `s ≠ −s`, so there are `φ(M)/2` fold classes.
- `Top = V ∩ (N, H]`, `T = [1,N] ∖ V`. When `|V| = N`, `|Top| = |T|`. Only Corollary 4.1 uses `|V| = N`, and only for cosmetic reasons.

Nothing below assumes `|V| = N` unless stated.

---

## 2. The band law

### Theorem 1 (band law)

Let `M ≥ 1`, `κ = ⌊M/N⌋`, `b ∈ (ℤ/M)^×` and `s = b⁻¹ (mod M)`. Then `b/M` is a strict witness if and only if

`V ∩ (js + Mℤ) = ∅` for every integer `j` with `|j| ≤ κ`.

Consequently `K(M) = #{s ∈ (ℤ/M)^× : js ∉ V (mod M) for all |j| ≤ κ}`.

**Proof.** For `v ∈ V` the number `dist(bv, Mℤ)` is a non-negative integer. Since `κ ≤ M/N < κ+1`, the inequality `dist(bv, Mℤ) > M/N` holds iff `dist(bv, Mℤ) ≥ κ+1`, iff `bv ≢ j (mod M)` for all `|j| ≤ κ`. Multiplying by the unit `s` gives `v ≢ js (mod M)`. The map `b ↦ b⁻¹` is a bijection of `(ℤ/M)^×`, which gives the count. ∎

### Corollaries

**1.1 (blocking).** If `M ∈ D(V)` then `K(M) = 0`. (Take `j = 0`.)

**1.2 (gcd-safety).** If `s` is a unit and `js ≡ ±v (mod M)` with `j ≠ 0`, then `gcd(v,M) = gcd(j,M)`, which divides `j`. So an element `v` with `M ∤ v` and `gcd(v,M) > κ` obstructs no `s`. In the first band this says every `v` with `1 < gcd(v,M) < M` is safe. In the second band `gcd ≥ 3` is safe, but `gcd(v,M) = 2` is not: such `v` can equal `±2s`.

**1.3 (counting bound).** If `M ∉ D(V)` then `K(M) ≥ φ(M) − 2κ·#{v ∈ V : gcd(v,M) ≤ κ}`.

*Proof.* Fix `v` with `g = gcd(v,M) ≤ κ`. A unit `s` is obstructed by `v` only if `js ≡ ±v` for some `1 ≤ j ≤ κ` with `gcd(j,M) = g`. For such `j` and a fixed sign the congruence `js ≡ ±v (mod M)` has exactly `g` solutions `s` modulo `M`. There are at most `⌊κ/g⌋` values of `j ≤ κ` divisible by `g`. So `v` obstructs at most `2·⌊κ/g⌋·g ≤ 2κ` units. ∎

**1.4 (zeroth band).** If `M < N` and `M ∉ D(V)` then `K(M) = φ(M)`.

**1.5 (first band, the brief's identity).** If `N ≤ M < 2N` and `M ∉ D(V)` then

`K(M) = φ(M) − |{±v mod M : v ∈ V, gcd(v,M) = 1}| = φ(M) − 2h_M`,

where `h_M` is the number of fold classes containing an element of `V`. This holds at `M = N` as well.

**1.6 (second band, doubling law).** If `2N ≤ M < 3N` and `M ∉ D(V)`, a unit `s` gives a strict witness `s⁻¹/M` iff `s ∉ ±V` and `2s ∉ ±V (mod M)`.

**1.7 (four-set law).** Let `x, z ≥ 1` be coprime with `max(H, 2N−1) < M := 2x+z < 3N`. Then `x⁻¹ mod M` is a strict witness iff `V ∩ {x, 2x, z, x+z} = ∅`.

*Proof.* `gcd(x,M) = gcd(x,z) = 1`, and `M > H` so `M ∉ D(V)`. Since `M > H`, each residue class modulo `M` contains at most one element of `[1,H]`, namely its representative in `[1,M−1]`. The representatives of `x, −x, 2x, −2x` are `x, x+z, 2x, z` (note `2x < M`). Apply 1.6. ∎

**1.8 (extended mediant / Schur law).** Let `1 ≤ x < y` be coprime with `N ≤ M := x+y < 2N` and `2x + y > H`. Then `x⁻¹ mod M` is a strict witness iff `x ∉ V`, `y ∉ V` and `x+y ∉ V`.

*Proof.* `gcd(x,M) = 1`. The multiples of `M` in `[1,H]`: only `M`, because `2M = 2x+2y > 2x+y > H`. The elements of `[1,H]` congruent to `x`: only `x`, because `x + M = 2x+y > H`. The elements congruent to `−x ≡ y`: only `y`, because `y + M = x+2y > 2x+y > H`. Apply 1.1 and 1.5. ∎

**1.9 (few coprime Schur triples in the complement).** The number of coprime pairs `x<y` with `N ≤ x+y < 2N`, `2x+y > H` and `x, y, x+y ∉ V` is at most `K_1/2`.

*Proof.* Distinct pairs give distinct `(M, x)` with `x < M/2`, hence distinct fold classes, and each gives the two witnesses `±x⁻¹`. ∎

**Relation to Wave 4 Theorem B.** Theorem B assumes `H/3 < q, q′ < N` and `q+q′ ≥ N`, which implies the hypotheses of 1.8 with `{x,y} = {q,q′}`. Corollary 1.8 drops the condition `y < N`. For `H = (3−κ)N` its range is `(1−κ)N < x < N`, `x < y < 2N − x`, a band of width `κN` on each side of `N`. It is empty at `κ = 0`, in agreement with Section 3.5(1) of the Wave 4 report. The shape "no `x, y, x+y` all outside `V`" is the sum-free condition on the complement of `V`, restricted to coprime pairs in that band.

**General band.** For `κN ≤ M < (κ+1)N` the forbidden residues of `bv` are `0, ±1, …, ±κ`, elements with `gcd(v,M) > κ` not divisible by `M` are safe, and each remaining `v` kills at most `2κ` units. This is the brief's `(kN,(k+1)N)` statement, with the closed left endpoint.

---

## 3. Robust transfer

### Theorem 2 (robust transfer)

Let `D ≥ 1` and for `M ≤ D` put

`w_M = min{ ((κ_M+1)N − M)/(M·N·H), 1/(2D²) }`.

Then `p_N(V) ≥ 2·Σ_{M=1}^{D} w_M·K(M)`.

**Proof.** Let `b/M` be a strict witness and `ρ = ((κ_M+1)N − M)/(MNH) > 0`. By Theorem 1, `‖vb/M‖ ≥ (κ_M+1)/M` for all `v ∈ V`. For `|θ| ≤ ρ` and `v ≤ H`,

`‖v(b/M + θ)‖ ≥ (κ_M+1)/M − Hρ = 1/N`.

So the interval of radius `ρ` about `b/M` lies in `U_V`. Two distinct reduced fractions with denominators at most `D` differ on `𝕋` by at least `1/D²`. So the open intervals of radius `w_M ≤ 1/(2D²)` about the strict witnesses with `M ≤ D` are pairwise disjoint subsets of `U_V`. ∎

In the tests the bound reaches `0.61·p_N(V)` (the `N = 32` outlier, `D = 122`).

---

## 4. Collisions, walls and the parity dichotomy

For `M ≥ 3` let `r_M = #{v ∈ V : gcd(v,M) = 1}`, let `h_M` be the number of fold classes modulo `M` that contain an element of `V`, and `coll_M = r_M − h_M ≥ 0`.

### Theorem 3

Let `N ≤ M < 2N` and `M ∉ D(V)`.

1. **Collision identity.** `coll_M = r_M − φ(M)/2 + K(M)/2`.
2. **Walls.** For every `d | M`: `K(M) ≥ φ(M) − 2·#{v ∈ V : gcd(v,d) = 1}`.
3. **Tiling defect.** The number of fold classes containing zero or at least two elements of `V` is at most `K(M)/2 + coll_M`.
4. The number of `v ∈ V` coprime to `M` whose fold class contains another element of `V` is at most `2·coll_M`.

**Proof.** (1) is Corollary 1.5 rewritten: `K(M) = φ(M) − 2h_M`. (2) `h_M ≤ r_M ≤ #{v : gcd(v,d) = 1}`. (3) Empty classes number `φ(M)/2 − h_M = K(M)/2`. A class with `m ≥ 2` elements contributes `m − 1 ≥ 1` to `coll_M`. (4) A class with `m ≥ 2` elements contributes `m ≤ 2(m−1)` elements. ∎

**Corollary 3.3 (parity dichotomy).** For every even `M ∈ [N,2N)`: either `M ∈ D(V)`, or `K(M) ≥ φ(M) − 2|V_odd|`. If `H < 3N`, then `M ∈ D(V)` iff `M ∈ V` or `2M ∈ V`. Hence

`K_1 ≥ Σ_{M even, N ≤ M < 2N, M ∉ D(V)} [φ(M) − 2|V_odd|]_+`.

The same holds with `2` replaced by any `d` and `V_odd` by `{v : gcd(v,d) = 1}`.

This is the correct form of the "few odd elements" shortcut. For `2[N]` the sum is empty. For "`2[N]` with `εN` evens swapped to odds" the moduli `M` and `M/2`-doubles removed from `V` become unblocked and the sum is positive, which is what the table in Section 7.3 shows.

---

## 5. The translation law

This is special to heights below `3N`. It makes rigorous the "sheets move with integer velocities" plan in Section 3.5(5) of the Wave 4 report for the top sheet.

### Theorem 4 (translation law)

Let `H < 3N`. Let `d ≠ 0` be an integer and `M_1`, `M_2 = M_1 + d`, `M_3 = M_1 + 2d` be integers in `[N, 2N)`, each greater than `2H/3`, none in `D(V)`. Define

`Z = { z ∈ V : z > H − M_3 − 2d, z + 2d ≥ 1, z + 2d ∉ V, gcd(z,M_1) = gcd(z,M_2) = gcd(z+2d,M_3) = 1 }`.

(a) The elements of `[1,H]` in the fold class of `z + 2d` modulo `M_3` are among

`z + 2d`, `z − M_1`, `M_1 − z`, `2M_2 − z`.

(b) For each `z ∈ Z` at least one of the following holds:
- (i) `z − M_1 ∈ V` or `M_1 − z ∈ V`, so the fold class of `z` modulo `M_1` contains two elements of `V`;
- (ii) `2M_2 − z ∈ V`, so the fold class of `z` modulo `M_2` contains two elements of `V`;
- (iii) the fold class of `z + 2d` modulo `M_3` contains no element of `V`, so `±(z+2d)⁻¹ mod M_3` are strict witnesses.

(c) `|Z| ≤ 2·coll_{M_1} + 2·coll_{M_2} + 2·K(M_3)`.

**Proof.** (a) The class consists of the integers `z + 2d + kM_3` and `−(z+2d) + kM_3`, `k ∈ ℤ`. Use `M_3 = M_1 + 2d` and `2M_3 − 2d = 2M_2`.

- `z + 2d + kM_3`: `k = 0` gives `z + 2d`. `k = −1` gives `z − M_1`. `k ≤ −2` gives at most `z − M_1 − M_3 < 0`, because `M_1 + M_3 = 2M_2 > 4H/3 > z`. `k ≥ 1` gives at least `z + 2d + M_3 > H` by the first condition on `z`.
- `−(z+2d) + kM_3`: `k ≤ 0` gives at most `−(z+2d) ≤ −1`. `k = 1` gives `M_1 − z`. `k = 2` gives `2M_2 − z`. `k ≥ 3` gives at least `3M_3 − 2d − z = M_3 + 2M_2 − z > 2H − z ≥ H`.

(b) `z + 2d` is a unit modulo `M_3`. If its fold class contains no element of `V` we are in case (iii) by Corollary 1.5, since `M_3 ∉ D(V)`. Otherwise by (a) and `z + 2d ∉ V`, one of `z − M_1`, `M_1 − z`, `2M_2 − z` lies in `V`. The first two are congruent to `±z` modulo `M_1` and differ from `z` (`M_1 − z = z` would give `M_1 = 2z`, impossible as `gcd(z,M_1) = 1` and `M_1 ≥ 3`). The third is congruent to `−z` modulo `M_2` and differs from `z` (`z = M_2` contradicts `gcd(z,M_2) = 1`). Since `z` is a unit modulo `M_1` and `M_2`, these are collisions in unit fold classes.

(c) By Theorem 3(4), at most `2·coll_{M_1}` elements `z` are in case (i) and at most `2·coll_{M_2}` in case (ii). In case (iii) map `z` to the empty fold class of `z + 2d` modulo `M_3`. There are `K(M_3)/2` empty classes. A given class `{±c}` is the image of `z` only if `z ≡ c − 2d` or `z ≡ −c − 2d (mod M_3)`, and each residue class has at most two elements in `[1,H]` because `H < 3M_3/2`. So at most `4·K(M_3)/2` elements are in case (iii). ∎

**Corollary 4.1 (prime triples).** Let `H < 3N` and let `p_1, p_2, p_3` be primes in arithmetic progression with difference `d ≠ 0`, all in `(max(N, 2H/3), 2N)`, with `p_i ∉ V` and `2p_i ∉ V`. Then every `z ∈ V` satisfies the three coprimality conditions automatically, and

`#{z ∈ V : z > H − p_3 − 2d, z + 2d ≥ 1, z + 2d ∉ V} ≤ 4|V| − (p_1 − 1) − (p_2 − 1) + K(p_1) + K(p_2) + 2K(p_3)`.

With `|V| = N` the right side is `(2N − p_1) + (2N − p_2) + 2 + K(p_1) + K(p_2) + 2K(p_3)`.

*Proof.* The multiples of `p_i` in `[1,H]` are `p_i` and `2p_i` (as `3p_i > 2H`), so `p_i ∉ D(V)` and every `z ∈ V` is coprime to `p_1` and `p_2`. If `p_3 | z + 2d` with `z + 2d ≥ 1`, then `z + 2d ∈ {p_3, 2p_3}` or `z + 2d ≥ 3p_3`. These give `z = p_1`, `z = 2p_2`, or `z ≥ p_3 + 2p_2 > H`, all excluded. For a prime `p ∉ D(V)`, `r_p = |V|` and Theorem 3(1) gives `2·coll_p = 2|V| − (p−1) + K(p)`. ∎

**Reading.** If the `K`'s are small and the three primes lie within `ηN` of `2N`, then the part of `V` above `H − 2N + O(ηN)` is invariant under `z ↦ z + 2d` up to about `4ηN` exceptions. For `[N]` this is correct and nearly sharp: `|Z| = 2d` while the bound is `2d + 2(2N − p_3) + d + 2`.

**Limits of Theorem 4.** These are the reasons it does not finish the problem.

1. The budget `(2N − p_1) + (2N − p_2)` is forced by the collision identity and is larger than the step `2d`. Iterating the translation from the top of `[1,H]` therefore cannot show that the strip `V ∩ (2N, H]` is empty or small.
2. Bounding `K(p_i)` by `p_N(V)` is only possible on average over moduli (Theorem 2 controls `Σ_M K(M)`, not single terms). Primes have density `1/ln N`, so averaging over prime triples loses a logarithm. Removing it needs moduli with no small prime factor, for which coprimality is no longer automatic. I have the bookkeeping for that version only as a sketch, and it is not claimed.
3. The theorem needs unblocked moduli. If `V` contains many of the candidates `M` or `2M`, nothing is said. Section 8.2 explains why this is the real obstruction.

---

## 6. The exact local law and band forcing

### Theorem 5 (exact local law)

Let `1 ≤ q < N`, `a ∈ (ℤ/q)^×` and `c ≡ −a⁻¹ (mod q)` (for `q = 1`: `a = 0`, `c = 0`). Let `x > 0`, `y = 1/x` and `t = a/q + y/q`.

(a) `t` is covered if and only if there are an integer `i ≥ 0` and `v ∈ V` with `v ≡ ic (mod q)` and `|vy − i| < q/N`, equivalently `|v − ix| < qx/N`.

(b) Let `q′_a` be the unique integer in `[N−q, N−1]` with `a·q′_a ≡ −1 (mod q)`. Then

`p_N(V) = Σ_{q=1}^{N−1} (1/q) Σ_{a ∈ (ℤ/q)^×} λ{ y ∈ (0, 1/q′_a) : |vy − i| ≥ q/N for all v ∈ V and all i ≥ 0 with i ≡ −va (mod q) }`.

**Proof.** (a) `‖vt‖ < 1/N` iff `|va/q + vy/q − m| < 1/N` for some `m ∈ ℤ`, iff `|vy − i| < q/N` with `i = mq − va`. The integers of this form are exactly those with `i ≡ −va (mod q)`, which is `v ≡ ic (mod q)`. If `i ≤ −1` then `|vy − i| ≥ 1 > q/N`, so only `i ≥ 0` can occur.

(b) Consecutive fractions `a/q < a′/q′` of the Farey sequence of order `N−1` satisfy `a′q − aq′ = 1` and `N − q ≤ q′ ≤ N−1`, so `q′ = q′_a`, and `a′/q′ − a/q = 1/(qq′)`. The open intervals `(a/q, a/q + 1/(qq′_a))` over all reduced `a/q` with `q ≤ N−1` partition `𝕋` up to a finite set. Each is parametrised by `t = a/q + y/q`, `y ∈ (0, 1/q′_a)`, with `dt = dy/q`. Apply (a). ∎

### Theorem 6 (band forcing)

Let `1 ≤ q < N` and `y > 0` with `y ≥ 1/(N·k(q))`. Let `unc_q(y)` be the number of `a ∈ (ℤ/q)^×` with `a/q + y/q` uncovered, and

`W_q(y) = Σ_{v ∈ V} Σ_{i ≥ 1 : |vy − i| < q/N, gcd(i,q) = gcd(v,q)} gcd(i,q)`.

Then `unc_q(y) ≥ φ(q) − W_q(y)`, and

`p_N(V) ≥ Σ_{q=1}^{N−1} (1/q) ∫_{1/(Nk(q))}^{1/(N−1)} [φ(q) − W_q(y)]_+ dy`.

**Proof.** Let `a` be a unit with `a/q + y/q` covered, and take `(i, v)` from Theorem 5(a). If `i = 0` then `q | v` and `vy < q/N`, so `v < q/(Ny) ≤ q·k(q) = v_q`, contradicting the minimality of `v_q` (and impossible if `q ∉ D(V)`). So `i ≥ 1` and `ic_a ≡ v (mod q)`. For fixed `(i,v)` put `g = gcd(i,q)`. The congruence `ic ≡ v (mod q)` is solvable only if `g | v`; a unit solution `c` forces `gcd(v,q) = g`; and then the solutions form one class modulo `q/g`, that is `g` classes modulo `q`. Since `a ↦ c_a` is a bijection of units, at most `W_q(y)` units `a` are covered. The integral bound follows from Theorem 5(b), because `1/(N−1) ≤ 1/q′_a` for every `a`. ∎

**Corollary 6.1 (prime-band forcing; Helium's C1).** Let `p < N` be prime and `p_N(V) = 0`. Then

`Σ_{k ≥ 1} Σ_{v ∈ V ∩ [kN−p, kN+p)} ω(k,v) ≥ p − 1`,

where `ω(k,v) = 1` if `p ∤ k` and `p ∤ v`, `ω(k,v) = p` if `p | k` and `p | v`, and `ω = 0` otherwise. In particular if `max V ≤ CN` and `p > C`, then `Σ_{k=1}^{C} |V ∩ [kN−p, kN+p)| ≥ p − 1`.

*Proof.* Take `x = N − ε`, `y = 1/x`, with `ε > 0` small. Then `y ≥ 1/N ≥ 1/(Nk(p))`, and `|v − ix| < px/N` reads `iN − p − ε(i − p/N) < v < iN + p − ε(i + p/N)`. Only finitely many `(i,v)` with `v ≤ max V` are relevant, and `i − p/N > 0`. So for all small `ε` the integer solutions are exactly `iN − p ≤ v ≤ iN + p − 1`, and `W_p(y)` equals the left side of the claim. Since `λ(U_V) = 0`, `unc_p(y) = 0` for almost every `y`, hence for some such `y`, and Theorem 6 gives `W_p(y) ≥ p − 1`. If `max V ≤ CN`, a window with `k ≥ C+1` starts at `kN − p > CN`, so only `k ≤ C` occur, and `p > C` gives `ω ≤ 1`. ∎

The half-open windows `[kN−p, kN+p)` come from approaching `x = N` from below. The bound is attained: `[N−1]` with `p = 2` has slack `0`.

**Corollary 6.2 (dilated windows).** The same argument at any `x` with `N−1 < x ≤ N·k(p)` gives, for exact covers and almost every such `x`: `Σ_{i ≥ 1} ω(i,v)·#{v ∈ V : |v − ix| < px/N} ≥ p − 1`. So if a prime `p < N` is missing from `V` (`k(p) ≥ 2`), then for almost every `x ∈ (N−1, 2N]` the set `V` has at least `p − 1` weighted points within `px/N` of the positive multiples of `x`. The robust form is the integral in Theorem 6.

**Corollary 6.3 (seed inequality).** Let `ξ_q = q/N`, `y_1 = min{1/N, (2 − ξ_q)/H}` and `h_q = Σ 1/v` over `v ∈ V` with `gcd(v,q) = 1` and `(1 − ξ_q)/y_1 < v < (1 + ξ_q)·N·k(q)`. Then

`p_N(V) ≥ Σ_{q=1}^{N−1} [ (φ(q)/q)·(y_1 − 1/(Nk(q))) − (2/N)·h_q ]_+`.

*Proof.* For `y < (2 − ξ_q)/H` no `i ≥ 2` can satisfy `|vy − i| < ξ_q` with `v ≤ H`. So on `(1/(Nk(q)), y_1)` only `i = 1` matters: `a` is covered iff some `v ≡ c_a (mod q)` has `y ∈ ((1−ξ_q)/v, (1+ξ_q)/v)`, an interval of length `2q/(Nv)`, which meets `(1/(Nk(q)), y_1)` only if `v` is in the stated range. Such `v` is coprime to `q` and determines `a`. Sum over `a` with weight `1/q` and use Theorem 5(b), noting `y_1 ≤ 1/N < 1/q′_a`. ∎

Corollary 6.3 is weak in practice (it sees only the first lobe). The integral in Theorem 6 is the usable form: it reaches `0.84·p_N(V)` in the tests.

---

## 7. The one-third law

### Theorem 7 (one-third law)

Let `1 ≤ u < N/2` with `u ∉ V`. Let `ℳ` be any set of integers `M` with `N + u < M < 2N` and `gcd(M,u) = 1`. Let `unc_ℳ(u)` be the number of `M ∈ ℳ` for which `u⁻¹ mod M` is a strict witness, and

`m_* = max_{1 ≤ W ≤ H+u} #{ j ∈ ℤ : W/(2N) < j < W/N }`.

Then `|ℳ| ≤ 3·m_*·|Top| + unc_ℳ(u)`. Moreover `m_* = 1` if `H + u ≤ 3N`, and `m_* ≤ ⌈(H+u)/(2N)⌉` always.

**Proof.** Let `M ∈ ℳ` not be counted in `unc_ℳ(u)`. By Corollaries 1.1 and 1.5, either `M | v` for some `v ∈ V`, or some `v ∈ V` has `v ≡ ±u (mod M)`.

- `v = jM`, `j ≥ 1`: then `v ≥ M > N`. Put `e = 0`.
- `v ≡ u`: `v ≠ u` since `u ∉ V`, and `0 < u < M`, so `v = u + jM` with `j ≥ 1` and `v > N`. Put `e = u`.
- `v ≡ −u`: `v = jM − u` with `j ≥ 1`, so `v ≥ M − u > N`. Put `e = −u`.

In each case `v ∈ Top`, `e ∈ {−u, 0, u}`, `W := v − e = jM` with `1 ≤ W ≤ H + u`, and `N < M < 2N` gives `W/(2N) < j < W/N`. For fixed `(v,e)` the number of possible `j`, hence of `M = W/j`, is at most `m_*`. There are `3|Top|` pairs `(v,e)`.

If `W ≤ 3N` then `j ∈ {1,2}`, and `j = 1` needs `W < 2N` while `j = 2` needs `W > 2N`, so `m_* = 1`. In general an open interval of length `W/(2N)` contains at most `⌈W/(2N)⌉` integers. ∎

**Summation.** Fix `M ∈ [N,2N)`. Distinct `u < N/2 ≤ M/2` lie in distinct fold classes, and each witness class gives two strict witnesses. Hence for any family of sets `ℳ_u`:

`Σ_u unc_{ℳ_u}(u) ≤ (1/2)·Σ_{M ∈ ∪ℳ_u} K(M)`.

**Corollary 7.1 (exact covers without speed 1).** If `p_N(V) = 0`, `max V ≤ 3N − 1` and `1 ∉ V`, then `|V ∩ (N, H]| ≥ (N−2)/3`.

*Proof.* Take `u = 1` and `ℳ = (N+1, 2N) ∩ ℤ`, so `|ℳ| = N − 2` and `m_* = 1`. A strict witness would give `p_N(V) > 0` by Theorem 2. ∎

**Corollary 7.2 (explicit one-third inequality).** Let `max V ≤ H ≤ 5N/2` and `0 < η ≤ 1/2`. For `u < N/2` let `c′_u(η) = #{M : N+u < M ≤ (2−η)N, gcd(M,u) = 1}`. Then

`p_N(V) ≥ (4η/(5N²))·Σ_{u < N/2, u ∉ V} [ c′_u(η) − 3|Top| ]_+`.

Consequently, with `τ = |Top|/N` and `δ = p_N(V)`: for every `θ > 0`,

`#{u < N/2 : u ∉ V, c′_u(η) ≥ (3τ + θ)N} ≤ 5δN/(4ηθ)`.

*Proof.* `H + u ≤ 3N`, so `m_* = 1`. By Theorem 7 with `ℳ_u = {M : N+u < M ≤ (2−η)N, gcd(M,u)=1}` and the summation remark, `Σ_{N ≤ M ≤ (2−η)N} K(M) ≥ 2·Σ_u [c′_u(η) − 3|Top|]_+`. In Theorem 2 take `D = 2N − 1`. For `N ≤ M ≤ (2−η)N`: `(2N − M)/(MNH) ≥ ηN/(2N·N·H) ≥ η/(5N²)`, and `1/(2D²) ≥ 1/(8N²) ≥ η/(5N²)`. So `w_M ≥ η/(5N²)`. ∎

Recall `#{M ∈ (A, A+L] : gcd(M,u) = 1} ≥ L·φ(u)/u − 2^{ω(u)}`, so `c′_u(η) ≥ ((1−η)N − u)·φ(u)/u − 2^{ω(u)}`. In words: a missing speed `u` forces `τ ≥ (1/3)(1 − η − u/N)·φ(u)/u` up to an error controlled by `δ`.

**Corollary 7.3 (any fixed height).** If `max V ≤ CN` then Theorem 7 holds with `3m_* ≤ 3⌈(2C+1)/4⌉`. So at every fixed height an almost-cover that omits a positive proportion of small rough speeds has at least `c_C·N` speeds above `N`, with `c_C = 1/(3⌈(2C+1)/4⌉) − o(1)`.

**What Theorem 7 does not give.** It bounds `τ` from below when low speeds are missing. Stability needs the opposite direction as well (a classification of sets with `τ ≥ 1/3`), and that is Lemma G territory.

---

## 8. The remaining bottleneck

### 8.1 The missing lemma

**Lemma G (CONJECTURE: top-strip exclusion).** For all `κ, ε ∈ (0,1)` there are `δ > 0` and `N_0` such that for `N ≥ N_0`: if `V ⊂ [1,(3−κ)N]`, `|V| = N` and `p_N(V) ≤ δ`, then `|V ∩ ((2+ε)N, (3−κ)N]| ≤ εN`.

**Conditional reduction.** `FRONTIER_INDEX.md` records (bounded-height/height-mill, IMPORTED, not re-audited): "Through `2.001N` with `o(N)` outliers, almost covers approach `[N−1]` or `2[N−1]` within `o(N)` edits." If that statement holds in the quantified form "for every `ε` there are `δ, ε′` such that `p_N(V) ≤ δ` and `|V ∖ [1, 2.001N]| ≤ ε′N` imply distance at most `εN` from `[N−1]` or `2[N−1]`", then Lemma G with `ε ≤ min(ε′, 0.001)` gives stability on `[1,(3−κ)N]`. The auditor should check that the recorded theorem really has this form.

Lemma G is false at `κ = 0` (`3[N−1]`), and its `δ` must tend to `0` with `κ`. Section 8.3 measures this.

### 8.2 Why the present tools stop here

Write `H = (3−κ)N` and `S = V ∩ (2N, H]`.

1. **Counting is not decisive in the second band.** For a prime `M ∈ (H, 3N)` the four-set law (Corollary 1.7) says the `(M−1)/2` fold classes must each meet `{x, 2x, z, x+z}`. Every `v ∈ V` serves exactly two classes (`v` or `M − v`, and whichever of `v/2`, `(M−v)/2` is an integer). So `N` speeds can serve `2N` classes while only about `1.5N` are needed. There is slack `N/2`, so no contradiction, and the slack is what `S` can use.
2. **Theorem 4 has a rigid budget.** Its defect allowance `(2N − M_1) + (2N − M_2)` is forced by the collision identity and exceeds the translation step. It shows that the upper part of `V` is nearly periodic along admissible steps, but it cannot show that a nearly periodic `S` is small.
3. **Blocked windows.** Theorems 3, 4 and 7 and Corollary 1.8 use moduli in `[N,2N)` that divide no element of `V`. For `H < 3N` a modulus `M` is blocked iff `M ∈ V` or `2M ∈ V`. The counting in Theorem 3 is tight only for moduli within `o(N)` of `2N` with `φ(M)/M` close to `1`. A set that contains a positive proportion of the rough integers just below `2N`, or of their doubles, switches a positive proportion of these moduli off. `2[N]`, `3[N]` and the odd numbers below `2N` all do exactly this with a different residue class, and the first band is blind to the last one (`K_1 = 0`, Section 7.3). So the blocked case is not an artefact: it contains the extremal examples and at least one non-cover that only the zeroth band detects.
4. **The bottom sheet.** Theorem 4 controls `z > H − M_3 − 2d`, roughly `z > (1−κ)N`. The speeds below that are constrained only through the zeroth band (cofactors `k(q)`) and Theorem 6.

So the first thing a proof of Lemma G has to settle is the blocked case. The statement below follows from stability; I do not know that it implies Lemma G, and it is offered as the next target, not as an equivalent form.

**Lemma G′ (CONJECTURE: blocked-window form).** Fix `κ, ε`. Let `V ⊂ [1,(3−κ)N]`, `|V| = N`, `p_N(V) ≤ δ`. Then, up to `εN` elements, the set `B = {M ∈ ((2−η)N, 2N) : M ∈ V or 2M ∈ V}` is one of `∅`, the even numbers, or (only in the limit `κ → 0`) the multiples of 3 in that window.

HEURISTIC, not a proof: if no modulus in the window is blocked and coprimality losses are ignored, Theorem 4 forces each sheet of `V` to be nearly full or nearly empty, and Theorem 7 then forces the `[N]` pattern. The work is in the mixed case, where `B` is a positive-density set that is not a residue class. There the unblocked moduli form the complementary set, the admissible translation steps `2d` are differences inside it, and one needs a classification of the possible periodic structures. I expect a finite case analysis after a `W`-trick, but I have not carried it out, and the logarithm loss described under Theorem 4 has to be removed first.

### 8.3 Evidence on Lemma G (numerical, weak)

All values are float sweeps from heuristic searches. They are upper bounds on the minimum, not certificates.

| Constraint | `N` | best miss found |
|---|---|---|
| far `≥ 0.25N` from `g[N]` (`g ≤ 3`), `≥ 0.2N` speeds above `2.1N`, `H ≤ 2.9N` | 24, 32, 48, 64 | 0.0083, 0.0065, 0.0075, 0.0103 |
| same with `≥ 0.1N` speeds above `2.1N` | 32, 48 | 0.0029, 0.0057 |
| truncated 3-grid `3[⌊H/3⌋]` plus free speeds, `H = 2.7N`, greedy and swap descent, `≥ 0.2N` above `2.1N` | 24, 36, 48, 60 | 0.0108, 0.0104, 0.0082, 0.0094 |
| same, `H = 2.9N` | 36, 48 | 0.0027, 0.0022 |
| far `≥ 0.3N` from `g[N]`, no top constraint, `H < 3N` | 40, 56, 80 | 0.0029, 0.0039, 0.0039 |

No decay in `N` is visible in any row, which is consistent with Lemma G. The truncated 3-grid rows show the `κ`-dependence: the floor is about `0.009` at `κ = 0.3` and about `0.0025` at `κ = 0.1`. Any proof of Lemma G must therefore produce `δ(κ) → 0`, apparently between linear and quadratic in `κ`. The unconstrained winners keep at most three speeds above `2N` (Wave 4B: `p_32 = 0.00024`), so near-covers avoid the top strip when allowed to.

The low values at small `N` in the last row (and the Wave 4B outlier `0.00024` at `N = 32`) do not persist: `0.0016, 0.0019, 0.00024, 0.0034, 0.0046` at `N = 16, 24, 32, 48, 64` and the values above at `40, 56, 80`.

---

## 9. Verification ledger

All scripts are reproduced verbatim in Appendix B and their complete raw output is in Appendix A. Exact rational arithmetic (`fractions.Fraction`) is used for every identity and inequality; float sweeps are used only for the searches and for the large-`N` table. Python 3, standard library only.

### 9.1 Test sets

`battery.py` builds, for each `N`: `[N]`, `[N−1]`, `2[N]`, `3[N]`, `3[N−1] ∪ {1}`, the Wave 4B outlier (`N ∈ {16,24,32,48,64}`), `2[N]` with the top `N/5` evens replaced by the top odds, `2[N]` with `N/5` random evens replaced by random odds, `[N/2] ∪ (N, 3N/2]`, the shifted interval `[N/2, 3N/2)`, the first `N` non-multiples of 3, the non-multiples of 3 at the top of `[3N)`, `[ρ] ∪ {evens ≤ 2N−ρ}`, the odd numbers below `2N`, `(N, 2N]`, `[N]` with `q → 2q` on `(N/2, 3N/4]`, and random subsets of `[3N)` and `[2N]`. These include every family named in the brief. Every theorem was run on this battery; the two `N = 12` exact covers were added where the script loops over `N = 12`.

### 9.2 The required special instances

- **`N = 32` outlier** (`t1.py`). Exact value `p_32 = 2879/12019968 = 0.000239518…`, as stated in the brief. Strict witnesses: `8/63, 55/63, 5/91, 86/91`, as stated. `K = 4`, `H = 61`, `s = K/H² = 0.001075`, and `s²/24 = 4.8·10⁻⁸ ≤ p ≤ 4√s = 0.131`. Theorem 2 gives `0.606·p`.
- **`N = 12` exact covers** (`ver2.py`, `ver6.py`). Reconstructed by constrained search, since Wave 1A's set is not in the workspace: `E12a = {1,4,6,7,10,11,13,16,17,18,19,23}` (distance 6 from `[12]`, `max = 23 < 2N`) and `E12b = {3,9,12,21,30,33,39,48,51,54,57,69}`. Both have `p_12 = 0` exactly, and both satisfy `|V ∩ g[14]| ≤ 7` for every `g`, matching the description in `FRONTIER_INDEX.md`. Every law above holds on both, in particular Corollary 6.1 for all primes below 12 and Theorem 7 on `E12b` (which omits speed 1, `H = 69`: `10 ≤ 81`).
- **Grids.** `[N]`, `[N−1]`, `2[N]`, `3[N]`, `3[N−1] ∪ {1}` have `p_N = 0` exactly at `N = 12, 16, 24, 30, 45`, have `K(M) = 0` for all `M`, and satisfy Corollary 6.1 with minimum slack `0` (at `[N−1]`, `p = 2`).

### 9.3 Results per statement

| Statement | Script | Instances | Violations |
|---|---|---|---|
| Thm 1, Cor 1.2, 1.3, 1.5, 1.6; Thm 3 (identity, walls) | `ver1.py` | 108 sets, 8356 `(V,M)` pairs | 0 |
| Cor 1.7 four-set law | `ver6.py` | 22,694 `(M,x)` pairs | 0 |
| Cor 1.8 extended mediant law; Thm 3(3) | `ver5.py` | 51,023 pairs | 0 |
| Thm 2 | `ver2.py` | 110 sets, 241 nontrivial `(V,D)` | 0 (best ratio 0.606) |
| Thm 4 (a), (b), (c); Cor 4.1 | `ver3.py` | 760 sets, 27,168 triples, 106,858 `z`; 222 prime triples | 0 |
| Thm 5(a) | `ver4.py` | 3000 random rational points | 0 |
| Thm 5(b) against the exact sweep | `ver4.py` | 130 sets | 0 mismatches |
| Thm 6 pointwise | `ver6.py` | 4400 `(V,q,y)`, 498 with equality and `unc > 0` | 0 |
| Thm 6 integrated against exact `p_N` | `ver6.py` | 88 sets | 0 (best ratio 0.836) |
| Cor 6.1 on exact covers | `ver6.py` | 230 `(cover, prime)` pairs | 0 (min slack 0) |
| Cor 6.3 | `ver4.py` | 130 sets, per `q` and total | 0 (nontrivial on 13) |
| Thm 7 (exact, simple and summed forms) | `ver5.py` | 443 sets, 2680 missing `u` | 0 |
| Cor 7.2 against exact `p_N` | `ver8.py` | 288 sets, 864 tests, 199 nontrivial | 0 (best ratio 0.296) |

### 9.4 Adversarial mixtures

Float sweep (`ver7.py`). `b0, b1, b2` are the numbers of strict witnesses with `M < N`, `N ≤ M < 2N`, `2N ≤ M < 3N`; "T2" is the lower bound of Theorem 2 with `D = 2H`.

| Family (`N = 96`) | miss | `K` | `b0 / b1 / b2` | T2 bound |
|---|---|---|---|---|
| `2[N]`, top 10% evens → top odds | 0.0156 | 1086 | 292 / 514 / 130 | 0.0046 |
| `2[N]`, 10% random evens → random odds | 0.0504 | 2506 | 190 / 422 / 662 | 0.0149 |
| `3[N]`, 10% random → non-multiples of 3 | 0.0443 | 5014 | 216 / 414 / 616 | 0.0134 |
| `[N]`, top 10% → their doubles | 0.0007 | 76 | 0 / 60 / 8 | 0.0002 |
| `2[N]`, top 30% evens → top odds | 0.0981 | 4768 | 912 / 882 / 1324 | 0.0275 |
| `2[N]`, 30% random evens → random odds | 0.0837 | 4526 | 312 / 838 / 1402 | 0.0261 |
| `3[N]`, 30% random → non-multiples of 3 | 0.0916 | 10160 | 344 / 916 / 1334 | 0.0272 |
| `[N]`, top 30% → their doubles | 0.0144 | 956 | 0 / 606 / 140 | 0.0045 |
| `[N/2] ∪ (N, 3N/2]` | 0.1015 | 2926 | 1186 / 696 / 1044 | 0.0320 |
| shifted `[N/2, 3N/2)` | 0.1238 | 4126 | 0 / 1392 / 2734 | 0.0423 |
| first `N` non-multiples of 3 | 0.1161 | 2396 | 690 / 346 / 1360 | 0.0251 |
| `[N/2] ∪ {evens ≤ 3N/2}` | 0.0737 | 2280 | 798 / 674 / 808 | 0.0220 |
| odd/even three-block mixture, `ρ = 1/3` | 0.0291 | 890 | 0 / 784 / 106 | 0.0109 |
| outlier-style (drop 30% smoothest, add 6-rough) | 0.0670 | 1986 | 434 / 42 / 716 | 0.0144 |

The misses are stable in `N` (Appendix A lists `N = 48, 96, 192, 384`): for example shifted interval `0.1229, 0.1238, 0.1251, 0.1249`, non-multiples of 3 `0.1159, 0.1161, 0.1162, 0.1163`, 30% top swap `0.0974, 0.0981, 0.1014, 0.1026`. None of the mixtures is an almost-cover. The one to watch is "`[N]`, top `ρN` → doubles" (`0.0007` at 10%, `0.0144` at 30%), whose miss is small but positive and scales with the edit distance, as stability predicts.

Odd numbers below `2N`: `K_1 = 0` at `N = 16, 24, 32, 48`, zeroth-band counts `23, 55, 95, 227`, miss `0.107, 0.110, 0.111, 0.112`.

---

## 10. Suggested audit order

1. Theorem 1 and Corollaries 1.5 to 1.8. Short, and everything else uses them.
2. Theorem 2. Check the disjointness radius and the inequality `‖v(b/M+θ)‖ ≥ (κ+1)/M − H|θ|`.
3. Theorem 7 and Corollary 7.2. Check the three cases and the count `m_*`.
4. Theorem 5 and Theorem 6, then Corollary 6.1. Check the exclusion of `i = 0` and the half-open windows.
5. Theorem 4. Check the enumeration in part (a), which is where `H < 3N` and `M_i > 2H/3` are used, and the factor 4 in part (c).
6. The quantified form of the imported `2.001N` theorem needed in Section 8.1.

---

## Appendix A: raw outputs

Output of `t1.py`, `ver1.py` to `ver6.py`, `ver8.py`, `ver7.py 48 96 192 384`, then the search logs.

```
$ python3 t1.py
p_32 = 2879/12019968 0.000239518108534066
M 63 witnesses [8, 55]
M 91 witnesses [5, 86]
K= 4 H= 61 s= 0.0010749798441279225 s^2/24= 4.814923605338719e-08 4sqrt(s)= 0.13114754098360656
16 H 29 K 6 band0 0 band1 4 band2 2 rest 0 miss 0.0016279644268773763 dist (7, 1)
24 H 54 K 10 band0 0 band1 4 band2 4 rest 2 miss 0.0019284817312902464 dist (7, 1)
32 H 61 K 4 band0 0 band1 2 band2 2 rest 0 miss 0.00023951810853405087 dist (11, 1)
48 H 92 K 52 band0 0 band1 40 band2 4 rest 8 miss 0.0034334190080072963 dist (15, 1)
64 H 168 K 220 band0 82 band1 40 band2 40 rest 58 miss 0.00464061926884083 dist (21, 1)
0.08s user 0.01s system 98% cpu 0.083 total

$ python3 ver1.py
sets 108 | (set,M) pairs 8356
clean-form mismatches 0 | first-band formula mismatches 0 | second-band doubling-form mismatches 0
gcd-safety violations 0 | counting-bound violations 0 | collision-identity violations 0 | wall violations 0
0.55s user 0.00s system 99% cpu 0.551 total

$ python3 ver2.py
N=12 exact covers (far from grids): 0 0 | caps |V cap g[14]|: [7, 5, 2, 2, 1, 2] [3, 1, 7, 2, 1, 4]
sets 110 | nontrivial (set,D) instances 241 | violations 0 | best ratio bound/p (0.6058790229523464, 32, 'outlier W32', 122)
0.41s user 0.00s system 99% cpu 0.417 total

$ python3 ver3.py
{'triples': 27168, 'zchecked': 106858, 'tri_viol': 0, 'cand_viol': 0, 'ineq_viol': 0, 'nontriv': 20399, 'prime_triples': 222, 'prime_auto_viol': 0, 'prime_ineq_viol': 0, 'sets': 760}
0.15s user 0.00s system 99% cpu 0.158 total

$ python3 ver4.py
pointwise local law: tests 3000 mismatches 0
sets 130 | exact-formula mismatches 0 | seed per-q violations 0 | seed total violations 0 | seed nontrivial 13
  N=24 [N]                                           p=0.000000 seed=0.000000
  N=24 [N-1]                                         p=0.000000 seed=0.000000
  N=24 2[N]                                          p=0.000000 seed=0.000000
  N=24 3[N]                                          p=0.000000 seed=0.000000
  N=24 3[N-1]+{1}                                    p=0.000000 seed=0.000000
  N=24 outlier W24                                   p=0.001928 seed=0.000000
  N=24 2[N], top 4 evens -> top odds                 p=0.034481 seed=0.000000
  N=24 2[N], 4 random evens -> random odds           p=0.050598 seed=0.000000
  N=24 [N/2] u (N,3N/2]                              p=0.104920 seed=0.000000
  N=24 shifted [N/2,3N/2)                            p=0.120208 seed=0.003820
  N=24 first N non-multiples of 3                    p=0.114060 seed=0.000000
  N=24 non-multiples of 3 in top of [3N)             p=0.116949 seed=0.000000
  N=24 V_rho: [rho] u evens<=2N-rho                  p=0.070593 seed=0.000000
  N=24 odds below 2N                                 p=0.110077 seed=0.000000
  N=24 (N,2N]                                        p=0.118538 seed=0.000000
  N=24 [N] thinned: q->2q for q in (N/2, 3N/4]       p=0.039290 seed=0.000000
  N=24 random0 in [3N)                               p=0.086511 seed=0.003343
  N=24 random1 in [3N)                               p=0.097820 seed=0.001620
  N=24 random2 in [3N)                               p=0.116581 seed=0.000000
  N=24 random3 in [3N)                               p=0.123276 seed=0.000000
  N=24 random0 in [2N]                               p=0.062773 seed=0.003927
  N=24 random1 in [2N]                               p=0.120398 seed=0.001310
  N=32 [N]                                           p=0.000000 seed=0.000000
  N=32 [N-1]                                         p=0.000000 seed=0.000000
  N=32 2[N]                                          p=0.000000 seed=0.000000
  N=32 3[N]                                          p=0.000000 seed=0.000000
  N=32 3[N-1]+{1}                                    p=0.000000 seed=0.000000
  N=32 outlier W32                                   p=0.000240 seed=0.000000
  N=32 2[N], top 6 evens -> top odds                 p=0.048514 seed=0.000000
  N=32 2[N], 6 random evens -> random odds           p=0.060005 seed=0.001368
  N=32 [N/2] u (N,3N/2]                              p=0.105813 seed=0.000000
  N=32 shifted [N/2,3N/2)                            p=0.123926 seed=0.003627
  N=32 first N non-multiples of 3                    p=0.114382 seed=0.001257
  N=32 non-multiples of 3 in top of [3N)             p=0.113000 seed=0.000000
  N=32 V_rho: [rho] u evens<=2N-rho                  p=0.072035 seed=0.000000
  N=32 odds below 2N                                 p=0.110775 seed=0.000000
  N=32 (N,2N]                                        p=0.115714 seed=0.000000
  N=32 [N] thinned: q->2q for q in (N/2, 3N/4]       p=0.036410 seed=0.000000
  N=32 random0 in [3N)                               p=0.111893 seed=0.000000
  N=32 random1 in [3N)                               p=0.120502 seed=0.001713
  N=32 random2 in [3N)                               p=0.073977 seed=0.000000
  N=32 random3 in [3N)                               p=0.086745 seed=0.000000
  N=32 random0 in [2N]                               p=0.075809 seed=0.000986
  N=32 random1 in [2N]                               p=0.084739 seed=0.000000
1.07s user 0.00s system 99% cpu 1.080 total

$ python3 ver5.py
{'sets': 443, 'u_checked': 2680, 'viol_exact': 0, 'viol_simple': 0, 'nontrivial': 19, 'schur_pairs': 51023, 'schur_mismatch': 0, 'tiling_viol': 0, 'sum_viol': 0}
  N=40 rand                                       |Top|=9  2*sum_u[c'_u-3|Top|]_+=22 <= K_1=186
  N=34 rand                                       |Top|=2  2*sum_u[c'_u-3|Top|]_+=38 <= K_1=56
  N=31 rand                                       |Top|=3  2*sum_u[c'_u-3|Top|]_+=18 <= K_1=54
  N=34 rand                                       |Top|=2  2*sum_u[c'_u-3|Top|]_+=40 <= K_1=60
  N=38 rand                                       |Top|=1  2*sum_u[c'_u-3|Top|]_+=30 <= K_1=36
  N=23 rand                                       |Top|=5  2*sum_u[c'_u-3|Top|]_+=12 <= K_1=74
  N=34 rand                                       |Top|=3  2*sum_u[c'_u-3|Top|]_+=26 <= K_1=54
  N=20 rand                                       |Top|=3  2*sum_u[c'_u-3|Top|]_+=2 <= K_1=34
  N=16 rand                                       |Top|=2  2*sum_u[c'_u-3|Top|]_+=2 <= K_1=22
  N=30 rand                                       |Top|=6  2*sum_u[c'_u-3|Top|]_+=20 <= K_1=84
  N=34 rand                                       |Top|=7  2*sum_u[c'_u-3|Top|]_+=2 <= K_1=102
  N=36 rand                                       |Top|=1  2*sum_u[c'_u-3|Top|]_+=22 <= K_1=26
0.16s user 0.00s system 99% cpu 0.162 total

$ python3 ver6.py
{'sets': 110, 'four_pairs': 22694, 'four_mismatch': 0, 'bf_tests': 4400, 'bf_viol': 0, 'bf_tight': 498, 'int_sets': 88, 'int_viol': 0}
  integrated band forcing / exact miss = 0.836   N=8 V_rho: [rho] u evens<=2N-rho                 p=0.05625 bound=0.04702
  integrated band forcing / exact miss = 0.665   N=12 V_rho: [rho] u evens<=2N-rho                 p=0.04792 bound=0.03189
  integrated band forcing / exact miss = 0.634   N=8 [N] thinned: q->2q for q in (N/2, 3N/4]      p=0.03333 bound=0.02113
  integrated band forcing / exact miss = 0.624   N=8 [N/2] u (N,3N/2]                             p=0.10126 bound=0.06317
  integrated band forcing / exact miss = 0.586   N=16 V_rho: [rho] u evens<=2N-rho                 p=0.06901 bound=0.04043
  integrated band forcing / exact miss = 0.578   N=8 random1 in [2N]                              p=0.09236 bound=0.05337
  integrated band forcing / exact miss = 0.223   N=12 random0 in [3N)                              p=0.11330 bound=0.02531
  integrated band forcing / exact miss = 0.199   N=12 random1 in [3N)                              p=0.11011 bound=0.02189
  integrated band forcing / exact miss = 0.036   N=24 outlier W24                                  p=0.00193 bound=0.00007
prime-band forcing on exact covers: (cover,prime) pairs 230 violations 0 min slack (0, 12, '[N-1]', 2)
odds<2N, N=16: K band0=23 band1=0 total=87  miss=0.1067
odds<2N, N=24: K band0=55 band1=0 total=213  miss=0.1101
odds<2N, N=32: K band0=95 band1=0 total=385  miss=0.1108
odds<2N, N=48: K band0=227 band1=0 total=895  miss=0.1115
E12b: c'_1 = 10 <= 3*m_*|Top| = 81
1.80s user 0.01s system 99% cpu 1.807 total

$ python3 ver8.py
{'sets': 288, 'tests': 864, 'viol': 0, 'nontrivial': 199}
  bound/p=0.296 N=32 thin19                         eta=0.25 p=0.01278 bound=0.00379
  bound/p=0.242 N=24 thin18                         eta=0.25 p=0.01986 bound=0.00481
  bound/p=0.235 N=8 thin2                          eta=0.25 p=0.04830 bound=0.01136
  bound/p=0.230 N=32 thin7                          eta=0.25 p=0.01190 bound=0.00273
  bound/p=0.215 N=24 thin28                         eta=0.25 p=0.01934 bound=0.00417
0.35s user 0.00s system 99% cpu 0.357 total

$ python3 ver7.py 48 96 192 384
N = 48
  2[N], top 10% evens -> top odds                                    miss=0.0110 K=   214 (b0=70,b1=102,b2=22) s=K/H^2=0.0237  s^2/24=2.34e-05<=p<=4sqrt(s)=0.62  T2-bound=0.0033
  2[N], 10% random evens -> random odds in [2N]                      miss=0.0215 K=   358 (b0=0,b1=122,b2=68) s=K/H^2=0.0388  s^2/24=6.29e-05<=p<=4sqrt(s)=0.79  T2-bound=0.0081
  3[N], 10% random -> random non-multiples in [3N]                   miss=0.0330 K=   944 (b0=0,b1=122,b2=148) s=K/H^2=0.0475  s^2/24=9.39e-05<=p<=4sqrt(s)=0.87  T2-bound=0.0108
  [N], top 10% -> their doubles                                      miss=0.0002 K=     8 (b0=0,b1=8,b2=0) s=K/H^2=0.0009  s^2/24=3.14e-08<=p<=4sqrt(s)=0.12  T2-bound=0.0001
  2[N], top 30% evens -> top odds                                    miss=0.0974 K=  1162 (b0=236,b1=224,b2=318) s=K/H^2=0.1288  s^2/24=6.91e-04<=p<=4sqrt(s)=1.44  T2-bound=0.0274
  2[N], 30% random evens -> random odds in [2N]                      miss=0.0792 K=  1002 (b0=62,b1=214,b2=264) s=K/H^2=0.1087  s^2/24=4.93e-04<=p<=4sqrt(s)=1.32  T2-bound=0.0238
  3[N], 30% random -> random non-multiples in [3N]                   miss=0.0699 K=  1530 (b0=132,b1=132,b2=424) s=K/H^2=0.0905  s^2/24=3.42e-04<=p<=4sqrt(s)=1.20  T2-bound=0.0195
  [N], top 30% -> their doubles                                      miss=0.0126 K=   206 (b0=0,b1=140,b2=28) s=K/H^2=0.0224  s^2/24=2.08e-05<=p<=4sqrt(s)=0.60  T2-bound=0.0040
  [N/2] u (N,3N/2]                                                   miss=0.1046 K=   754 (b0=300,b1=182,b2=272) s=K/H^2=0.1454  s^2/24=8.81e-04<=p<=4sqrt(s)=1.53  T2-bound=0.0329
  shifted [N/2,3N/2)                                                 miss=0.1229 K=  1014 (b0=0,b1=348,b2=666) s=K/H^2=0.2012  s^2/24=1.69e-03<=p<=4sqrt(s)=1.79  T2-bound=0.0428
  first N non-multiples of 3                                         miss=0.1159 K=   582 (b0=166,b1=86,b2=330) s=K/H^2=0.1155  s^2/24=5.55e-04<=p<=4sqrt(s)=1.36  T2-bound=0.0254
  V_rho: [N/2] u evens <= 3N/2                                       miss=0.0748 K=   578 (b0=212,b1=164,b2=202) s=K/H^2=0.1115  s^2/24=5.18e-04<=p<=4sqrt(s)=1.34  T2-bound=0.0222
  odds<=rhoN u odds in ((1-rho)N,N] u evens<=(2-2rho)N, rho=1/3      miss=0.0297 K=   226 (b0=0,b1=200,b2=26) s=K/H^2=0.0552  s^2/24=1.27e-04<=p<=4sqrt(s)=0.94  T2-bound=0.0112
  outlier-style: drop 30% smoothest of [N], add 6-rough in (N,2N)    miss=0.0594 K=   428 (b0=98,b1=8,b2=154) s=K/H^2=0.0540  s^2/24=1.22e-04<=p<=4sqrt(s)=0.93  T2-bound=0.0124
N = 96
  2[N], top 10% evens -> top odds                                    miss=0.0156 K=  1086 (b0=292,b1=514,b2=130) s=K/H^2=0.0298  s^2/24=3.69e-05<=p<=4sqrt(s)=0.69  T2-bound=0.0046
  2[N], 10% random evens -> random odds in [2N]                      miss=0.0504 K=  2506 (b0=190,b1=422,b2=662) s=K/H^2=0.0680  s^2/24=1.93e-04<=p<=4sqrt(s)=1.04  T2-bound=0.0149
  3[N], 10% random -> random non-multiples in [3N]                   miss=0.0443 K=  5014 (b0=216,b1=414,b2=616) s=K/H^2=0.0605  s^2/24=1.52e-04<=p<=4sqrt(s)=0.98  T2-bound=0.0134
  [N], top 10% -> their doubles                                      miss=0.0007 K=    76 (b0=0,b1=60,b2=8) s=K/H^2=0.0021  s^2/24=1.77e-07<=p<=4sqrt(s)=0.18  T2-bound=0.0002
  2[N], top 30% evens -> top odds                                    miss=0.0981 K=  4768 (b0=912,b1=882,b2=1324) s=K/H^2=0.1307  s^2/24=7.12e-04<=p<=4sqrt(s)=1.45  T2-bound=0.0275
  2[N], 30% random evens -> random odds in [2N]                      miss=0.0837 K=  4526 (b0=312,b1=838,b2=1402) s=K/H^2=0.1228  s^2/24=6.28e-04<=p<=4sqrt(s)=1.40  T2-bound=0.0261
  3[N], 30% random -> random non-multiples in [3N]                   miss=0.0916 K= 10160 (b0=344,b1=916,b2=1334) s=K/H^2=0.1225  s^2/24=6.25e-04<=p<=4sqrt(s)=1.40  T2-bound=0.0272
  [N], top 30% -> their doubles                                      miss=0.0144 K=   956 (b0=0,b1=606,b2=140) s=K/H^2=0.0259  s^2/24=2.80e-05<=p<=4sqrt(s)=0.64  T2-bound=0.0045
  [N/2] u (N,3N/2]                                                   miss=0.1015 K=  2926 (b0=1186,b1=696,b2=1044) s=K/H^2=0.1411  s^2/24=8.30e-04<=p<=4sqrt(s)=1.50  T2-bound=0.0320
  shifted [N/2,3N/2)                                                 miss=0.1238 K=  4126 (b0=0,b1=1392,b2=2734) s=K/H^2=0.2018  s^2/24=1.70e-03<=p<=4sqrt(s)=1.80  T2-bound=0.0423
  first N non-multiples of 3                                         miss=0.1161 K=  2396 (b0=690,b1=346,b2=1360) s=K/H^2=0.1172  s^2/24=5.72e-04<=p<=4sqrt(s)=1.37  T2-bound=0.0251
  V_rho: [N/2] u evens <= 3N/2                                       miss=0.0737 K=  2280 (b0=798,b1=674,b2=808) s=K/H^2=0.1100  s^2/24=5.04e-04<=p<=4sqrt(s)=1.33  T2-bound=0.0220
  odds<=rhoN u odds in ((1-rho)N,N] u evens<=(2-2rho)N, rho=1/3      miss=0.0291 K=   890 (b0=0,b1=784,b2=106) s=K/H^2=0.0543  s^2/24=1.23e-04<=p<=4sqrt(s)=0.93  T2-bound=0.0109
  outlier-style: drop 30% smoothest of [N], add 6-rough in (N,2N)    miss=0.0670 K=  1986 (b0=434,b1=42,b2=716) s=K/H^2=0.0620  s^2/24=1.60e-04<=p<=4sqrt(s)=1.00  T2-bound=0.0144
N = 192
  2[N], top 10% evens -> top odds                                    miss=0.0175
  2[N], 10% random evens -> random odds in [2N]                      miss=0.0530
  3[N], 10% random -> random non-multiples in [3N]                   miss=0.0499
  [N], top 10% -> their doubles                                      miss=0.0009
  2[N], top 30% evens -> top odds                                    miss=0.1014
  2[N], 30% random evens -> random odds in [2N]                      miss=0.0860
  3[N], 30% random -> random non-multiples in [3N]                   miss=0.0853
  [N], top 30% -> their doubles                                      miss=0.0162
  [N/2] u (N,3N/2]                                                   miss=0.1025
  shifted [N/2,3N/2)                                                 miss=0.1251
  first N non-multiples of 3                                         miss=0.1162
  V_rho: [N/2] u evens <= 3N/2                                       miss=0.0744
  odds<=rhoN u odds in ((1-rho)N,N] u evens<=(2-2rho)N, rho=1/3      miss=0.0296
  outlier-style: drop 30% smoothest of [N], add 6-rough in (N,2N)    miss=0.0654
N = 384
  2[N], top 10% evens -> top odds                                    miss=0.0192
  2[N], 10% random evens -> random odds in [2N]                      miss=0.0446
  3[N], 10% random -> random non-multiples in [3N]                   miss=0.0431
  [N], top 10% -> their doubles                                      miss=0.0010
  2[N], top 30% evens -> top odds                                    miss=0.1026
  2[N], 30% random evens -> random odds in [2N]                      miss=0.0841
  3[N], 30% random -> random non-multiples in [3N]                   miss=0.0954
  [N], top 30% -> their doubles                                      miss=0.0165
  [N/2] u (N,3N/2]                                                   miss=0.1033
  shifted [N/2,3N/2)                                                 miss=0.1249
  first N non-multiples of 3                                         miss=0.1163
  V_rho: [N/2] u evens <= 3N/2                                       miss=0.0747
  odds<=rhoN u odds in ((1-rho)N,N] u evens<=(2-2rho)N, rho=1/3      miss=0.0293
  outlier-style: drop 30% smoothest of [N], add 6-rough in (N,2N)    miss=0.0644
```

### Search logs

`search3.py` (far from every grid, no top constraint), `search4.py` (Lemma G attack, logs `g*`), `search5.py` (truncated 3-grid attack).

```
== s12.log
N=12 C=6.0 Dmin=0 seed=3009 miss=0 dist=(6, 1) V=[1, 4, 6, 7, 10, 11, 13, 16, 17, 18, 19, 23]
N=12 C=6.0 Dmin=0 seed=3013 miss=6.245e-17 dist=(6, 3) V=[3, 9, 12, 21, 30, 33, 39, 48, 51, 54, 57, 69]
N=12 C=6.0 Dmin=0 seed=3008 miss=0.00045045 dist=(5, 1) V=[1, 2, 3, 7, 8, 10, 11, 17, 18, 19, 35, 37]
all misses: [0.0, 0.0, 0.00045, 0.00045, 0.001335, 0.001425, 0.001425, 0.00216, 0.002269, 0.003751, 0.004622, 0.004622, 0.004708, 0.007218]
== s40.log
N=40 C=3.0 Dmin=12 seed=3001 miss=0.00294794 dist=(16, 1) V=[1, 2, 3, 5, 7, 8, 9, 11, 12, 13, 17, 19, 20, 21, 23, 25, 28, 29, 30, 31, 32, 35, 37, 38, 41, 43, 47, 49, 53, 54, 59, 61, 66, 67, 71, 72, 73, 78, 79, 102]
N=40 C=3.0 Dmin=12 seed=3012 miss=0.00352619 dist=(14, 1) V=[1, 4, 5, 6, 7, 9, 11, 13, 16, 17, 19, 20, 21, 23, 24, 25, 27, 28, 29, 30, 31, 32, 35, 36, 37, 38, 41, 43, 47, 49, 52, 53, 59, 61, 66, 67, 68, 71, 73, 79]
N=40 C=3.0 Dmin=12 seed=3002 miss=0.00355278 dist=(14, 1) V=[1, 2, 5, 6, 7, 8, 9, 11, 13, 17, 19, 20, 21, 23, 24, 25, 27, 28, 29, 30, 31, 32, 35, 36, 37, 39, 41, 43, 47, 49, 52, 53, 59, 61, 66, 67, 68, 71, 73, 76]
all misses: [0.002948, 0.003526, 0.003553, 0.003553, 0.003553, 0.003553, 0.003652, 0.003675, 0.003784, 0.003818, 0.00405, 0.004175, 0.004655, 0.006105]
== s56.log
N=56 C=3.0 Dmin=17 seed=3000 miss=0.00389088 dist=(17, 1) V=[1, 3, 4, 5, 7, 8, 9, 11, 12, 13, 15, 17, 19, 20, 21, 23, 25, 27, 28, 29, 31, 32, 33, 34, 35, 36, 37, 39, 40, 41, 43, 44, 47, 48, 49, 51, 52, 53, 55, 59, 61, 67, 71, 76, 79, 83, 89, 90, 97, 101, 103, 107, 109, 126, 138, 150]
N=56 C=3.0 Dmin=17 seed=3009 miss=0.00389211 dist=(17, 1) V=[1, 3, 4, 5, 7, 9, 11, 12, 13, 15, 16, 17, 19, 20, 23, 25, 27, 28, 29, 31, 32, 33, 34, 35, 36, 37, 39, 40, 41, 42, 43, 44, 47, 48, 49, 51, 52, 53, 55, 59, 61, 65, 67, 71, 76, 79, 83, 85, 89, 90, 95, 101, 103, 107, 138, 150]
N=56 C=3.0 Dmin=17 seed=3005 miss=0.00403563 dist=(17, 1) V=[1, 3, 4, 5, 7, 8, 9, 11, 12, 13, 15, 17, 19, 20, 23, 25, 27, 28, 29, 31, 32, 33, 34, 35, 36, 37, 39, 41, 42, 43, 44, 46, 47, 48, 49, 51, 52, 53, 55, 59, 61, 67, 71, 73, 76, 79, 83, 89, 90, 97, 101, 103, 107, 109, 120, 150]
all misses: [0.003891, 0.003892, 0.004036, 0.004114, 0.004174, 0.004189, 0.004252, 0.0043, 0.004637, 0.00488, 0.004882, 0.005447, 0.007585, 0.009683]
== s80.log
N=80 C=3.0 Dmin=24 seed=3006 miss=0.00385691 dist=(31, 1) V=[1, 4, 5, 6, 7, 11, 13, 16, 17, 18, 19, 20, 23, 24, 25, 28, 29, 30, 31, 35, 37, 41, 42, 43, 44, 45, 47, 49, 51, 52, 53, 54, 55, 57, 58, 59, 61, 64, 65, 66, 67, 68, 70, 71, 73, 76, 77, 78, 79, 83, 85, 89, 91, 95, 97, 101, 103, 107, 109, 112, 113, 115, 119, 120, 121, 124, 125, 126, 127, 131, 133, 137, 138, 139, 143, 144, 148, 149, 150, 157]
N=80 C=3.0 Dmin=24 seed=3010 miss=0.00431234 dist=(24, 1) V=[1, 3, 4, 5, 7, 10, 11, 12, 13, 15, 16, 17, 18, 19, 23, 25, 28, 29, 31, 35, 37, 39, 40, 41, 42, 43, 44, 45, 47, 48, 49, 51, 52, 53, 54, 55, 57, 58, 59, 60, 61, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 76, 77, 79, 83, 85, 89, 91, 92, 95, 97, 101, 103, 107, 109, 112, 113, 115, 119, 121, 124, 125, 127, 131, 137, 143, 149, 150]
N=80 C=3.0 Dmin=24 seed=3001 miss=0.00454346 dist=(32, 1) V=[1, 2, 5, 6, 7, 8, 11, 13, 17, 18, 19, 20, 23, 24, 25, 28, 29, 30, 31, 32, 35, 37, 41, 42, 43, 44, 47, 49, 52, 53, 54, 55, 57, 59, 61, 63, 65, 66, 67, 68, 71, 72, 73, 74, 76, 77, 78, 79, 83, 85, 89, 90, 91, 95, 97, 101, 102, 103, 107, 109, 112, 113, 115, 116, 119, 120, 121, 124, 125, 127, 131, 133, 137, 138, 139, 143, 149, 150, 151, 192]
all misses: [0.003857, 0.004312, 0.004543, 0.0048, 0.00517, 0.005278, 0.005358, 0.00556, 0.005589, 0.005612, 0.005629, 0.005961, 0.007147, 0.00993]
== g24.log
N=24 C=2.9 m3=5 best miss=0.00830563 #>2.1N=5 V=[1, 6, 8, 10, 11, 13, 14, 18, 19, 21, 23, 29, 31, 32, 34, 37, 41, 43, 47, 52, 53, 60, 61, 66]
all misses: [0.00831, 0.00831, 0.00831, 0.00842, 0.00879, 0.0088, 0.00918, 0.00946, 0.00963, 0.00969, 0.01022, 0.01045, 0.01222, 0.01426]
== g32.log
N=32 C=2.9 m3=6 best miss=0.00648604 #>2.1N=6 V=[2, 8, 9, 10, 12, 14, 22, 26, 30, 32, 34, 38, 40, 42, 46, 47, 48, 49, 50, 52, 54, 56, 58, 59, 61, 62, 70, 72, 74, 82, 86, 88]
all misses: [0.00649, 0.00649, 0.00655, 0.00655, 0.00666, 0.00858, 0.0086, 0.00929, 0.00933, 0.00946, 0.01007, 0.01072, 0.01162, 0.01209]
== g48.log
N=48 C=2.9 m3=10 best miss=0.0075211 #>2.1N=11 V=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 26, 30, 34, 38, 42, 46, 48, 50, 54, 56, 58, 62, 64, 66, 70, 72, 74, 76, 78, 80, 82, 86, 88, 90, 94, 98, 102, 104, 106, 110, 114, 118, 120, 122, 130, 134, 136]
all misses: [0.00752, 0.00787, 0.00873, 0.00925, 0.00993, 0.01136, 0.01146, 0.01222, 0.0124, 0.01368, 0.0139, 0.01415, 0.0157, 0.01917]
== g64.log
N=64 C=2.9 m3=13 best miss=0.0103239 #>2.1N=13 V=[2, 4, 6, 10, 14, 16, 18, 22, 24, 26, 28, 30, 34, 38, 40, 42, 46, 50, 54, 58, 62, 64, 66, 70, 72, 74, 76, 78, 82, 86, 88, 94, 96, 98, 100, 102, 103, 104, 106, 107, 109, 110, 112, 113, 114, 116, 118, 122, 126, 130, 134, 136, 138, 142, 146, 154, 158, 160, 166, 168, 178, 180, 182, 184]
all misses: [0.01032, 0.01079, 0.01129, 0.01274, 0.01324, 0.01372, 0.01421, 0.0143, 0.01454, 0.01504, 0.0165, 0.01693, 0.01983, 0.02099]
== g32b.log
N=32 C=2.9 m3=3 best miss=0.00294593 #>2.1N=3 V=[1, 3, 4, 5, 7, 9, 11, 12, 13, 16, 17, 19, 20, 21, 22, 23, 25, 27, 28, 29, 30, 31, 37, 41, 43, 47, 49, 53, 59, 68, 72, 78]
all misses: [0.00295, 0.00295, 0.00295, 0.00295, 0.00295, 0.00295, 0.00295, 0.0036, 0.00385, 0.00417, 0.00428, 0.0046, 0.00474, 0.00666]
== g48b.log
N=48 C=2.9 m3=5 best miss=0.0056526 #>2.1N=5 V=[1, 3, 4, 5, 7, 8, 9, 11, 12, 13, 15, 17, 19, 20, 21, 23, 24, 25, 26, 27, 28, 29, 31, 32, 33, 35, 36, 37, 39, 41, 43, 44, 47, 49, 53, 59, 67, 71, 79, 83, 89, 90, 91, 102, 114, 120, 126, 138]
all misses: [0.00565, 0.00571, 0.00611, 0.00617, 0.00672, 0.00675, 0.00682, 0.00682, 0.00769, 0.00777, 0.0083, 0.00873, 0.00914, 0.00944]
== s5.log (search5.py: N C f passes = 24 2.7 0.2 3 | 36 2.7 0.2 3 | 48 2.7 0.2 3 | 36 2.9 0.2 3 | 48 2.9 0.2 3 | 60 2.7 0.2 2; pass-0 lines filtered)
N=24 H=64 m=21  miss(3[m])=0.02542  free=3
after greedy: miss=0.01078  #>2.1N=5
final 0.01078231790951098 [2, 3, 6, 9, 12, 15, 18, 21, 22, 23, 24, 27, 30, 33, 36, 39, 42, 45, 48, 51, 54, 57, 60, 63]
N=36 H=97 m=32  miss(3[m])=0.02197  free=4
after greedy: miss=0.01036  #>2.1N=7
final 0.010359998872368596 [2, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 42, 45, 48, 51, 54, 57, 60, 63, 66, 68, 69, 70, 72, 74, 75, 78, 81, 84, 87, 90, 93, 96]
N=48 H=129 m=43  miss(3[m])=0.01910  free=5
after greedy: miss=0.00859  #>2.1N=10
pass 1: miss=0.00822 #>2.1N=10 dist to 3[N]=5
final 0.008217091153259505 [2, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 42, 44, 45, 46, 48, 51, 54, 57, 60, 63, 66, 69, 72, 75, 78, 81, 84, 87, 90, 93, 94, 96, 98, 99, 102, 105, 108, 111, 114, 117, 120, 123, 126, 129]
N=36 H=104 m=34  miss(3[m])=0.00529  free=2
after greedy: miss=0.00270  #>2.1N=9
final 0.002699188936848368 [3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 35, 36, 37, 39, 42, 45, 48, 51, 54, 57, 60, 63, 66, 69, 72, 75, 78, 81, 84, 87, 90, 93, 96, 99, 102]
N=48 H=139 m=46  miss(3[m])=0.00392  free=2
after greedy: miss=0.00215  #>2.1N=13
final 0.002154081896960886 [2, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 42, 45, 48, 51, 54, 57, 60, 63, 66, 69, 72, 75, 78, 81, 84, 87, 90, 93, 94, 96, 99, 102, 105, 108, 111, 114, 117, 120, 123, 126, 129, 132, 135, 138]
N=60 H=162 m=54  miss(3[m])=0.02090  free=6
after greedy: miss=0.00964  #>2.1N=12
pass 1: miss=0.00936 #>2.1N=12 dist to 3[N]=6
final 0.009364972991575415 [2, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 42, 45, 48, 51, 54, 55, 57, 58, 60, 63, 66, 69, 72, 75, 78, 81, 84, 87, 90, 93, 96, 99, 102, 105, 108, 111, 112, 114, 117, 118, 120, 122, 123, 126, 129, 132, 135, 138, 141, 144, 147, 150, 153, 156, 159, 162]
```

---

## Appendix B: scripts (verbatim)

All scripts sit in one directory and import `core.py` and `battery.py`. Run as `python3 <name>.py`; `ver7.py` takes the list of `N`; the search scripts take the arguments shown in their headers and in Appendix A.

### `core.py`

```python
# core tools for Wave 5B (pure Python 3, no dependencies)
import math, random
from fractions import Fraction as F
from math import gcd

def phi(n):
    r = n; p = 2; m = n
    while p * p <= m:
        if m % p == 0:
            while m % p == 0: m //= p
            r -= r // p
        p += 1
    if m > 1: r -= r // m
    return r

def miss(V, N):
    """uncovered measure of the circle by the open arcs ||v t|| < 1/N (float sweep on [0,1/2], doubled)."""
    iv = []
    for v in V:
        w = 1.0 / (N * v)
        for k in range(0, v // 2 + 2):
            iv.append((k / v - w, k / v + w))
    iv.sort()
    tot = 0.0; cur = 0.0
    for a, b in iv:
        if a >= 0.5: break
        if a > cur: tot += a - cur
        if b > cur: cur = b
    if cur < 0.5: tot += 0.5 - cur
    return 2 * tot

def miss_exact(V, N):
    iv = []
    for v in V:
        for k in range(0, v + 1):
            iv.append((F(k * N - 1, N * v), F(k * N + 1, N * v)))
    iv.sort()
    tot = F(0); cur = F(0)
    for a, b in iv:
        if a >= 1: break
        if a > cur: tot += a - cur
        if b > cur: cur = b
    if cur < 1: tot += 1 - cur
    return tot

def witnesses(V, N, M):
    """strict witnesses at denominator M: units b (0<=b<M) with N*min_v dist(b v, M Z) > M."""
    out = []
    for b in range(M):
        if gcd(b, M) != 1: continue
        ok = True
        for v in V:
            r = (b * v) % M
            if N * min(r, M - r) <= M:
                ok = False; break
        if ok: out.append(b)
    return out

def Kcount(V, N, Mmax, Mmin=1):
    return {M: len(witnesses(V, N, M)) for M in range(Mmin, Mmax + 1)}

def grid_dist(V, N, gmax):
    S = set(V)
    return min((N - len(S & set(g * j for j in range(1, N + 1))), g) for g in range(1, gmax + 1))

W32 = [1,4,5,6,7,9,11,13,16,17,19,20,21,22,23,24,25,28,29,30,31,35,37,41,43,47,49,52,53,54,59,61]
W16 = [1,4,5,6,9,11,13,14,15,19,20,23,24,25,27,29]
W24 = [1,2,3,5,7,8,9,11,12,13,14,17,19,20,21,22,23,29,30,31,32,41,43,54]
W48 = [1,4,5,6,7,8,9,11,13,15,17,19,20,23,24,25,26,27,28,29,31,32,33,35,36,37,38,39,41,42,43,44,47,49,53,55,59,61,65,67,68,71,73,79,80,90,91,92]
W64 = [1,3,4,5,7,9,11,12,13,15,16,17,19,20,21,23,25,28,29,31,33,34,35,36,37,39,40,41,43,44,46,47,48,49,51,52,53,54,55,58,59,61,64,65,67,71,73,77,79,83,85,89,90,95,97,100,101,107,109,113,114,119,125,168]
WIN = {16: W16, 24: W24, 32: W32, 48: W48, 64: W64}
```

### `battery.py`

```python
# adversarial test battery shared by all verification scripts
import random
from core import WIN
def battery(N, rnd=None, nrand=4):
    rnd = rnd or random.Random(1000+N)
    B = {}
    B["[N]"] = list(range(1, N+1))
    B["[N-1]"] = list(range(1, N))
    B["2[N]"] = [2*j for j in range(1, N+1)]
    B["3[N]"] = [3*j for j in range(1, N+1)]
    B["3[N-1]+{1}"] = [1]+[3*j for j in range(1, N)]
    if N in WIN: B["outlier W%d" % N] = list(WIN[N])
    e = max(1, N//5)
    ev = [2*j for j in range(1, N+1)]
    B["2[N], top %d evens -> top odds" % e] = sorted(ev[:N-e] + [2*N-1-2*i for i in range(e)])
    B["2[N], %d random evens -> random odds" % e] = sorted(set(rnd.sample(ev, N-e)) | set(rnd.sample(range(1, 3*N, 2), e)))
    B["[N/2] u (N,3N/2]"] = list(range(1, N//2+1)) + list(range(N+1, N+1+(N-N//2)))
    B["shifted [N/2,3N/2)"] = list(range(N//2, N//2+N))
    B["first N non-multiples of 3"] = [v for v in range(1, 3*N) if v % 3][:N]
    B["non-multiples of 3 in top of [3N)"] = [v for v in range(1, 3*N) if v % 3][-N:]
    rho = N//2 - (N//2) % 2
    B["V_rho: [rho] u evens<=2N-rho"] = sorted(set(range(1, rho+1)) | set(range(2, 2*N-rho+1, 2)))
    B["odds below 2N"] = list(range(1, 2*N, 2))
    B["(N,2N]"] = list(range(N+1, 2*N+1))
    half = N//2
    B["[N] thinned: q->2q for q in (N/2, 3N/4]"] = sorted((set(range(1, N+1)) - set(range(half+1, half+1+N//4))) | set(2*q for q in range(half+1, half+1+N//4)))
    for i in range(nrand):
        B["random%d in [3N)" % i] = sorted(rnd.sample(range(1, 3*N), N))
    for i in range(2):
        B["random%d in [2N]" % i] = sorted(rnd.sample(range(1, 2*N+1), N))
    return B
```

### `t1.py`

```python
from core import *
N=32; V=W32
p=miss_exact(V,N); print("p_32 =",p, float(p))
H=max(max(V),N)
tot=0
for M in range(1,2*H+1):
    w=witnesses(V,N,M)
    if w: print("M",M,"witnesses",w); tot+=len(w)
print("K=",tot,"H=",H,"s=",tot/H**2, "s^2/24=",(tot/H**2)**2/24,"4sqrt(s)=",4*(tot/H**2)**0.5)
for N,V in WIN.items():
    H=max(max(V),N); K=Kcount(V,N,2*H)
    tot=sum(K.values()); b1=sum(c for M,c in K.items() if N<M<2*N); b0=sum(c for M,c in K.items() if M<=N); b2=sum(c for M,c in K.items() if 2*N<=M<3*N)
    print(N,"H",H,"K",tot,"band0",b0,"band1",b1,"band2",b2,"rest",tot-b0-b1-b2,"miss",miss(V,N), "dist",grid_dist(V,N,3))
```

### `ver1.py`

```python
# Theorem 1 (band law, clean form, gcd-safety), Theorem 3 (collision identity, walls). Exact integer arithmetic.
from core import *
from battery import battery
import random
tot_M=0; mism_clean=0; mism_first=0; viol_gcd=0; viol_wall=0; viol_coll=0; viol_bound=0; nsets=0; mism_second=0
for N in (8,12,16,24,32):
    for name,V in battery(N).items():
        nsets+=1
        H=max(max(V),N); Vs=set(V)
        for M in range(1,2*H+1):
            tot_M+=1
            kap=M//N
            W=set(witnesses(V,N,M))            # brute force, 5A convention N*dist > M
            blocked=any(v%M==0 for v in V)
            # clean form: b=s^{-1}, s unit, j*s not in +-V (mod M) for 1<=j<=kappa, and M not in D(V)
            res=set(v%M for v in V)|set((-v)%M for v in V)
            C=set()
            if not blocked:
                for s in range(M):
                    if gcd(s,M)!=1: continue
                    if all(((j*s)%M) not in res for j in range(1,kap+1)): C.add(pow(s,-1,M) if M>1 else 0)
            if C!=W: mism_clean+=1
            # gcd-safety: v with gcd(v,M)>kappa and M not| v never kills a unit b
            for v in V:
                g=gcd(v,M)
                if v%M!=0 and g>kap:
                    for b in range(M):
                        if gcd(b,M)==1:
                            r=(b*v)%M
                            if N*min(r,M-r)<=M: viol_gcd+=1
            # counting bound K >= phi - 2*kappa*#{gcd<=kappa} when unblocked
            if not blocked and len(W) < phi(M)-2*kap*sum(1 for v in V if gcd(v,M)<=kap): viol_bound+=1
            if N<M<2*N:
                units=[v for v in V if gcd(v,M)==1]
                classes=set(min(v%M,M-v%M) for v in units)
                if not blocked:
                    if len(W)!=phi(M)-2*len(classes): mism_first+=1
                    coll=len(units)-len(classes)
                    if 2*coll!=2*len(units)-phi(M)+len(W): viol_coll+=1
                    # walls: for every d | M, K >= phi(M) - 2*#{v: gcd(v,d)=1}
                    for d in range(1,M+1):
                        if M%d==0 and len(W) < phi(M)-2*sum(1 for v in V if gcd(v,d)==1): viol_wall+=1
                else:
                    if len(W)!=0: mism_first+=1
            if 2*N<=M<3*N and not blocked:
                cnt=sum(1 for s in range(M) if gcd(s,M)==1 and s not in res and (2*s)%M not in res)
                if cnt!=len(W): mism_second+=1
print("sets",nsets,"| (set,M) pairs",tot_M)
print("clean-form mismatches",mism_clean,"| first-band formula mismatches",mism_first,"| second-band doubling-form mismatches",mism_second)
print("gcd-safety violations",viol_gcd,"| counting-bound violations",viol_bound,"| collision-identity violations",viol_coll,"| wall violations",viol_wall)
```

### `ver2.py`

```python
# Theorem 2 (robust transfer): p_N(V) >= sum_{M<=D} 2 w_M K(M), w_M = min(((kappa+1)N-M)/(M N H), 1/(2 D^2)). Exact rationals.
from core import *
from battery import battery
E12a=[1,4,6,7,10,11,13,16,17,18,19,23]; E12b=[3,9,12,21,30,33,39,48,51,54,57,69]
print("N=12 exact covers (far from grids):", miss_exact(E12a,12), miss_exact(E12b,12),
      "| caps |V cap g[14]|:", [len(set(E12a)&set(g*j for j in range(1,15))) for g in range(1,7)], [len(set(E12b)&set(g*j for j in range(1,15))) for g in range(1,7)])
nsets=0; viol=0; nontriv=0; best=None
for N in (8,12,16,24,32):
    B=battery(N)
    if N==12: B["E12a exact cover"]=E12a; B["E12b exact cover"]=E12b
    for name,V in B.items():
        H=max(max(V),N); p=miss_exact(V,N); nsets+=1
        for D in (2*N-1, 3*N-1, 2*H):
            K=Kcount(V,N,D)
            lb=F(0)
            for M,c in K.items():
                if c==0: continue
                kap=M//N
                w=min(F((kap+1)*N-M, M*N*H), F(1,2*D*D))
                lb+=2*w*c
            if lb>0: nontriv+=1
            if p<lb: viol+=1; print("VIOLATION",N,name,D,p,lb)
            if lb>0 and (best is None or lb/p>best[0]): best=(float(lb/p),N,name,D)
        if p==0 and sum(Kcount(V,N,2*H).values())!=0: viol+=1; print("cover with K>0?!",N,name)
print("sets",nsets,"| nontrivial (set,D) instances",nontriv,"| violations",viol,"| best ratio bound/p",best)
```

### `ver3.py`

```python
# Theorem 4 (translation / propagation law below 3N). Exact integer arithmetic, brute force.
from core import *
from battery import battery
import random
rnd=random.Random(77)
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
def check(V,N,stats):
    H=max(V); S=set(V)
    lo=max(N,(2*H)//3)            # need M_i > N and M_i > 2H/3
    Ms=[M for M in range(lo+1,2*N) if 3*M>2*H and all(v%M for v in V)]
    Mset=set(Ms)
    if not Ms: return
    info={}
    for M in Ms:
        units=[v for v in V if gcd(v,M)==1]
        cls={}
        for v in units: cls.setdefault(min(v%M,M-v%M),[]).append(v)
        coll=len(units)-len(cls)
        K=phi(M)-2*len(cls)
        info[M]=(cls,coll,K)
    for M1 in Ms:
        for M3 in Ms:
            if M3==M1 or (M1+M3)%2: continue
            M2=(M1+M3)//2
            if M2 not in Mset: continue
            d=M2-M1
            stats['triples']+=1
            Z=[]
            for z in V:
                if not (z>H-M3-2*d and z+2*d>=1): continue
                if gcd(z,M1)!=1 or gcd(z,M2)!=1 or gcd(z+2*d,M3)!=1: continue
                if (z+2*d) in S: continue
                Z.append(z)
                c1=any(w in S for w in (z-M1,M1-z) if w>0 and w!=z)
                c2=(2*M2-z) in S and (2*M2-z)!=z
                c=(z+2*d)%M3; c=min(c,M3-c)
                c3=c not in info[M3][0]
                # full candidate list check: every element of V in the class +-(z+2d) mod M3 is one of z-M1, M1-z, 2M2-z
                for w in info[M3][0].get(c,[]):
                    if w not in (z-M1,M1-z,2*M2-z): stats['cand_viol']+=1
                if not (c1 or c2 or c3): stats['tri_viol']+=1
                stats['zchecked']+=1
            bound=2*info[M1][1]+2*info[M2][1]+2*info[M3][2]
            if len(Z)>bound: stats['ineq_viol']+=1
            if Z: stats['nontriv']+=1
            if isprime(M1) and isprime(M2) and isprime(M3):
                stats['prime_triples']+=1
                # prime corollary: coprimality automatic -> count all z in range with z+2d not in V
                Zp=[z for z in V if z>H-M3-2*d and z+2*d>=1 and (z+2*d) not in S]
                if set(Zp)!=set(Z): stats['prime_auto_viol']+=1
                b2=4*len(V)-(M1-1)-(M2-1)+info[M1][2]+info[M2][2]+2*info[M3][2]
                if len(Zp)>b2: stats['prime_ineq_viol']+=1
stats=dict(triples=0,zchecked=0,tri_viol=0,cand_viol=0,ineq_viol=0,nontriv=0,prime_triples=0,prime_auto_viol=0,prime_ineq_viol=0,sets=0)
E12a=[1,4,6,7,10,11,13,16,17,18,19,23]
for N in (8,12,16,24,32,48,64):
    B=battery(N,nrand=6)
    if N==12: B["E12a"]=E12a
    for name,V in B.items():
        if max(V)>=3*N: continue
        stats['sets']+=1; check(V,N,stats)
# extra random sets at heights 2N..3N-1 with varied sizes
for it in range(600):
    N=rnd.randint(8,40); H=rnd.randint(2*N-3,3*N-1); k=rnd.randint(max(3,N//2),N)
    V=sorted(rnd.sample(range(1,H+1),min(k,H)))
    stats['sets']+=1; check(V,N,stats)
print(stats)
```

### `ver4.py`

```python
# Theorem 5 (exact local law and AP-window formula for p_N), Theorem 6 (seed inequality). Exact rationals.
from core import *
from battery import battery
import random
rnd=random.Random(5)
def union_len(iv,lo,hi):
    iv=sorted((max(a,lo),min(b,hi)) for a,b in iv if b>lo and a<hi)
    tot=F(0); cur=lo
    for a,b in iv:
        if a>cur: tot+=a-cur
        if b>cur: cur=b
    if cur<hi: tot+=hi-cur
    return tot      # uncovered length inside (lo,hi)
def local_formula(V,N):
    total=F(0); perq={}
    for q in range(1,N):
        sq=F(0)
        for a in range(q):
            if gcd(a,q)!=1: continue
            if q==1: qp=N-1
            else:
                c=(-pow(a,-1,q))%q
                qp=next(x for x in range(N-q,N) if x%q==c)
            iv=[]
            for v in V:
                i=(-v*a)%q
                while F(i)-F(q,N) < F(v,qp):
                    iv.append(((F(i)-F(q,N))/v,(F(i)+F(q,N))/v)); i+=q
            sq+=union_len(iv,F(0),F(1,qp))
        perq[q]=sq/q; total+=sq/q
    return total,perq
def seed_bound(V,N,perq=None):
    H=max(max(V),N); tot=F(0); viol=0
    for q in range(1,N):
        mult=[v for v in V if v%q==0]
        invNk=F(q,N*min(mult)) if mult else F(0)        # 1/(N k) = q/(N v_q)
        y1=min(F(1,N),F(2*N-q,N*H))                      # (2-xi)/H
        if mult: upper=F((N+q)*min(mult),q)             # (1+xi) N k = (N+q) v_q / q
        lower=F(N-q,N)/y1
        h=sum(F(1,v) for v in V if gcd(v,q)==1 and v>lower and (not mult or v<upper))
        term=F(phi(q),q)*(y1-invNk)-F(2,N)*h
        if perq is not None and term>perq[q]: viol+=1
        if term>0: tot+=term
    return tot,viol
# pointwise local law at random rational points
pw=0; pwbad=0
for it in range(3000):
    N=rnd.randint(3,30); H=rnd.randint(N,3*N); V=rnd.sample(range(1,H+1),min(N,H))
    q=rnd.randint(1,N-1); a=rnd.choice([x for x in range(q) if gcd(x,q)==1]) if q>1 else 0
    x=F(rnd.randint(1,4000),rnd.randint(1,40))
    t=F(a,q)+1/(q*x)
    cov=any(min((v*t)%1,1-(v*t)%1)<F(1,N) for v in V)
    c=(-pow(a,-1,q))%q if q>1 else 0
    law=False
    for v in V:
        i=0
        while i*x-F(q,N)*x < v:
            if (v-i*c)%q==0 and abs(v-i*x)<F(q,N)*x: law=True
            i+=1
    pw+=1
    if cov!=law: pwbad+=1
print("pointwise local law: tests",pw,"mismatches",pwbad)
nsets=0; fm=0; sv=0; sq=0; nontriv=0; rows=[]
E12a=[1,4,6,7,10,11,13,16,17,18,19,23]
for N in (6,8,12,16,24,32):
    B=battery(N)
    if N==12: B["E12a exact cover"]=E12a
    for name,V in B.items():
        p=miss_exact(V,N); f,perq=local_formula(V,N); nsets+=1
        if f!=p: fm+=1; print("FORMULA MISMATCH",N,name,p,f)
        sb,v=seed_bound(V,N,perq); sq+=v
        if sb>p: sv+=1; print("SEED VIOLATION",N,name)
        if sb>0: nontriv+=1
        if N in (24,32): rows.append((N,name,float(p),float(sb)))
print("sets",nsets,"| exact-formula mismatches",fm,"| seed per-q violations",sq,"| seed total violations",sv,"| seed nontrivial",nontriv)
for r in rows: print("  N=%d %-45s p=%.6f seed=%.6f"%r)
```

### `ver5.py`

```python
# Theorem 7 (one-third law: a missing low speed forces mass above N), Corollary 1.4 (extended mediant / Schur law),
# Corollary 3.2 (tiling defect). Exact integer arithmetic.
from core import *
from battery import battery
import random
rnd=random.Random(9)
def mstar(w,N):   # number of integers j with w/(2N) < j < w/N
    return sum(1 for j in range(1,w//N+2) if w<2*N*j and N*j<w)
stats=dict(sets=0,u_checked=0,viol_exact=0,viol_simple=0,nontrivial=0,schur_pairs=0,schur_mismatch=0,tiling_viol=0,sum_viol=0)
examples=[]
E12a=[1,4,6,7,10,11,13,16,17,18,19,23]
def run(V,N,name):
    H=max(max(V),N); S=set(V); stats['sets']+=1
    top=sum(1 for v in V if v>N)
    blockedM=set(M for M in range(N+1,2*N) if any(v%M==0 for v in V))
    K1=0; hitcls={}
    for M in range(N+1,2*N):
        cls=set(min(v%M,M-v%M) for v in V if gcd(v,M)==1)
        hitcls[M]=cls
        if M not in blockedM: K1+=phi(M)-2*len(cls)
        # tiling defect (Cor 3.2): unit classes whose number of representatives in V is != 1  <= coll + K/2
        if M not in blockedM:
            cnt={}
            for v in V:
                if gcd(v,M)==1: cnt[min(v%M,M-v%M)]=cnt.get(min(v%M,M-v%M),0)+1
            units=sum(cnt.values()); coll=units-len(cnt); K=phi(M)-2*len(cnt)
            bad=sum(1 for c in cnt.values() if c!=1)+K//2
            if bad>coll+K//2: stats['tiling_viol']+=1
    lhs_sum=0
    for u in range(1,(N+1)//2):
        if u in S: continue
        stats['u_checked']+=1
        mods=[M for M in range(N+u+1,2*N) if gcd(M,u)==1]
        unc=sum(1 for M in mods if M not in blockedM and u not in hitcls[M])
        blk=sum(1 for M in mods if M in blockedM)
        hits=sum(1 for M in mods if M not in blockedM and u in hitcls[M])
        assert len(mods)==unc+blk+hits
        m=max(mstar(w,N) for w in range(N+1,H+u+1)) if H+u>N else 0
        if len(mods) > 3*m*top+unc: stats['viol_exact']+=1
        if H+u<=3*N:
            if len(mods) > 3*top+unc: stats['viol_simple']+=1
            if len(mods)>3*top: stats['nontrivial']+=1; lhs_sum+=len(mods)-3*top
    if H+N//2<=3*N and 2*lhs_sum>K1: stats['sum_viol']+=1
    if lhs_sum>0 and len(examples)<12: examples.append((N,name,top,2*lhs_sum,K1))
    # extended mediant / Schur law: coprime x<y, N<x+y<2N, 2x+y>H : b = x^{-1} mod (x+y) is a strict witness iff x,y,x+y not in V
    for x in range(1,N):
        for y in range(x+1,2*N-x):
            if x+y<=N or 2*x+y<=H or gcd(x,y)!=1: continue
            M=x+y; b=pow(x,-1,M)
            wit=all(N*min((b*v)%M,M-(b*v)%M)>M for v in V)
            stats['schur_pairs']+=1
            if wit!=((x not in S) and (y not in S) and (M not in S)): stats['schur_mismatch']+=1
for N in (8,12,16,24,32,48):
    B=battery(N,nrand=6)
    if N==12: B["E12a"]=E12a
    for name,V in B.items(): run(V,N,name)
for it in range(300):
    N=rnd.randint(8,40); H=rnd.randint(N,4*N); V=sorted(rnd.sample(range(1,H+1),min(N,H)))
    run(V,N,"rand")
print(stats)
for e in examples: print("  N=%d %-42s |Top|=%d  2*sum_u[c'_u-3|Top|]_+=%d <= K_1=%d"%e)
# explicit corollary: no first-band witness and 1 not in V, H<=3N-1  =>  3|V cap (N,H]| >= N-2
```

### `ver6.py`

```python
# ver6: (a) four-set second-band law  (b) band-forcing inequality (pointwise, exact)  (c) integrated band forcing vs exact miss
#       (d) prime-band forcing (Helium C1, half-open windows) on exact covers  (e) odds below 2N: first band blind
from core import *
from battery import battery
import random
E12a=[1,4,6,7,10,11,13,16,17,18,19,23]
E12b=[3,9,12,21,30,33,39,48,51,54,57,69]
def nrm(x):                      # distance of a Fraction to the nearest integer
    f=x-(x.numerator//x.denominator); return min(f,1-f)
def unc_count(V,N,q,y):          # number of units a mod q with a/q + y/q uncovered (exact)
    c=0
    for a in range(q):
        if gcd(a,q)!=1: continue
        t=F(a,q)+y/q
        if all(nrm(v*t)>=F(1,N) for v in V): c+=1
    return c
def Wq(V,N,q,y):                 # weighted pair count of the band-forcing theorem
    w=0
    for v in V:
        g=gcd(v,q)
        lo=v*y-F(q,N); hi=v*y+F(q,N)                  # integers i>=1 with lo < i < hi
        i=max(1,lo.numerator//lo.denominator+1)
        while i<hi:
            if gcd(i,q)==g: w+=g
            i+=1
    return w
def integrated(V,N):             # sum_q (1/q) int_{1/(N k(q))}^{1/(N-1)} [phi(q) - W_q(y)]_+ dy, exact
    tot=F(0)
    for q in range(1,N):
        mult=[v for v in V if v%q==0]
        lo=F(q,N*min(mult)) if mult else F(0)
        hi=F(1,N-1)
        if lo>=hi: continue
        bps={lo,hi}
        for v in V:
            i=1
            while F(i,1)-F(q,N) < v*hi:
                for b in ((F(i)-F(q,N))/v,(F(i)+F(q,N))/v):
                    if lo<b<hi: bps.add(b)
                i+=1
        bps=sorted(bps); ph=phi(q)
        for l,r in zip(bps,bps[1:]):
            w=Wq(V,N,q,(l+r)/2)
            if w<ph: tot+=F(ph-w,q)*(r-l)
    return tot
rnd=random.Random(6)
st=dict(sets=0,four_pairs=0,four_mismatch=0,bf_tests=0,bf_viol=0,bf_tight=0,int_sets=0,int_viol=0)
best=[]
for N in (8,12,16,24,32):
    B=battery(N,random.Random(N))
    if N==12: B["E12a exact cover"]=E12a; B["E12b exact cover"]=E12b
    for name,V in B.items():
        V=sorted(V); H=max(V); S=set(V); st['sets']+=1
        # (a) four-set law: coprime x,z>=1, max(H,2N-1) < M=2x+z < 3N : x^{-1} mod M strict witness iff V∩{x,2x,z,x+z}=∅
        if H<3*N:
            for M in range(max(H,2*N-1)+1,3*N):
                wit=set(witnesses(V,N,M))
                for x in range(1,(M+1)//2):
                    if gcd(x,M)!=1: continue
                    z=M-2*x; st['four_pairs']+=1
                    if (pow(x,-1,M) in wit) != (not (S & {x,2*x,z,x+z})): st['four_mismatch']+=1
        # (b) band forcing, pointwise: unc_q(y) >= phi(q) - W_q(y) for 1/(N k(q)) <= y < 1/(N-1)
        for _ in range(40):
            q=rnd.randint(1,N-1)
            mult=[v for v in V if v%q==0]
            lo=F(q,N*min(mult)) if mult else F(0)
            hi=F(1,N-1)
            if lo>=hi: continue
            y=lo+(hi-lo)*F(rnd.randint(0,9999),10000)
            if y==0: continue
            u=unc_count(V,N,q,y); w=Wq(V,N,q,y); st['bf_tests']+=1
            if u<phi(q)-w: st['bf_viol']+=1
            if u==phi(q)-w and u>0: st['bf_tight']+=1
        # (c) integrated band forcing <= exact miss
        if N<=24:
            lb=integrated(V,N); p=miss_exact(V,N); st['int_sets']+=1
            if lb>p: st['int_viol']+=1
            if p>0: best.append((float(lb/p),N,name,float(p),float(lb)))
print(st)
best.sort(reverse=True)
for r in best[:6]+best[-3:]: print("  integrated band forcing / exact miss = %.3f   N=%d %-44s p=%.5f bound=%.5f"%r)
# (d) prime-band forcing on exact covers
def primes(n): return [p for p in range(2,n) if all(p%d for d in range(2,int(p**.5)+1))]
covers={}
for N in (12,16,24,30,45):
    covers[(N,"[N]")]=list(range(1,N+1)); covers[(N,"[N-1]")]=list(range(1,N))
    covers[(N,"2[N]")]=[2*j for j in range(1,N+1)]; covers[(N,"3[N]")]=[3*j for j in range(1,N+1)]
    covers[(N,"3[N-1]+{1}")]=[1]+[3*j for j in range(1,N)]
covers[(12,"E12a")]=E12a; covers[(12,"E12b")]=E12b
bad=0; cnt=0; slack=[]
for (N,name),V in covers.items():
    assert miss_exact(V,N)==0,(N,name)
    for p in primes(N):
        plain=0; weighted=0; k=1
        while k*N-p<=max(V):
            for v in V:
                if k*N-p<=v<k*N+p:
                    plain+=1
                    if gcd(v,p)==gcd(k,p): weighted+=gcd(k,p)
            k+=1
        cnt+=1
        if weighted<p-1: bad+=1
        if plain<p-1: bad+=1
        slack.append((weighted-(p-1),N,name,p))
print("prime-band forcing on exact covers: (cover,prime) pairs",cnt,"violations",bad,"min slack",min(slack))
# (e) first band is blind to the odd numbers below 2N
for N in (16,24,32,48):
    V=list(range(1,2*N,2)); K=Kcount(V,N,2*max(V))
    print("odds<2N, N=%d: K band0=%d band1=%d total=%d  miss=%.4f"%(N,sum(c for M,c in K.items() if M<N),sum(c for M,c in K.items() if N<=M<2*N),sum(K.values()),miss(V,N)))
# (f) one-third law on E12b (omits speed 1, H=69): c'_1 = N-2 <= 3*m_* *|Top|
V=E12b; N=12; top=len([v for v in V if v>N]); mstar=-(-(max(V)+1)//(2*N))
print("E12b: c'_1 =",N-2,"<= 3*m_*|Top| =",3*mstar*top)
```

### `ver7.py`

```python
# adversarial mixture families: miss (float sweep), witness counts by band, transfer bound; larger N
from core import *
import random, sys
def fams(N,rnd):
    B={}
    ev=[2*j for j in range(1,N+1)]
    for eps in (0.1,0.3):
        e=int(eps*N)
        B["2[N], top %.0f%% evens -> top odds"%(100*eps)]=sorted(ev[:N-e]+[2*N-1-2*i for i in range(e)])
        B["2[N], %.0f%% random evens -> random odds in [2N]"%(100*eps)]=sorted(set(rnd.sample(ev,N-e))|set(rnd.sample(range(1,2*N,2),e)))
        t3=[3*j for j in range(1,N+1)]
        B["3[N], %.0f%% random -> random non-multiples in [3N]"%(100*eps)]=sorted(set(rnd.sample(t3,N-e))|set(rnd.sample([v for v in range(1,3*N) if v%3],e)))
        B["[N], top %.0f%% -> their doubles"%(100*eps)]=sorted(set(range(1,N-e+1))|set(2*q for q in range(N-e+1,N+1)))
    B["[N/2] u (N,3N/2]"]=list(range(1,N//2+1))+list(range(N+1,N+1+(N-N//2)))
    B["shifted [N/2,3N/2)"]=list(range(N//2,N//2+N))
    B["first N non-multiples of 3"]=[v for v in range(1,3*N) if v%3][:N]
    rho=N//2-(N//2)%2
    B["V_rho: [N/2] u evens <= 3N/2"]=sorted(set(range(1,rho+1))|set(range(2,2*N-rho+1,2)))
    B["odds<=rhoN u odds in ((1-rho)N,N] u evens<=(2-2rho)N, rho=1/3"]=sorted(set(v for v in range(1,N+1,2) if v<=N//3 or v>N-N//3)|set(range(2,2*N-2*(N//3)+1,2)))
    # outlier style: drop the 0.3N numbers of [N] with smallest phi(q)/q having a multiple <=2N kept; add numbers coprime to 6 in (N,2N)
    e=int(0.3*N)
    order=sorted(range(2,N+1),key=lambda q:phi(q)/q)
    drop=set(order[:e])
    add=[v for v in range(N+1,2*N) if gcd(v,6)==1][:e]
    B["outlier-style: drop 30% smoothest of [N], add 6-rough in (N,2N)"]=sorted((set(range(1,N+1))-drop)|set(add))
    return B
for N in [int(a) for a in sys.argv[1:]]:
    rnd=random.Random(N)
    print("N =",N)
    for name,V in fams(N,rnd).items():
        assert len(V)==N,(name,len(V))
        H=max(V); m=miss(V,N)
        if N<=96:
            K=Kcount(V,N,2*H)
            b0=sum(c for M,c in K.items() if M<=N); b1=sum(c for M,c in K.items() if N<M<2*N); b2=sum(c for M,c in K.items() if 2*N<=M<3*N); tot=sum(K.values())
            D=2*H; lb=sum(2*c*min(((M//N+1)*N-M)/(M*N*H),1/(2*D*D)) for M,c in K.items())
            s=tot/H**2
            print("  %-66s miss=%.4f K=%6d (b0=%d,b1=%d,b2=%d) s=K/H^2=%.4f  s^2/24=%.2e<=p<=4sqrt(s)=%.2f  T2-bound=%.4f"%(name,m,tot,b0,b1,b2,s,s*s/24,4*s**0.5,lb))
        else:
            print("  %-66s miss=%.4f"%(name,m))
```

### `ver8.py`

```python
# ver8: explicit one-third inequality (Corollary 7.2):  for max V <= H <= 5N/2, 0<eta<=1/2,
#   p_N(V) >= (4 eta/(5 N^2)) * sum_{u<N/2, u not in V} [ c'_u(eta) - 3|Top| ]_+ ,
#   c'_u(eta) = #{M : N+u < M <= (2-eta)N, gcd(M,u)=1},  Top = V ∩ (N,H].
# General height: replace 3|Top| by 3 m_*|Top| and 4eta/(5N^2) by min(2eta/(N H), 1/(2N^2))... checked in the form
#   p >= 2*w*K with w = min(eta/(2 N H), 1/(8 N^2)).
from core import *
from battery import battery
import random
st=dict(sets=0,tests=0,viol=0,nontrivial=0); best=[]
for N in (8,12,16,24,32):
    B=battery(N,random.Random(100+N),nrand=10)
    rnd=random.Random(N)
    for i in range(30):                      # thin-missing sets: [N] minus a few low elements plus a few above N
        m=rnd.randint(1,max(1,N//6)); drop=rnd.sample(range(1,N//2),m); add=rnd.sample(range(N+1,5*N//2+1),m)
        B["thin%d"%i]=sorted((set(range(1,N+1))-set(drop))|set(add))
    for name,V in B.items():
        V=sorted(V); H=max(V); S=set(V); st['sets']+=1
        top=len([v for v in V if v>N]); p=miss_exact(V,N)
        for eta in (F(1,10),F(1,4),F(1,2)):
            tot=0
            for u in range(1,(N+1)//2):
                if u in S or 2*u>=N: continue
                mstar=1 if H+u<=3*N else -(-(H+u)//(2*N))
                c=sum(1 for M in range(N+u+1,2*N) if M*1<=(2-eta)*N and gcd(M,u)==1)
                tot+=max(0,c-3*mstar*top)
            w=min(eta/(2*N*H),F(1,8*N*N))
            lb=4*w*tot; st['tests']+=1
            if lb>p: st['viol']+=1
            if lb>0: st['nontrivial']+=1; best.append((float(lb/p),N,name,float(eta),float(p),float(lb)))
print(st); best.sort(reverse=True)
for r in best[:5]: print("  bound/p=%.3f N=%d %-30s eta=%.2f p=%.5f bound=%.5f"%r)
```

### `search3.py`

```python
# constrained annealing: N-subsets of [C*N], far (>= Dmin edits) from every g[N] (g<=gmax), minimise miss
import random, math, sys
from multiprocessing import Pool
from core import miss

def anneal(args):
    N,C,seed,steps,Dmin,T0,gmax,capL,cap=args
    rnd=random.Random(seed)
    top=int(C*N)
    U=list(range(1,top+1))
    gs=list(range(1,gmax+1))
    L = N if capL is None else capL
    def ing(v,g): return v%g==0 and v<=g*L
    def ok_counts(cnt):
        if cap is None: return all(N-cnt[g]>=Dmin for g in gs)
        return all(cnt[g]<=cap for g in gs)
    tries=0
    while True:
        V=set(rnd.sample(U,N)); tries+=1
        cnt={g:sum(1 for v in V if ing(v,g)) for g in gs}
        if ok_counts(cnt): break
        if tries>20000: return (9.0,[],(0,0),seed)
    cur=miss(V,N); best=(cur,sorted(V))
    Vl=list(V)
    for s in range(steps):
        T=T0*(1-s/steps)**2+2e-5
        i=rnd.randrange(N); a=Vl[i]; b=rnd.randint(1,top)
        if b in V: continue
        c2=dict(cnt)
        for g in gs: c2[g]+= (1 if ing(b,g) else 0)-(1 if ing(a,g) else 0)
        if not ok_counts(c2): continue
        V.remove(a); V.add(b)
        m=miss(V,N)
        if m<=cur or rnd.random()<math.exp((cur-m)/T):
            cur=m; Vl[i]=b; cnt=c2
            if cur<best[0]: best=(cur,sorted(V))
            if cur==0.0: break
        else:
            V.remove(b); V.add(a)
    d=min((N-sum(1 for v in best[1] if v%g==0 and v<=g*N),g) for g in gs)
    return (best[0],best[1],d,seed)

if __name__=="__main__":
    N=int(sys.argv[1]); C=float(sys.argv[2]); steps=int(sys.argv[3]); Dfrac=float(sys.argv[4]); nseed=int(sys.argv[5]); T0=float(sys.argv[6])
    gmax=int(sys.argv[7]) if len(sys.argv)>7 else int(C)
    capL=int(sys.argv[8]) if len(sys.argv)>8 else None
    cap=int(sys.argv[9]) if len(sys.argv)>9 else None
    Dmin=int(round(Dfrac*N))
    with Pool(min(nseed,14)) as p:
        res=p.map(anneal,[(N,C,3000+i,steps,Dmin,T0,gmax,capL,cap) for i in range(nseed)])
    res.sort()
    for m,V,d,seed in res[:3]:
        print(f"N={N} C={C} Dmin={Dmin} seed={seed} miss={m:.6g} dist={d} V={V}",flush=True)
    print("all misses:",[round(r[0],6) for r in res],flush=True)
```

### `search4.py`

```python
# Falsification search for "Lemma G": N-subsets of [C*N] with >= m3 elements above 2.1N, far (>=Dmin) from g[N], g<=3; minimise miss
import random, math, sys
from multiprocessing import Pool
from core import miss
def anneal(args):
    N,C,seed,steps,Dmin,T0,m3=args
    rnd=random.Random(seed); top=int(C*N); lo3=int(2.1*N)
    gs=[1,2,3]
    def ing(v,g): return v%g==0 and v<=g*N
    hi=list(range(lo3+1,top+1)); low=list(range(1,lo3+1))
    while True:
        V=set(rnd.sample(hi,m3))|set(rnd.sample(low,N-m3))
        cnt={g:sum(1 for v in V if ing(v,g)) for g in gs}
        if all(N-cnt[g]>=Dmin for g in gs): break
    n3=m3
    cur=miss(V,N); best=(cur,sorted(V)); Vl=list(V)
    for s in range(steps):
        T=T0*(1-s/steps)**2+2e-5
        i=rnd.randrange(N); a=Vl[i]; b=rnd.randint(1,top)
        if b in V: continue
        n3b=n3+(1 if b>lo3 else 0)-(1 if a>lo3 else 0)
        if n3b<m3: continue
        c2=dict(cnt)
        for g in gs: c2[g]+=(1 if ing(b,g) else 0)-(1 if ing(a,g) else 0)
        if any(N-c2[g]<Dmin for g in gs): continue
        V.remove(a); V.add(b)
        m=miss(V,N)
        if m<=cur or rnd.random()<math.exp((cur-m)/T):
            cur=m; Vl[i]=b; cnt=c2; n3=n3b
            if cur<best[0]: best=(cur,sorted(V))
        else:
            V.remove(b); V.add(a)
    return (best[0],best[1],seed)
if __name__=="__main__":
    N=int(sys.argv[1]); C=float(sys.argv[2]); steps=int(sys.argv[3]); Dfrac=float(sys.argv[4]); nseed=int(sys.argv[5]); T0=float(sys.argv[6]); f3=float(sys.argv[7])
    with Pool(min(nseed,14)) as p:
        res=p.map(anneal,[(N,C,5000+i,steps,int(round(Dfrac*N)),T0,int(round(f3*N))) for i in range(nseed)])
    res.sort()
    m,V,seed=res[0]
    print(f"N={N} C={C} m3={int(round(f3*N))} best miss={m:.6g} #>2.1N={sum(1 for v in V if v>2.1*N)} V={V}",flush=True)
    print("all misses:",[round(r[0],5) for r in res],flush=True)
```

### `search5.py`

```python
# search5: attack on Lemma G from the 3-grid side.  Start from 3[m], m = floor(C N/3) (truncated 3-grid, below C*N),
# greedily add N-m free speeds in [1, C N], then steepest-descent single swaps keeping >= f*N speeds above 2.1N.
from core import *
import sys
N=int(sys.argv[1]); C=float(sys.argv[2]); f=float(sys.argv[3]); passes=int(sys.argv[4])
H=int(C*N); m=H//3; V=[3*j for j in range(1,m+1)]
print("N=%d H=%d m=%d  miss(3[m])=%.5f  free=%d"%(N,H,m,miss(V,N),N-m))
while len(V)<N:
    best=min((miss(V+[w],N),w) for w in range(1,H+1) if w not in V); V.append(best[1])
V.sort(); cur=miss(V,N); print("after greedy: miss=%.5f  #>2.1N=%d"%(cur,sum(v>2.1*N for v in V)))
need=int(f*N)
for ps in range(passes):
    improved=False
    for v in list(V):
        rest=[u for u in V if u!=v]; S=set(rest)
        cands=[(miss(rest+[w],N),w) for w in range(1,H+1) if w not in S and sum(u>2.1*N for u in rest+[w])>=need]
        b=min(cands)
        if b[0]<cur-1e-12: V=sorted(rest+[b[1]]); cur=b[0]; improved=True
    print("pass %d: miss=%.5f #>2.1N=%d dist to 3[N]=%d"%(ps,cur,sum(v>2.1*N for v in V),N-len(set(V)&set(3*j for j in range(1,N+1)))))
    if not improved: break
print("final",cur,V)
```

