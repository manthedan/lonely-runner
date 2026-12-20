# Wave 6C strike report (Claude Fable 5.2, 2026-12-20)

Structural strike on Lemma G and the region above `2N`. Status labels: **PROVED** (complete proof in this file, verified exactly), **IMPORTED** (taken from elsewhere, not re-audited), **HEURISTIC**, **OPEN**.

---

## 0. Headline verdict

**Lemma G is not closed, and no stability theorem at `(2+c_0)N`, `5N/2` or `(3−κ)N` is proved here.** The secondary target (`gain71`) was inspected and not attacked (Section 9).

What this report does contain is a set of exact finite-`N` laws for the free strip `(H, 3N)` and for free moduli just below `2N`, each with a complete proof, explicit constants and exact verification with zero violations. They show that, at a free modulus near `2N`, Lemma G below `12N/5` is equivalent to one explicit two-window inequality, and they isolate the case in which no such modulus exists (Section 8).

### 0.1 What is proved

| # | Statement | Status |
|---|---|---|
| Thm 1 | **Free-strip count formula and trichotomy.** For `max(H,2N−1) < M < 3N`: `K(M) = 2·#{a < M/2 : gcd(a,M)=1, V ∩ {a, 2a, M−2a, M−a} = ∅}`, with the pair, triple and Schur forms according to the size of `a`. General band: the ladder law `V ∩ {s,2s,…,κs}`. | PROVED |
| Thm 2 | **Sharp one-third forcing.** The minimum cover of the doubling graph on `[1,n]` is `T(n) = #{v ≤ n : ν_2(v) odd} ≥ n/3 − (⌊log_2 n⌋+1)/4 − 2/3`. Quantified: for `2N−1 ≤ H ≤ 3N−16`, `κ = (3N−H)/N`, `Y = ⌊κN/8⌋`: `|V ∩ [1,2Y]| ≥ T(2Y) − N·√(36·p_N(V)/(5κ))`. | PROVED |
| Thm 3 | **Band-2 half law.** A missing speed `b` forces `a ∈ V` or `a+b ∈ V` for every `a > H/2` coprime to `b` with `max(H,2N−1) < 2a+b < 3N`; quantified with constant `4η/(9N²)`. | PROVED |
| Thm 4 | **Four-window budget** at a free modulus `m ∈ [N,2N)`, `2m > H`: two-sided bound on `|V∩[1,X)| + |V∩(m−X,m)| + |V∩(m,m+X)| + |V∩(2m−X,2m)|`; additive form `coll_m ≤ P_m ≤ 2·coll_m`. | PROVED |
| Thm 5 | **Three-window inequality for the top strip.** At a free modulus `m > 2H/3`, `n = H−m`: `|V∩(m,H]| ≤ u_m(n+1) + |V| − φ(m)/2 + K(m)/2 − |V∩[1,n]| − |V∩[m−n,m)|`, with two cover lower bounds for the subtracted terms. Consequence: top-strip density at most `2/3` above a free prime, for exact covers below about `12N/5`. | PROVED |
| Thm 6 | **Three-prime rigidity below `2N`.** If `π_1 < π_2 < π_3 < 2N` are primes with `π_1 ≥ N + H/2` and `|V| ≤ N`, then either `V ⊇ [1,N−1]` or `p_N(V) ≥ 1/(2N³)`. One prime suffices for the Lonely Runner statement with `N−1` speeds (Prop 6.1). | PROVED (off target, see 0.2) |

### 0.2 Corrections and flags for the audit

1. **The barrier is `2.001N`, not `2N`.** The repository file `bounded-height/height-mill/README.md` (IMPORTED, read-only, not re-audited) states stability through `2.001N` with `o(N)` outliers of unrestricted size, by a limiting argument with no explicit `δ(ε)`. `bounded-height/height-gap/README.md` Theorem 2 states a soft separation theorem at `7N/3`: limits of `|V Δ P_1|/N` lie in `{0} ∪ (3/20, ∞)` and of `|V Δ P_2|/N` in `{0} ∪ (1/5, ∞)`. So "isolation of `[N]` and `2[N]` at `7N/3`" already exists in soft form. What is open at `7N/3` is the exclusion of far profiles.
2. **The pair law is known in limit form.** The same repository file lists the test `F(u) + F(2u) ≥ 1` for `0 < u < 1/3` at height `7/3`. This is the limit of Theorem 2 here, since `(3N−H)/2N = 1/3` at `H = 7N/3`. New in this report: the exact finite-`N` statement, the count formula, the sharp constant `1/3` and the explicit quantified Corollary 2.3. I could not compare with Helium Wave 5C Theorem 3, because **the Wave 5C and 5D memos are not in the workspace**; I rely on the brief's summary that its constant at height 2 is `1/4`.
3. **Theorem 6 is elementary and probably known in spirit.** It is a counting argument of the Bohman–Peng / coprime-matching type and is weaker in range than what the repository already has below `2N`. It is included because it is exact, self-contained and quantified, and because its failure above `2N` (Section 8.2) shows precisely what changes at `2N`.
4. **My pre-write-up notes contained one wrong range.** The four-window budget needs `2m > H`, not `m > 2H/3`. The three-window form (Theorem 5) needs `m > 2H/3`. Both are stated correctly below.
5. A test of the "top-fullness" corollary first failed because my script omitted the side condition `2a < M`. The statement (Corollary 1.2) includes it; the corrected test has zero mismatches.

### 0.3 The remaining gap in one sentence

Theorem 5 bounds the top strip only at a modulus `m` near `2N` with `m ∉ V` and `φ(m)/2 ≥ |V| − o(N)`. A set that contains most of the rough integers just below `2N` switches all such moduli off (Case B, Section 8.3), and even when such a modulus exists the method gives density `2/3`, not `ε`.

---

## 1. Conventions and what is used from Wave 5B

Conventions are those of `fable_wave5_strike.md` Section 1. `N ≥ 3`, `V` a finite set of positive integers, `H ≥ max V`.

- `A_v = {t : ‖vt‖ < 1/N}`, `p_N(V)` is the measure of the uncovered set.
- `D(V)` is the set of divisors of elements of `V`. `M` is *free* if `M ∉ D(V)`.
- `b/M` (reduced) is a **strict witness** if `N·dist(bv, Mℤ) > M` for all `v ∈ V`, a **weak witness** if `≥`. `K(M)` counts strict witnesses.
- Band `κ`: `κN ≤ M < (κ+1)N`. Fold class: `{s,−s} ⊂ (ℤ/M)^×`.
- `r_M = #{v ∈ V : gcd(v,M)=1}`, `h_M` = number of fold classes meeting `V`, `coll_M = r_M − h_M`.
- `M_0 = max(H, 2N−1)`. The **free strip** is `{M : M_0 < M < 3N}`. It is nonempty iff `H ≤ 3N−2`. Every `M` in it lies in band 2 and exceeds `H`, so it is free.
- `A_bad = {a ≥ 1 : a ∉ V and 2a ∉ V}`.
- `ν_2(v)` is the 2-adic valuation, `T(n) = #{1 ≤ v ≤ n : ν_2(v) odd}`.
- `u_m(X) = #{1 ≤ t < X : gcd(t,m) = 1}`.

The following Wave 5B statements are used. All are PROVED there, and each proof is a few lines.

- **W5B Theorem 1 (band law).** `b/M` is a strict witness iff `V ∩ (js + Mℤ) = ∅` for all `|j| ≤ κ_M`, where `s = b⁻¹ mod M`.
- **W5B Corollary 1.4.** If `M < N` is free then `K(M) = φ(M)`.
- **W5B Corollary 1.5.** If `N ≤ M < 2N` is free then `K(M) = φ(M) − 2h_M`.
- **W5B Corollary 1.6.** If `2N ≤ M < 3N` is free, the unit `s` gives a strict witness iff `s ∉ ±V` and `2s ∉ ±V (mod M)`.
- **W5B Theorem 2 (robust transfer).** For `D ≥ 1`: `p_N(V) ≥ 2·Σ_{M ≤ D} w_M·K(M)`, `w_M = min{((κ_M+1)N − M)/(MNH), 1/(2D²)}`.
- **W5B Theorem 3(1) (collision identity).** If `N ≤ M < 2N` is free then `coll_M = r_M − φ(M)/2 + K(M)/2`.

Two weights are used repeatedly.

**(W1)** If `H < 3N`, `0 < η ≤ 1/2` and `2N ≤ M ≤ (3−η)N`, then with `D = 3N−1`: `w_M ≥ η/(9N²)`. Indeed `(3N−M)/(MNH) ≥ ηN/(3N·N·3N)` and `1/(2(3N−1)²) > 1/(18N²) ≥ η/(9N²)`.

**(W2)** If `H ≤ 5N/2`, `0 < η ≤ 1/2` and `N ≤ M ≤ (2−η)N`, then with `D = 2N−1`: `w_M ≥ η/(5N²)`. (This is the computation in W5B Corollary 7.2.)

No other import is used in any proof. Imports that only serve to interpret a range are flagged where they occur.

---

## 2. The free strip: exact count and trichotomy

### Theorem 1 (free-strip formula) — PROVED

Let `H < 3N` and `M_0 < M < 3N`.

**(i) Count formula.**

`K(M) = 2·#{1 ≤ a < M/2 : gcd(a,M) = 1 and V ∩ {a, 2a, M−2a, M−a} = ∅}`.

**(ii) Trichotomy.** For a unit `a < M/2` write `b = M − 2a ≥ 1`. The class of `a` is a witness class iff:

- **(P) pair form,** if `a < (M−H)/2`: `a ∉ V` and `2a ∉ V`;
- **(T) triple form,** if `(M−H)/2 ≤ a < M−H`: `a ∉ V`, `2a ∉ V` and `M−2a ∉ V`;
- **(S) Schur form,** if `a > H/2`: `a ∉ V`, `b ∉ V` and `a+b ∉ V`.

In the remaining range all four elements can matter.

**(iii) Ladder law (any band).** Let `M > H`, `κ = ⌊M/N⌋`, and let `s` be a unit modulo `M` with `1 ≤ s` and `κs < M − H`. Then `s⁻¹/M` is a strict witness iff `V ∩ {s, 2s, …, κs} = ∅`.

**Proof.** (i) `M` is free and in band 2. By W5B Corollary 1.6 the unit `s` gives a witness iff `s, −s, 2s, −2s ∉ V (mod M)`. This condition is invariant under `s ↦ −s`, so witnesses come in fold classes, two per class, and each class has a unique representative `a ∈ [1, M/2)` (a unit is never `M/2` because `M ≥ 3`). Since `M > H`, a residue class contains at most one element of `[1,H]`, namely its representative in `[1, M−1]`. The representatives of `a, −a, 2a, −2a` are `a`, `M−a`, `2a` (as `2a < M`) and `M−2a`. The map `b ↦ b⁻¹` is a bijection of the units, which gives the count.

(ii) `M−a > H` iff `a < M−H`, `M−2a > H` iff `a < (M−H)/2`, and `2a > H` iff `a > H/2`. An element larger than `H` is not in `V`. Drop the corresponding conditions from (i). In (S), `M − a = a + b`.

(iii) By the band law, `s⁻¹/M` is a witness iff no `v ∈ V` is congruent to `js` for `|j| ≤ κ`. For `j = 0` this holds because `M > H`. For `1 ≤ j ≤ κ` the representative of `js` is `js` itself (as `κs < M`), and the representative of `−js` is `M − js ≥ M − κs > H`. ∎

**Corollary 1.1 (differences of missing speeds).** Let `a > H/2` and `b ≥ 1` be coprime with `M_0 < 2a + b < 3N`. If `a ∉ V` and `b ∉ V`, then `a + b ∈ V` or `a⁻¹/(2a+b)` is a strict witness. Equivalently: if `x > y > H/2` are both missing from `V`, `gcd(x,y) = 1`, `M_0 < x + y < 3N` and `x − y ∉ V`, there is a strict witness at `M = x + y`.

*Proof.* Form (S) with `y = a`, `x = a + b`; `gcd(x,y) = gcd(a,b) = gcd(a,M)`. ∎

**Corollary 1.2 (top-fullness).** Let `a ∈ A_bad`, `gcd(a,M) = 1`, `2a < M`, `M_0 < M < 3N` and `H + a < M ≤ H + 2a`. Then `a⁻¹/M` is a strict witness iff `M − 2a ∉ V`. Hence, if `K(M) = 0` on the whole free strip, then for every `a ∈ A_bad`:

1. no `M` with `max(M_0, H+2a) < M < 3N` is coprime to `a`;
2. every `v ∈ (H−a, H]` with `gcd(v,a) = 1` and `max(M_0, H+a) < v + 2a < 3N` belongs to `V`.

*Proof.* The hypotheses place `a` in range (T). For (1) use (P). For (2) put `M = v + 2a`; then `gcd(a,M) = gcd(a,v)`. ∎

So an element of `A_bad` below `(3N−H)/2` is either impossible (range (P)) or forces a full top interval of `V` of length about `a` (range (T)). This is a law in the direction opposite to Lemma G: it says when the top of `V` must be full.

**Corollary 1.3 (the Lonely Runner form).** If `N ∤ M`, weak and strict witnesses with denominator `M` coincide, because `N·dist(bv, Mℤ) = M` forces `N | M`. The free strip contains a multiple of `N` only when `H < 2N` (namely `M = 2N`). So a set with empty uncovered set satisfies every law of this report exactly at every `M ≠ 2N` of the strip, whatever its size.

**Verification** (`v1.py`, `v3.py`): 88,396 pairs `(M,a)` on 530 sets against brute-force witnesses, 0 mismatches in the four-set law, in each of the three forms (26,072 / 24,107 / 26,062 cases) and in the weak-versus-strict comparison. Ladder law: 83,931 cases, heights up to `4N`, 0 mismatches. Count formula: 4,800 moduli, 0 mismatches. Top-fullness: 6,157 cases, 0 mismatches.

---

## 3. Sharp one-third forcing

### Lemma 2.1 (the doubling graph) — PROVED

Let `G_n` be the graph on `[1,n]` with edges `{a, 2a}`, `2a ≤ n`. Its minimum vertex cover has size

`T(n) = #{v ≤ n : ν_2(v) odd} = Σ_{i ≥ 1} (−1)^{i+1}·⌊n/2^i⌋`,

and its maximum independent set has size `n − T(n) = #{v ≤ n : ν_2(v) even}`. Moreover, with `L = ⌊log_2 n⌋`,

`T(n) ≥ n/3 − (L+1)/4 − 2/3`.

**Proof.** `G_n` is the disjoint union of the paths `o, 2o, 4o, …` over odd `o ≤ n`. A path with `ℓ` vertices has minimum cover `⌊ℓ/2⌋`, attained by its 2nd, 4th, … vertices, which are exactly the vertices with odd `ν_2`. This gives the first formula and, by complementation, the independent set. Since `#{v ≤ n : ν_2(v) ≥ i} = ⌊n/2^i⌋`, summing `⌊n/2^i⌋ − ⌊n/2^{i+1}⌋` over odd `i` gives the alternating sum. For the bound, `⌊n/2^i⌋ − ⌊n/2^{i+1}⌋ = ⌈⌊n/2^i⌋/2⌉ > n/2^{i+1} − 1/2`. Sum over the odd `i ≤ L`, of which there are at most `(L+1)/2`: `T(n) > Σ_{i odd ≤ L} n/2^{i+1} − (L+1)/4`. The full series `Σ_{i odd} n/2^{i+1}` equals `n/3`, and its tail over odd `i > L` is at most `(n/2^{L+2})·(4/3) < 2/3` because `n < 2^{L+1}`. ∎

`3[N]` and `{v : ν_2(v) odd}` both have density exactly `1/3` and both hit every pair `{a,2a}`, so `1/3` cannot be improved by this law alone.

### Lemma 2.2 — PROVED

`Σ_{a ≤ Y} a/φ(a) ≤ 2Y` for every `Y ≥ 1`.

**Proof.** `a/φ(a) = Σ_{d | a} μ²(d)/φ(d)` (both sides are multiplicative and agree at prime powers). Hence `Σ_{a ≤ Y} a/φ(a) = Σ_d (μ²(d)/φ(d))·⌊Y/d⌋ ≤ Y·Π_p (1 + 1/(p(p−1)))`. The factors for `p ≤ 13` multiply to `(3/2)(7/6)(21/20)(43/42)(111/110)(157/156) < 1.9106`. For odd `n ≥ 17`, `1/(n(n−1)) < (1/2)(1/(n−2) − 1/n)`, so `Σ_{p ≥ 17} 1/(p(p−1)) < 1/30` and the remaining product is below `e^{1/30} < 1.0339`. `1.9106 × 1.0339 < 1.9754 < 2`. ∎

### Theorem 2 (pair law) — PROVED

Let `H < 3N`.

**(a) Witness count.** For `M_0 < M < 3N`: `K(M) ≥ 2·#{a ∈ A_bad : 2a < M − H, gcd(a,M) = 1}`.

**(b) Cover inequality.** For every `Y ≥ 1`: `|V ∩ [1,2Y]| ≥ T(2Y) − |A_bad ∩ [1,Y]|`.

**(c) Quantified form.** For `0 < η ≤ 1/2`,

`p_N(V) ≥ (4η/(9N²))·Σ_{a ∈ A_bad} c″_a(η)`, where `c″_a(η) = #{M : max(M_0, H+2a) < M ≤ (3−η)N, M < 3N, gcd(M,a) = 1}`.

**(d) Exact forcing.** If `K(M) = 0` on the free strip (in particular if `p_N(V) = 0`), then `V ∩ {a, 2a} ≠ ∅` for every `a ≤ Y_0 := ⌊(3N−1−H)/3⌋`, and for every `a < (P−H)/2` when `P` is a prime of the strip. Consequently `|V ∩ [1, 2Y_0]| ≥ T(2Y_0)`.

**Proof.** (a) Form (P) of Theorem 1: each such `a` is a witness class, distinct `a < M/2` are distinct classes, and each class carries two witnesses. (b) If `a ≤ Y` and `a ∉ A_bad` then `V` meets `{a,2a}`. So `(V ∩ [1,2Y]) ∪ (A_bad ∩ [1,Y])` is a vertex cover of `G_{2Y}`; apply Lemma 2.1. (c) By (a) and W5B Theorem 2 with `D = 3N−1` and weight (W1): `p_N(V) ≥ 2·Σ_M w_M K(M) ≥ 2·(η/(9N²))·2·Σ_M #{a} `, and exchanging the sums gives `Σ_a c″_a(η)`. (d) The integers `M` with `max(2N−1, H+2a) < M ≤ 3N−1` number `min(N, 3N−1−H−2a) ≥ a` when `a ≤ Y_0`. Any `a` consecutive integers contain one congruent to `1` modulo `a`, which is coprime to `a`. By (a), `a ∈ A_bad` would give `K(M) > 0`. For a prime `P` every `a < P` is coprime to `P`. The last claim is (b) with `A_bad ∩ [1,Y_0] = ∅`. ∎

### Corollary 2.3 (explicit one-third inequality) — PROVED

Let `2N − 1 ≤ H ≤ 3N − 16`, `κ = (3N − H)/N` and `Y = ⌊κN/8⌋`. Then

`|A_bad ∩ [1,Y]| ≤ N·√(36·p_N(V)/(5κ))` and `|V ∩ [1, 2Y]| ≥ T(2Y) − N·√(36·p_N(V)/(5κ))`.

In particular `|V ∩ [1,2Y]| ≥ 2Y/3 − (⌊log_2 2Y⌋ + 1)/4 − 2/3 − N·√(7.2·p_N(V)/κ)`.

**Proof.** Put `η = κ/4 ≤ 1/2` (as `κ ≤ 1 + 1/N`). Here `M_0 = H`. For `a ≤ Y` the range `H + 2a < M ≤ (3−η)N` contains at least `(3−η)N − 1 − H − 2a = 3κN/4 − 1 − 2a ≥ κN/2 − 1` integers. A range of `L` consecutive integers contains at least `⌊L/a⌋·φ(a) ≥ (L − a)·φ(a)/a` integers coprime to `a`. So `c″_a(η) ≥ (3κN/8 − 1)·φ(a)/a ≥ (5κN/16)·φ(a)/a`, using `κN ≥ 16`. Theorem 2(c) gives

`p_N(V) ≥ (κ/(9N²))·(5κN/16)·Σ_{a ∈ A} φ(a)/a`, `A := A_bad ∩ [1,Y]`,

that is `Σ_{a∈A} φ(a)/a ≤ 144·N·p_N(V)/(5κ²)`. By Cauchy–Schwarz and Lemma 2.2, `|A|² ≤ (Σ_{a∈A} φ(a)/a)·(Σ_{a ≤ Y} a/φ(a)) ≤ (144Np/(5κ²))·(κN/4) = 36N²p/(5κ)`. Now apply Theorem 2(b). ∎

**Reading.** In an almost-cover below `(3−κ)N`, the set `V` contains at least a third of `[1, κN/4]`, up to `N·√(7.2p/κ)` elements. The statement is non-trivial for `p_N(V) < κ³/1037`. The proof also shows the linear bound `Σ_{a ∈ A} φ(a)/a ≤ 28.8·N·p_N(V)/κ²`, so each missing pair `{a,2a}` with `a` rough costs about `κ²/(29N)`.

**Remark (higher bands).** The ladder law gives, for `M > H` in band `κ` and exact covers, `V ∩ {s, 2s, …, κs} ≠ ∅` for all units `s < (M−H)/κ`. For `κ = 3` the triples `6^j·t·{1,2,3}` with `gcd(t,6) = 1` are pairwise disjoint (the pairs `(ν_2, ν_3)` of their elements are `(j,j), (j+1,j), (j,j+1)`), so any set hitting all triples `{s,2s,3s}` has lower density at least `(1/9)·Σ_j 6^{−j} = 2/15`. The brief quotes `1/9` for this constant. The exact value is a known constant of Chung–Erdős–Graham type; I recall `≈ 0.1997` but have not verified it, and nothing here uses it.

**Verification** (`v2.py`): `T(n)` equals the brute-force minimum cover for `n ≤ 22`; closed form and lower bound for all `n ≤ 2·10^5` (`3T(n) − n` ranges in `[−9, 9]`); Lemma 2.2 for `Y ≤ 3000` (largest ratio `1.9425`). On 484 sets: cover inequality for every `Y`, witness count (a) at every strip modulus, quantified form (c) for `η ∈ {1/2, 1/4, 1/8}` against exact `p_N` (1,452 checks; the bound reaches `0.27·p_N`), Corollary 2.3 (242 checks): 0 violations.

---

## 4. The band-2 half law

### Theorem 3 (half law) — PROVED

Let `H < 3N`. For `b ≥ 1` and `0 ≤ η ≤ 1/2` put

`𝒜_b(η) = {a ∈ ℤ : a > H/2, gcd(a,b) = 1, M_0 < 2a + b < 3N, 2a + b ≤ (3−η)N}`, `𝒜_b = 𝒜_b(0)`.

**(a)** For `b ∉ V` and `a ∈ 𝒜_b`: `a⁻¹/(2a+b)` is a strict witness iff `a ∉ V` and `a + b ∉ V`.

**(b)** For `0 < η ≤ 1/2`:

`p_N(V) ≥ (4η/(9N²))·Σ_{b ∉ V} [ |𝒜_b(η)| − |V ∩ 𝒜_b(η)| − |V ∩ (b + 𝒜_b(η))| ]_+`.

**(c)** If `K(M) = 0` on the free strip and `b ∉ V`, then every `a ∈ 𝒜_b` has `a ∈ V` or `a + b ∈ V`, and so `|V ∩ (H/2, (3N+b)/2)| ≥ |𝒜_b|/2`.

**Proof.** (a) is form (S) of Theorem 1 with `M = 2a + b`; `gcd(a,M) = gcd(a,b)`. (b) For fixed `b ∉ V` the number of `a ∈ 𝒜_b(η)` with `a, a+b ∉ V` is at least the bracket. Different pairs `(a,b)` give different pairs `(M,a)` with `a < M/2`, hence different fold classes, each with two witnesses. Apply W5B Theorem 2 with `D = 3N−1` and (W1). (c) By (a), each `a ∈ 𝒜_b` is covered by `a` or `a+b`; an element of `V` covers at most two values of `a`; and `a < (3N−b)/2`, `a + b < (3N+b)/2`. ∎

**Reading.** Since both terms subtracted in (b) are at most `|V ∩ (H/2, H]|`, each missing speed `b` costs at least `(4η/(9N²))·(|𝒜_b(η)| − 2·|V ∩ (H/2, H]|)`. This is the band-2 counterpart of W5B Corollary 7.2, and it locates the forced mass: it must sit in `(H/2, (3N+b)/2)`. The law is tight on `2[N]`: for odd `b < N` and `a ∈ (N, (3N−b)/2)` coprime to `b`, exactly one of `a`, `a+b` is even.

**Verification** (`v1.py`, `v3.py`): form (S) on 26,062 cases, 0 mismatches. Inequality (b) against exact `p_N` for `η ∈ {1/2, 1/4}`: 848 checks, 0 violations.

---

## 5. Budgets at a free modulus below `2N`

### Theorem 4 (four-window budget) — PROVED

Let `N ≤ m < 2N`, `m ∉ V` and `2m > H`. Then `m` is free. For `1 ≤ X ≤ ⌈m/2⌉` put

`W_m(X) = |V ∩ [1,X)| + |V ∩ (m−X, m)| + |V ∩ (m, m+X)| + |V ∩ (2m−X, 2m)|`.

Then

`u_m(X) − K(m)/2 ≤ W_m(X) ≤ u_m(X) + |V| − φ(m)/2 + K(m)/2`.

Moreover, if `P_m` is the number of unordered pairs `{v,v′} ⊂ V`, both coprime to `m`, with `v + v′ ∈ {m, 2m, 3m}` or `|v − v′| = m`, then

`coll_m ≤ P_m ≤ 2·coll_m = 2r_m − φ(m) + K(m) ≤ 2|V| − φ(m) + K(m)`.

**Proof.** The only multiple of `m` in `[1,H]` is `m`, so `m ∉ D(V)`. For a unit `t` with `1 ≤ t < m/2`, the elements of `[1, 2m)` in the fold class `{±t}` are `t, m−t, m+t, 2m−t`. Let `n_t = |V ∩ {t, m−t, m+t, 2m−t}|`. Then `Σ_t n_t = r_m`, `h_m = #{t : n_t ≥ 1}`, the number of empty classes is `φ(m)/2 − h_m = K(m)/2` (W5B Corollary 1.5), and `coll_m = Σ_t (n_t − 1)_+`.

Every `t < X` is below `m/2`. The elements of `V` coprime to `m` in the four windows number `Σ_{t < X, unit} n_t`. This sum is at least `u_m(X)` minus the number of empty classes, and at most `u_m(X) + Σ_t (n_t − 1)_+ = u_m(X) + coll_m`. The windows contain in addition at most `|V| − r_m` elements not coprime to `m`. With the collision identity, `coll_m + |V| − r_m = |V| − φ(m)/2 + K(m)/2`.

For the pairs: two elements of `V ∩ [1,2m)` coprime to `m` lie in the same fold class iff `v ≡ ±v′ (mod m)`, iff `|v − v′| = m` or `v + v′ ∈ {m, 2m, 3m}`. So `P_m = Σ_t C(n_t, 2)`, and for `0 ≤ n ≤ 4`: `(n−1)_+ ≤ C(n,2) ≤ 2(n−1)_+`. ∎

**Corollary 4.1 (distance-set law at a free prime).** Let `p` be a prime with `2H/3 < p < 2N`, `p ∉ V`, and suppose `K(p) = 0` and `|V| = N`. Then every class `{t, p−t, p+t}`, `1 ≤ t ≤ (p−1)/2`, meets `V`, and all but at most `(2N − p + 1)/2` of them meet `V` exactly once. In particular, outside those exceptions: `t ∈ V` implies `p − t ∉ V` and `p + t ∉ V`, and `t ∉ V` implies that exactly one of `p − t`, `p + t` is in `V`.

*Proof.* `2p − t > 3p/2 > H`, so the classes are as stated; `r_p = N`; `coll_p = N − (p−1)/2`. ∎

**Verification** (`v3.py`): collision identity at 3,805 free moduli; both budget bounds for every `X` (53,350 checks); `coll_m ≤ P_m ≤ 2·coll_m` (3,805 checks): 0 violations.

### Theorem 5 (three-window inequality for the top strip) — PROVED

Let `N ≤ m < 2N`, `m ∉ V`, `2H/3 < m < H`, and `n = H − m`. Let `J = {M ∈ ℤ : m − n ≤ 2M < m}` and `Z_J = #{M ∈ J : M ∉ V and 2M ∉ V}`. Then

**(a)** `|V ∩ (m, H]| ≤ u_m(n+1) + |V| − φ(m)/2 + K(m)/2 − |V ∩ [1,n]| − |V ∩ [m−n, m)|`;

**(b)** `|V ∩ [1,n]| ≥ T(n) − |A_bad ∩ [1, n/2]|`;

**(c)** `|V ∩ [m−n, m)| ≥ |J| − |V ∩ J| − Z_J`. If moreover `m > 5H/6`, then `J ⊂ (H/3, N)`, `Z_J = |J ∖ D(V)|`, and each `M` counted by `Z_J` has `K(M) = φ(M)`.

Consequently

`|V ∩ (m, H]| ≤ (n − T(n)) + |A_bad ∩ [1,n/2]| + |V| − φ(m)/2 + K(m)/2 − (|J| − |V ∩ J| − Z_J)_+`.

**Proof.** (a) Apply the upper bound of Theorem 4 with `X = n + 1`. This is allowed: `n < m/2` because `m > 2H/3`, so `n + 1 ≤ ⌈m/2⌉`. The windows are `[1,n]`, `[m−n, m)`, `(m, H]`, and `(2m − n − 1, 2m)`, which lies above `H` because `3m − 1 ≥ 2H`. (b) is Theorem 2(b) with `2Y` replaced by `n` (the same argument on `G_n`). (c) `|V ∩ [m−n,m)| ≥ #{M ∈ J : 2M ∈ V}`, and an `M ∈ J` with `2M ∉ V` is either in `V` or counted by `Z_J`. If `m > 5H/6` then `(m−n)/2 > H/3`, and `M < m/2 < N`; for `H/3 < M` the multiples of `M` in `[1,H]` are `M` and `2M`, so `M ∉ D(V)` iff `M, 2M ∉ V`, and W5B Corollary 1.4 applies. The last display uses `u_m(n+1) ≤ n`. ∎

**Corollary 5.1 (two-thirds bound for exact covers).** Let `p_N(V) = 0`, `|V| ≤ N`, `2N − 1 ≤ H < 3N`, and let `p ∉ V` be a prime with `2H/3 < p < min(2N, H)` and `⌊(H − p)/2⌋ ≤ ⌊(3N−1−H)/3⌋`. Then, with `n = H − p`,

`|V ∩ (p, H]| ≤ n − T(n) + N − (p−1)/2 ≤ 2n/3 + (2N − p + 1)/2 + (⌊log_2 n⌋ + 1)/4 + 2/3`.

*Proof.* `K(p) = 0` and `K(M) = 0` on the free strip by W5B Theorem 2, so `A_bad ∩ [1, n/2] = ∅` by Theorem 2(d). Use Lemma 2.1. ∎

For `H = (2+c)N` and `p = 2N − g` the bound reads `|V ∩ (2N, H]| ≤ (2/3)·cN + (7/6)·g + O(log N)`, and the side condition holds when `5c ≤ 2 − 3g/N − O(1/N)`, that is for `H` up to about `12N/5`.

**Corollary 5.2 (averaged form for almost-covers).** Let `H ≤ 5N/2`, `0 < η ≤ 1/2`, and let `R` be a nonempty set of integers `m ∉ V` with `max(N, 2H/3) < m ≤ (2−η)N` and `m < H`. Then some `m ∈ R` has `K(m) ≤ 5N²·p_N(V)/(2η|R|)`, and for that `m` Theorem 5 holds with `K(m)/2` replaced by `5N²·p_N(V)/(4η|R|)`.

*Proof.* W5B Theorem 2 with `D = 2N−1` and (W2): `Σ_{m ∈ R} K(m) ≤ 5N²·p_N(V)/(2η)`. ∎

**What Theorem 5 says in words.** Take `|V| = N` and a free `m` close to `2N` with `φ(m)` close to `m`, so that `|V| − φ(m)/2` is small. Then the three windows `[1,n]`, `[m−n,m)`, `(m,H]` together hold at most `n + o(N)` elements of `V`. The first holds at least `n/3` (pair law). The second holds at least `n/2 − |V ∩ J|`, where `J ≈ [N − n/2, N)` (zeroth band). So

`|V ∩ (m,H]| ≤ n/6 + |V ∩ J| + (small)`,

and the top strip can exceed density `1/6` only by as much as `V` populates the window `J` just below `N`. For `[N]`-like sets `J` is full and the bound is `2n/3`; for `2[N]`-like sets it is `5n/12`.

**Verification** (`v3.py`, `v4.py`): (a), (b), (c) and the combined bound at 5,505 pairs `(V, m)` on 964 sets: 0 violations; (a) holds with equality in 879 cases. The identification of `Z_J` with free zeroth-band moduli: 1,984 checks, 0 mismatches. Corollary 5.1 on the exact covers `[N−1] ∪ {x}`, `2[N−1] ∪ {x}` and `E12a`: 312 checks, 0 violations.

---

## 6. Exact rigidity below `2N` (bonus)

### Theorem 6 (three-prime rigidity) — PROVED

Let `π_1 < π_2 < π_3 < 2N` be primes, and let `V ⊂ [1,H]` with `|V| ≤ N` and `H ≤ 2(π_1 − N)`. If `K(M) = 0` for every `M ∈ [1, N−1] ∪ {π_1, π_2, π_3}`, then `V ⊇ [1, N−1]`. Consequently, for such `H`:

**either `V ⊇ [1,N−1]` (so `V = [1,N−1]` or `[1,N−1] ∪ {x}`), or `p_N(V) ≥ 1/(2N³)`.**

**Proof.** Note `H/2 ≤ π_1 − N < N`, so `H < 2N` and `π_i ≥ N + H/2 > H`.

*Zeroth band.* For `M ≤ N−1`, `K(M) = 0` forces `M ∈ D(V)` (W5B Corollary 1.4). If `M > H/2`, the only multiple of `M` in `[1,H]` is `M`. So `E := [1,N−1] ∖ V ⊂ [1, ⌊H/2⌋]`.

*Counting.* Let `F = V ∩ [N, H]`. Then `|V| = (N − 1 − |E|) + |F| ≤ N`, so `|F| ≤ |E| + 1`.

*The primes.* Fix `i`. `π_i` is a free modulus of the first band and exceeds `H`, so each residue class contains at most one element of `V`, and by W5B Corollary 1.5 every fold class `{s, π_i − s}`, `1 ≤ s ≤ (π_i−1)/2`, meets `V`. For `s ∈ E` we have `s ≤ H/2 < π_i/2` and `s ∉ V`, so `π_i − s ∈ V`. Also `π_i − s ≥ π_i − H/2 ≥ N`. Hence `π_i − E ⊂ F`.

*Sumset.* If `E ≠ ∅` then `|F| ≥ |{π_1,π_2,π_3} − E| ≥ |E| + 2`, by the bound `|A + B| ≥ |A| + |B| − 1` for finite sets of integers. This contradicts `|F| ≤ |E| + 1`. So `E = ∅`.

*Quantified form.* If `V ⊉ [1,N−1]` there is a strict witness with denominator `M ∈ [1,N−1] ∪ {π_i}`. In W5B Theorem 2 take `D = 2N−1`. For `M ≤ N−1`: `(N−M)/(MNH) ≥ 1/((N−1)·N·(2N−1)) > 1/(2N³)`. For `M = π_i`: `(2N − M)/(MNH) ≥ 1/(2N·N·2N) = 1/(4N³)`. And `1/(2D²) > 1/(8N²) ≥ 1/(4N³)`. So `p_N(V) ≥ 2·w_M ≥ 1/(2N³)`. ∎

**Proposition 6.1 (one prime suffices for the Lonely Runner statement) — PROVED.** Let `π` be a prime with `N + H/2 < π < 2N` and `V ⊂ [1,H]` with `|V| ≤ N − 1`. Then there is a weak witness with denominator `M ≤ N` or `M = π`. In particular some `t` has `‖vt‖ ≥ 1/N` for all `v ∈ V`.

*Proof.* Suppose not. For `M ≤ N`, `b/M` is a weak witness iff `M ∤ v` for all `v`, so `D(V) ⊇ [1,N]` and `E := [1,N] ∖ V ⊂ [1,⌊H/2⌋]`. With `F = V ∩ (N,H]`: `|V| = N − |E| + |F| ≤ N−1`, so `|F| ≤ |E| − 1`. At `M = π` weak and strict witnesses coincide (`N ∤ π`), and as above `π − E ⊂ V`; now `π − s > N` strictly, so `π − E ⊂ F` and `|F| ≥ |E|`. Contradiction. ∎

**Remarks.**

1. *Range.* The hypothesis is `H ≤ 2N − 2g`, where `2N − g` is the third largest prime below `2N` (Theorem 6) or the largest (Proposition 6.1, with strict inequality). By Baker–Harman–Pintz (IMPORTED, used only to interpret the range) `g = O(N^{0.525})`. This is weaker than what is known below `2N` and is not a new frontier result.
2. *Two primes are not enough, and the proof says exactly why.* With two primes the count gives `|F| = |E| + 1` and `|{π_1,π_2} − E| = |E| + 1`, which forces `E` to be an arithmetic progression with difference `π_2 − π_1`. The exhaustive search finds precisely these sets: at `N = 22`, `H = 30`, primes `(41,43)`: `E = {13,15}`, `F = {26,28,30}`; primes `(37,41)`: `E = {11,15}`, `F = {22,26,30}`.
3. *Why this dies at `2N`.* The argument rests on the forced set `(H/2, N−1] ⊂ V` and on `π > H`. For `H ≥ 2N` the first is empty and the second is impossible. Section 8.2 describes what replaces them.

**Verification** (`v5.py`, exhaustive). The fast test used in the enumeration agrees with the definition of `K` on 3,000 random sets (0 mismatches), and every reported survivor was re-checked against the definition.

- Theorem 6 at `N = 22`, `H = 30`, primes `37, 41, 43`: all 735,471 sets of size 22 containing the forced elements; exactly 9 survive, all of the form `[1,21] ∪ {x}`. (Sets of smaller size are covered: a witness for `V` is a witness for every subset, and a smaller set avoiding some `e ≤ 21` extends to a 22-set avoiding `e`.)
- Two primes: `(41,43)` and `(37,41)` leave one extra survivor each (Remark 2); `(37,43)` none; one prime `(43)` leaves six.
- Proposition 6.1: `(N,H,π) = (22,29,37), (22,29,41), (22,29,43), (12,21,23), (10,17,19), (16,25,29), (16,29,31)`: 0 survivors among 203,490 / 203,490 / 203,490 / 92,378 / 6,435 / 352,716 / 20,058,300 sets. With the hypothesis violated by equality, `(22,30,37)`, 48 sets survive the moduli `≤ N` and `37`, so the strict inequality is needed for this mechanism.

---

## 7. The required instances

All values exact (`v6.py`, `N = 32` unless stated). "Strip" is the free strip `(M_0, 3N)`; "formula" is Theorem 1(i).

| Instance | `p_N` | `K` in bands 0, 1, 2 | Strip `K` / formula | `A_bad` below `(3N−H)/2` | `\|V∩[1,2Y_0]\|` vs `T(2Y_0)` | Free primes in `(2H/3, 2N)` |
|---|---|---|---|---|---|---|
| `[N]` | 0 | 0, 0, 0 | 0 / 0 | none | 32 ≥ 15 | 37, 41, 43, 47, 53, 59, 61 |
| `2[N]` | 0 | 0, 0, 0 | 0 / 0 | none | 10 ≥ 6 | 43, 47, 53, 59, 61 |
| `3[N−1] ∪ {1}` | 0 | 0, 0, 0 | 0 / 0 | none (`Y_0 = 0`) | 0 ≥ 0 | none (63 ∈ V) |
| `3[N−1] ∪ {2}` | 0 | 0, 0, 0 | 0 / 0 | none (`Y_0 = 0`) | 0 ≥ 0 | none |
| `V_6″` (`H = 3N`) | 0.0751 | 0, 0, 204 | strip empty | not applicable | not applicable | window empty |
| `V_6″` cut below `3N`, plus `{4}` | 0.0503 | 0, 0, 148 | 50 / 50 | none | 1 ≥ 1 | none |
| odd numbers below `2N` | 0.1108 | 95, 0, 100 | 100 / 100 | 2, 4, …, 16 | 10 ≥ 6 | none |
| `N = 32` outlier | `2879/12019968` | 0, 2, 2 | 2 / 2 | none | 14 ≥ 7 | none |
| `E12a` (`N = 12`, exact cover) | 0 | 0, 0, 0 | 0 / 0 | none | 4 ≥ 3 | none |
| `[N−1] ∪ {2N+5}` | 0 | 0, 0, 0 | 0 / 0 | none | 16 ≥ 5 | 47, 53, 59, 61 |

Remarks.

- **`N = 32` outlier.** The exact value `2879/12019968` is reproduced. Its two band-2 witnesses are at `M = 91`, inside the strip, and Theorem 1(i) counts them. The pair law is silent on it (`A_bad` is empty below `17.5`).
- **Odd numbers below `2N`.** The first band is blind (`K = 0`), as in Wave 5B. The free strip is not: `A_bad` is the set of even numbers up to 16 and the strip carries 100 witnesses. Theorem 2(c) gives `p_N ≥ 2.6·10⁻³`.
- **`V_6″`.** Its maximum is `3N`, so the strip is empty and Theorems 1–5 are silent. The ladder law on `(H, H+N)` was checked on it (100 classes, 0 mismatches). The cut version has 50 strip witnesses.
- **`3[N−1] ∪ {x}`.** `H = 3N − 3`; the strip is `{3N−2, 3N−1}` and `Y_0 = 0`. Every law holds trivially. This is the expected degeneration at `κ → 0`.
- **Both sporadic near-covers are Case B sets.** The `N = 32` outlier contains every prime in `(2H/3, 2N)` (41, 43, 47, 53, 59, 61), and `E12a` contains 17, 19, 23. Neither has a free prime, so Corollaries 4.1 and 5.1 never apply to them. The search winners `W16`, `W24`, `W48` stored in `core.py` contain 2 of 3, 2 of 4 and 4 of 6 of these primes. This is small-`N` evidence only, but it points at Section 8.3: near-covers far from `[N]` and `2[N]` live where the free-modulus laws are switched off.
- Theorem 5 at the tightest free modulus: `2[N]`, `m = 61`: `2 ≤ 4`; `[N−1] ∪ {2N+5}`, `m = 61`: `1 ≤ 7`.
- Theorem 6 applies to `[N]` (primes 53, 59, 61) and not to the outlier or `E12a` (`H` too close to `2N`), consistent with their existence.

---

## 8. The remaining bottleneck

### 8.1 Lemma G below `12N/5` is a statement about two windows

Theorem 5(a) is one half of a conservation law. By the two bounds of Theorem 4 at `X = n+1`,

`u_m(n+1) − K(m)/2 ≤ |V ∩ [1,n]| + |V ∩ [m−n,m)| + |V ∩ (m,H]| ≤ u_m(n+1) + |V| − φ(m)/2 + K(m)/2`.

So at a free `m` near `2N` with `φ(m) ≈ m` and `K(m) ≈ 0`, the three windows hold `n + o(N)` elements of `V` in total. The upper bound is attained by `2[N]` at every odd prime `m ∈ (4N/3, 2N)` (both sides equal `(3n+1)/2`; checked for `N = 16, 24, 32, 40`), and it held with equality in 879 of the 5,505 tested cases. Therefore, in the presence of such a modulus and up to `o(N)`,

**`|V ∩ (m,H]| ≤ εN` (Lemma G for the strip above `m`) ⟺ `|V ∩ [1,n]| + |V ∩ [m−n, m)| ≥ n − εN`,**

that is: for almost every `t ≤ n`, the class `{t, m−t, m+t}` is not represented by its top element alone. The tools of this report give `n/3` for the first window and `n/2 − |V ∩ J|` for the second. Closing the gap between `n/3 + n/2 − |V ∩ J|` and `n` is the missing step.

### 8.2 What changes at `2N`

Theorem 6 works below `2N` for three reasons, and each fails above.

1. The forced set `(H/2, N−1] ⊂ V` becomes the matching "`M ∈ V` or `2M ∈ V` for `H/3 < M < N`". This is a choice, not a forcing.
2. The primes `π` near `2N` exceed `H` below `2N`, so they are always free. Above `2N` they can belong to `V`, and a set can switch them off.
3. A fold class `{s, π−s}` becomes `{s, π−s, π+s}`. The inclusion `π − E ⊂ F` becomes a signed selection from `(π − E) ∪ (π + E)`, and the sumset bound gives nothing when `E` is periodic modulo 2. `2[N]` is exactly this: `E` is the odd numbers and `F` the even ones.

### 8.3 Case A, Case B, and what is open

**Proposition 8.1 (Case A bound) — PROVED.** Let `2N − 1 ≤ H ≤ 3N − 16`, `H ≤ 5N/2`, `|V| ≤ N`, `κ = (3N−H)/N`, `0 < η ≤ 1/2`, `θ ≥ 0`, and assume `(H − (2−2η)N)/2 ≤ ⌊κN/8⌋` and `(2−2η)N ≥ 2H/3`. Let `R` be a nonempty set of integers `m ∉ V` with `(2−2η)N < m ≤ (2−η)N`, `m < H` and `φ(m) ≥ (1−θ)m`. Then

`|V ∩ ((2−η)N, H]| ≤ (2/3)·(H − (2−2η)N) + (θ + η)·N + N·√(36·p_N(V)/(5κ)) + 5N²·p_N(V)/(4η|R|) + (log_2 N)/4 + 1`.

*Proof.* Take `m ∈ R` from Corollary 5.2 and `n = H − m < H − (2−2η)N`. In Theorem 5: `n − T(n) ≤ 2n/3 + (log_2 N)/4 + 1` (Lemma 2.1); `|A_bad ∩ [1,n/2]| ≤ |A_bad ∩ [1,⌊κN/8⌋]| ≤ N·√(36p/(5κ))` (Corollary 2.3); `|V| − φ(m)/2 ≤ N − (1−θ)(1−η)N ≤ (θ+η)N`; `K(m)/2 ≤ 5N²p/(4η|R|)`. Finally `(2−η)N ≥ m`. ∎

With `H = (2+c)N` and `|R| ≥ ρηN` the bound is `(2c/3 + 7η/3 + θ)·N + N·√(7.2p/(1−c)) + 5Np/(4η²ρ) + O(log N)`, valid for `5c + 8η ≤ 1` (the constant `1/8` in Corollary 2.3 costs range here; with other constants the method reaches `c < 2/5`).

So, for an almost-cover below `(2+c)N`, one of the following holds for each choice of `(η, θ, ρ)`.

- **Case A.** At least `ρηN` integers `m ∈ ((2−2η)N, (2−η)N]` with `φ(m) ≥ (1−θ)m` are missing from `V`. Then the strip above `(2−η)N` has at most `(2c/3 + 7η/3 + θ + o(1))·N` elements. This is Lemma G with `2/3` in place of `ε`.
- **Case B.** `V` contains all but `ρηN` of those integers. The integers with `φ(m) ≥ (1−θ)m` have positive density depending only on `θ` (IMPORTED: continuity of the distribution of `φ(m)/m`, Schoenberg; used only to say that Case B is a positive-density condition). Primes alone are not a robust obstruction: swapping all primes of the window into `V` changes `p_N` by at most `2/N` per prime, about `2η/ln N` in total, which is why the statement must be made with moduli of positive density.

**OPEN 1 (exclude Case B).** Show that an almost-cover of size `N` below `(2+c)N` cannot contain almost all `m ∈ ((2−2η)N, (2−η)N]` with `φ(m) ≥ (1−θ)m`. This follows from stability, so it is necessary. The odd numbers below `2N` and `V_6″` have this shape, and so do the sporadic objects at `N = 12` and `N = 32`. The first band cannot see such a set at these moduli; the zeroth band and the free strip can (Section 7), and a proof has to use them.

**OPEN 2 (from `2/3` to `ε` in Case A).** This is the two-window statement of Section 8.1.

**HEURISTIC (a route for OPEN 2).** Write `f = 1_V`. At free rough moduli `m′` the conservation law reads `f(t) + f(m′−t) + f(m′+t) = 1` for most `t ≤ n`. If `t_1 ∈ V` then `f(m′ ± t_1) = 0`; if `t_2 ∉ V` then `f(m″ − t_2) + f(m″ + t_2) = 1`. If `m′, m″, m‴` are free rough moduli in arithmetic progression with difference `d = t_2 − t_1`, then `m″ − t_2 = m′ − t_1` and `m″ + t_2 = m‴ + t_1`, so both terms vanish, a contradiction. Three rough integers in progression with difference `d` exist in abundance iff `6 | d`. So in Case A the low window `V ∩ [1,n]` should be nearly periodic modulo 6, and the pair law then restricts its residue set `S ⊂ ℤ/6` to those with `0 ∈ S`, `S ∩ {1,2} ≠ ∅`, `S ∩ {2,4} ≠ ∅`, `S ∩ {4,5} ≠ ∅`. The minimal ones are `{0,2,4}` (the `2[N]` pattern), `{0,1,4}` and `{0,2,5}`. A proof would have to make the periodicity quantitative (this is W5B Theorem 4 with rough moduli, where the logarithmic loss was not removed) and then exclude the two exotic patterns and every non-full superset with further laws. None of this is proved.

### 8.4 The question of Section 8.1 of Wave 5B: a direct quantified theorem at `(2+c_0)N`?

Not obtained. The honest position:

- The repository's `2.001N` theorem (IMPORTED) is soft. It gives no `δ(ε)`.
- **Deletion bound (PROVED, trivial).** For `S ⊂ V`: `p_N(V ∖ S) ≤ p_N(V) + 2|S|/N`, since each `A_v` has measure `2/N`. So if a quantified statement below `2N` were available in the form "`V′ ⊂ [1,2N]`, `|V′| ≤ N`, `p_N(V′) ≤ δ_0` implies distance at most `εN` from `[N]` or `2[N]`", then every `V ⊂ [1,H]` with `p_N(V) ≤ δ_0/2` and `|V ∩ (2N,H]| ≤ δ_0·N/4` would be within `(ε + δ_0/4)·N`. Lemma G is therefore needed exactly at the level `ε_G = δ_0/4`.
- Theorem 5 gives `2/3` where `δ_0/4` is needed. Deleting the whole strip instead costs `2c`, which is why a deletion argument can only reach `c_0` of the order of the miss of the best far sets (HEURISTIC: `c_0 ≈ 0.002`, from far sets with miss `0.003`–`0.005` in the Wave 5B searches). This explains the size of the constant `2.001` and shows that a larger `c_0` needs genuine top-strip exclusion.
- **Blindness (PROVED, trivial).** For a free `M ∈ (H/2, 2N)`, a speed `v ∈ (2N, H]` lies in the fold class of `v − M`, and `2N − M < v − M ≤ H − M`. So only the classes `{±t}` with `2N − M < t ≤ H − M` see the top strip in the first band. In the free strip a speed `v > 2N` appears only on the diagonals `M − a = v`, `M − 2a = v` and `2a = v` of Theorem 1(i).

---

## 9. The secondary target (`gain71`)

Not attacked. I read `gain71/README.md` (read-only). The certificate is a linear-programming and profile computation with a fixed table and a C++ checker; improving `0.5355/k` unconditionally means redoing that optimisation with a new truncation, which is not a one-session task and has no partial result worth reporting. No claim is made.

---

## 10. Verification ledger

Pure Python 3, exact integers and `Fraction`s, no dependencies. Scripts and raw outputs are in the appendices. Test sets: the battery in `core.py` (25 or 26 sets for each `N ∈ {8,12,16,24,32}`, including every instance required by the brief), `E12a`, `E12b`, and random sets.

| Statement | Script | Checks | Violations |
|---|---|---|---|
| Thm 1(i) four-set law per class | `v1.py` | 88,396 | 0 |
| Thm 1(ii) forms (P) / (T) / (S) | `v1.py` | 26,072 / 24,107 / 26,062 | 0 |
| Cor 1.3 weak = strict off multiples of `N` | `v1.py` | every strip modulus, 530 sets | 0 |
| Thm 1(iii) ladder law, heights up to `4N` | `v1.py` | 83,931 | 0 |
| Thm 1(i) count formula for `K(M)` | `v3.py` | 4,800 | 0 |
| Cor 1.2 top-fullness | `v3.py` | 6,157 | 0 |
| Lemma 2.1: `T(n)` = brute-force minimum cover | `v2.py` | `n ≤ 22` | 0 |
| Lemma 2.1: closed form, lower bound | `v2.py` | `n ≤ 2·10^5` | 0 |
| Lemma 2.2 | `v2.py` | `Y ≤ 3000` | 0 |
| Thm 2(a), (b) | `v2.py` | 484 sets, all `M`, all `Y` | 0 |
| Thm 2(c) against exact `p_N` | `v2.py` | 1,452 | 0 |
| Cor 2.3 against exact `p_N` | `v2.py` | 242 | 0 |
| Thm 3(b) against exact `p_N` | `v3.py` | 848 | 0 |
| Thm 4 collision identity, budgets, pair count | `v3.py` | 3,805 / 53,350 / 3,805 | 0 |
| Thm 5(a), (b), (c), combined | `v4.py` | 5,505 | 0 |
| Thm 5(c) `Z_J` = free zeroth-band moduli | `v4.py` | 1,984 | 0 |
| Cor 5.1 on exact covers | `v4.py` | 312 | 0 |
| Thm 6, exhaustive, `N = 22`, `H = 30` | `v5.py` | 735,471 sets | 0 (9 survivors, all `⊇ [1,21]`) |
| Prop 6.1, exhaustive, seven parameter triples | `v5.py` | 21,120,299 sets | 0 survivors |
| Required instances | `v6.py` | Section 7 | 0 |
| Equality in Thm 5(a) on `2[N]`; primes contained in the sporadic sets | `v7.py` | `N = 16, 24, 32, 40`; five sets | as stated |

Not verified numerically, because they are consequences by pure algebra of verified statements: Corollary 5.2 and Proposition 8.1. The quantified form of Theorem 6 (`p_N ≥ 1/(2N³)`) is a direct application of W5B Theorem 2 and was not separately tested.

---

## 11. Suggested audit order

1. Theorem 1(i): the four representatives `a, M−a, 2a, M−2a` and the use of `M > H`.
2. Lemma 2.1 and Theorem 2(d): the count `min(N, 3N−1−H−2a) ≥ a`.
3. Corollary 2.3: the range count `≥ κN/2 − 1`, the weight (W1) with `η = κ/4`, and Lemma 2.2.
4. Theorem 4: the class `{t, m−t, m+t, 2m−t}` and the treatment of elements not coprime to `m`.
5. Theorem 5(a): the choice `X = n+1` and the empty fourth window.
6. Theorem 6: `π_i − s ≥ N` and the count `|F| ≤ |E| + 1`.
7. Section 0.2, items 1 and 2: compare with the repository statements before citing anything here as new.

---

## Appendix A: raw outputs

All scripts were run with Python 3 in a session scratch directory under `/tmp`. Outputs are verbatim.

### `core.py` smoke test

```
miss_exact(W32,32) = 2879/12019968
T(1..16) = [0, 1, 1, 1, 1, 2, 2, 3, 3, 4, 4, 4, 4, 5, 5, 5]
V6pp(12) = [1, 5, 7, 11, 13, 17, 18, 19, 23, 24, 30, 36]
```

### `v1.py`

```
{'sets': 530, 'pairs': 88396, 'four_mis': 0, 'pair_form': 26072, 'pair_mis': 0, 'triple_form': 24107, 'triple_mis': 0, 'schur_form': 26062, 'schur_mis': 0, 'weak_mis': 0, 'kfold': 83931, 'kfold_mis': 0}
```

### `v2.py`

```
(a) T(n) == brute-force min cover for n<=22: True
    closed form ok: True  bound 12T>=4n-3(L+1)-8 ok (n<=2e5): True  range of 3T(n)-n: -9 9
    sum_{a<=Y} a/phi(a) <= 2Y for Y<=3000: True  max ratio 1.9425
(b,c,d) {'sets': 484, 'cover_viol': 0, 'K_viol': 0, 'quant_viol': 0, 'quant_checked': 1452, 'cor_checked': 242, 'cor_viol': 0, 'cs_viol': 0, 'best_ratio': 0.26666666666666666}
(e) E12a: H=23 Y0=4  V cap {a,2a} nonempty for a<=Y0: True  |V cap [1,2Y0]|=4 >= T(2Y0)=3
```

### `v3.py`

```
{'sets': 430, 'Kformula': 4800, 'Kformula_mis': 0, 'half_checked': 848, 'half_viol': 0, 'coll_id_mis': 0, 'budget_checked': 53350, 'budget_lo_viol': 0, 'budget_hi_viol': 0, 'pair_checked': 3805, 'pair_viol': 0, 'top_checked': 1215, 'top_viol': 0, 'top_tight': 4, 'full_checked': 6157, 'full_mis': 0}
```

### `v4.py`

```
{'sets': 964, 'checked': 5505, 'three_viol': 0, 'low_viol': 0, 'mid_viol': 0, 'comb_viol': 0, 'zfree_mis': 0, 'zchecked': 1984, 'tight': 879, 'cor_checked': 312, 'cor_viol': 0}
```

### `v5.py`

```
fast-test vs definition mismatches: 0
ThmR N=22 H=30 primes=(37, 41, 43) hyp(pi1>=N+H/2)=True: 735471 sets, survivors 9 = 9 containing [1,N-1] + 0 others; definition-check True
ThmR N=22 H=30 primes=(41, 43) hyp(pi1>=N+H/2)=True: 735471 sets, survivors 10 = 9 containing [1,N-1] + 1 others; definition-check True
     e.g. E = [13, 15]  F = [26, 28, 30]
ThmR N=22 H=30 primes=(37, 43) hyp(pi1>=N+H/2)=True: 735471 sets, survivors 9 = 9 containing [1,N-1] + 0 others; definition-check True
ThmR N=22 H=30 primes=(37, 41) hyp(pi1>=N+H/2)=True: 735471 sets, survivors 10 = 9 containing [1,N-1] + 1 others; definition-check True
     e.g. E = [11, 15]  F = [22, 26, 30]
ThmR N=22 H=30 primes=(43,) hyp(pi1>=N+H/2)=True: 735471 sets, survivors 15 = 9 containing [1,N-1] + 6 others; definition-check True
     e.g. E = [15]  F = [28, 30]
     e.g. E = [14]  F = [28, 29]
ThmR N=16 H=20 primes=(29, 31) hyp(pi1>=N+H/2)=True: 1365 sets, survivors 5 = 5 containing [1,N-1] + 0 others; definition-check True
ThmR N=16 H=22 primes=(29, 31) hyp(pi1>=N+H/2)=True: 18564 sets, survivors 8 = 7 containing [1,N-1] + 1 others; definition-check True
     e.g. E = [9, 11]  F = [18, 20, 22]
ThmR N=21 H=24 primes=(37, 41) hyp(pi1>=N+H/2)=True: 560 sets, survivors 4 = 4 containing [1,N-1] + 0 others; definition-check True
ThmR N=22 H=32 primes=(37, 41, 43) hyp(pi1>=N+H/2)=False: 8436285 sets, survivors 11 = 11 containing [1,N-1] + 0 others; definition-check True
LRC  N=22 H=29 pi=37 hyp(pi>N+H/2)=True: 203490 sets, survivors 0
LRC  N=22 H=29 pi=41 hyp(pi>N+H/2)=True: 203490 sets, survivors 0
LRC  N=22 H=29 pi=43 hyp(pi>N+H/2)=True: 203490 sets, survivors 0
LRC  N=12 H=21 pi=23 hyp(pi>N+H/2)=True: 92378 sets, survivors 0
LRC  N=10 H=17 pi=19 hyp(pi>N+H/2)=True: 6435 sets, survivors 0
LRC  N=16 H=25 pi=29 hyp(pi>N+H/2)=True: 352716 sets, survivors 0
LRC  N=16 H=29 pi=31 hyp(pi>N+H/2)=True: 20058300 sets, survivors 0
LRC  N=22 H=30 pi=37 hyp(pi>N+H/2)=False: 817190 sets, survivors 48
```

### `v6.py`

```
== [N]  N=32 |V|=32 H=32 (H/N=1.000)  p_N=0=0.000e+00  K by band (0,1,2)=[0, 0, 0]
   free strip (63,96): K=0, four-set formula=0; Y0=21; A_bad below Y1=32.0: []; |V cap [1,2Y0]|=32 >= T(2Y0)=15: True; pair-law bound(eta=1/2)=0.000e+00 <= p: True
   free moduli in (2H/3,2N) not in V: 31 of 32; free primes: [37, 41, 43, 47, 53, 59, 61]
   prime m=59: K=0, classes empty/single/multiple = 0/26/3, coll=3 = |V|-(m-1)/2+K/2 = 3
   prime m=61: K=0, classes empty/single/multiple = 0/28/2, coll=2 = |V|-(m-1)/2+K/2 = 2
   Theorem 6 primes pi >= N+H/2 below 2N: [53, 59, 61] -> applies
== 2[N]  N=32 |V|=32 H=64 (H/N=2.000)  p_N=0=0.000e+00  K by band (0,1,2)=[0, 0, 0]
   free strip (64,96): K=0, four-set formula=0; Y0=10; A_bad below Y1=16.0: []; |V cap [1,2Y0]|=10 >= T(2Y0)=6: True; pair-law bound(eta=1/2)=0.000e+00 <= p: True
   free moduli in (2H/3,2N) not in V: 11 of 21; free primes: [43, 47, 53, 59, 61]
   top-strip bound, tightest free modulus m=61: |V cap (m,H]|=2 <= 4 (K(m)=0), slack 2
   prime m=59: K=0, classes empty/single/multiple = 0/26/3, coll=3 = |V|-(m-1)/2+K/2 = 3
   prime m=61: K=0, classes empty/single/multiple = 0/28/2, coll=2 = |V|-(m-1)/2+K/2 = 2
== 3[N-1]+{1}  N=32 |V|=32 H=93 (H/N=2.906)  p_N=0=0.000e+00  K by band (0,1,2)=[0, 0, 0]
   free strip (93,96): K=0, four-set formula=0; Y0=0; A_bad below Y1=1.5: []; |V cap [1,2Y0]|=0 >= T(2Y0)=0: True; pair-law bound(eta=1/2)=0.000e+00 <= p: True
   free moduli in (2H/3,2N) not in V: 0 of 1; free primes: []
== 3[N-1]+{2}  N=32 |V|=32 H=93 (H/N=2.906)  p_N=0=0.000e+00  K by band (0,1,2)=[0, 0, 0]
   free strip (93,96): K=0, four-set formula=0; Y0=0; A_bad below Y1=1.5: []; |V cap [1,2Y0]|=0 >= T(2Y0)=0: True; pair-law bound(eta=1/2)=0.000e+00 <= p: True
   free moduli in (2H/3,2N) not in V: 0 of 1; free primes: []
== V6''  N=32 |V|=32 H=96 (H/N=3.000)  p_N=805374040300599876053/10726062977378489368320=7.509e-02  K by band (0,1,2)=[0, 0, 204]
   H >= 3N: free strip empty; general band law on (H,H+N): 100 classes checked, 0 mismatches
   free moduli in (2H/3,2N) not in V: 0 of 0; free primes: []
== V6'' cut below 3N (+1 filler: 4)  N=32 |V|=32 H=90 (H/N=2.812)  p_N=539926457962697063513/10726062977378489368320=5.034e-02  K by band (0,1,2)=[0, 0, 148]
   free strip (90,96): K=50, four-set formula=50; Y0=1; A_bad below Y1=3.0: []; |V cap [1,2Y0]|=1 >= T(2Y0)=1: True; pair-law bound(eta=1/2)=0.000e+00 <= p: True
   free moduli in (2H/3,2N) not in V: 2 of 3; free primes: []
   top-strip bound, tightest free modulus m=63: |V cap (m,H]|=5 <= 38 (K(m)=0), slack 33
== odds below 2N  N=32 |V|=32 H=63 (H/N=1.969)  p_N=105564567452977477153/952964553290147077680=1.108e-01  K by band (0,1,2)=[95, 0, 100]
   free strip (63,96): K=100, four-set formula=100; Y0=10; A_bad below Y1=16.5: [2, 4, 6, 8, 10, 12, 14, 16]; |V cap [1,2Y0]|=10 >= T(2Y0)=6: True; pair-law bound(eta=1/2)=2.604e-03 <= p: True
   free moduli in (2H/3,2N) not in V: 10 of 21; free primes: []
   top-strip bound, tightest free modulus m=62: |V cap (m,H]|=1 <= 18 (K(m)=0), slack 17
   Theorem 6 primes pi >= N+H/2 below 2N: [] -> does not apply
== N=32 outlier W32  N=32 |V|=32 H=61 (H/N=1.906)  p_N=2879/12019968=2.395e-04  K by band (0,1,2)=[0, 2, 2]
   free strip (63,96): K=2, four-set formula=2; Y0=11; A_bad below Y1=17.5: []; |V cap [1,2Y0]|=14 >= T(2Y0)=7: True; pair-law bound(eta=1/2)=0.000e+00 <= p: True
   free moduli in (2H/3,2N) not in V: 14 of 23; free primes: []
   top-strip bound, tightest free modulus m=55: |V cap (m,H]|=2 <= 16 (K(m)=0), slack 14
   Theorem 6 primes pi >= N+H/2 below 2N: [] -> does not apply
== E12a (exact cover)  N=12 |V|=12 H=23 (H/N=1.917)  p_N=0=0.000e+00  K by band (0,1,2)=[0, 0, 0]
   free strip (23,36): K=0, four-set formula=0; Y0=4; A_bad below Y1=6.5: []; |V cap [1,2Y0]|=4 >= T(2Y0)=3: True; pair-law bound(eta=1/2)=0.000e+00 <= p: True
   free moduli in (2H/3,2N) not in V: 3 of 8; free primes: []
   top-strip bound, tightest free modulus m=21: |V cap (m,H]|=1 <= 7 (K(m)=0), slack 6
   Theorem 6 primes pi >= N+H/2 below 2N: [] -> does not apply
== [N-1]+{2N+5}  N=32 |V|=32 H=69 (H/N=2.156)  p_N=0=0.000e+00  K by band (0,1,2)=[0, 0, 0]
   free strip (69,96): K=0, four-set formula=0; Y0=8; A_bad below Y1=13.5: []; |V cap [1,2Y0]|=16 >= T(2Y0)=5: True; pair-law bound(eta=1/2)=0.000e+00 <= p: True
   free moduli in (2H/3,2N) not in V: 17 of 17; free primes: [47, 53, 59, 61]
   top-strip bound, tightest free modulus m=61: |V cap (m,H]|=1 <= 7 (K(m)=0), slack 6
   prime m=59: K=0, classes empty/single/multiple = 0/26/3, coll=3 = |V|-(m-1)/2+K/2 = 3
   prime m=61: K=0, classes empty/single/multiple = 0/28/2, coll=2 = |V|-(m-1)/2+K/2 = 2
```

### `v7.py`

```
(a) 2[N], N=16: 3 primes, equality at all: True
(a) 2[N], N=24: 4 primes, equality at all: True
(a) 2[N], N=32: 5 primes, equality at all: True
(a) 2[N], N=40: 6 primes, equality at all: True
(b) W32 N=32 H=61 |V|=32 p_N=2.395e-04 primes in (2H/3,2N): [41, 43, 47, 53, 59, 61]  in V: [41, 43, 47, 53, 59, 61]  free: []
(b) E12a N=12 H=23 |V|=12 p_N=0.000e+00 primes in (2H/3,2N): [17, 19, 23]  in V: [17, 19, 23]  free: []
(b) W16 N=16 H=29 |V|=16 p_N=1.628e-03 primes in (2H/3,2N): [23, 29, 31]  in V: [23, 29]  free: [31]
(b) W24 N=24 H=54 |V|=24 p_N=1.928e-03 primes in (2H/3,2N): [37, 41, 43, 47]  in V: [41, 43]  free: [37, 47]
(b) W48 N=48 H=92 |V|=48 p_N=3.433e-03 primes in (2H/3,2N): [67, 71, 73, 79, 83, 89]  in V: [67, 71, 73, 79]  free: [83, 89]
battery sizes: [25, 25, 26, 26, 26]
```

---

## Appendix B: scripts (verbatim)

Pure Python 3, no dependencies. `core.py` must be in the same directory as the others.

### `core.py`

```python
# core tools for Wave 6C (pure Python 3, standard library only)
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

def isprime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True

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

def witnesses(V, N, M, weak=False):
    """strict witnesses at denominator M: units b with N*dist(bv, MZ) > M for all v (weak: >=)."""
    out = []
    for b in range(M):
        if gcd(b, M) != 1: continue
        ok = True
        for v in V:
            r = (b * v) % M
            d = min(r, M - r)
            if (N * d < M) if weak else (N * d <= M):
                ok = False; break
        if ok: out.append(b)
    return out

def K(V, N, M): return len(witnesses(V, N, M))

def nu2(v):
    c = 0
    while v % 2 == 0: v //= 2; c += 1
    return c

def T(n):
    """number of v in [1,n] with odd 2-adic valuation = min vertex cover of the doubling graph on [1,n]."""
    return sum(1 for v in range(1, n + 1) if nu2(v) % 2 == 1)

W32 = [1,4,5,6,7,9,11,13,16,17,19,20,21,22,23,24,25,28,29,30,31,35,37,41,43,47,49,52,53,54,59,61]
W16 = [1,4,5,6,9,11,13,14,15,19,20,23,24,25,27,29]
W24 = [1,2,3,5,7,8,9,11,12,13,14,17,19,20,21,22,23,29,30,31,32,41,43,54]
W48 = [1,4,5,6,7,8,9,11,13,15,17,19,20,23,24,25,26,27,28,29,31,32,33,35,36,37,38,39,41,42,43,44,47,49,53,55,59,61,65,67,68,71,73,79,80,90,91,92]
WIN = {16: W16, 24: W24, 32: W32, 48: W48}
E12a = [1,4,6,7,10,11,13,16,17,18,19,23]
E12b = [3,9,12,21,30,33,39,48,51,54,57,69]

def V6pp(N):
    return sorted(set(v for v in range(1, 2*N+1) if gcd(v, 6) == 1) | set(v for v in range(N+1, 3*N+1) if v % 6 == 0))

def battery(N, rnd=None, nrand=4):
    rnd = rnd or random.Random(1000 + N)
    B = {}
    B["[N]"] = list(range(1, N+1))
    B["[N-1]"] = list(range(1, N))
    B["2[N]"] = [2*j for j in range(1, N+1)]
    B["2[N-1]+{1}"] = [1] + [2*j for j in range(1, N)]
    B["3[N-1]+{1}"] = [1] + [3*j for j in range(1, N)]
    B["3[N-1]+{2}"] = [2] + [3*j for j in range(1, N)]
    B["V6''"] = V6pp(N)
    B["V6'' cut below 3N"] = [v for v in V6pp(N) if v < 3*N]
    B["odds below 2N"] = list(range(1, 2*N, 2))
    if N in WIN: B["outlier W%d" % N] = list(WIN[N])
    e = max(1, N//5)
    ev = [2*j for j in range(1, N+1)]
    B["2[N], top %d evens -> top odds" % e] = sorted(ev[:N-e] + [2*N-1-2*i for i in range(e)])
    B["[N], top %d -> doubles" % e] = sorted(set(range(1, N-e+1)) | set(2*q for q in range(N-e+1, N+1)))
    B["[N/2] u (N,3N/2]"] = list(range(1, N//2+1)) + list(range(N+1, N+1+(N-N//2)))
    B["shifted [N/2,3N/2)"] = list(range(N//2, N//2+N))
    B["first N non-multiples of 3"] = [v for v in range(1, 3*N) if v % 3][:N]
    rho = N//2 - (N//2) % 2
    B["V_rho: [rho] u evens<=2N-rho"] = sorted(set(range(1, rho+1)) | set(range(2, 2*N-rho+1, 2)))
    B["(N,2N]"] = list(range(N+1, 2*N+1))
    c = max(1, N//6)
    B["2[N-c] u evens in (2N,2N+2c]"] = sorted([2*j for j in range(1, N-c+1)] + [2*N+2*j for j in range(1, c+1)])
    B["[N-c] u (2N,2N+c]"] = list(range(1, N-c+1)) + list(range(2*N+1, 2*N+c+1))
    B["nu2-odd numbers below 3N"] = [v for v in range(1, 3*N) if nu2(v) % 2 == 1]
    for i in range(nrand):
        B["random%d in [3N)" % i] = sorted(rnd.sample(range(1, 3*N), N))
    for i in range(2):
        B["random%d in [5N/2]" % i] = sorted(rnd.sample(range(1, 5*N//2+1), N))
    return B
```

### `v1.py`

```python
# v1: Theorem 1 (free-strip trichotomy of the four-set law) and its general-band form (kappa-fold law).
# Exact integer arithmetic, brute force against the definition of a strict / weak witness.
from core import *
import random
rnd = random.Random(61)
st = dict(sets=0, pairs=0, four_mis=0, pair_form=0, pair_mis=0, triple_form=0, triple_mis=0,
          schur_form=0, schur_mis=0, weak_mis=0, kfold=0, kfold_mis=0)
def run(V, N):
    V = sorted(V); H = max(V); S = set(V); st['sets'] += 1
    if H < 3*N:
        for M in range(max(H, 2*N-1)+1, 3*N):
            wit = set(witnesses(V, N, M)); wk = set(witnesses(V, N, M, weak=True))
            if M % N and wit != wk: st['weak_mis'] += 1
            for a in range(1, (M+1)//2):
                if gcd(a, M) != 1: continue
                b = M - 2*a; st['pairs'] += 1
                w = pow(a, -1, M) in wit
                if w != (not (S & {a, 2*a, b, a+b})): st['four_mis'] += 1
                if 2*a < M - H:                       # (P) pair form: b > H
                    st['pair_form'] += 1
                    if w != (a not in S and 2*a not in S): st['pair_mis'] += 1
                elif a < M - H:                       # (T) triple form: b <= H < a+b
                    st['triple_form'] += 1
                    if w != (a not in S and 2*a not in S and b not in S): st['triple_mis'] += 1
                if 2*a > H:                           # (S) Schur form: 2a > H
                    st['schur_form'] += 1
                    if w != (a not in S and b not in S and (a+b) not in S): st['schur_mis'] += 1
    # general band: M > H, kappa = floor(M/N), unit s with kappa*s < M-H: witness iff V misses {s,2s,...,kappa s}
    for M in range(H+1, H+2*N):
        kap = M // N
        wit = set(witnesses(V, N, M))
        for s in range(1, M):
            if gcd(s, M) != 1 or kap*s >= M - H: continue
            st['kfold'] += 1
            if (pow(s, -1, M) in wit) != (not any(j*s in S for j in range(1, kap+1))): st['kfold_mis'] += 1
for N in (8, 12, 16, 24, 32):
    for name, V in battery(N).items(): run(V, N)
run(E12a, 12); run(E12b, 12)
for it in range(400):
    N = rnd.randint(6, 30); H = rnd.randint(N, 4*N); k = rnd.randint(max(2, N//2), N)
    run(rnd.sample(range(1, H+1), min(k, H)), N)
print(st)
```

### `v2.py`

```python
# v2: Theorem 2 (pair law, sharp one-third forcing) -- exact arithmetic.
from core import *
from fractions import Fraction as Fr
from itertools import combinations
import random
rnd = random.Random(62)
# (a) T(n) = min vertex cover of the doubling graph {a,2a} on [1,n]  (brute force, n <= 22)
def mvc(n):
    E = [(a, 2*a) for a in range(1, n//2+1)]
    for k in range(0, n+1):
        for C in combinations(range(1, n+1), k):
            S = set(C)
            if all(a in S or b in S for a, b in E): return k
bad = [n for n in range(1, 23) if mvc(n) != T(n)]
print("(a) T(n) == brute-force min cover for n<=22:", not bad)
# closed form and explicit bound  12 T(n) >= 4n - 3(L+1) - 8,  L = floor(log2 n);  also 3T(n) <= n + 3(L+1)/... (report max dev)
worst_lo = 0; worst_hi = 0; ok_cf = True; ok_b = True
for n in range(1, 200001):
    t = sum((-1)**(i+1) * (n >> i) for i in range(1, n.bit_length()+1))
    if n <= 4000 and t != T(n): ok_cf = False
    L = n.bit_length()-1
    if 12*t < 4*n - 3*(L+1) - 8: ok_b = False
    worst_lo = min(worst_lo, 3*t - n); worst_hi = max(worst_hi, 3*t - n)
print("    closed form ok:", ok_cf, " bound 12T>=4n-3(L+1)-8 ok (n<=2e5):", ok_b, " range of 3T(n)-n:", worst_lo, worst_hi)
# (a') sum_{a<=Y} a/phi(a) <= 2Y
s = Fr(0); okS = True; mx = 0
for a in range(1, 3001):
    s += Fr(a, phi(a)); mx = max(mx, float(s)/a)
    if s > 2*a: okS = False
print("    sum_{a<=Y} a/phi(a) <= 2Y for Y<=3000:", okS, " max ratio %.4f" % mx)
# (b),(c),(d)
st = dict(sets=0, cover_viol=0, K_viol=0, quant_viol=0, quant_checked=0, cor_checked=0, cor_viol=0, cs_viol=0, best_ratio=0.0)
def run(V, N, exact=True):
    V = sorted(V); H = max(V); S = set(V)
    if H >= 3*N: return
    st['sets'] += 1
    M0 = max(H, 2*N-1)
    Abad = [a for a in range(1, 3*N) if a not in S and 2*a not in S]
    # (b) vertex-cover inequality for every Y
    for Y in range(1, 3*N//2):
        if len([v for v in V if v <= 2*Y]) < T(2*Y) - len([a for a in Abad if a <= Y]): st['cover_viol'] += 1
    # K(M) >= 2 #{a in Abad : 2a < M-H, gcd(a,M)=1}
    for M in range(M0+1, 3*N):
        if K(V, N, M) < 2*len([a for a in Abad if 2*a < M-H and gcd(a, M) == 1]): st['K_viol'] += 1
    if not exact: return
    p = miss_exact(V, N)
    for eta in (Fr(1, 2), Fr(1, 4), Fr(1, 8)):
        tot = 0
        for a in Abad:
            lo = max(M0, H+2*a)
            tot += len([M for M in range(lo+1, 3*N) if M <= (3-eta)*N and gcd(M, a) == 1])
        lb = 4*eta*tot/(9*N*N); st['quant_checked'] += 1
        if lb > p: st['quant_viol'] += 1
        if p > 0: st['best_ratio'] = max(st['best_ratio'], float(lb/p))
    # Corollary 2.3: kappa N = 3N-H >= 16, Y = floor((3N-H)/8):  (T(2Y)-|V cap [1,2Y]|)_+^2 <= (36/5) N^2 p / kappa
    if 3*N - H >= 16:
        Y = (3*N-H)//8; kap = Fr(3*N-H, N); st['cor_checked'] += 1
        d = T(2*Y) - len([v for v in V if v <= 2*Y])
        if d > 0 and d*d > Fr(36, 5)*N*N*p/kap: st['cor_viol'] += 1
        A = [a for a in Abad if a <= Y]
        if len(A)**2 > 2*Y*sum(Fr(phi(a), a) for a in A): st['cs_viol'] += 1
for N in (8, 12, 16, 24, 32):
    for name, V in battery(N).items(): run(V, N)
run(E12a, 12)
for it in range(300):
    N = rnd.randint(6, 20); H = rnd.randint(N, 3*N-1); k = rnd.randint(max(2, N//2), N)
    run(rnd.sample(range(1, H+1), min(k, H)), N)
for it in range(60):   # near-misses: thin sets that make A_bad large
    N = rnd.randint(18, 28); H = rnd.randint(2*N, 3*N-17)
    V = set(range(1, N+1)); 
    for _ in range(rnd.randint(1, N//2)):
        V.discard(rnd.randint(1, N)); V.add(rnd.randint(N+1, H))
    run(V, N)
print("(b,c,d)", st)
# (e) exact covers: forcing range a <= (3N-1-H)/3
V = E12a; N = 12; H = max(V); Y0 = (3*N-1-H)//3
print("(e) E12a: H=%d Y0=%d  V cap {a,2a} nonempty for a<=Y0:" % (H, Y0), all(a in V or 2*a in V for a in range(1, Y0+1)),
      " |V cap [1,2Y0]|=%d >= T(2Y0)=%d" % (len([v for v in V if v <= 2*Y0]), T(2*Y0)))
```

### `v3.py`

```python
# v3: Theorem 3 (free-strip count formula, half law), Theorem 4 (four-window budget, additive form),
#     Theorem 5 (top-strip two-thirds bound).  Exact arithmetic.
from core import *
from fractions import Fraction as Fr
import random
rnd = random.Random(63)
st = dict(sets=0, Kformula=0, Kformula_mis=0, half_checked=0, half_viol=0, coll_id_mis=0, budget_checked=0,
          budget_lo_viol=0, budget_hi_viol=0, pair_checked=0, pair_viol=0, top_checked=0, top_viol=0, top_tight=0,
          full_checked=0, full_mis=0)
def run(V, N, exact=True):
    V = sorted(V); H = max(V); S = set(V); nV = len(V); st['sets'] += 1
    Abad = set(a for a in range(1, 3*N) if a not in S and 2*a not in S)
    if H < 3*N:
        M0 = max(H, 2*N-1); Kcache = {}
        for M in range(M0+1, 3*N):
            k = K(V, N, M); Kcache[M] = k; st['Kformula'] += 1
            cnt = sum(1 for a in range(1, (M+1)//2) if gcd(a, M) == 1 and not (S & {a, 2*a, M-2*a, M-a}))
            if k != 2*cnt: st['Kformula_mis'] += 1
            # top-fullness (Cor 1.2): a in Abad, H+a < M <= H+2a, gcd(a,M)=1 : witness iff M-2a not in V
            wit = set(witnesses(V, N, M))
            for a in Abad:
                if H + a < M <= H + 2*a and 2*a < M and gcd(a, M) == 1:
                    st['full_checked'] += 1
                    if (pow(a, -1, M) in wit) != ((M-2*a) not in S): st['full_mis'] += 1
        if exact:
            p = miss_exact(V, N)
            for eta in (Fr(1, 2), Fr(1, 4)):
                tot = 0
                for b in range(1, 3*N):
                    if b in S: continue
                    A = [a for a in range(H//2+1, 3*N) if M0 < 2*a+b < 3*N and 2*a+b <= (3-eta)*N and gcd(a, b) == 1]
                    tot += max(0, len(A) - len([a for a in A if a in S]) - len([a for a in A if a+b in S]))
                st['half_checked'] += 1
                if 4*eta*tot/(9*N*N) > p: st['half_viol'] += 1
    for m in range(N, 2*N):
        if m in S or 2*m <= H: continue
        units = [t for t in range(1, (m+1)//2) if gcd(t, m) == 1]
        n = {t: len(S & {t, m-t, m+t, 2*m-t}) for t in units}
        r = len([v for v in V if gcd(v, m) == 1]); h = len([t for t in units if n[t]]); coll = r - h
        k = K(V, N, m); ph = phi(m)
        if 2*coll != 2*r - ph + k or sum(n.values()) != r: st['coll_id_mis'] += 1
        for X in range(1, (m+1)//2 + 1):
            u = len([t for t in units if t < X])
            W = len([v for v in V if v < X or m-X < v < m or m < v < m+X or 2*m-X < v < 2*m])
            st['budget_checked'] += 1
            if 2*W < 2*u - k: st['budget_lo_viol'] += 1
            if 2*W > 2*u + 2*nV - ph + k: st['budget_hi_viol'] += 1
        P = sum(1 for i, v in enumerate(V) for w in V[i+1:] if gcd(v, m) == 1 and gcd(w, m) == 1 and ((v+w) % m == 0 or w-v == m))
        st['pair_checked'] += 1
        if not (coll <= P <= 2*coll): st['pair_viol'] += 1
        if 3*m > 2*H and H > m:
            nn = H - m; top = len([v for v in V if v > m])
            bound2 = 2*(nn - T(nn)) + 2*len([a for a in Abad if 2*a <= nn]) + 2*nV - ph + k
            st['top_checked'] += 1
            if 2*top > bound2: st['top_viol'] += 1
            if 2*top == bound2: st['top_tight'] += 1
for N in (8, 12, 16, 24, 32):
    for name, V in battery(N).items(): run(V, N)
run(E12a, 12); run(E12b, 12, exact=False)
for it in range(300):
    N = rnd.randint(6, 22); H = rnd.randint(N, 3*N-1); k = rnd.randint(max(2, N//2), N+2)
    run(rnd.sample(range(1, H+1), min(k, H)), N)
print(st)
```

### `v4.py`

```python
# v4: Theorem 5 (three-window inequality and its two vertex-cover lower bounds), Corollary 5.1 on exact covers. Exact arithmetic.
from core import *
import random
rnd = random.Random(64)
st = dict(sets=0, checked=0, three_viol=0, low_viol=0, mid_viol=0, comb_viol=0, zfree_mis=0, zchecked=0, tight=0, cor_checked=0, cor_viol=0)
def run(V, N, exactcover=False):
    V = sorted(V); H = max(V); S = set(V); nV = len(V); st['sets'] += 1
    Abad = set(a for a in range(1, 3*N) if a not in S and 2*a not in S)
    for m in range(N, 2*N):
        if m in S or not (3*m > 2*H and m < H): continue
        n = H - m; k = K(V, N, m); ph = phi(m)
        u = len([t for t in range(1, n+1) if gcd(t, m) == 1])
        top = len([v for v in V if v > m]); low = len([v for v in V if v <= n]); mid = len([v for v in V if m-n <= v < m])
        A1 = len([a for a in Abad if 2*a <= n])
        J = [M for M in range(1, m) if m-n <= 2*M < m]
        Z = len([M for M in J if M not in S and 2*M not in S])
        st['checked'] += 1
        if 2*(top + low + mid) > 2*u + 2*nV - ph + k: st['three_viol'] += 1
        if 2*(top + low + mid) == 2*u + 2*nV - ph + k: st['tight'] += 1
        if low < T(n) - A1: st['low_viol'] += 1
        if mid < len(J) - len([M for M in J if M in S]) - Z: st['mid_viol'] += 1
        if 2*top > 2*u + 2*nV - ph + k - 2*(T(n) - A1) - 2*(len(J) - len([M for M in J if M in S]) - Z): st['comb_viol'] += 1
        if 6*m > 5*H:      # then J subset (H/3,N) and Z counts the free zeroth-band moduli in J
            st['zchecked'] += 1
            if Z != len([M for M in J if all(v % M for v in V)]) or any(K(V, N, M) != phi(M) for M in J if M not in S and 2*M not in S):
                st['zfree_mis'] += 1
        if exactcover and isprime(m) and H >= 2*N-1 and n//2 <= (3*N-1-H)//3:
            st['cor_checked'] += 1
            if 2*top > 2*(n - T(n)) + 2*nV - (m-1): st['cor_viol'] += 1
for N in (8, 12, 16, 24, 32):
    for name, V in battery(N).items(): run(V, N)
run(E12a, 12, True); run(E12b, 12)
for N in (12, 16, 24, 32, 40):          # exact covers [N-1]+{x}, 2[N-1]+{x}
    for x in range(N, 3*N):
        run(list(range(1, N)) + [x], N, True)
        if x % 2 or x >= 2*N: run([2*i for i in range(1, N)] + [x], N, True)
for it in range(400):
    N = rnd.randint(6, 26); H = rnd.randint(N+2, 3*N-1); k = rnd.randint(max(2, N//2), N+2)
    run(rnd.sample(range(1, H+1), min(k, H)), N)
print(st)
```

### `v5.py`

```python
# v5: Theorem 6 (three-prime rigidity below 2N) and Proposition 6.1 (one-prime LRC statement): exhaustive checks.
from core import *
from itertools import combinations
import random
rnd = random.Random(65)
def survivors(N, H, size, primes, ztop, weak):
    """all V subset [1,H], |V|=size, with no (weak/strict) witness at any M<=ztop and at every pi in primes (fast test)"""
    forced = [M for M in range(1, ztop+1) if 2*M > H]
    rest = [v for v in range(1, H+1) if v not in forced]
    fm = sum(1 << v for v in forced)
    mult = [sum(1 << (j*M) for j in range(1, H//M+1)) for M in range(1, ztop+1) if 2*M <= H]
    pairs = {p: [(1 << s) | (1 << (p-s)) for s in range(1, (p+1)//2)] for p in primes}
    out = []; tot = 0
    for C in combinations(rest, size-len(forced)):
        tot += 1; m = fm
        for v in C: m |= 1 << v
        if any(not (m & mm) for mm in mult): continue
        if all(all(m & pm for pm in pairs[p]) for p in primes): out.append(sorted(forced + list(C)))
    return tot, out
def slow_ok(V, N, primes, ztop, weak):
    return all(len(witnesses(V, N, M, weak=weak)) == 0 for M in list(range(1, ztop+1)) + list(primes))
# cross-check the fast test against the definition on random sets
mis = 0
for it in range(3000):
    N = rnd.randint(8, 22); H = rnd.randint(N+1, 2*N-2); weak = rnd.random() < .5; ztop = N if weak else N-1
    primes = [p for p in range(H+1, 2*N) if isprime(p)]
    if not primes: continue
    V = sorted(rnd.sample(range(1, H+1), min(H, N - (1 if weak else 0))))
    if rnd.random() < .5: V = sorted(set(V) | set(range(H//2+1, ztop+1)))[:H]
    S = set(V)
    fast = all(any(j*M in S for j in range(1, H//M+1)) for M in range(1, ztop+1)) and \
           all(all(s in S or p-s in S for s in range(1, (p+1)//2)) for p in primes)
    if fast != slow_ok(V, N, primes, ztop, weak): mis += 1
print("fast-test vs definition mismatches:", mis)
# Theorem 6: N=22, primes 37,41,43, H<=30 (pi_1 >= N+H/2), |V|=22, strict witnesses, zeroth band M<=N-1
for N, H, primes in ((22, 30, (37, 41, 43)), (22, 30, (41, 43)), (22, 30, (37, 43)), (22, 30, (37, 41)), (22, 30, (43,)),
                     (16, 20, (29, 31)), (16, 22, (29, 31)), (21, 24, (37, 41)), (22, 32, (37, 41, 43))):
    tot, out = survivors(N, H, N, primes, N-1, False)
    rigid = [V for V in out if set(range(1, N)) <= set(V)]
    other = [V for V in out if not set(range(1, N)) <= set(V)]
    chk = all(slow_ok(V, N, primes, N-1, False) for V in out)
    print("ThmR N=%d H=%d primes=%s hyp(pi1>=N+H/2)=%s: %d sets, survivors %d = %d containing [1,N-1] + %d others; definition-check %s"
          % (N, H, primes, 2*min(primes) >= 2*N+H, tot, len(out), len(rigid), len(other), chk))
    for V in other[:2]: print("     e.g. E =", sorted(set(range(1, N)) - set(V)), " F =", [v for v in V if v >= N])
# Proposition 6.1 (LRC form): |V| = N-1, weak witnesses, zeroth band M<=N, one prime pi > N+H/2
for N, H, p in ((22, 29, 37), (22, 29, 41), (22, 29, 43), (12, 21, 23), (10, 17, 19), (16, 25, 29), (16, 29, 31), (22, 30, 37)):
    tot, out = survivors(N, H, N-1, (p,), N, True)
    print("LRC  N=%d H=%d pi=%d hyp(pi>N+H/2)=%s: %d sets, survivors %d" % (N, H, p, 2*p > 2*N+H, tot, len(out)))
```

### `v6.py`

```python
# v6: the required special instances, every law evaluated explicitly.  Exact arithmetic.
from core import *
from fractions import Fraction as Fr
def report(name, V, N):
    V = sorted(V); H = max(V); S = set(V); nV = len(V)
    p = miss_exact(V, N)
    b = [sum(K(V, N, M) for M in range(max(1, k*N), (k+1)*N)) for k in range(3)]
    print("== %s  N=%d |V|=%d H=%d (H/N=%.3f)  p_N=%s=%.3e  K by band (0,1,2)=%s" % (name, N, nV, H, H/N, p, float(p), b))
    Abad = [a for a in range(1, 3*N) if a not in S and 2*a not in S]
    if H < 3*N:
        M0 = max(H, 2*N-1); Y0 = (3*N-1-H)//3; Y1 = (3*N-H)/2
        Kfree = sum(K(V, N, M) for M in range(M0+1, 3*N))
        pred = 2*sum(1 for M in range(M0+1, 3*N) for a in range(1, (M+1)//2) if gcd(a, M) == 1 and not (S & {a, 2*a, M-2*a, M-a}))
        tot = sum(len([M for M in range(max(M0, H+2*a)+1, 3*N) if 2*M <= 5*N and gcd(M, a) == 1]) for a in Abad)
        lb = Fr(4, 2*9*N*N)*tot
        print("   free strip (%d,%d): K=%d, four-set formula=%d; Y0=%d; A_bad below Y1=%.1f: %s; |V cap [1,2Y0]|=%d >= T(2Y0)=%d: %s; pair-law bound(eta=1/2)=%.3e <= p: %s"
              % (M0, 3*N, Kfree, pred, Y0, Y1, [a for a in Abad if a < Y1][:12], len([v for v in V if v <= 2*Y0]), T(2*Y0),
                 len([v for v in V if v <= 2*Y0]) >= T(2*Y0) - len([a for a in Abad if a <= Y0]), float(lb), lb <= p))
    else:
        # general band law on (H, H+N): unit s with kappa*s < M-H is a witness iff V misses {s,...,kappa s}
        mis = 0; cnt = 0
        for M in range(H+1, H+N):
            kap = M//N; wit = set(witnesses(V, N, M))
            for s in range(1, M):
                if gcd(s, M) == 1 and kap*s < M-H:
                    cnt += 1; mis += (pow(s, -1, M) in wit) != (not any(j*s in S for j in range(1, kap+1)))
        print("   H >= 3N: free strip empty; general band law on (H,H+N): %d classes checked, %d mismatches" % (cnt, mis))
    free = [m for m in range(N, 2*N) if m not in S and 3*m > 2*H]
    fp = [m for m in free if isprime(m)]
    print("   free moduli in (2H/3,2N) not in V: %d of %d; free primes: %s" % (len(free), len([m for m in range(N, 2*N) if 3*m > 2*H]), fp))
    best = None
    for m in free:
        if H <= m: continue
        nn = H-m; top = len([v for v in V if v > m]); k = K(V, N, m)
        bd = Fr(2*(nn-T(nn)) + 2*len([a for a in Abad if 2*a <= nn]) + 2*nV - phi(m) + k, 2)
        if best is None or bd - top < best[0]: best = (bd-top, m, top, bd, k)
    if best: print("   top-strip bound, tightest free modulus m=%d: |V cap (m,H]|=%d <= %s (K(m)=%d), slack %s" % (best[1], best[2], best[3], best[4], best[0]))
    for m in fp[-2:]:
        units = range(1, (m+1)//2); k = K(V, N, m)
        n = [len(S & {t, m-t, m+t, 2*m-t}) for t in units]
        print("   prime m=%d: K=%d, classes empty/single/multiple = %d/%d/%d, coll=%d = |V|-(m-1)/2+K/2 = %s"
              % (m, k, n.count(0), n.count(1), len([x for x in n if x > 1]), sum(x-1 for x in n if x), Fr(2*len([v for v in V if v % m]) - (m-1) + k, 2)))
    if H < 2*N:
        P = [q for q in range(N, 2*N) if isprime(q) and 2*q >= 2*N+H]
        print("   Theorem 6 primes pi >= N+H/2 below 2N: %s -> %s" % (P, "applies" if len(P) >= 3 else "does not apply"))
N = 32
report("[N]", range(1, N+1), N)
report("2[N]", range(2, 2*N+1, 2), N)
report("3[N-1]+{1}", [3*i for i in range(1, N)] + [1], N)
report("3[N-1]+{2}", [3*i for i in range(1, N)] + [2], N)
report("V6''", V6pp(N), N)
report("V6'' cut below 3N (+1 filler: 4)", [v for v in V6pp(N) if v < 3*N] + [4], N)
report("odds below 2N", range(1, 2*N, 2), N)
report("N=32 outlier W32", W32, N)
report("E12a (exact cover)", E12a, 12)
report("[N-1]+{2N+5}", list(range(1, N)) + [2*N+5], N)
```

### `v7.py`

```python
# v7: two side checks quoted in the report.
from core import *
# (a) Theorem 5(a) holds with equality on 2[N] at every odd prime m in (4N/3, 2N); both sides equal (3n+1)/2
for N in (16, 24, 32, 40):
    V = list(range(2, 2*N+1, 2)); H = 2*N; S = set(V); ok = True; cnt = 0
    for m in range(N, 2*N):
        if m in S or not isprime(m) or not (3*m > 2*H and m < H): continue
        n = H-m; top = len([v for v in V if v > m]); low = len([v for v in V if v <= n]); mid = len([v for v in V if m-n <= v < m])
        u = len([t for t in range(1, n+1) if gcd(t, m) == 1]); cnt += 1
        ok &= (2*(top+low+mid) == 2*u + 2*len(V) - phi(m) + K(V, N, m)) and 2*(top+low+mid) == 3*n+1
    print("(a) 2[N], N=%d: %d primes, equality at all: %s" % (N, cnt, ok))
# (b) primes in (2H/3, 2N) contained in the sporadic sets
for name, V, N in (('W32', W32, 32), ('E12a', E12a, 12), ('W16', W16, 16), ('W24', W24, 24), ('W48', W48, 48)):
    H = max(V); S = set(V); pr = [q for q in range(N, 2*N) if isprime(q) and 3*q > 2*H]
    print("(b) %s N=%d H=%d |V|=%d p_N=%.3e primes in (2H/3,2N): %s  in V: %s  free: %s"
          % (name, N, H, len(V), float(miss_exact(V, N)), pr, [q for q in pr if q in S], [q for q in pr if q not in S]))
print("battery sizes:", [len(battery(N)) for N in (8, 12, 16, 24, 32)])
```
