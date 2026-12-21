# Wave 8C strike report: `gain71` ceiling analysis and the finite-$`N`$ Case 1 attack

Claude Fable 5.2 (`xhigh`), 2026-12-21. Single new file; no existing workspace file was modified. All scripts were run from a session scratch directory and are reproduced verbatim in Appendix S; their raw outputs are in Appendix R.

**Status labels used throughout.**

- **[PROVED]**: complete proof in this file (pure analysis / exact arithmetic, no partial-bin approximations).
- **[EXACT]**: a finite statement verified by exhaustive or exact integer / `Fraction` computation (scripts in the appendix).
- **[FLOAT]**: floating-point exploration only. Nothing is claimed from it except where the outputs were re-evaluated exactly, which is then labelled [EXACT].
- **[RECONSTRUCTED]**: the object was rebuilt from second-hand notes, not from the original source.
- **[CONJECTURE]**, **[OPEN]**: what they say.

---

## 0. Executive summary

**Neither target was closed.** `gain71`'s $`0.5355/k`$ for all $`V`$ is not improved, and there is no general proof of the Case-1 contradiction below $`3N`$. What this wave delivers is a set of exact structural results that explain *why* the two requested mechanisms stall, exact finite-$`N`$ Case-1 contradictions for $`N \le 60`$, and the explicit witnesses asked for.

### Target B (Case 1 below $`3N`$)

| # | Result | Status |
|---|---|---|
| B1 | Hitting-set reformulation: "no strict witness of denominator $`\le D`$" $`\iff`$ $`V`$ meets every band set $`B(M,s)`$ | PROVED |
| B2.1 | Explicit witnesses killing the `f_KILL` lift $`V_{\mathrm{KILL}}(N,C)`$: a Band-1-low family and a Band-2-blocked family, each of size $`\asymp N^2`$ | PROVED for the explicit set defined here (171,907 instances checked); identification with 7C's `f_KILL` is RECONSTRUCTED |
| B2.2 | $`V_6''(N)`$ is killed by the single explicit Band-2-blocked witness $`s=3`$, $`M=2N+4`$, for every $`N\equiv0 \pmod 3`$, $`N\ge6`$; it has **no** witness in Bands 0 and 1 for $`N=24,48,96`$ | PROVED (witness; 999 values re-checked) / EXACT (census) |
| B2.3 | Census for odds $`<2N`$, $`W_{32}`$, $`E_{12a}`$ | EXACT |
| B3 | Single-modulus identities: Band 1 $`K(M)=\varphi(M)-2h_M`$; Band 2, odd $`M`$: $`K(M)=\varphi(M)-4h_M+2e_M`$ (the doubling identity) | PROVED (4,788 exact checks, 0 mismatches) |
| B4 | **LP-ghost obstruction**: the fractional relaxation of the Case-1 hitting problem has value $`\le N-\tfrac12`$; exact values $`47/5,\ 51/4,\ 16`$ at $`N=12,16,20`$ (integer optimum $`N-1`$). No weighted witness count can prove $`\lvert V\rvert\ge N`$ | PROVED (bound) + EXACT (values) |
| B5 | **Finite Case-1 contradiction**: for $`N\in\{16,20,\dots,48\}`$ and $`H\in\{2N-1,\lfloor 5N/2\rfloor\}`$, every $`V\subset[1,H]`$ with $`\lvert V\rvert\le N`$ containing all primes of $`(3N/2,2N)`$ has a strict witness of denominator $`<3N`$. Same with all (or all odd) integers of $`(3N/2,2N)`$ and a *linear* excess: $`\lvert V\rvert\ge N+g`$ with $`g`$ up to $`8`$ at $`N=60`$ | EXACT (exhaustive branch and bound; 120 minimizers re-verified; lower bounds cross-checked by an independent solver for $`N\le 22`$ only) |
| B6 | A general (all $`N`$) Case-1 lower bound on $`K(V;3N)`$ | **NOT ACHIEVED** |

### Target A (`gain71`)

| # | Result | Status |
|---|---|---|
| A1 | Primitive-nesting lemma $`\lvert\bigcup_v A_v\rvert\le 2\delta\,k_{\mathrm{eff}}(V)`$ and its **ceiling**: $`k-k_{\mathrm{eff}}(V)\le G(V):=\sum_{u<v}\gcd(u,v)/v`$. Nesting alone gives nothing when $`G(V)=o(k)`$ | PROVED |
| A2 | **Cutoff-level family and exact per-set certificate** of the one-sided ownership scheme: for any cutoff level $`m\in(0,\mu]`$, $`T_p(V;\mu,m)=(\mu-m)+\Phi^{(m)}_p(V;\mu)<1\Rightarrow`$ clearance $`\mu/(2n)`$, with explicit measure bound. The README's scheme is $`m=1`$ | PROVED by the argument of the `coprime-clearance` README §1 (which states only $`m=1`$; the generalisation is mine and should be audited) |
| A3 | Grid-kernel values $`K_w(1,1)=1`$ and $`K_w(p,\tfrac{2}{1+p})=\tfrac{(1+p)^2}{4p}`$ exactly. No sup-norm bound on the one-sided kernel can prove any fixed $`c>\tfrac12`$ for large $`n`$ | PROVED |
| A4 | **Explicit ceiling of the exact certificate.** (a) README normalisation $`m=1`$: fails at $`c=0.70`$ on $`X_{32}`$ for all 12 tested $`p`$ (min $`1.0081`$). (b) Free cutoff level: $`X_{32}`$ is rescued ($`0.897`$), but $`Q_{16}`$ and $`R_{12}`$ fail at $`c=0.725`$ on the whole $`6\times8`$ grid of $`(p,m)`$ (min $`1.0469`$, $`1.0370`$). Every tested set passes at $`c=0.70`$ (worst exact value $`0.984`$) and at $`c=0.65`$ (worst $`0.885`$) | EXACT (finite grids in $`(p,m)`$; not proved for all real $`(p,m)`$) |
| A5 | Harmonic (GCD-sum) form of the coprime theorem: the near-pair term is bounded by $`(1+1/p)\,D\sum_{v<u,\ (1+p)Du\ge\gcd}\gcd(v,u)/u`$ | PROVED from the README's §4 truncated estimate (normalisation $`m=1`$) |
| A6 | Any all-$`V`$ theorem beating $`0.5355/k`$ | **NOT ACHIEVED** |

### Falsified or obstructed paths

1. **Weighted / first-moment / LP-dual arguments for Case 1** are dead: Theorem B4. The LP optimum is about $`0.8N`$, and even with the odd numbers of $`(3N/2,2N)`$ forced at $`N=16`$ it is $`109/7<16`$.
2. **Single-modulus counting** (collision identity, doubling identity) has ghost baselines $`N/2`$ and $`3N/4`$; only free primes just below $`2N`$ give $`N-1`$, and Case 1 blocks exactly those.
3. **"$`K\equiv0`$ below $`3N`$ characterises covers"** is false at height $`3N-1`$: e.g. $`\{5,11,13,14,16,18,23\}`$ at $`N=8`$ has no witness below $`3N`$ but $`p_N\approx 7.5\cdot10^{-2}`$.
4. **$`k_{\mathrm{eff}}`$ nesting as a universal gain** is dead on GCD-sparse sets (Theorem A1), and **the exact one-sided certificate as a route to $`3/4`$ for all $`V`$** is dead at $`c=0.725`$ on explicit small sets even with the cutoff level optimised (A4). I found no way to glue the two arguments. *Correction recorded for the audit trail:* my first reading during this wave was that the scheme already fails at $`c=0.70`$ on three-cluster sets. That holds only for the README's normalisation $`m=1`$; freeing the cutoff level rescues those sets (A4.3).
5. **Sup-norm kernel bounds for the one-sided scheme** cannot work at all (A3); a distributional bound over pairs is required, which is what `gain71`'s profile/entropy machinery does.

### Verification counts

- Band law vs definition: 10,584 + 4,788 = **15,372** checks, 0 mismatches.
- Doubling identity: **4,788** random $`(V,N,M)`$ instances, 0 mismatches.
- Explicit `f_KILL`-lift witness families: **171,907** $`(M,s)`$ instances, 0 failures. $`V_6''`$ witness: **999** values of $`N`$.
- Exact minimum hitting sets: **120** solver rows (all with $`H\le127`$), every reported minimizer independently re-verified ($`K(M)=0`$ for all $`M<3N`$, forced set contained, size as claimed), 0 bad.
- Solver cross-validation: brute force over all subsets for $`N=5,6,7,8`$ (4/4 agree) and an independent Python iterative-deepening solver (30/30 rows agree, even $`N`$ from 8 to 22).
- LP: exact primal = dual rational certificates at $`N=12,16,20`$ and for the forced instance at $`N=16`$; rational brackets of width $`<0.005`$ at $`N=24,28`$.
- Pair functional $`\Phi`$: **984** exact `Fraction` evaluations (in the 394 of them where both were computed, the README-faithful count and the periodic upper bound agree to all printed digits).

---

# Part B. The finite-$`N`$ attack on Case 1

## B0. Conventions and the band law

$`N\ge3`$ is an integer, $`V`$ a finite set of positive integers, $`H\ge\max V`$. A reduced fraction $`b/M`$ is a **strict witness** for $`(V,N)`$ if $`N\cdot\operatorname{dist}(bv,M\mathbb Z)>M`$ for every $`v\in V`$, that is $`\lVert vb/M\rVert>1/N`$. $`K(M)=K_N(V;M)`$ is the number of strict witnesses with denominator $`M`$ ($`b`$ running over $`(\mathbb Z/M)^\times`$). $`p_N(V)`$ is the measure of $`\{t\in[0,1):\lVert vt\rVert\ge 1/N\ \forall v\}`$.

**Band law (Wave 5B, Theorem 1; restated with proof).** Let $`\kappa=\lfloor M/N\rfloor`$ and $`s\equiv b^{-1}\pmod M`$. Then $`b/M`$ is a strict witness iff $`V\cap(js+M\mathbb Z)=\emptyset`$ for every integer $`\lvert j\rvert\le\kappa`$.

*Proof.* For an integer $`x`$, $`\operatorname{dist}(x,M\mathbb Z)\le M/N`$ iff $`x\equiv j\pmod M`$ for some integer $`\lvert j\rvert\le M/N`$, i.e. $`\lvert j\rvert\le\kappa`$. Apply this to $`x=bv`$ and multiply the congruence $`bv\equiv j`$ by $`s`$. $`\square`$

Call such an $`s`$ a **witness unit**. The number of witness units equals $`K(M)`$. Bands: Band $`\kappa`$ is $`\kappa N\le M<(\kappa+1)N`$. A modulus is **free** if $`M>H`$ and **blocked** if $`M\le H`$. Following Waves 6C/7C, with $`C=H/N`$: Band 1 low is $`N\le M\le H/2`$, Band 1 high is $`H/2<M<2N`$, Band 2 blocked is $`2N\le M\le H`$, Band 2 free is $`H<M<3N`$.

## B1. Hitting-set reformulation

For $`1\le M`$, $`s\in(\mathbb Z/M)^\times`$ put

```math
B(M,s)=\{v\in[1,H]:\ v\equiv js \pmod M\ \text{for some integer } \lvert j\rvert\le\lfloor M/N\rfloor\}.
```

**Theorem B1 [PROVED].** $`K_N(V;M)=0`$ iff $`V\cap B(M,s)\neq\emptyset`$ for every unit $`s`$ mod $`M`$. Hence $`V\subset[1,H]`$ has no strict witness with denominator $`\le D`$ iff $`V`$ is a hitting set of the family $`\mathcal B_N(H,D)=\{B(M,s):M\le D\}`$.

*Proof.* Immediate from the band law. $`\square`$

Define $`\tau_N(H,D;R)=\min\{\lvert V\rvert: R\subset V\subset[1,H],\ V \text{ hits } \mathcal B_N(H,D)\}`$ and its LP relaxation $`\tau^*_N(H,D;R)`$ (minimise $`\sum_v x_v`$ over $`x\in[0,1]^{H}`$ with $`x_v=1`$ on $`R`$ and $`\sum_{v\in B}x_v\ge1`$ for all $`B`$). Since $`[N-1]=\{1,\dots,N-1\}`$ has no strict witness at all (it is the tight instance), $`\tau_N(H,D;R)\le N-1+\lvert R\rvert`$ always.

Case 1 in this language: $`R`$ is the set of primes (or of units mod $`Q`$) in $`((2-\varepsilon_0)N,2N)`$, $`D=3N-1`$, and the goal is a lower bound $`\tau_N(H,3N-1;R)\ge N+1`$ (or $`\ge(1+c)N`$) for $`H<3N`$.

## B2. Which exact witnesses kill the benchmark sets

### B2.0 Census [EXACT]

$`K(M)`$ was computed by the band law for every $`M<3N`$. "mod." is the number of moduli in the sub-band with $`K>0`$, "$`\Sigma K`$" their total, "first" the smallest such $`(M,K)`$.

| Set | $`N`$ | $`\lvert V\rvert`$ | $`H`$ | Band 0 | Band 1 low | Band 1 high | Band 2 blocked | Band 2 free |
|---|---|---|---|---|---|---|---|---|
| $`V_{\mathrm{KILL}}`$, $`C=14/5`$ | 240 | 228 | 479 | 2 mod., $`\Sigma K=112`$, first $`(160,64)`$ | **96 mod., $`\Sigma K=2168`$, first $`(241,2)`$** | none | **188 mod., $`\Sigma K=3522`$, first $`(480,4)`$** | 26 mod., $`\Sigma K=104`$, first $`(673,6)`$ |
| $`V_{\mathrm{KILL}}`$, $`C=14/5`$ | 480 | 459 | 959 | 2, 224 | **192, 9114** | none | **381, 14126** | 51, 252 |
| $`V_{\mathrm{KILL}}`$, $`C=17/6`$ | 240 | 226 | 479 | 2, 128 | **100, 2450** | none | **198, 3930** | 21, 82 |
| $`V_6''`$ | 24 | 24 | 72 | none | none | none | **17 mod., $`\Sigma K=110`$, first $`(52,2)`$** | (empty band) |
| $`V_6''`$ | 48 | 48 | 144 | none | none | none | **37, 450, first $`(100,2)`$** | (empty) |
| $`V_6''`$ | 96 | 96 | 288 | none | none | none | **77, 1756, first $`(196,2)`$** | (empty) |
| $`V_6''\cap[1,3N)`$ | 48 | 47 | 138 | none | none | none | 32, 352, first $`(100,2)`$ | 5, 98, first $`(139,34)`$ |
| odds $`<2N`$ | 48 | 48 | 95 | 23, 227, first $`(2,1)`$ | (empty) | none | (empty) | 22, 232, first $`(101,2)`$ |
| odds $`<2N`$ without $`1`$ | 48 | 47 | 95 | 23, 227 | (empty) | none | (empty) | 46, 324, first $`(98,2)`$ |
| $`W_{32}`$ | 32 | 32 | 61 | none | (empty) | 1 mod.: $`(63,2)`$ | (empty) | 1 mod.: $`(91,2)`$ |
| $`E_{12a}`$ | 12 | 12 | 23 | none | (empty) | none | (empty) | none |

Here the sub-bands for $`V_{\mathrm{KILL}}`$ are the *model* ones of Wave 7C (Band 1 low $`=(1,C/2]`$, Band 2 blocked $`=[2,C]`$, with the model parameter $`C`$, although the finite lift has $`H<2N`$), and for the other sets they are defined from the actual $`H`$. Exact $`p_N`$: $`V_6''(24)`$: $`\approx7.68\cdot10^{-2}`$; $`V_6''(48)`$: $`\approx7.59\cdot10^{-2}`$; odds $`<96`$: $`\approx1.115\cdot10^{-1}`$; $`W_{32}`$: $`2879/12019968\approx2.40\cdot10^{-4}`$; $`E_{12a}`$: $`0`$ (exact cover). Full rationals are in Appendix R.

Answers to the brief's question, in words:

- **`f_KILL`** is killed by *both* Band 1 low and Band 2 blocked, each with $`\asymp N^2`$ witnesses ($`\Sigma K/N^2\approx0.040`$ and $`0.061`$ at $`N=480`$). The Band 0 and Band 2 free witnesses in the table are boundary effects of the lift (they grow linearly, not quadratically) and Band 1 high has none, in agreement with Theorem C2(a).
- **$`V_6''`$** is killed by Band 2 blocked *only*. Bands 0 and 1 are completely clean.
- **Odds $`<2N`$** are killed by Band 0 (the witness $`1/2`$) and by Band 2 free; Band 1 is clean.
- **$`W_{32}`$** has exactly two witness moduli below $`3N`$: $`M=63`$ (free, Band 1; witness units $`s=8,55`$) and $`M=91`$ (Band 2 free; $`s=18,73`$).
- **$`E_{12a}`$** is an exact cover and has no witness.

### B2.1 The `f_KILL` lift: explicit witness families

**Definition [RECONSTRUCTED from the Wave 7C thread notes; the 7C report itself was not readable from this machine].** For $`8/3<C<3`$ let

```math
S_C=\bigcup_{j\ge1}\bigl(4^{-j},2\cdot4^{-j}\bigr)\ \cup\ \bigl(\tfrac23,\tfrac C4\bigr)\ \cup\ \bigl(\tfrac C2,2\bigr),\qquad \lvert S_C\rvert=\tfrac13+\tfrac C4-\tfrac23+2-\tfrac C2=\tfrac{11}{12}+\tfrac{3-C}{4},
```

which matches the mass in Theorem C2(a). Write $`\mathcal D=\bigcup_{j\ge1}(4^{-j},2\cdot4^{-j})\subset(0,\tfrac12)`$ and $`V_{\mathrm{KILL}}(N,C)=\{v\in\mathbb Z_{\ge1}: v/N\in S_C\}`$. The two propositions below are statements about this explicit finite set and do not depend on the identification.

**Proposition B2.1(a) (Band 1 low) [PROVED].** Let $`N\ge1`$, $`8/3<C<3`$, $`V=V_{\mathrm{KILL}}(N,C)`$. Let $`M`$ be an integer with $`N<M\le CN/2`$ and $`s`$ an integer with $`\gcd(s,M)=1`$,

```math
1\le s\le\min\Bigl(\tfrac{CN}2-M,\ 2M-2N,\ M-\tfrac{CN}4\Bigr),\qquad s/N\notin\mathcal D.
```

Then $`s`$ is a witness unit modulo $`M`$, so $`\pm s^{-1}/M`$ are strict witnesses.

*Proof.* $`M<\tfrac32N`$, so $`\kappa=1`$ and we must show $`0,s,M-s\notin V \bmod M`$. Every $`v\in V`$ is $`<2N<2M`$. Elements $`v<M`$ are their own residues. Elements $`v\ge M`$ have $`v/N\ge M/N>1`$, hence $`v/N\in(C/2,2)`$ because $`S_C\cap(1,C/2]=\emptyset`$; in particular $`v\ne M`$ (as $`M/N\le C/2`$) and the residue is $`v-M\in(\tfrac{CN}2-M,\,2N-M)`$. So residue $`0`$ is not hit, and

```math
V\bmod M\ \subset\ \{x<M:\ x/N\in S_C\}\ \cup\ \{x\in\mathbb Z:\ \tfrac{CN}2-M<x<2N-M\}.
```

*The residue $`s`$.* $`s/N\le C/2-M/N<C/2-1<\tfrac12`$ and $`S_C\cap(0,\tfrac12)=\mathcal D`$, so $`s/N\notin S_C`$ by hypothesis; and $`s\le\tfrac{CN}2-M`$ puts $`s`$ outside the second set.
*The residue $`M-s`$.* From $`s\le2M-2N`$ we get $`M-s\ge2N-M`$, so $`M-s`$ is outside the second set and $`(M-s)/N\ge2-M/N\ge2-C/2>\tfrac12`$, hence $`\notin\mathcal D`$. From $`s\le M-CN/4`$ we get $`(M-s)/N\ge C/4`$, hence $`\notin(\tfrac23,\tfrac C4)`$. Finally $`(M-s)/N<M/N\le C/2`$, hence $`\notin(\tfrac C2,2)`$. $`\square`$

**Proposition B2.1(b) (Band 2 blocked) [PROVED].** Same $`N,C,V`$. Let $`M`$ be an integer with $`2N\le M\le\min(\tfrac{3C}4,\ \tfrac C2+\tfrac23)N`$ and $`s`$ an integer with $`\gcd(s,M)=1`$ and

```math
M-\tfrac{CN}2\ \le\ s\ \le\ \min\Bigl(\tfrac{2N}3,\ \tfrac12\bigl(M-\tfrac{CN}4\bigr)\Bigr).
```

Then $`s`$ is a witness unit modulo $`M`$.

*Proof.* $`M<\tfrac94N<3N`$, so $`\kappa=2`$; and $`\max V<2N\le M`$, so $`V\bmod M=V`$ and residue $`0`$ is not hit. It remains to show that the four integers $`s,\ 2s,\ M-s,\ M-2s\in[1,M-1]`$ are not in $`V`$.
(i) $`s/N\in[M/N-C/2,\ \tfrac23]\subset[\tfrac12,\tfrac23]`$, and $`S_C\cap[\tfrac12,\tfrac23]=\emptyset`$.
(ii) $`2s/N\in[1,\tfrac43]`$, and $`S_C\cap[1,\tfrac43]=\emptyset`$ because $`C/4<1`$ and $`C/2>\tfrac43`$. *This is exactly where $`C>8/3`$ enters.*
(iii) $`(M-s)/N\in[M/N-\tfrac23,\ C/2]\subset[\tfrac43,\tfrac C2]`$, disjoint from $`S_C`$.
(iv) $`M-2s\ge CN/4`$ by the upper bound on $`s`$, and $`M-2s\le CN-M\le(C-2)N<N`$ by the lower bound, so $`(M-2s)/N\in[\tfrac C4,1)`$, disjoint from $`S_C`$. $`\square`$

*Sanity checks against the census.* At $`N=240`$, $`C=14/5`$, $`M=480`$: the admissible range is $`144\le s\le156`$ and the units among these are $`149,151`$, giving exactly the census entry $`K(480)=4`$. At $`M=289`$: the range is $`s\le47`$, $`s/240\notin\mathcal D`$ leaves $`\{2,3\}\cup[8,15]\cup[30,47]`$, minus $`34`$ ($`\gcd(34,289)=17`$): 27 units, $`K=54`$, again exactly the census value. At $`M=241`$: $`s\le 2`$, $`1/240\in\mathcal D`$, so $`s=2`$ and $`K=2`$. The script `fin.py` verifies the two propositions on 171,907 instances $`(N,C,M,s)`$ with $`N\in\{60,96,240,480,1000\}`$, $`C\in\{27/10,14/5,17/6,29/10\}`$.

*Quadratic count.* For fixed $`C`$ the admissible region in (a) has area $`N^2\int_1^{C/2}\min(\tfrac C2-m,\,2m-2,\,m-\tfrac C4)\,dm`$ before the $`\mathcal D`$ and coprimality restrictions; for $`C=14/5`$ this is $`\tfrac{4}{75}N^2`$, and the restrictions remove a bounded proportion. This is the source of the $`\asymp N^2`$ entries in the table. So the `f_KILL` profile is not a near-miss: it is at witness-density distance $`\Theta(1)`$ from a cover in both of the bands that Theorem C2(a) omits.

### B2.2 $`V_6''`$: one explicit Band-2-blocked witness

$`V_6''(N)=\{v\le2N:\gcd(v,6)=1\}\cup\{v\in(N,3N]:6\mid v\}`$, which has $`N`$ elements when $`6\mid N`$.

**Proposition B2.2 [PROVED].** Let $`N\equiv0\pmod3`$, $`N\ge6`$, $`M=2N+4`$. Then $`s=3`$ is a witness unit modulo $`M`$ for $`V_6''(N)`$; equivalently $`b/M`$ with $`b=(4N+9)/3`$ is a strict witness. $`M`$ is a Band 2 blocked modulus ($`2N\le M\le 3N=H`$).

*Proof.* $`\gcd(3,2N+4)=1`$ since $`2N+4\equiv1\pmod 3`$, and $`3b=4N+9=2M+1`$. As $`N\ge 5`$, $`\kappa=2`$, and we must show no $`v\in V_6''`$ is $`\equiv0,3,6,2N-2,2N+1\pmod{2N+4}`$. Note $`2N-2\equiv4`$ and $`2N+4\equiv4\pmod 6`$.
(i) $`v\le2N`$ with $`\gcd(v,6)=1`$: $`v`$ is its own residue; $`3,6`$ and $`2N-2`$ are not coprime to $`6`$, and $`2N+1>2N`$.
(ii) $`v=6k\in(N,2N+3]`$: own residue; $`6k\ne3`$; $`6k>N\ge6`$ so $`6k\ne6`$; $`2N-2\equiv4\pmod6`$; $`2N+1`$ is odd.
(iii) $`v=6k\in[2N+4,3N]`$: residue $`6k-2N-4\equiv2\pmod6`$, in $`[0,N-4]`$; it is not $`0`$ (as $`2N+4\equiv4\pmod 6`$), not $`3`$ or $`6`$ (residue class mod 6), and $`\le N-4<2N-2`$. $`\square`$

This is the witness $`(52,2),(100,2),(196,2)`$ of the census; `fin.py` re-checks the residue condition for all 999 values $`N\equiv0\ (3)`$, $`6\le N\le3000`$.

### B2.3 Odd numbers

$`1/2`$ is a strict witness for any set of odd numbers ($`\lVert v/2\rVert=\tfrac12>\tfrac1N`$). Removing it needs an even element; the census shows the remaining obstruction is Band 2 free.

## B3. Single-modulus counting identities

A **fold class** modulo $`M`$ is a pair $`\{x,-x\}`$; a **unit fold class** is one with $`\gcd(x,M)=1`$. For $`M\ge3`$ there are $`\varphi(M)/2`$ unit fold classes. Say $`V`$ *meets* a class if some $`v\in V`$ reduces into it.

**Theorem B3 [PROVED].** Let $`h_M`$ be the number of unit fold classes met by $`V`$.

(a) (Band 1) If $`N\le M<2N`$ then $`K(M)=0`$ when $`V\cap M\mathbb Z\ne\emptyset`$, and otherwise

```math
K(M)=\varphi(M)-2h_M.
```

(b) (Band 2, odd modulus) If $`2N\le M<3N`$ and $`M`$ is odd then $`K(M)=0`$ when $`V\cap M\mathbb Z\neq\emptyset`$, and otherwise

```math
K(M)=\varphi(M)-4h_M+2e_M,
```

where $`e_M`$ is the number of unit fold classes $`\{\pm x\}`$ such that both $`\{\pm x\}`$ and $`\{\pm2x\}`$ are met by $`V`$.

*Proof.* (a) By the band law with $`\kappa=1`$, a unit $`s`$ is a witness unit iff $`0,s,-s\notin V\bmod M`$. If $`0`$ is not hit, this says the class $`\{\pm s\}`$ is not met, and each unmet unit class contributes its two elements.
(b) With $`\kappa=2`$, $`s`$ is a witness unit iff $`0,\pm s,\pm2s\notin V\bmod M`$. As $`M`$ is odd, $`x\mapsto2x`$ is a bijection of $`(\mathbb Z/M)^\times`$ commuting with $`x\mapsto-x`$, so it induces a bijection $`\delta`$ of the set of unit fold classes. Let $`A`$ be the set of met unit classes, $`\lvert A\rvert=h_M`$. The class of $`s`$ is bad iff it lies in $`A\cup\delta^{-1}(A)`$, and $`\lvert A\cup\delta^{-1}A\rvert=2h_M-\lvert A\cap\delta^{-1}A\rvert=2h_M-e_M`$. Hence $`K(M)=2(\varphi(M)/2-2h_M+e_M)`$. $`\square`$

**Corollary B3.1 [PROVED].** If $`K(M)=0`$ and $`V\cap M\mathbb Z=\emptyset`$ then $`\lvert V\rvert\ge h_M\ge\varphi(M)/2`$ in Band 1, and $`\lvert V\rvert\ge h_M=\varphi(M)/4+e_M/2`$ in Band 2 with $`M`$ odd.

*What this gives and does not give.* For a *free* prime $`M=q\in(H,2N)`$ the corollary reads $`\lvert V\rvert\ge(q-1)/2`$, which is $`N-O(1)`$ only when $`H<q`$ with $`q`$ close to $`2N`$. In Case 1 the set $`V`$ itself contains the primes just below $`2N`$, so those moduli are blocked ($`q\in V\cap q\mathbb Z`$ gives $`K(q)=0`$ for free). In Band 2 the best baseline is $`\varphi(M)/4<3N/4`$. So every single-modulus count has a ghost baseline strictly below $`N`$: $`N/2`$ from Band 1 away from $`2N`$ and $`3N/4`$ from Band 2. The only genuinely nonlinear term is $`e_M`$ (pairs $`v,v'\in V`$ with $`v'\equiv\pm2v\pmod M`$), and it enters with the helpful sign only as $`e_M/2`$.

Verification: `t2.py` checks (b) on 4,788 random instances ($`3\le N\le40`$, all odd $`M\in[2N,3N)`$, 12 random $`V\subset[1,M-1]`$ each) against both the band law and the definition: 0 mismatches.

## B4. The LP-ghost obstruction

**Theorem B4 [PROVED].** Let $`N\ge3`$, $`H\ge2N-1`$, $`D\le3N-1`$. Then $`x_v=\tfrac12`$ for $`1\le v\le2N-1`$, $`x_v=0`$ otherwise, is feasible for the fractional hitting problem of $`\mathcal B_N(H,D)`$. Consequently

```math
\tau^*_N(H,D;\emptyset)\ \le\ N-\tfrac12\ <\ N.
```

*Proof.* We must show $`\lvert B(M,s)\cap[1,2N-1]\rvert\ge2`$ for all $`1\le M\le3N-1`$ and all units $`s`$.
*$`M\le N-1`$ ($`\kappa=0`$).* $`B(M,s)\supset\{M,2M\}`$ and $`2M\le2N-2`$.
*$`N\le M\le2N-1`$ ($`\kappa=1`$).* The residues of $`s`$ and $`-s`$ are nonzero and distinct (else $`M\mid2s`$, so $`M\mid 2`$), and both representatives lie in $`[1,M-1]\subset[1,2N-2]`$.
*$`2N\le M\le3N-1`$ ($`\kappa=2`$).* Let $`r_1=\min(s\bmod M,\,M-s\bmod M)`$ and $`r_2`$ the same for $`2s`$. Both are in $`[1,M/2]\subset[1,2N-1]`$ (as $`M/2\le(3N-1)/2\le 2N-1`$) and both lie in $`B(M,s)`$. They are distinct: $`r_1=r_2`$ would give $`2s\equiv\pm s`$, i.e. $`M\mid s`$ or $`M\mid3s`$, impossible for a unit $`s`$ and $`M\ge6`$. $`\square`$

**Corollary B4.1 (no weighted witness count proves Case 1) [PROVED].** Let $`w(M,s)\ge0`$ be any weights on band sets with $`M\le3N-1`$ such that every $`v\in[1,H]`$ carries total weight $`\sum_{(M,s):\,v\in B(M,s)}w(M,s)\le1`$. Then $`\sum w\le\tau^*_N\le N-\tfrac12`$. In other words, an argument of the form "if $`\lvert V\rvert<L`$ then some nonnegative combination of the indicator functions $`\mathbf 1[V\cap B(M,s)=\emptyset]`$ is positive" can only work for $`L\le\tau^*`$. This covers first-moment witness counts, the robust transfer $`p_N\ge2\sum w_MK(M)`$ used as a counting device, and any LP dual certificate in the band variables.

*Proof.* Weak LP duality: $`\sum_{(M,s)}w(M,s)\le\sum_{(M,s)}w(M,s)\sum_{v\in B(M,s)}x_v=\sum_vx_v\sum_{(M,s)\ni v}w(M,s)\le\sum_vx_v`$ for the feasible $`x`$ of Theorem B4. $`\square`$

**Exact LP values [EXACT].** ($`H=2N-1`$, $`D=3N-1`$, no forcing; rounded primal and dual solutions were re-verified in exact rational arithmetic, `lpdrive.py`.)

| $`N`$ | 12 | 16 | 20 | 24 | 28 |
|---|---|---|---|---|---|
| $`\tau^*`$ | $`47/5`$ | $`51/4`$ | $`16`$ | $`\in[97777/5041,\ 97/5]`$ | $`\in[114661/5041,\ 91/4]`$ |
| $`\tau^*/N`$ | 0.783 | 0.797 | 0.800 | 0.808 | 0.8125 |
| $`\tau`$ (integer) | 11 | 15 | 19 | 23 | 27 |

With the odd numbers $`\{25,27,29,31\}`$ of $`(3N/2,2N)`$ forced at $`N=16`$: $`\tau^*=4+81/7=109/7\approx15.57<16`$, while the integer optimum is $`17`$. So the true LP optimum is near $`0.8N`$, far below the bound $`N-\tfrac12`$ of Theorem B4, the integrality gap is about $`0.2N`$, and *prime saturation does not repair it*. The optimal fractional solutions are close to $`x\approx\tfrac12`$ on $`[1,N)`$ and $`\tfrac14`$ on $`(N,2N)`$ with a sparse set of corrections (Appendix R); they are the finite shadows of the fractional ghosts met in Waves 6B to 7C.

**Consequence for strategy.** A proof of Case 1 must use integrality: either the $`\{0,1\}`$ constraint itself (as Conjecture 7D's MAXSAT formulation does) or a nonlinear inequality such as the $`e_M`$ term of Theorem B3(b) or the Hunter–Worsley four-set law. Anything expressible as a nonnegative linear functional of witness indicators is ruled out by Corollary B4.1.

## B5. Exact integer minima under saturation

### B5.1 Method

`hs.cpp` computes $`\tau_N(H,3N-1;R)`$ exactly by exhaustive branch and bound on 128-bit masks (superset band sets removed; lower bound by greedy disjoint packing of unhit sets; branching on a smallest unhit set). **The solver is valid only for $`H\le127`$; rows with $`H>127`$ from earlier runs overflowed and are discarded, none appear below.**

Checks: (i) every reported minimizer was re-verified by `vt.py` with the band-law counter, for all $`M<3N`$: 120 rows, 0 bad (this certifies all upper bounds); (ii) lower bounds agree with brute-force enumeration of all subsets for $`N=5,6,7,8`$ and with an independent Python iterative-deepening solver that uses no packing bound, for the 30 rows listed in Appendix R (even $`N`$ from 8 to 22, heights $`2N-1`$ and $`\lfloor5N/2\rfloor\le64`$, forced and unforced; all agree). **For larger $`N`$ the lower bounds rest on `hs.cpp` alone.**

### B5.2 Results [EXACT]

Entries are $`\tau_N(H,3N-1;R)-N`$. $`N`$ runs over multiples of 4.

**Height $`H=\lfloor5N/2\rfloor`$, $`N=12,16,\dots,48`$:**

| Forced set $`R`$ | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 | 44 | 48 |
|---|---|---|---|---|---|---|---|---|---|---|
| none | $`-1`$ | $`-1`$ | $`-1`$ | $`-1`$ | | | | | | |
| all integers in $`(3N/2,2N)`$ | 0 | 1 | 1 | 1 | 2 | 2 | 3 | 3 | 4 | 4 |
| odd integers in $`(3N/2,2N)`$ | 0 | 1 | 1 | 1 | 2 | 2 | 3 | 3 | 4 | 4 |
| all integers in $`(7N/4,2N)`$ | 0 | 1 | 1 | 1 | 2 | 2 | 3 | 3 | 4 | 4 |
| odd integers in $`(N,2N)`$ | 1 | 2 | 2 | 2 | 4 | 4 | 5 | 6 | 6 | 7 |
| units mod 6 in $`(N,2N)`$ | 0 | 1 | 1 | 2 | 3 | 1 | 3 | 5 | 4 | 5 |
| **primes in $`(3N/2,2N)`$** ($`\lvert R\rvert=2,2,2,4,3,3,4,5,5,4`$) | $`-1`$ | 1 | 1 | 1 | 2 | 1 | 3 | 3 | 4 | 3 |
| primes in $`(7N/4,2N)`$ ($`\lvert R\rvert=1,2,1,2,1,2,2,3,2,1`$) | $`-1`$ | 1 | 0 | 1 | 0 | 1 | 1 | 2 | 1 | 0 |

**Height $`H=2N-1`$, $`N=12,16,\dots,60`$:**

| Forced set $`R`$ | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 | 44 | 48 | 52 | 56 | 60 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all integers in $`(3N/2,2N)`$ | 0 | 1 | 2 | 2 | 3 | 4 | 4 | 5 | 5 | 6 | 6 | 8 | 8 |
| odd integers in $`(3N/2,2N)`$ | 0 | 1 | 2 | 2 | 3 | 4 | 4 | 5 | 5 | 6 | 6 | 8 | 8 |
| odd integers in $`(N,2N)`$ | 1 | 2 | 2 | 3 | 4 | 4 | 5 | 6 | 6 | 7 | 8 | 8 | 9 |
| **primes in $`(3N/2,2N)`$** | 0 | 1 | 1 | 2 | 2 | 1 | 3 | 4 | 4 | 3 | 5 | | |

Unforced: $`\tau_N(H,3N-1;\emptyset)=N-1`$ in every case computed ($`N=5,\dots,8`$ by brute force; even $`N\le24`$ by the solver, at $`H=2N-1`$ and $`\lfloor 5N/2\rfloor`$, and $`N=8,10,12`$ at $`H=3N-1`$).

**Theorem B5 (finite Case-1 contradiction) [EXACT].** Let $`N\in\{16,20,24,\dots,48\}`$ and $`H\in\{2N-1,\lfloor5N/2\rfloor\}`$, or $`N=52`$ and $`H=2N-1`$. Every $`V\subset[1,H]`$ with $`\lvert V\rvert\le N`$ that contains all primes of the interval $`(3N/2,2N)`$ has a strict witness $`b/M`$ with $`M\le3N-1`$. More generally, with $`g`$ the table entry, every $`V\subset[1,H]`$ containing the indicated forced set and with $`\lvert V\rvert<N+g`$ has such a witness; for $`R=`$ all (or all odd) integers of $`(3N/2,2N)`$ and $`H=2N-1`$ this holds with $`g=8`$ at $`N=56,60`$.

So at these $`N`$, Case-1 configurations of the extremal sizes $`N-1`$ and $`N`$ do not exist, and the witness can always be taken in Bands 0 to 2. This is the requested "exact Case-1 contradiction" at finite $`N`$, with the caveat on the lower-bound cross-check stated in B5.1.

### B5.3 Structure of the minimizers, and two empirical laws

1. **Wasted-prime regime.** When $`\lvert R\rvert`$ is small, $`\tau=N-1+\lvert R\rvert`$: the forced elements are useless and the best one can do is $`[N-1]\cup R`$. All rows with $`\lvert R\rvert\le2`$ and $`N\ge16`$ show this ($`\lvert R\rvert=1\Rightarrow\tau=N`$; $`\lvert R\rvert=2\Rightarrow\tau=N+1`$).

2. **Plateau regime.** Once $`\lvert R\rvert`$ exceeds a threshold, $`\tau`$ stops growing and is independent of $`\varepsilon_0`$ and of $`Q`$ (rows 2, 3, 4 of the first table are identical). The minimizers are three-block sets. Examples at $`H=2N-1`$, $`R=`$ all integers of $`(3N/2,2N)`$:
   - $`N=48`$: $`[1,15]\cup\{17\}\cup[19,23]\cup\{32,36\}\cup[65,95]`$ (54 elements);
   - $`N=56`$: $`[1,17]\cup\{19\}\cup[21,27]\cup\{36,37,38,40\}\cup[77,111]`$ (64 elements);

   that is, a low block $`\approx[1,N/2)`$ with a few doubling holes, a short patch, and a top block $`[bN,2N)`$ with $`b\approx1.36`$ to $`1.38`$. At $`H=\lfloor5N/2\rfloor`$: $`N=48`$: $`[1,17]\cup\{19,34,35,36,71\}\cup[73,101]\cup\{103\}`$ (52 elements).

   **[CONJECTURE B (linear stability gap)].** For fixed $`\varepsilon_0>0`$ there is $`c(\varepsilon_0,C)>0`$ with $`\tau_N(CN,3N-1;R)\ge(1+c)N`$ for all large $`N`$ when $`R\supset`$ all integers (or all units mod $`Q`$) of $`((2-\varepsilon_0)N,2N)`$. The data give excess $`\approx0.133N`$ at $`H=2N-1`$ ($`8/60`$) and $`\approx0.083N`$ at $`H=5N/2`$ ($`4/48`$), still drifting upward.

   **[CONJECTURE B′ (prime saturation)].** If $`R`$ is the set of primes of $`((2-\varepsilon_0)N,2N)`$ then $`\tau_N(CN,3N-1;R)\ge N-1+\min(\lvert R\rvert,\,cN)-O(1)`$. The table shows that the $`O(1)`$ cannot be dropped ($`N=24,32,40`$ at $`\varepsilon_0=\tfrac12`$ fall 1 to 3 short of $`N-1+\lvert R\rvert`$).

3. **Relation to Conjecture 7D and Theorem C2(c).** With *all* of $`(N,2N)`$ forced ($`Q=1`$, $`\varepsilon_0=1`$) the exact minima at $`H=\lfloor5N/2\rfloor`$ are $`15,17,20,22,25,27,30`$ for $`N=12,14,\dots,24`$, attained by exact covers of the form $`N\cdot\mathcal D`$-type low set $`\cup\,(N,2N)`$ (e.g. $`N=24`$: $`\{2,6,7,8,9,10,11\}\cup[25,47]`$, $`p_N=0`$). This is consistent with the sharp $`4/3`$ of Theorem C2(c) in the limit. For partial saturation the integer minima above are *below* the value $`1+(\varepsilon_0/2)\mu(\Omega)`$ quoted for Conjecture 7D in the frontier index when $`\varepsilon_0`$ is large and *above* it when $`\varepsilon_0`$ is small. I could not read the exact statement of 7D (which constraints and which $`\Omega`$), so I record the data without asserting agreement or conflict. One point is firm: the finite problem does not have a single $`\varepsilon_0`$-proportional law; it has the two regimes above.

### B5.4 Caveats

- $`\tau_N(H,3N-1;R)`$ bounds the size of sets with **no witness below $`3N`$**. That is weaker than being a cover. Small-excess minimizers are *not* covers: e.g. the size-19 minimizer $`[1,7]\cup[26,37]`$ at $`N=18`$ has $`p_N\approx6.9\cdot10^{-3}`$, and the unforced minimizer $`\{1,3,4,5,7,8,9,11,19,23,30\}`$ at $`N=12`$, $`H=30`$ has $`p_N\approx8.4\cdot10^{-3}`$. Witnesses in bands $`\ge3`$ kill them. At $`H=3N-1`$ this is drastic (item 3 of the falsified list in §0).
- Therefore $`\tau`$ is a *lower* bound for the stability threshold of true covers, which is the right direction for a contradiction, but the plateau values should not be read as the true stability constant.

## B6. Where the proof attempt stops

I tried to turn the finite data into a proof for general $`N`$ and failed. The obstacles are precise:

1. *Linear methods are excluded* (Theorem B4, Corollary B4.1), including with saturation.
2. *Single-modulus identities* (Theorem B3) stop at ghost baselines $`N/2`$ and $`3N/4`$.
3. Even the unforced baseline "$`K\equiv0`$ below $`3N`$ and $`H<3N`$ imply $`\lvert V\rvert\ge N-1`$" is unproven in general; it is LRC at linear height in disguise, and it is what the wasted-prime law of B5.3 needs as input.
4. The minimizers in the plateau regime are three-block sets whose top block lies inside $`(N,2N)`$ and whose low block lies below $`N/2`$; a proof must therefore handle interactions between Band 0 (multiples), Band 1 low (pairs $`\{s,M-s\}`$ straddling the two blocks) and Band 2 blocked (the doubling map) simultaneously. No two of the three suffice on the data: `f_KILL` survives Band 0 + Band 1 high + Band 2 free, $`V_6''`$ survives Bands 0 and 1 entirely, and odd numbers survive Band 1 entirely.

**Suggested next step (concrete).** Prove the wasted-prime law for one prime: *if $`q\in V`$ is a prime in $`(3N/2,2N)`$, $`V\subset[1,H]`$, $`H<2N`$, and $`K(M)=0`$ for all $`M<3N`$, then $`\lvert V\setminus\{q\}\rvert\ge N-1`$.* The data support it for every $`N\ge16`$ tested, it is a statement about a single blocked modulus, and it isolates the mechanism: $`q`$ kills its own modulus for free and contributes nothing else. The natural tool is Theorem B3(b) at the odd moduli $`M=q+2j`$, where $`q`$ occupies the fold class $`\{\pm2j\}`$ only.


---

# Part A. `gain71`: concave truncation, primitive nesting, and where each stops

## A0. Setting

$`V`$ is a set of $`n=k`$ positive integers. "Clearance $`c/n`$" means there is a time $`t`$ with $`\lVert vt\rVert\ge c/n`$ for all $`v\in V`$. `gain71` proves $`c=\mu/2=0.5355`$ ($`\mu=1.071`$) for all $`V`$; the Lean-verified `coprime-clearance` package proves every $`c<3/4`$ for sets with small near-pair density $`B_T(V)`$. Both rest on an inequality of the shape

```math
1\ \le\ (\text{terms that vanish with }\lvert U\rvert)\ +\ (\text{truncation cost})\ +\ \sum_{\text{pairs}}(\text{pair cost}),
```

and `gain71` controls the pair sum for *all* $`V`$ by two-sided profiles, auxiliary fractions and an entropy term, ending at $`0.998936<1`$. The brief asks whether concave truncation, primitive nesting ($`k_{\mathrm{eff}}`$) or a multi-regime split can push $`\mu`$ beyond $`1.071`$ for all $`V`$.

**Short answer.** I could not prove it. What I can prove is a sharp description of what each mechanism can and cannot do (A1, A2, A3, A5). What I can compute exactly is that the *simplest* one-sided scheme, with the cutoff level treated as a free parameter and evaluated without any kernel loss, has slack on every set I tested up to $`c=0.70`$, and fails on explicit 12- and 16-element sets at $`c=0.725`$ (A4). The missing ingredient for a theorem is a distributional bound on the pair sum, not a new mechanism.

## A1. Primitive nesting and its ceiling

Let $`\mathcal D(V)`$ be the set of positive integers dividing at least one element of $`V`$, and for $`q\in\mathcal D(V)`$ let $`v_q=\min\{v\in V:q\mid v\}`$. Define

```math
k_{\mathrm{eff}}(V)=\sum_{q\in\mathcal D(V)}\frac{\varphi(q)}{v_q},\qquad G(V)=\sum_{\substack{u,v\in V\\u<v}}\frac{\gcd(u,v)}{v}.
```

**Lemma A1.0 (nesting) [PROVED].** For every $`\delta>0`$, $`\bigl\lvert\bigcup_{v\in V}\{t\in[0,1):\lVert vt\rVert<\delta\}\bigr\rvert\le2\delta\,k_{\mathrm{eff}}(V)`$. Hence $`V`$ has clearance $`1/(2k_{\mathrm{eff}}(V))`$, and $`k_{\mathrm{eff}}(V)\le k`$.

*Proof.* On the circle, $`\{t:\lVert vt\rVert<\delta\}`$ is the union of the arcs of radius $`\delta/v`$ centred at $`a/v`$, $`a\in\mathbb Z/v`$. Write $`a/v=a'/q`$ in lowest terms, so $`q\mid v`$ and $`q\in\mathcal D(V)`$. Since $`v\ge v_q`$, the arc is contained in the arc of radius $`\delta/v_q`$ about $`a'/q`$. So the union is contained in $`\bigcup_{q\in\mathcal D(V)}\bigcup_{a'\in(\mathbb Z/q)^\times}I(a'/q,\delta/v_q)`$, of measure at most $`\sum_q\varphi(q)\cdot2\delta/v_q`$. If $`2\delta k_{\mathrm{eff}}<1`$ some $`t`$ is uncovered, i.e. $`\lVert vt\rVert\ge\delta`$ for all $`v`$; let $`\delta\uparrow1/(2k_{\mathrm{eff}})`$ and use compactness. Finally $`\sum_{q\mid v}\varphi(q)=v`$ gives $`k=\sum_v\frac1v\sum_{q\mid v}\varphi(q)=\sum_q\varphi(q)\sum_{v\in V,\,q\mid v}\frac1v\ge k_{\mathrm{eff}}`$. $`\square`$

**Theorem A1 (nesting ceiling) [PROVED].** $`0\le k-k_{\mathrm{eff}}(V)\le G(V)`$.

*Proof.* From the last display, $`k-k_{\mathrm{eff}}=\sum_{v\in V}\frac1v\sum_{q\mid v,\ v_q<v}\varphi(q)`$. If $`q\mid v`$ and $`v_q<v`$ then $`u=v_q`$ is an element of $`V`$ below $`v`$ with $`q\mid\gcd(u,v)`$. Hence $`\sum_{q\mid v,\ v_q<v}\varphi(q)\le\sum_{u\in V,\,u<v}\ \sum_{q\mid\gcd(u,v)}\varphi(q)=\sum_{u<v}\gcd(u,v)`$. $`\square`$

**Corollary A1.1 [PROVED].** The nesting lemma yields clearance $`c/k`$ with $`c=k/(2k_{\mathrm{eff}})\le\frac12\bigl(1-G(V)/k\bigr)^{-1}`$ when $`G(V)<k`$. To reach $`c\ge0.5355`$ by nesting one needs $`G(V)\ge(1-\tfrac1{1.071})k>0.0662\,k`$. For pairwise coprime $`V`$ with $`\min V\ge m`$ one has $`G(V)=\sum_{u<v}1/v\le\binom k2/m`$, so nesting gives nothing once $`\min V\gg k`$.

Exact values (script `fin.py`): for the first 20 primes $`k/(2k_{\mathrm{eff}})=0.533`$; for $`[20]`$ it is $`0.802`$; $`k_{\mathrm{eff}}/k=0.608`$ for $`[1000]`$ (the limit is $`6/\pi^2`$) and $`0.824`$ for $`(1000,2000]`$. So nesting is a large gain on divisor-rich sets and no gain on GCD-sparse ones. Pairing schemes are the opposite: their near-pair errors are *bounded* by GCD sums (Theorem A5). Both are governed by the same statistic $`G(V)/k`$, but the provable bounds leave a wide range uncovered: nesting needs $`G/k>0.066`$ merely to be allowed to help (and is not guaranteed to), while Theorem A5 needs $`G/k\lesssim0.02`$.

## A2. The cutoff-level family and its exact certificate

Setting (as in the `coprime-clearance` README, branch `formalize-coprime-clearance`): $`n\ge2`$, $`\tfrac12\le c<\tfrac34`$, $`\mu=2c`$, $`D=\mu/n`$, $`0<p\le\tfrac12`$ with $`c(1+p)<1`$, $`U=U_c(V)=\{t\in[0,1]:\lVert vt\rVert>c/n\ \forall v\}`$, $`a_v=D/v`$. For $`v\ne u`$, $`g=\gcd(v,u)`$, and a truncation length $`A_v\in[0,a_v]`$:

```math
S_{a,b}(d)=\{z\in[0,a]:\ -z\le r,\ pz-b\le r\le pz\},\quad r=d-\tfrac{a+b}2,\qquad C_A(v,u)=\sum_{0\le i<v}\ \sum_{0\le j\le u}\bigl\lvert S_{a_v,a_u}(\tfrac ju-\tfrac iv)\cap[0,A_v]\bigr\rvert.
```

**Lemma A2.0 (cutoff-level family) [PROVED by the argument of README §1; the README states it only for the normalisation $`\sum_vvA_v=1`$. This generalisation is my reading of that proof and has not been machine-checked.]** Let $`\lambda\ge0`$, $`A_v=\min(a_v,\lambda)`$ and $`m=\sum_{v}vA_v\in[0,\mu]`$. Then

```math
1\ \le\ \lvert U\rvert+(\mu-m)+p^{-1}\!\int_UY+\sum_{v\ne u}C_A(v,u),\qquad p^{-1}\!\int_UY\le\frac L{2p}\lvert U\rvert+\frac{\mu+2\mu^2}{2L}\quad(L>0).
```

*Proof.* The README assigns to each covered time $`t`$ a triple (speed $`v`$, right endpoint $`R`$ of a hitting interval with maximal right endpoint, distance $`z=R-t\in[0,a_v]`$). (1) The times with $`z>A_v`$ have total measure at most $`\sum_vv(a_v-A_v)=\mu-m`$, since speed $`v`$ has $`v`$ intervals per period and each contributes a $`z`$-range of length $`a_v-A_v`$. (2) For the times with $`z\le A_v`$ the README's pairing $`R-z\leftrightarrow R+pz`$ applies verbatim: the outside point is either in $`U`$ (charge $`p^{-1}\int_UY`$) or covered by a partner speed $`u\ne v`$ whose displacement satisfies the constraints defining $`S_{a_v,a_u}`$, with $`z\in[0,A_v]`$ (charge $`C_A(v,u)`$). Neither step uses the value of $`m`$; the README takes $`m=1`$ only to make the continuum part of the pair sum at most $`(1+p)/2`$. The second inequality is the README's (3), which does not involve the truncation. $`\square`$

The cutoff $`A_v=\min(a_v,\lambda)`$ is the *concave truncation* of the brief (concave in $`a_v`$): slow speeds are truncated at exact cost $`\mu-m`$. The level $`m`$ is a genuine free parameter: $`m=\mu`$ is "no truncation", $`m=1`$ is the README.

Define $`\Phi^{(m)}_p(V;\mu)=\sum_{v\ne u}C_A(v,u)`$ and the **certificate value**

```math
T_p(V;\mu,m)=(\mu-m)+\Phi^{(m)}_p(V;\mu).
```

It is a finite sum of lengths of intervals with rational endpoints, hence exactly computable.

**Corollary A2 (per-set certificate) [PROVED from Lemma A2.0].** If $`\sigma:=1-T_p(V;\mu,m)>0`$ for some admissible $`p`$ and some $`m\in(0,\mu]`$, then

```math
\lvert U_c(V)\rvert\ \ge\ \frac{p\,\sigma^2}{2p\sigma+\mu+2\mu^2}\ >0,
```

so $`V`$ has strict clearance $`c/n=\mu/(2n)`$.

*Proof.* Combine the two inequalities of the lemma: $`\sigma-\frac{\mu+2\mu^2}{2L}\le(1+\frac L{2p})\lvert U\rvert`$. Take $`L=(\mu+2\mu^2)/\sigma`$: the left side is $`\sigma/2`$ and $`1+\frac L{2p}=\frac{2p\sigma+\mu+2\mu^2}{2p\sigma}`$. $`\square`$

So **"$`T_p(V;\mu,m)<1`$ for some $`(p,m)`$" is a rigorous certificate with no kernel, sup-norm or entropy loss.** `coprime-clearance` bounds $`T`$ from above uniformly at $`m=1`$ under a sparsity hypothesis. The right question for Target A is: *how large can $`\min_{p,m}T_p(V;\mu,m)`$ be over all $`V`$?* If it is below 1 for all $`V`$ at some $`\mu>1.071`$, `gain71` is beaten.

*Implementation.* `phix.py` evaluates $`\Phi^{(1)}`$ in `Fraction` arithmetic in two ways: with the README's exact index ranges ($`0\le i<v`$, $`0\le j\le u`$, each displacement $`mg/(vu)`$ counted as often as it occurs), and with the periodic upper bound that counts each displacement $`g`$ times. They agree to all printed digits in every evaluation. `phim.py` evaluates $`T_p(V;\mu,m)`$ for general $`m`$ with the periodic count (an upper bound for $`T`$ in general). For the failure statements of Theorem A4(b) the README-faithful count was computed as well (`phim5.py`): it equals the periodic count at every one of the 176 grid points checked, so the failures are failures of the README's own functional.

## A3. The grid kernel is not bounded by 1

The README's symmetric grid kernel is $`K_w(s,y)=\dfrac{G(1,s;y)+G(s,1;y)}{2sy}`$ with $`G(a,b;y)=\sum_{m\ge1}\lvert S_{a,b}(m/y)\rvert`$, $`w=2p`$; for $`v\le u`$, $`s=v/u`$, $`y=Du/\gcd(v,u)`$, the untruncated pair $`\{v,u\}`$ costs $`C(v,u)+C(u,v)\le 2D^2K_w(s,y)`$. Its continuum limit has maximum $`(1+w)/(2+w)`$.

**Proposition A3 [PROVED].** For $`0<p<1`$:
(i) $`K_w(1,1)=1`$; (ii) $`K_w\bigl(p,\tfrac2{1+p}\bigr)=\dfrac{(1+p)^2}{4p}`$.
Hence $`\sup K_w\ge\frac{(1+p)^2}{4p}\ge1`$ for every $`p`$, with $`\sup K_w\to\infty`$ as $`p\to0`$ (the README's bound $`K_w\le3+1/p`$ shows the order $`1/p`$ is right).

*Proof.* (i) $`a=b=1`$, $`y=1`$: $`d=m`$, $`r=m-1`$. For $`m=1`$, $`r=0`$ and every $`z\in[0,1]`$ satisfies $`-z\le0`$, $`pz-1\le0\le pz`$: length $`1`$. For $`m\ge2`$, $`r\ge1>pz`$: empty. So $`G(1,1;1)=1`$ and $`K_w=2/2=1`$.
(ii) $`y=2/(1+p)`$, so $`d=m(1+p)/2`$ and, for both orders, $`(a+b)/2=(1+p)/2`$, $`r=(m-1)(1+p)/2`$. *Order $`(1,p)`$:* for $`m=1`$, $`r=0`$, all $`z\in[0,1]`$ satisfy $`-z\le0`$, $`pz-p\le0\le pz`$: length $`1`$; for $`m\ge2`$, $`r\ge\frac{1+p}2>p\ge pz`$: empty. So $`G(1,p;y)=1`$. *Order $`(p,1)`$:* for $`m=1`$ all $`z\in[0,p]`$ qualify: length $`p`$; for $`m\ge2`$, $`r>p^2\ge pz`$: empty. So $`G(p,1;y)=p`$ and $`K_w=\frac{1+p}{2p\cdot2/(1+p)}`$. $`\square`$

*Which pairs these are.* (i) is the limit of pairs of nearly equal speeds with reduced value $`\approx N=1/D`$; exactly, $`[C(m,m+1)+C(m+1,m)]/(2D^2)=m/(m+1)`$ at $`D=1/m`$, $`p=\tfrac14`$, for $`m=10,100,1000`$ (`fin.py`). (ii) is a pair with speed ratio $`p`$ and **reduced sum exactly $`2N`$** ($`D(v+u)/g=(1+p)y=2`$): the two arcs are tangent. An exact grid scan (`fin.py`) finds no larger value: e.g. $`25/16`$ at $`(s,y)=(\tfrac14,\tfrac85)`$ for $`p=\tfrac14`$.

**Corollary A3.1 (no sup-norm argument) [PROVED].** Any bound of the form $`\Phi^{(\mu)}\le D^2\sum_{v\ne u}\kappa`$ with a constant $`\kappa\ge\sup K_w\ge1`$ gives a certificate value $`\mu^2\kappa(1-\tfrac1n)`$, which is $`\ge1`$ as soon as $`\mu\ge(1-\tfrac1n)^{-1/2}`$. So the one-sided kernel admits no sup-norm proof of any fixed $`c>\tfrac12`$ for large $`n`$. (`gain71` gets its near-pair sup down to $`0.8100`$ only by using two-sided tests, and its far value $`0.7785`$ is what caps $`\mu`$ at $`1.071`$.) Any improvement must bound the *distribution* of $`(s,y)`$ over the pairs of $`V`$: expensive pairs are near-tangent ones, and a fixed $`v`$ can have only few partners with $`u'+v'`$ close to $`2N`$ at a given gcd.

## A4. Exact evaluation on adversarial sets

### A4.1 Test sets

- $`[n]`$; $`P_{20}`$ = first 20 primes; intervals and dense composite clusters (A4.4).
- Adversaries found by float hill-climbing, then re-evaluated exactly:
  - against the README normalisation $`m=1`$: $`X_{20}=\{2,\dots,8,10\}\cup\{23,27,29,31\}\cup\{52,\dots,59\}`$; $`Y_{20}=\{1,\dots,8,10\}\cup\{27,29,31\}\cup\{52,\dots,59\}`$; $`X_{32}=\{2,\dots,11,13,14,16\}\cup\{37,41,43,47,49,51\}\cup\{82,83,86,\dots,96\}`$; $`Z_{16}=\{1,\dots,6,8,10,19,21,41,42,43,44,46,48\}`$; $`W_{20}=\{6,9,12,\dots,17,19,21,22,46,50,81,87,93,106,171,174,196\}`$. The persistent shape is a three-cluster set of height $`3n`$ (about $`0.4n`$ small speeds, $`0.2n`$ odd speeds near $`1.2n`$ to $`1.6n`$, $`0.4n`$ speeds near $`2.6n`$ to $`3n`$);
  - against the two-parameter certificate $`\min_{p,m}T`$: $`Q_{16}=\{22,23,24,26,28,66,67,68,70,72,74,75,78,89,114,160\}`$, $`R_{12}=\{1,7,8,9,10,11,24,26,27,43,75,112\}`$, $`S_{20}=\{1,2,4,5,7,10,14,19,23,27,33,51,\dots,54,56,\dots,60\}`$.

### A4.2 README normalisation $`m=1`$ [EXACT]

$`\min_p T_p(V;\mu,1)`$ over the tested admissible $`p`$ (5 to 12 values in $`[10^{-6},\tfrac12]`$; all individual values are in Appendix R):

| Set | $`c=0.625`$ | $`c=0.65`$ | $`c=0.675`$ | $`c=0.70`$ | $`c=0.725`$ |
|---|---|---|---|---|---|
| $`[20]`$ | 0.347 | 0.434 | 0.524 | 0.614 | |
| $`P_{20}`$ | 0.743 | 0.788 | 0.846 | 0.880 | |
| $`X_{20}`$ | 0.756 | 0.844 | 0.897 | 0.975 | **1.032** |
| $`Y_{20}`$ | 0.789 | 0.903 | 0.964 | 0.982 | |
| $`X_{32}`$ | 0.758 | 0.814 | 0.936 | **1.008** | **1.057** |
| $`Z_{16}`$ | | 0.768 | | 0.989 | |
| $`W_{20}`$ | | 0.897 | 0.976 | | |

**Theorem A4(a) [EXACT; for the listed $`p`$ only].** For $`V=X_{32}`$, $`\mu=\tfrac75`$, $`m=1`$: $`T_p\ge1.0081`$ for each $`p\in\{10^{-6},\tfrac1{1000},\tfrac1{100},\tfrac1{50},\tfrac1{20},\tfrac1{10},\tfrac3{20},\tfrac14,\tfrac3{10},\tfrac7{20},\tfrac38,\tfrac25\}`$. For $`\mu=\tfrac{29}{20}`$, $`T_p\ge1.0571`$ at 12 values of $`p\in[10^{-6},\tfrac38]`$ (admissible range $`p<0.379`$), and $`T_p(X_{20})\ge1.0318`$ at 11 values. *So the README's scheme, even evaluated exactly, cannot certify $`c=0.70`$ for $`X_{32}`$ at any tested $`p`$.*

### A4.3 Free cutoff level [EXACT]

The failure in A4.2 is an artefact of fixing $`m=1`$. Values of $`\min T_p(V;\mu,m)`$ over the grid $`p\in\{\tfrac1{1000},\tfrac1{20},\tfrac1{10},\tfrac14,\tfrac7{20},\tfrac38\}`$ (as admissible), $`m\in\{\tfrac25,\tfrac35,\tfrac45,1,\tfrac{11}{10},\tfrac65,\tfrac{13}{10},\mu\}`$ (subgrids for some sets, see Appendix R), with the minimising $`(p,m)`$:

| Set | $`n`$ | $`c=0.65`$ ($`\mu=\tfrac{13}{10}`$) | $`c=0.70`$ ($`\mu=\tfrac75`$) | $`c=0.725`$ ($`\mu=\tfrac{29}{20}`$) | $`n/(2k_{\mathrm{eff}})`$ | true $`c`$ |
|---|---|---|---|---|---|---|
| $`[20]`$ | 20 | 0.125 $`(\tfrac1{1000},\mu)`$ | 0.204 $`(\tfrac1{1000},\mu)`$ | | 0.802 | 0.952 |
| $`P_{20}`$ | 20 | 0.767 $`(\tfrac1{1000},\tfrac65)`$ | 0.848 $`(\tfrac1{1000},\mu)`$ | | 0.533 | 5.00 |
| $`X_{20}`$ | 20 | 0.824 $`(\tfrac1{1000},\tfrac45)`$ | 0.892 $`(\tfrac7{20},\mu)`$ | 0.871 $`(\tfrac7{20},\mu)`$ | 0.655 | 3.20 |
| $`X_{32}`$ | 32 | 0.804 $`(\tfrac1{1000},\tfrac45)`$ | 0.897 $`(\tfrac7{20},\mu)`$ | 0.878 $`(\tfrac7{20},\mu)`$ | 0.650 | 3.04 |
| $`Z_{16}`$ | 16 | | 0.837 $`(\tfrac7{20},\mu)`$ | 0.828 $`(\tfrac7{20},\mu)`$ | 0.696 | 1.78 |
| $`W_{20}`$ | 20 | 0.885 $`(\tfrac1{1000},\tfrac45)`$ | | | | |
| $`S_{20}`$ | 20 | | 0.905 $`(\tfrac1{1000},1)`$ | 0.990 $`(\tfrac1{1000},\tfrac45)`$ | | |
| $`R_{12}`$ | 12 | | 0.641 $`(\tfrac1{1000},\mu)`$ | **1.037** $`(\tfrac1{1000},\mu)`$ | 0.585 | 2.24 |
| $`Q_{16}`$ | 16 | | 0.984 $`(\tfrac1{1000},1)`$ | **1.047** $`(\tfrac1{20},1)`$ | 0.572 | 3.41 |

"true $`c`$" is $`n\cdot\max_t\min_v\lVert vt\rVert`$, computed exactly by enumerating crossing points (`fin.py`).

**Theorem A4(b) [EXACT; for the listed grid only].** For $`V=Q_{16}`$ and $`\mu=\tfrac{29}{20}`$ ($`c=0.725`$): $`T_p(V;\mu,m)\ge1.0469`$ at all $`48`$ grid points $`(p,m)`$, $`p\in\{\tfrac1{1000},\tfrac1{20},\tfrac1{10},\tfrac14,\tfrac7{20},\tfrac38\}`$, $`m\in\{\tfrac25,\tfrac35,\tfrac45,1,\tfrac{11}{10},\tfrac65,\tfrac{13}{10},\tfrac{29}{20}\}`$. For $`V=R_{12}`$ and $`\mu=\tfrac{29}{20}`$: $`T\ge1.0370`$ at the 48 grid points with $`p\in\{\tfrac1{1000},\tfrac1{20},\tfrac1{10},\tfrac14,\tfrac13,\tfrac7{20}\}`$; at $`\mu=\tfrac{37}{25}`$: $`T\ge1.0857`$.

**Theorem A4(c) [EXACT].** Every set in the table has $`\min_{p,m}T<1`$ at $`\mu=\tfrac75`$ (where computed), the worst being $`Q_{16}`$ at $`0.9841`$; and at $`\mu=\tfrac{13}{10}`$ the worst is $`W_{20}`$ at $`0.8847`$.

**Reading.** With the cutoff level free, the exact one-sided certificate proves $`c=0.70`$ on every set I could construct or find, and provably (on the grid) does not prove $`c=0.725`$ on $`Q_{16}`$ and $`R_{12}`$. The scheme's ceiling for general $`V`$ is therefore in $`[0.70,0.725)`$ **on present evidence**, strictly below the $`3/4`$ of the sparse case. I did not prove failure for all real $`(p,m)`$: $`T`$ is continuous in both and the margin is $`0.047`$, but no Lipschitz bound was derived. Float hill-climbs against $`\min_{p,m}T`$ (A4.4) found nothing above $`0.98`$ at $`\mu=1.4`$ for $`n\le20`$.

**Honesty note.** All these adversarial sets are *easy* instances of the lonely runner problem (true clearance $`2/n`$ to $`3.4/n`$). They defeat the certificate, not the conjecture. The truly hard sets ($`[n]`$-like) have enormous certificate slack ($`T=0.20`$ at $`c=0.70`$).

### A4.4 Further data

[EXACT, $`n=40`$, $`p=\tfrac14`$, `phi.py`] $`T`$ at $`\mu=1.30`$ for $`m=1`$ / $`m=\mu`$: $`[40]`$: $`0.503`$ / $`0.233`$; first 40 primes: $`0.859`$ / $`0.871`$; $`\{41,\dots,80\}`$: $`0.819`$ / $`0.813`$; 40 random elements of $`[1,2000]`$: $`0.858`$ / $`0.893`$. At $`\mu=1.07`$, $`m=1`$: $`0.122`$, $`0.594`$, $`0.464`$, $`0.602`$. So neither normalisation dominates: truncation helps on far (sparse) sets, no truncation helps on dense ones, and the optimum is set-dependent.

[FLOAT, $`n=60`$, `phiscan.py`] Composite clusters, tested first as the brief demands, at $`\mu=1.3`$, $`p=\tfrac14`$, $`m=1`$ (threshold for $`\Phi`$: $`0.700`$): $`\Phi=0.430`$ for $`2\cdot[A,A+n)`$, $`0.435`$ for two dilates, $`0.356`$ for multiples of 6 plus odd numbers, $`0.144`$ for 7-smooth numbers, $`0.481`$ for random subsets of $`[N,3N]`$, and at most $`0.5995`$ over all intervals $`[A,A+n)`$ with $`A/N\in[0,6]`$. *Dense composite clusters are not the adversaries of this functional.*

[FLOAT, hill-climbs] Maximising $`\min_pT_p(V;\mu,1)`$: $`n=16`$, $`H_{\max}=48`$: $`0.874`$ at $`\mu=1.3`$; $`n=20`$, $`H_{\max}=60`$: $`0.859`$ / $`0.907`$ / $`0.974`$ at $`\mu=1.3/1.35/1.4`$. Maximising $`\min_{p,m}T`$ (grid $`p\in\{0.9p_{\max},0.25,0.1,0.01\}`$, $`m\in\{\mu,1.2,1,0.8\}`$): $`\mu=1.3`$: $`0.859`$ ($`n=16`$); $`\mu=1.4`$: $`0.979`$ ($`n=16`$), $`0.941`$ ($`n=20`$); $`\mu=1.45`$: $`0.987`$ ($`n=16`$, $`H_{\max}=48`$), $`1.0002`$ ($`S_{20}`$; exact re-check gives $`0.990`$ on the finer grid), $`1.0495`$ ($`Q_{16}`$, $`H_{\max}=160`$); $`\mu=1.48`$: $`1.025`$ and $`1.105`$ ($`R_{12}`$).

**[CONJECTURE A].** For every finite $`V`$ with $`n\ge2`$ there are admissible $`p`$ and $`m\in(0,\mu]`$ with $`T_p(V;\mu,m)<1`$ at $`\mu=\tfrac{13}{10}`$. By Corollary A2 this would give clearance $`0.65/n`$ for all $`V`$, against `gain71`'s $`0.5355/n`$. The largest value found at $`\mu=\tfrac{13}{10}`$ is $`0.885`$. The evidence is $`n\le40`$ only, and the worst case may creep up with $`n`$; the statement at $`\mu=\tfrac54`$ is safer (largest value found $`0.79`$) and would already give $`0.625/n`$.

## A5. The harmonic form of the coprime theorem

**Theorem A5 [PROVED from the README's §4 bound $`C_\lambda(v,u)\le vu\,A_{1+p}(A_v,a_u)+g\min(A_v,a_u/p)`$ and its continuum summation $`\le(1+p)/2`$, both at $`m=1`$].** In the setting of A2 with $`m=1`$,

```math
\Phi^{(1)}_p(V;\mu)\ \le\ \frac{1+p}2+\Bigl(1+\frac1p\Bigr)h_p(V),\qquad h_p(V):=D\sum_{\substack{v<u\\(1+p)Du\ \ge\ \gcd(v,u)}}\frac{\gcd(v,u)}u\ \le\ D\,G(V).
```

*Proof.* Summing the first terms of the cited bound over all ordered pairs gives at most $`(1+p)/2`$ (README §4: $`\min(kz,a_u)\le k\min(z,A_u)`$ for $`z\le A_v\le\lambda`$, then the rectangle identity and $`\sum vA_v=1`$). For the second terms, note that $`C_\lambda(v,u)=0`$ unless some nonzero displacement $`d=mg/(vu)`$, $`m\ge1`$, admits $`z`$ with $`r\le pz\le pA_v`$, which requires $`g/(vu)\le\frac{a_v+a_u}2+pa_v`$, i.e. $`g\le D(\tfrac u2+\tfrac v2+pu)\le(1+p)D\max(v,u)`$; the same bound holds with the roles exchanged. So only unordered pairs $`\{v<u\}`$ with $`(1+p)Du\ge g`$ contribute, and for those $`g\min(A_v,a_u/p)+g\min(A_u,a_v/p)\le g\,a_u/p+g\,a_u=(1+\tfrac1p)Dg/u`$. $`\square`$

**Corollary A5.1 [PROVED].** If $`h_p(V)<\dfrac{p\,(3-2\mu-p)}{2(1+p)}`$ then $`\lvert U_c(V)\rvert>0`$, with the explicit bound of Corollary A2 for $`\sigma=\tfrac{3-2\mu-p}2-(1+\tfrac1p)h_p(V)`$.

This replaces the two-parameter hypothesis "$`B_T(V)\le\varepsilon`$" of the package's Theorem A by a single Gál-type GCD sum (the $`B_T`$ form follows by splitting the sum at $`Du=Tg`$; always $`h_p\le(1+p)\mu^2/2`$). It is a reformulation, not a new range of $`c`$: it still requires $`G(V)=O(n)`$ with a small constant, e.g. $`G(V)\le0.022\,n`$ at $`\mu=1.2`$, $`p=0.3`$. For comparison $`G(V)/n`$ is $`0.29`$ for $`Q_{16}`$, $`0.31`$ for $`P_{20}`$, $`0.63`$ for $`X_{20}`$, $`0.71`$ for $`X_{32}`$, $`1.34`$ for $`[20]`$: every interesting set is outside the range of the GCD-sum bound, although the exact certificate handles all of them at $`c=0.70`$.

## A6. Verdict on the three requested mechanisms

1. **Concave truncation.** It is the common cutoff $`A_v=\min(a_v,\lambda)`$, and its level $`m`$ is a free parameter that the existing write-up fixes at 1 (Lemma A2.0). Freeing it matters: it moves the exact ceiling on three-cluster sets from below $`0.70`$ to above it. With $`(p,m)`$ free the exact certificate reaches $`c=0.70`$ on every tested set and fails at $`c=0.725`$ on $`Q_{16}`$, $`R_{12}`$ (grid). So concave truncation with a *common* cutoff cannot reach $`3/4`$ for all $`V`$ through this inequality. Non-uniform truncation profiles $`A_v\in[0,a_v]`$ (also covered by the proof of Lemma A2.0) were not explored and are the obvious next degree of freedom.
2. **$`k_{\mathrm{eff}}`$ primitive nesting.** Sharp ceiling: Theorem A1. It is useless on GCD-sparse sets ($`0.533`$ on $`P_{20}`$, $`0.572`$ on $`Q_{16}`$), and it cannot be combined with the pairing bound through the statistic $`G(V)`$: the nesting gain is bounded *above* by $`G(V)`$, and the pairing error is also only bounded above by it. A dichotomy would need a lower bound on the nesting gain in terms of the actual pair cost; $`[n]`$ versus $`X_{32}`$ shows the two are not comparable.
3. **Multi-regime decomposition.** On every test set at least one of {nesting, exact certificate} gives $`c\ge0.65`$ (last columns of the table), and the certificate alone always does. I have no proof in general: a union of a GCD-sparse part and a dense part defeats the naive split because $`k_{\mathrm{eff}}`$ does not localise and $`T`$ has cross terms.

**Bottom line for Target A.** `gain71`'s $`0.5355/k`$ stands. The route I would pursue is Conjecture A: a *distributional* bound for the exact functional of the one-sided scheme with free cutoff level. Proposition A3 identifies the only expensive pairs (near-tangent, reduced sum near $`2N`$), and the data say the total cost stays below 1 up to $`\mu\approx1.4`$. A proof at $`\mu=\tfrac54`$ would improve `gain71` to $`0.625/k`$ by Corollary A2.

---

# Part C. Lean-readiness notes

| Result | What a formalisation needs | Difficulty |
|---|---|---|
| Band law, Thm B1 | Already in the Wave 5B/6C style; `ZMod M`, units, one congruence manipulation | trivial |
| Thm B3 (a), (b) | Finite counting on `(ZMod M)ˣ` modulo $`\pm1`$; bijectivity of doubling for odd $`M`$; $`\lvert A\cup\delta^{-1}A\rvert=2\lvert A\rvert-\lvert A\cap\delta^{-1}A\rvert`$ | easy |
| Prop B2.1 (a), (b) | Pure interval arithmetic over $`\mathbb Q`$ on the explicit set; each step is a linear inequality (`linarith` after clearing denominators). The dyadic part needs only $`\mathcal D\subset(0,\frac12)`$ and the hypothesis $`s/N\notin\mathcal D`$ | easy |
| Prop B2.2 | Residues mod $`6`$ and mod $`2N+4`$; `omega` after writing $`N=3m`$ | easy |
| Thm B4, Cor B4.1 | Three-case cardinality bound plus weak duality (a finite double-sum exchange) | easy |
| Thm B5 | A finite unsatisfiability statement per $`(N,H,R)`$. Not checkable by `decide`. Recommended: re-derive via a SAT/cardinality encoding with a DRAT/LRAT proof and a verified checker; the instances are small ($`H\le127`$ variables, a few hundred to a few thousand band clauses). The upper bounds are explicit sets checkable by direct evaluation of the band law | medium (infrastructure) |
| Lemma A1.0, Thm A1 | Union bound on the circle, $`\sum_{q\mid v}\varphi(q)=v`$ (`Nat.sum_totient`) | easy |
| Lemma A2.0 | **Should be formalised first**: it generalises the package's inequality (2) from $`\sum vA_v=1`$ to an arbitrary cutoff. In the Lean package the truncation enters through `Truncation.lean`; the change is to carry $`m`$ instead of 1 in the direct-charge term | easy to medium, given the package |
| Cor A2, Thm A5, Cor A5.1 | Algebraic corollaries of inequalities already in the package; Thm A5 additionally needs the vanishing criterion for $`C_\lambda`$, a two-line inequality | easy, given the package |
| Prop A3 | Explicit evaluation of two finite sums of interval lengths | easy |
| Thm A4 | Exact rational evaluation of $`T`$ at specific $`(V,\mu,p,m)`$: `norm_num`-style but with large numerators. More valuable after a proof for all real $`(p,m)`$ | medium |


---

# Appendix S. Scripts (verbatim)

All scripts were run with Python 3 / Apple clang from one scratch directory (`g++ -O2 -std=c++17 -o hs hs.cpp`, `g++ -O2 -std=c++17 -o lp lp.cpp`). Scripts marked *exact* use only integers and `fractions.Fraction`; scripts marked *float* are exploratory and nothing is claimed from them except through an exact re-check.

### `core8.py` (exact: band-law counter, definition counter, exact $`p_N`$, the benchmark sets)

```python
# Wave 8C core tools (pure Python 3, exact integers / Fractions)
from fractions import Fraction as F
from math import gcd

def Kband(V, N, M):
    """number of strict witnesses b/M via the band law: units s with j*s not in V (mod M) for |j|<=floor(M/N)"""
    kap = M // N
    res = bytearray(M)
    for v in V: res[v % M] = 1
    if res[0]: return 0
    cnt = 0
    for s in range(1, M):
        if gcd(s, M) != 1: continue
        ok = True
        x = 0
        for j in range(1, kap + 1):
            x += s
            if x >= M: x -= M
            if res[x] or res[M - x]: ok = False; break
        if ok: cnt += 1
    return cnt

def Kdef(V, N, M):
    """definition: units b with N*dist(bv, MZ) > M for all v"""
    c = 0
    for b in range(1, M + 1):
        if gcd(b, M) != 1: continue
        if all(N * min((b * v) % M, M - (b * v) % M) > M for v in V): c += 1
    return c

def witness_units(V, N, M):
    kap = M // N
    res = bytearray(M)
    for v in V: res[v % M] = 1
    out = []
    if res[0]: return out
    for s in range(1, M):
        if gcd(s, M) != 1: continue
        if all(not res[(j * s) % M] and not res[(-j * s) % M] for j in range(1, kap + 1)): out.append(s)
    return out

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

def VKILL(N, C):
    """finite-N lift of Wave 7C f_KILL (reconstructed): S = U_{j>=1}(4^-j, 2*4^-j) u (2/3, C/4) u (C/2, 2); V = {v : v/N in S}"""
    C = F(C)
    V = set()
    for v in range(1, 2 * N):
        x = F(v, N)
        inD = False
        j = 1
        while F(1, 4 ** j) * N >= F(1, 2):
            if F(1, 4 ** j) < x < F(2, 4 ** j): inD = True
            j += 1
        if inD or F(2, 3) < x < C / 4 or C / 2 < x < 2: V.add(v)
    return sorted(V)

def V6pp(N):
    return sorted(set(v for v in range(1, 2*N+1) if gcd(v, 6) == 1) | set(v for v in range(N+1, 3*N+1) if v % 6 == 0))

W32 = [1,4,5,6,7,9,11,13,16,17,19,20,21,22,23,24,25,28,29,30,31,35,37,41,43,47,49,52,53,54,59,61]
E12a = [1,4,6,7,10,11,13,16,17,18,19,23]
```

### `t1.py` (exact: band law vs definition; `f_KILL`-lift census)

```python
from core8 import *
import random
rnd = random.Random(8)
mis = 0; n = 0
for it in range(300):
    N = rnd.randint(4, 14); H = rnd.randint(N, 4*N); V = rnd.sample(range(1, H+1), rnd.randint(2, min(H, N+2)))
    for M in range(1, 4*N):
        n += 1
        if Kband(V, N, M) != Kdef(V, N, M): mis += 1
print("Kband vs definition:", n, "checks,", mis, "mismatches")
for N, C in ((240, F(14,5)), (480, F(14,5)), (240, F(17,6))):
    V = VKILL(N, C); H = max(V)
    print("VKILL N=%d C=%s |V|=%d (model mass*N=%s) H=%d" % (N, C, len(V), (F(5,3)-C/4)*N, H))
    bands = {}
    for M in range(1, 3*N):
        k = Kband(V, N, M)
        if k:
            x = F(M, N)
            if M < N: key = 'B0 (0,1)'
            elif x <= C/2: key = 'B1low (1,C/2]'
            elif M < 2*N: key = 'B1high (C/2,2)'
            elif x <= C: key = 'B2blocked [2,C]'
            else: key = 'B2free (C,3)'
            d = bands.setdefault(key, [0, 0, None]); d[0] += 1; d[1] += k
            if d[2] is None: d[2] = (M, k)
    for key in sorted(bands): print("   ", key, "moduli with K>0:", bands[key][0], " total K:", bands[key][1], " first:", bands[key][2])
```

### `t2.py` (exact: census for the other benchmark sets; doubling identity)

```python
# Wave 8C: witness census by sub-band for the benchmark sets, and exact check of the Band-2 doubling identity.
import random, sys
from core8 import *
def phi(M): return sum(1 for s in range(1, M + 1) if gcd(s, M) == 1)
def census(name, V, N, exact=True):
    H = max(V); n = len(V)
    bands = [("B0  M<N", 1, N - 1), ("B1 low  N<=M<=H/2", N, min(H // 2, 2 * N - 1)), ("B1 high H/2<M<2N", max(N, H // 2 + 1), 2 * N - 1),
             ("B2 blocked 2N<=M<=H", 2 * N, min(H, 3 * N - 1)), ("B2 free  H<M<3N", max(2 * N, H + 1), 3 * N - 1)]
    p = miss_exact(V, N) if exact else None
    print("%s: N=%d |V|=%d H=%d  p_N=%s" % (name, N, n, H, ("%s (%.4e)" % (p, float(p))) if exact else "n/a"))
    for nm, lo, hi in bands:
        rows = [(M, Kband(V, N, M)) for M in range(lo, hi + 1)]
        pos = [(M, k) for M, k in rows if k]
        print("   %-22s moduli=%4d  with K>0: %4d  total K=%6d  first=%s" % (nm, len(rows), len(pos), sum(k for _, k in pos), pos[0] if pos else None))
if __name__ == "__main__":
    for N in (24, 48, 96):
        census("V6''", V6pp(N), N, exact=(N <= 48))
        census("V6'' cut <3N", [v for v in V6pp(N) if v < 3 * N], N, exact=(N <= 48))
        census("odds<2N", list(range(1, 2 * N, 2)), N, exact=(N <= 48))
        census("odds<2N minus {1}", list(range(3, 2 * N, 2)), N, exact=(N <= 48))
    census("W32", W32, 32); census("E12a", E12a, 12)
    # Band-2 doubling identity: odd M in [2N,3N), V subset of [1,M-1]:  K(M) = phi(M) - 4h + 2e
    rnd = random.Random(8); checks = bad = 0
    for N in range(3, 41):
        for M in range(2 * N, 3 * N):
            if M % 2 == 0: continue
            for t in range(12):
                V = [v for v in range(1, M) if rnd.random() < rnd.choice([0.05, 0.15, 0.3])]
                met = set(min(v, M - v) for v in V if gcd(v, M) == 1)
                h = len(met); e = sum(1 for x in met if min(2 * x % M, M - 2 * x % M) in met)
                checks += 1
                if Kband(V, N, M) != phi(M) - 4 * h + 2 * e or Kband(V, N, M) != Kdef(V, N, M): bad += 1
    print("doubling identity: checks=%d mismatches=%d" % (checks, bad))
```

### `hs.cpp` (exact: minimum hitting set by branch and bound (valid for $`H\le127`$))

```cpp
// Exact minimum hitting set for the band-law family (Wave 8C).
// Universe [1,H]; sets B(M,s) = {v<=H : v = j*s (mod M), |j|<=floor(M/N)}, 1<=M<=D, s unit mod M.
// V has no strict witness with denominator <=D  <=>  V hits every B(M,s).
// usage: hs N H D mode Q eps_num eps_den [ub] [forbid...]
//   mode 0: no forced elements; mode 1: force all v in ((2-eps)N, 2N) with gcd(v,Q)=1
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <set>
#include <algorithm>
#include <numeric>
using namespace std;
typedef unsigned __int128 u128;
static int N,H,D; static vector<u128> S; static int best; static u128 bestset; static long long nodes=0;
static inline int pc(u128 x){return __builtin_popcountll((unsigned long long)x)+__builtin_popcountll((unsigned long long)(x>>64));}
static inline int low(u128 x){unsigned long long a=(unsigned long long)x; if(a) return __builtin_ctzll(a); return 64+__builtin_ctzll((unsigned long long)(x>>64));}
static int lb(const vector<int>& un, u128 allowed){ // greedy disjoint packing
  int c=0; u128 used=0; 
  vector<pair<int,int>> o; o.reserve(un.size());
  for(int i:un){ o.push_back({pc(S[i]&allowed),i}); }
  sort(o.begin(),o.end());
  for(auto&pr:o){ u128 m=S[pr.second]&allowed; if(!(m&used)){c++; used|=m;} }
  return c;
}
static void rec(u128 chosen,int k,u128 allowed,vector<int> un){
  nodes++;
  // filter unhit
  vector<int> u2; u2.reserve(un.size());
  for(int i:un) if(!(S[i]&chosen)) u2.push_back(i);
  if(u2.empty()){ if(k<best){best=k;bestset=chosen;} return; }
  if(k+1>=best) return;
  // unit propagation / pick min-size set
  int bi=-1,bs=1000;
  for(int i:u2){ int c=pc(S[i]&allowed); if(c==0) return; if(c<bs){bs=c;bi=i; if(c==1)break;} }
  if(bs>1){ if(k+lb(u2,allowed)>=best) return; }
  u128 m=S[bi]&allowed; 
  // order candidates by number of unhit sets they hit (desc)
  vector<pair<int,int>> cand;
  u128 mm=m; while(mm){int e=low(mm); mm&=mm-1; int c=0; u128 b=((u128)1)<<e; for(int i:u2) if(S[i]&b) c++; cand.push_back({-c,e});}
  sort(cand.begin(),cand.end());
  u128 al=allowed;
  for(auto&pr:cand){ u128 b=((u128)1)<<pr.second; rec(chosen|b,k+1,al,u2); al&=~b; if(k+1>=best) return; }
}
int main(int argc,char**argv){
  N=atoi(argv[1]);H=atoi(argv[2]);D=atoi(argv[3]); int mode=atoi(argv[4]); int Q=atoi(argv[5]); int en=atoi(argv[6]), ed=atoi(argv[7]);
  int ub= argc>8? atoi(argv[8]) : H+1;
  set<pair<unsigned long long,unsigned long long>> seen; 
  for(int M=1;M<=D;M++){ int kap=M/N; for(int s=1;s<=max(1,M/2);s++){ if(std::gcd(s,M)!=1) continue; u128 m=0;
      for(int v=1;v<=H;v++){ bool in=false; for(int j=0;j<=kap&&!in;j++){ long long r=((long long)j*s)%M; if(v%M==r || v%M==(M-r)%M) in=true; } if(in) m|=((u128)1)<<v; }
      if(seen.insert({(unsigned long long)m,(unsigned long long)(m>>64)}).second) S.push_back(m); } }
  // remove supersets
  sort(S.begin(),S.end(),[](u128 a,u128 b){int x=pc(a),y=pc(b); return x<y || (x==y && a<b);});
  vector<u128> T; for(u128 m:S){ bool dom=false; for(u128 t:T) if((t&m)==t){dom=true;break;} if(!dom) T.push_back(m); }
  size_t before=S.size(); S=T;
  u128 forced=0; 
  if(mode>=1){ for(int v=1;v<=H;v++) if((long long)v*ed>(long long)(2*ed-en)*N && v<2*N && std::gcd(v,Q)==1){ bool pr=v>1; for(int d=2;d*d<=v;d++) if(v%d==0) pr=false; if(mode==1||pr) forced|=((u128)1)<<v; } }
  u128 allowed=0; for(int v=1;v<=H;v++) allowed|=((u128)1)<<v;
  for(int i=9;i<argc;i++){ allowed&=~(((u128)1)<<atoi(argv[i])); }
  vector<int> un(S.size()); iota(un.begin(),un.end(),0);
  best=ub; bestset=0;
  rec(forced,pc(forced),allowed,un);
  printf("N=%d H=%d D=%d mode=%d Q=%d eps=%d/%d sets=%zu(min %zu) forced=%d  MIN=%d%s nodes=%lld  V=",N,H,D,mode,Q,en,ed,before,S.size(),pc(forced),best,(best==ub?"(=ub, none found below)":""),nodes);
  for(int v=1;v<=H;v++) if(bestset&(((u128)1)<<v)) printf("%d ",v); printf("\n");
}
```

### `table.py` (driver for `hs`)

```python
import subprocess, sys, re, time
def run(N, H, D, mode, Q, en, ed, timeout=1500):
    try:
        out = subprocess.run(["./hs", str(N), str(H), str(D), str(mode), str(Q), str(en), str(ed)], capture_output=True, text=True, timeout=timeout).stdout
    except subprocess.TimeoutExpired:
        return None
    m = re.search(r"forced=(\d+)\s+MIN=(\d+).*nodes=(\d+)\s+V=(.*)", out)
    return int(m.group(1)), int(m.group(2)), int(m.group(3)), m.group(4).strip()
hn, hd = [int(x) for x in sys.argv[1].split("/")]
cases = [tuple(int(y) for y in x.split(",")) for x in sys.argv[2].split(";")]   # mode,Q,en,ed
Ns = range(int(sys.argv[3]), int(sys.argv[4]) + 1, int(sys.argv[5]))
for (mode, Q, en, ed) in cases:
    for N in Ns:
        H = hn * N // hd - (1 if hn * N % hd == 0 and len(sys.argv) > 6 else 0); D = 3 * N - 1
        t = time.time(); r = run(N, H, D, mode, Q, en, ed)
        if r is None: print("mode=%d Q=%d eps=%d/%d N=%d H=%d TIMEOUT" % (mode, Q, en, ed, N, H), flush=True); break
        print("mode=%d Q=%d eps=%d/%d N=%d H=%d |R|=%d min=%d min-N=%d nodes=%d %.1fs V=%s" % (mode, Q, en, ed, N, H, r[0], r[1], r[1] - N, r[2], time.time() - t, r[3]), flush=True)
```

### `drive.py` (driver for `hs` (small-$`N`$ details))

```python
import subprocess, sys, time, re
from core8 import *
def run(N, H, D, mode, Q, en, ed, timeout=600):
    t = time.time()
    try:
        out = subprocess.run(["./hs", str(N), str(H), str(D), str(mode), str(Q), str(en), str(ed)], capture_output=True, text=True, timeout=timeout).stdout
    except subprocess.TimeoutExpired:
        return None
    m = re.search(r"forced=(\d+)\s+MIN=(\d+).*V=(.*)", out)
    V = [int(x) for x in m.group(3).split()]
    return int(m.group(1)), int(m.group(2)), V, time.time() - t
Ns = [int(x) for x in sys.argv[1].split(",")]
Hmul = F(sys.argv[2]); Dmul = int(sys.argv[3])
for N in Ns:
    H = int(Hmul * N); D = Dmul * N - 1
    r = run(N, H, D, 0, 1, 1, 1)
    print("N=%d H=%d D=%d  free min=%s  (%.1fs)  p_N=%.2e  V=%s" % (N, H, D, r[1], r[3], float(miss_exact(r[2], N)), r[2]), flush=True)
    for mode, Q in ((1, 1), (1, 2), (1, 6), (2, 1)):
        for en, ed in ((1, 4), (1, 2), (1, 1)):
            r = run(N, H, D, mode, Q, en, ed)
            if r is None: print("   Q=%d eps=%d/%d TIMEOUT" % (Q, en, ed), flush=True); continue
            print("   mode=%d" % mode + " Q=%d eps=%d/%d |R|=%d  min=%d  excess over N-1: %d  (%.1fs) p_N=%.2e V=%s" % (Q, en, ed, r[0], r[1], r[1] - (N - 1), r[3], float(miss_exact(r[2], N)), r[2]), flush=True)
```

### `chk.py` (exact: $`p_N`$ and first witness modulus of a given set)

```python
import sys
from core8 import *
N = int(sys.argv[1]); V = [int(x) for x in sys.argv[2:]]
p = miss_exact(V, N); H = max(V)
first = None
for M in range(1, 8*H):
    k = Kband(V, N, M)
    if k: first = (M, k); break
print("N=%d |V|=%d H=%d p_N=%s (%.3e) first witness modulus: %s" % (N, len(V), H, p, float(p), first))
```

### `vt.py` (exact: independent re-verification of every reported minimizer)

```python
# Wave 8C: independent re-verification of every solver-reported minimiser (valid rows H<=127): contains the forced set, right size, K(M)=0 for all M<=3N-1.
import re, sys
from core8 import Kband
from math import gcd
def isprime(q): return q > 1 and all(q % d for d in range(2, int(q ** .5) + 1))
ok = bad = 0
for fn in sys.argv[1:]:
    for line in open(fn):
        m = re.match(r"mode=(\d) Q=(\d+) eps=(\d+)/(\d+) N=(\d+) H=(\d+) \|R\|=(\d+) min=(\d+) .* V=(.*)", line)
        if not m: continue
        mode, Q, en, ed, N, H, R, mn = [int(x) for x in m.groups()[:8]]; V = [int(x) for x in m.group(9).split()]
        if H > 127: continue
        forced = [v for v in range(1, H + 1) if v < 2 * N and v * ed > (2 * ed - en) * N and gcd(v, Q) == 1 and (mode == 1 or isprime(v))]
        good = len(forced) == R and set(forced) <= set(V) and len(V) == mn and max(V) <= H and all(Kband(V, N, M) == 0 for M in range(1, 3 * N))
        ok += good; bad += (not good)
print("minimiser re-verification: %d rows OK, %d rows BAD" % (ok, bad))
```

### `xval.py` (exact: brute force and independent solver cross-validation)

```python
# Wave 8C: independent cross-validation of the C++ hitting-set solver (hs) by (i) brute-force subset enumeration with Kband and
# (ii) an independent Python iterative-deepening DFS on Python-int masks (no packing bound).
import subprocess, re, sys, itertools
from core8 import *
def bandsets(N, H, D):
    S = set()
    for M in range(1, D + 1):
        kap = M // N
        for s in range(1, M):
            if gcd(s, M) != 1 and M > 1: continue
            m = 0
            for j in range(-kap, kap + 1):
                r = (j * s) % M
                for v in range(r if r else M, H + 1, M): m |= 1 << v
            S.add(m)
        if M == 1: S.add(sum(1 << v for v in range(1, H + 1)))
    return sorted(S)
def dfs(sets, k, chosen):
    for m in sets:
        if not (m & chosen): break
    else: return chosen
    if k == 0: return None
    best = None; bl = 999
    for m in sets:                      # branch on an unhit set of smallest size
        if not (m & chosen):
            c = bin(m).count("1")
            if c < bl: bl, best = c, m
    if bl == 0: return None
    x = best
    while x:
        b = x & -x; x ^= b
        r = dfs(sets, k - 1, chosen | b)
        if r is not None: return r
    return None
def pymin(N, H, D, forced):
    sets = bandsets(N, H, D); ch = sum(1 << v for v in forced)
    for k in range(0, H + 1):
        r = dfs(sets, k, ch)
        if r is not None: return len(forced) + k, [v for v in range(1, H + 1) if r >> v & 1]
def hs(N, H, D, mode, Q, en, ed):
    out = subprocess.run(["./hs", str(N), str(H), str(D), str(mode), str(Q), str(en), str(ed)], capture_output=True, text=True).stdout
    return int(re.search(r"MIN=(\d+)", out).group(1))
def brute(N, H, D):
    for k in range(0, H + 1):
        for V in itertools.combinations(range(1, H + 1), k):
            if all(Kband(V, N, M) == 0 for M in range(1, D + 1)): return k, V
if __name__ == "__main__":
    agree = tot = 0
    for N in (5, 6, 7, 8):
        H = 2 * N - 1; D = 3 * N - 1
        b = brute(N, H, D); h = hs(N, H, D, 0, 1, 1, 2); p = pymin(N, H, D, [])
        tot += 1; agree += (b[0] == h == p[0]); print("brute N=%d H=%d D=%d: brute=%d hs=%d py=%d  %s" % (N, H, D, b[0], h, p[0], b[1]))
    for N in range(8, 29, 2):
        for (Hn, Hd) in ((2, 1), (5, 2)):
            H = Hn * N // Hd - (1 if Hn * N % Hd == 0 and Hd == 1 else 0); D = 3 * N - 1
            if H > 64: continue
            for mode in (0, 1):
                forced = [v for v in range(1, H + 1) if 2 * v > 3 * N and v < 2 * N] if mode else []
                h = hs(N, H, D, mode, 1, 1, 2); p = pymin(N, H, D, forced)
                ok = all(Kband(p[1], N, M) == 0 for M in range(1, D + 1))
                tot += 1; agree += (h == p[0] and ok)
                print("N=%d H=%d mode=%d |R|=%d: hs=%d py=%d zero-K-check=%s" % (N, H, mode, len(forced), h, p[0], ok), flush=True)
    print("agreement: %d / %d" % (agree, tot))
```

### `lp.cpp` (float: dense simplex for the packing LP (its output is only used as a guess))

```cpp
// Packing LP:  max sum_j y_j  s.t.  sum_{j : v in B_j} y_j <= 1 for every row v,  y >= 0.   (dense tableau simplex, doubles)
// input: m n, then n lines: k r_1 ... r_k (rows of column j).  output: value, row duals x_v (m numbers), then nonzero y_j.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cmath>
using namespace std;
int main(){
  int m,n; if(scanf("%d %d",&m,&n)!=2) return 1;
  int W=n+m+1; vector<vector<double>> T(m+1, vector<double>(W,0.0));
  for(int j=0;j<n;j++){ int k; scanf("%d",&k); for(int i=0;i<k;i++){int r; scanf("%d",&r); T[r][j]=1.0;} T[m][j]=-1.0; }
  srand(12345);
  for(int i=0;i<m;i++){ T[i][n+i]=1.0; T[i][W-1]=1.0+1e-7*(rand()%1000)/1000.0; }
  vector<int> basis(m); for(int i=0;i<m;i++) basis[i]=n+i;
  long it=0;
  while(true){
    int e=-1; double best=-1e-9; for(int j=0;j<W-1;j++) if(T[m][j]<best){best=T[m][j];e=j;}
    if(e<0) break;
    int l=-1; double br=1e300; for(int i=0;i<m;i++) if(T[i][e]>1e-9){ double r=T[i][W-1]/T[i][e]; if(r<br-1e-12){br=r;l=i;} }
    if(l<0){ printf("UNBOUNDED\n"); return 1; }
    double pv=T[l][e]; for(int j=0;j<W;j++) T[l][j]/=pv;
    for(int i=0;i<=m;i++) if(i!=l){ double f=T[i][e]; if(fabs(f)>1e-12){ for(int j=0;j<W;j++) T[i][j]-=f*T[l][j]; } }
    basis[l]=e; if(++it>200000){ printf("ITERLIMIT\n"); return 1; }
  }
  printf("%.10f\n",T[m][W-1]);
  for(int i=0;i<m;i++) printf("%.10f ",T[m][n+i]); printf("\n");
  for(int i=0;i<m;i++) if(basis[i]<n && T[i][W-1]>1e-9) printf("%d %.10f\n",basis[i],T[i][W-1]);
}
```

### `lpdrive.py` (exact: rational primal/dual verification of the LP values)

```python
# LP relaxation of the band-law hitting-set problem with forced elements; exact verification of rounded primal/dual solutions.
import subprocess, sys
from fractions import Fraction as F
from math import gcd
def bandsets(N, H, D):
    S = set()
    for M in range(1, D + 1):
        kap = M // N
        for s in range(1, max(1, M // 2) + 1):
            if gcd(s, M) != 1: continue
            res = set()
            for j in range(0, kap + 1): res.add((j * s) % M); res.add((-j * s) % M)
            S.add(frozenset(v for v in range(1, H + 1) if v % M in res))
    S = sorted(S, key=len); out = []
    for b in S:
        if not any(t <= b for t in out): out.append(b)
    return out
def solve(N, H, D, forced, den=None):
    forced = set(forced)
    sets = [b for b in bandsets(N, H, D) if not (b & forced)]
    rows = [v for v in range(1, H + 1) if v not in forced]; idx = {v: i for i, v in enumerate(rows)}
    inp = "%d %d\n" % (len(rows), len(sets)) + "\n".join("%d %s" % (len(b), " ".join(str(idx[v]) for v in b)) for b in sets) + "\n"
    out = subprocess.run(["./lp"], input=inp, capture_output=True, text=True).stdout.split("\n")
    val = float(out[0]); x = [float(t) for t in out[1].split()]
    y = {}
    for line in out[2:]:
        if line.strip(): j, w = line.split(); y[int(j)] = float(w)
    return val, rows, sets, x, y
def certify(rows, sets, x, y, den=5040):
    # exact primal (upper bound on LP min) and dual (lower bound) after rounding to denominator den
    xr = {v: F(round(t * den), den) for v, t in zip(rows, x)}
    slack = min(sum(xr[v] for v in b) for b in sets)
    ub = sum(xr.values()) / slack if slack > 0 else None            # scaled primal is feasible
    yr = {j: F(round(w * den), den) for j, w in y.items()}
    load = {v: F(0) for v in rows}
    for j, w in yr.items():
        for v in sets[j]: load[v] += w
    mx = max(load.values()) if load else F(1)
    lb = sum(yr.values()) / max(mx, F(1))
    return lb, ub, xr, yr
if __name__ == "__main__":
    N = int(sys.argv[1]); H = int(sys.argv[2]); D = int(sys.argv[3]); forced = [int(t) for t in sys.argv[4:]]
    val, rows, sets, x, y = solve(N, H, D, forced)
    lb, ub, xr, yr = certify(rows, sets, x, y)
    print("N=%d H=%d D=%d forced=%d  LP(float)=%.6f  => total %.6f ; exact bracket for LP over unforced part: [%s, %s] = [%.5f, %.5f]" % (N, H, D, len(forced), val, val + len(forced), lb, ub, lb, ub if ub else -1))
    print(" primal x (nonzero):", " ".join("%d:%s" % (v, xr[v]) for v in rows if xr[v] > 0))
```

### `phi.py` (exact: pair functional (periodic count), $`m=1`$ and untruncated)

```python
# Exact pair functional of the one-sided ownership scheme (coprime-clearance README, inequality (2)), exact Fractions.
#   1 <= |U| + (mu-1) + p^{-1} int_U Y + Phi,   Phi = sum_{v != u} C_lambda(v,u),
#   C_lambda(v,u) = g * sum_{m>=1} | S_{a,b}(m g/(v u)) ∩ [0, A_v] |,  a = D/v, b = D/u, A_v = min(a, lam), sum_v v A_v = 1,
#   S_{a,b}(d) = { z in [0,a] : -z <= r, p z - b <= r <= p z },  r = d - (a+b)/2.
from fractions import Fraction as F
from math import gcd
def cutoff(V, D):
    # lam in [0, D/min V] with sum_v min(D, lam v) = 1   (requires mu = n D >= 1)
    V = sorted(V); n = len(V)
    # speeds v < D/lam are truncated (weight lam*v), others weight D
    for k in range(n + 1):          # k slowest truncated
        s = sum(V[:k]); rest = (n - k) * D
        if s == 0:
            if rest == 1: return F(D, 1) / V[0] if n else None
            continue
        lam = (1 - rest) / s
        if lam <= 0: continue
        lo = F(D) / V[k] if k < n else F(0)      # need lam >= D/V[k] (speed k untruncated) and lam <= D/V[k-1]
        hi = F(D) / V[k - 1]
        if lo <= lam <= hi: return lam
    return None
def seglen(a, b, d, p, Av):
    r = d - (a + b) / 2
    lo = max(F(0), -r, r / p); hi = min(Av, (r + b) / p)
    return hi - lo if hi > lo else F(0)
def Cpair(v, u, D, p, lam=None):
    a = F(D) / v; b = F(D) / u; g = gcd(v, u); P = v * u
    Av = a if lam is None else min(a, lam)
    tot = F(0); m = 1
    dmax = (a + b) / 2 + p * a
    while F(m * g, P) <= dmax:
        tot += seglen(a, b, F(m * g, P), p, Av); m += 1
    return g * tot
def Phi(V, mu, p, trunc=True):
    n = len(V); D = F(mu) / n
    lam = cutoff(V, D) if trunc else None
    return sum(Cpair(v, u, D, p, lam) for v in V for u in V if u != v), lam
if __name__ == "__main__":
    import random
    p = F(1, 4)
    for name, V in (("[n], n=40", list(range(1, 41))), ("primes<=173 (40)", [q for q in range(2, 174) if all(q % d for d in range(2, int(q**.5) + 1))][:40]),
                    ("g[N,2N]-type: 41..80", list(range(41, 81))), ("[n] n=80", list(range(1, 81))),
                    ("random 40 in [1,2000]", sorted(random.Random(1).sample(range(1, 2001), 40)))):
        for mu in (F(107, 100), F(13, 10), F(3, 2)):
            ph, lam = Phi(V, mu, p); ph0, _ = Phi(V, mu, p, False)
            print("%-24s mu=%.2f p=%.2f  Phi_trunc=%.4f  (mu-1)+Phi=%.4f  | untruncated Phi=%.4f" % (name, mu, p, ph, mu - 1 + ph, ph0))
```

### `phix.py` (exact: README-faithful and periodic pair functional at $`m=1`$)

```python
# Wave 8C: exact (Fraction) evaluation of the pair term of inequality (2) of the coprime-clearance README,
#   Phi_readme = sum_{v != u} C_lambda(v,u),  C_lambda(v,u) = sum_{0<=i<v} sum_{0<=j<=u} | S_{a,b}(j/u - i/v) ∩ [0,A_v] |   (d != 0),
# and of its periodic upper bound Phi_per (every displacement m g/(vu) counted g times; this is phi.py's Phi).
import sys
from fractions import Fraction as F
from math import gcd
from phi import cutoff, seglen
def Cpair2(v, u, D, p, lam):
    a = F(D) / v; b = F(D) / u; g = gcd(v, u); P = v * u; v1 = v // g; u1 = u // g
    Av = min(a, lam)
    per = F(0); rd = F(0); m = 1
    dmax = (a + b) / 2 + p * a
    inv = pow(u1, -1, v1) if v1 > 1 else 0
    while F(m * g, P) <= dmax:
        s = seglen(a, b, F(m * g, P), p, Av)
        if s > 0:
            per += g * s
            i0 = (-m * inv) % v1 if v1 > 1 else 0
            cnt = sum(1 for t in range(g) if (i0 + t * v1) * u + m * g <= P)      # i < v automatic; j = (m g + i u)/v <= u
            rd += cnt * s
        m += 1
    return rd, per
def Phi2(V, mu, p):
    n = len(V); D = F(mu) / n; lam = cutoff(V, D)
    rd = per = F(0)
    for v in V:
        for u in V:
            if u != v:
                x, y = Cpair2(v, u, D, p, lam); rd += x; per += y
    return rd, per, lam
SETS = {
 "X20": [2,3,4,5,6,7,8,10,23,27,29,31,52,53,54,55,56,57,58,59],
 "Y20": [1,2,3,4,5,6,7,8,10,27,29,31,52,53,54,55,56,57,58,59],
 "X32": [2,3,4,5,6,7,8,9,10,11,13,14,16,37,41,43,47,49,51,82,83,86,87,88,89,90,91,92,93,94,95,96],
 "[20]": list(range(1, 21)), "[32]": list(range(1, 33)),
 "P20": [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71],
 "Z16": [1,2,3,4,5,6,8,10,19,21,41,42,43,44,46,48],
 "Q16": [22,23,24,26,28,66,67,68,70,72,74,75,78,89,114,160],
 "R12": [1,7,8,9,10,11,24,26,27,43,75,112],
 "S20": [1,2,4,5,7,10,14,19,23,27,33,51,52,53,54,56,57,58,59,60],
 "W20": [6,9,12,13,14,15,16,17,19,21,22,46,50,81,87,93,106,171,174,196],
}
if __name__ == "__main__":
    names = sys.argv[1].split(","); mus = [F(x) for x in sys.argv[2].split(",")]; ps = [F(x) for x in sys.argv[3].split(",")]
    for nm in names:
        V = SETS[nm]
        for mu in mus:
            row = []
            for p in ps:
                if p > F(1, 2) or mu * (1 + p) >= 2: row.append("   --   "); continue
                rd, per, lam = Phi2(V, mu, p)
                row.append("%.4f/%.4f" % (mu - 1 + rd, mu - 1 + per))
            print("%-5s mu=%-6s (mu-1)+Phi_readme/(mu-1)+Phi_per at p=%s:  %s" % (nm, mu, ",".join(str(p) for p in ps), "  ".join(row)), flush=True)
```

### `phim.py` (exact: cutoff-level family $`T_p(V;\mu,m)`$)

```python
# Wave 8C: the cutoff-level family.  For any lam >= 0 put A_v = min(D/v, lam), m = sum_v v A_v in (0, mu]; the README argument gives
#   1 <= |U| + (mu - m) + p^{-1} int_U Y + sum_{v != u} C_lam(v,u)          (README: m = 1).
# Exact evaluation of T_p(V; mu, m) = (mu - m) + Phi^{(m)}_p(V; mu)  (periodic count, which equals the README count on all sets used here).
import sys
from fractions import Fraction as F
from phi import Cpair
from phix import SETS
def cutoff_m(V, D, m):
    V = sorted(V); n = len(V)
    if m >= n * D: return None                       # untruncated
    for k in range(1, n + 1):                        # k slowest speeds truncated: weight lam*v each, the rest weight D
        s = sum(V[:k]); rest = (n - k) * D
        lam = (m - rest) / s
        if lam <= 0: continue
        lo = F(D) / V[k] if k < n else F(0); hi = F(D) / V[k - 1]
        if lo <= lam <= hi: return lam
    raise ValueError
def T(V, mu, p, m):
    n = len(V); D = F(mu) / n; lam = cutoff_m(V, D, m)
    return mu - min(m, mu) + sum(Cpair(v, u, D, p, lam) for v in V for u in V if u != v)
if __name__ == "__main__":
    names = sys.argv[1].split(","); mus = [F(x) for x in sys.argv[2].split(",")]; ps = [F(x) for x in sys.argv[3].split(",")]; ms = [F(x) for x in sys.argv[4].split(",")]
    for nm in names:
        V = SETS[nm]
        for mu in mus:
            for p in ps:
                if p > F(1, 2) or mu * (1 + p) >= 2: continue
                row = ["%.4f" % T(V, mu, p, min(m, mu)) for m in ms if m <= mu] + ["%.4f" % T(V, mu, p, mu)]
                print("%-4s mu=%-6s p=%-7s T at m=%s,mu(untruncated): %s" % (nm, mu, p, ",".join(str(m) for m in ms if m <= mu), "  ".join(row)), flush=True)
```

### `phim5.py` (exact: README-faithful count for Theorem A4(b))

```python
# Wave 8C: Theorem A4(b) with the README-faithful index ranges (not the periodic upper bound), general cutoff level m.
from fractions import Fraction as F
from phix import SETS, Cpair2
from phim import cutoff_m
def T2(V, mu, p, m):
    n = len(V); D = F(mu) / n; lam = cutoff_m(V, D, m)
    if lam is None: lam = F(D) / min(V)              # untruncated: A_v = a_v
    rd = per = F(0)
    for v in V:
        for u in V:
            if u != v:
                x, y = Cpair2(v, u, D, p, lam); rd += x; per += y
    return mu - min(m, mu) + rd, mu - min(m, mu) + per
for nm, mu, ps in (("Q16", F(29, 20), "1/1000,1/20,1/10,1/4,7/20,3/8"), ("R12", F(29, 20), "1/1000,1/20,1/10,1/4,1/3,7/20"), ("R12", F(37, 25), "1/1000,1/20,1/10,1/4,1/3,7/20"), ("Q16", F(7, 5), "1/1000,1/20"), ("X32", F(7, 5), "1/4,7/20")):
    V = SETS[nm]; lo = None; cnt = 0; same = True
    for p in [F(x) for x in ps.split(",")]:
        for m in [F(x) for x in "2/5,3/5,4/5,1,11/10,6/5,13/10".split(",")] + [mu]:
            a, b = T2(V, mu, p, m); cnt += 1; same &= (a == b)
            if lo is None or a < lo[0]: lo = (a, p, m)
    print("%s mu=%s: %d grid points, README-count min T = %.6f at (p,m)=(%s,%s); README count == periodic count at every point: %s" % (nm, mu, cnt, lo[0], lo[1], lo[2], same), flush=True)
```

### `fin.py` (exact: $`k_{\mathrm{eff}}`$, $`G(V)`$, true gaps, grid-kernel values, Prop. B2.1/B2.2 checks)

```python
# Wave 8C: final exact side-checks (k_eff, Gal sum, true gaps, grid-kernel values, W32 / V6'' witnesses).
from fractions import Fraction as F
from math import gcd
from core8 import *
from phi import seglen, Cpair
from phix import SETS
def keff(V):
    V = sorted(V); vq = {}
    for v in V:
        for q in range(1, v + 1):
            if v % q == 0 and q not in vq: vq[q] = v
    ph = lambda q: sum(1 for a in range(1, q + 1) if gcd(a, q) == 1)
    return sum(F(ph(q), v) for q, v in vq.items())
def gal(V): return sum(F(gcd(u, v), max(u, v)) for u in V for v in V if u < v)
def gap(V):
    """exact max_t min_v ||v t||: candidates are crossing points t = a/(u+v), a/|u-v| and peaks a/(2v)"""
    dens = set(2 * v for v in V) | set(u + v for u in V for v in V if u < v) | set(v - u for u in V for v in V if u < v)
    best = F(0); bt = None
    for q in dens:
        for a in range(0, q // 2 + 1):
            t = F(a, q); m = min(abs(v * t - round(v * t)) for v in V)
            if m > best: best, bt = m, t
    return best, bt
def Gsum(a, b, y, p):
    tot = F(0); m = 1
    while F(m) / y <= (a + b) / 2 + p * a: tot += seglen(a, b, F(m) / y, p, a); m += 1
    return tot
def Kw(s, y, p): return (Gsum(F(1), s, y, p) + Gsum(s, F(1), y, p)) / (2 * s * y)
if __name__ == "__main__":
    SETS["Z16"] = [1,2,3,4,5,6,8,10,19,21,41,42,43,44,46,48]
    for nm in ("[20]", "P20", "X20", "X32", "Z16"):
        V = SETS[nm]; n = len(V); ke = keff(V); g, t = gap(V)
        print("%-5s n=%d k_eff=%s (%.4f)  n/(2k_eff)=%.4f  G(V)=%.3f  true gap = %s at t=%s  => gap*n = %.4f" % (nm, n, ke, float(ke), n / (2 * float(ke)), float(gal(V)), g, t, float(g * n)))
    for nm, V in (("[1000]", range(1, 1001)), ("(1000,2000]", range(1001, 2001))):
        ke = keff(V); print("%s: k_eff/k = %.5f" % (nm, float(ke) / len(V)))
    for p in (F(1, 20), F(1, 4), F(1, 2)):
        assert Kw(F(1), F(1), p) == 1
        best = max((Kw(F(i, 20), F(j, 20), p), F(i, 20), F(j, 20)) for i in range(1, 21) for j in range(4, 81))
        print("p=%s: K_w(1,1)=1 exactly; max of K_w on grid s in {1/20..1}, y in {4/20..4}: %s = %.4f at (s,y)=(%s,%s); continuum max (1+2p)/(2+2p) = %.4f" % (p, best[0], float(best[0]), best[1], best[2], float((1 + 2 * p) / (2 + 2 * p))))
    for m in (10, 100, 1000):
        D = F(1, m); p = F(1, 4)
        c = Cpair(m, m + 1, D, p) + Cpair(m + 1, m, D, p)
        print("pair (%d,%d), D=1/%d, p=1/4: [C(v,u)+C(u,v)]/(2 D^2) = %s = %.5f" % (m, m + 1, m, c / (2 * D * D), float(c / (2 * D * D))))
    print("W32 witness units: M=63:", witness_units(W32, 32, 63), " M=91:", witness_units(W32, 32, 91))
    cnt = 0
    for N in range(6, 3001, 3):
        M = 2 * N + 4; V = V6pp(N); res = set(v % M for v in V)
        assert gcd(3, M) == 1 and not (res & {0, 3, 6, M - 3, M - 6}); cnt += 1
        if N <= 60: assert 3 in witness_units(V, N, M)
    print("V6'' witness s=3 at M=2N+4 verified for all N = 0 mod 3, 6 <= N <= 3000: %d values" % cnt)
    import random
    rnd = random.Random(5); cnt = 0
    for N in (60, 96, 240, 480, 1000):
        for C in (F(27, 10), F(14, 5), F(17, 6), F(29, 10)):
            V = set(VKILL(N, C))
            def inD(x):
                j = 1
                while F(1, 4 ** j) * N >= F(1, 2):
                    if F(1, 4 ** j) < x < F(2, 4 ** j): return True
                    j += 1
                return False
            for M in range(N + 1, 3 * N):
                if M <= C * N / 2:
                    for s in range(1, M):
                        if s <= min(C * N / 2 - M, 2 * M - 2 * N, M - C * N / 4) and not inD(F(s, N)):
                            assert not ({s % M, (M - s) % M, 0} & set(v % M for v in V)) ; cnt += 1
                            break_ = False
                if 2 * N <= M <= min(3 * C * N / 4, C * N / 2 + F(2 * N, 3)):
                    for s in range(1, M):
                        if M - C * N / 2 <= s <= min(F(2 * N, 3), (M - C * N / 4) / 2):
                            assert not ({s, 2 * s, M - s, M - 2 * s} & V) and max(V) < M; cnt += 1
    print("Prop B2.1 (VKILL explicit witness families): %d (M,s) instances verified, 0 failures" % cnt)
```

### `phisearch.py` (float: hill-climb for $`\Phi^{(1)}_p`$)

```python
# float hill-climb: maximise the truncated one-sided pair functional Phi over n-sets of speeds (exploration only; winners re-checked exactly)
import random, sys
from math import gcd
def cutoff(V, D):
    V = sorted(V); n = len(V)
    for k in range(1, n + 1):
        s = sum(V[:k]); rest = (n - k) * D
        lam = (1 - rest) / s
        if lam <= 0: continue
        lo = D / V[k] if k < n else 0.0; hi = D / V[k - 1]
        if lo - 1e-15 <= lam <= hi + 1e-15: return lam
    return D / V[0]
def Cpair(v, u, D, p, lam):
    a = D / v; b = D / u; g = gcd(v, u); P = v * u
    Av = min(a, lam); tot = 0.0; m = 1; dmax = (a + b) / 2 + p * a; step = g / P
    d = step
    while d <= dmax:
        r = d - (a + b) / 2
        lo = max(0.0, -r, r / p); hi = min(Av, (r + b) / p)
        if hi > lo: tot += hi - lo
        m += 1; d = m * step
    return g * tot
def Phi(V, mu, p):
    n = len(V); D = mu / n; lam = cutoff(V, D)
    return sum(Cpair(v, u, D, p, lam) for v in V for u in V if u != v)
if __name__ == "__main__":
    n = int(sys.argv[1]); Hmax = int(sys.argv[2]); mu = float(sys.argv[3]); p = float(sys.argv[4]); seeds = int(sys.argv[5])
    best = (0, None)
    for seed in range(seeds):
        rnd = random.Random(seed)
        V = sorted(rnd.sample(range(1, Hmax + 1), n)); cur = Phi(V, mu, p)
        stall = 0
        while stall < 400:
            W = list(V); i = rnd.randrange(n)
            if rnd.random() < 0.5: x = rnd.randint(1, Hmax)
            else: x = max(1, min(Hmax, V[rnd.randrange(n)] * rnd.choice([1, 2, 3]) // rnd.choice([1, 2, 3]) + rnd.randint(-2, 2)))
            if x in W: stall += 1; continue
            W[i] = x; W.sort(); val = Phi(W, mu, p)
            if val > cur + 1e-12: V, cur, stall = W, val, 0
            else: stall += 1
        if cur > best[0]: best = (cur, V)
        print("seed %d: Phi=%.4f  V=%s" % (seed, cur, V), flush=True)
    print("BEST n=%d Hmax=%d mu=%.3f p=%.2f: Phi=%.4f (mu-1+Phi=%.4f) V=%s" % (n, Hmax, mu, p, best[0], mu - 1 + best[0], best[1]))
```

### `phimin.py` (float: hill-climb for $`\min_pT_p(\cdot,1)`$)

```python
# Wave 8C: float hill-climb maximising  min_p [(mu-1) + Phi_p(V; mu)]  over n-subsets of [1,Hmax]  (exploration; winners re-checked exactly by phix.py)
import random, sys
from phisearch import Phi
PG = [0.01, 0.05, 0.15, 0.3, 0.45]
def obj(V, mu):
    best = 9.0
    for p in PG:
        if mu * (1 + p) >= 2: continue
        val = mu - 1 + Phi(V, mu, p)
        if val < best: best = val
        if best < obj.cut: break
    return best
obj.cut = -1.0
if __name__ == "__main__":
    n = int(sys.argv[1]); Hmax = int(sys.argv[2]); mu = float(sys.argv[3]); seeds = int(sys.argv[4])
    top = (0, None)
    for seed in range(seeds):
        rnd = random.Random(100 + seed)
        V = sorted(rnd.sample(range(1, Hmax + 1), n)); obj.cut = -1.0; cur = obj(V, mu); stall = 0
        while stall < 250:
            W = list(V); i = rnd.randrange(n)
            if rnd.random() < 0.5: x = rnd.randint(1, Hmax)
            else: x = max(1, min(Hmax, V[rnd.randrange(n)] * rnd.choice([1, 2, 3]) // rnd.choice([1, 2, 3]) + rnd.randint(-2, 2)))
            if x in W: stall += 1; continue
            W[i] = x; W.sort(); obj.cut = cur; val = obj(W, mu)
            if val > cur + 1e-12: V, cur, stall = W, val, 0
            else: stall += 1
        if cur > top[0]: top = (cur, V)
        print("seed %d: minp=%.4f V=%s" % (seed, cur, V), flush=True)
    print("BESTMIN n=%d Hmax=%d mu=%.3f: min_p[(mu-1)+Phi_p]=%.4f V=%s" % (n, Hmax, mu, top[0], top[1]))
```

### `phimm.py` (float: hill-climb for $`\min_{p,m}T`$)

```python
# Wave 8C: float hill-climb maximising the two-parameter certificate value  min_{p,m} [(mu - m) + Phi^{(m)}_p(V; mu)]  (exploration only).
import random, sys
from phisearch import Cpair
def cutoff_m(V, D, m):
    n = len(V)
    if m >= n * D - 1e-12: return D / V[0]
    for k in range(1, n + 1):
        s = sum(V[:k]); rest = (n - k) * D
        lam = (m - rest) / s
        if lam <= 0: continue
        lo = D / V[k] if k < n else 0.0; hi = D / V[k - 1]
        if lo - 1e-15 <= lam <= hi + 1e-15: return lam
    return D / V[0]
def T(V, mu, p, m):
    n = len(V); D = mu / n; lam = cutoff_m(V, D, m)
    return mu - min(m, mu) + sum(Cpair(v, u, D, p, lam) for v in V for u in V if u != v)
def obj(V, mu, cut):
    pmax = min(0.5, 2 / mu - 1)
    best = 9.0
    for p in (0.9 * pmax, 0.25, 0.1, 0.01):
        for m in (mu, 1.2, 1.0, 0.8):
            val = T(V, mu, p, m)
            if val < best:
                best = val
                if best < cut: return best
    return best
if __name__ == "__main__":
    n = int(sys.argv[1]); Hmax = int(sys.argv[2]); mu = float(sys.argv[3]); seeds = int(sys.argv[4])
    top = (0, None)
    for seed in range(seeds):
        rnd = random.Random(200 + seed)
        V = sorted(rnd.sample(range(1, Hmax + 1), n)); cur = obj(V, mu, -1.0); stall = 0
        while stall < 250:
            W = list(V); i = rnd.randrange(n)
            if rnd.random() < 0.5: x = rnd.randint(1, Hmax)
            else: x = max(1, min(Hmax, V[rnd.randrange(n)] * rnd.choice([1, 2, 3]) // rnd.choice([1, 2, 3]) + rnd.randint(-2, 2)))
            if x in W: stall += 1; continue
            W[i] = x; W.sort(); val = obj(W, mu, cur)
            if val > cur + 1e-12: V, cur, stall = W, val, 0
            else: stall += 1
        if cur > top[0]: top = (cur, V)
        print("seed %d: min_{p,m} T=%.4f V=%s" % (seed, cur, V), flush=True)
    print("BEST2 n=%d Hmax=%d mu=%.3f: min_{p,m} T=%.4f V=%s" % (n, Hmax, mu, top[0], top[1]))
```

### `phiscan.py` (float: intervals and composite families)

```python
from phisearch import Phi
import random
n = 60
for mu, p in ((1.3, 0.25), (1.2, 0.25), (1.2, 0.5), (1.071, 0.5)):
    N = n / mu; res = []
    for A10 in range(0, 61, 3):
        A = max(1, int(A10 / 10 * N)); V = list(range(A, A + n)); res.append((Phi(V, mu, p), A))
    best = max(res)
    print("intervals [A,A+n), n=%d mu=%.3f p=%.2f: max Phi=%.4f at A=%d (A/N=%.2f); need Phi < 2-mu=%.3f; all: %s" % (n, mu, p, best[0], best[1], best[1] / N, 2 - mu, " ".join("%.2f" % r[0] for r in res)))
# structured composite families at mu=1.3, p=.25
mu, p = 1.3, 0.25; N = n / mu
fam = {}
fam["evens-ish 2*[A..]"] = [2 * a for a in range(int(N), int(N) + n)]
fam["two dilates 2,3 of [N/2..]"] = sorted(set([2 * a for a in range(int(.6 * N), int(.6 * N) + n // 2)] + [3 * a for a in range(int(.6 * N), int(.6 * N) + n // 2 + 5)]))[:n]
fam["multiples of 6 + odd"] = sorted([6 * a for a in range(int(N / 3), int(N / 3) + n // 2)] + [a for a in range(int(N), int(3 * N)) if a % 6 in (1, 5)][:n - n // 2])
fam["smooth: 2^a3^b5^c7^d"] = sorted(x for x in range(1, 100000) if (lambda y: [y := y // q if 0 else y for q in ()] or 1)(x) and all(False for _ in ()))[:0]
sm = []
x = 1
for x in range(1, 20000):
    y = x
    for q in (2, 3, 5, 7):
        while y % q == 0: y //= q
    if y == 1: sm.append(x)
fam["smooth: 2^a3^b5^c7^d"] = sm[:n]
fam["[N,2N] cap odd + [N/2,N]"] = sorted(set([a for a in range(int(N), int(2 * N)) if a % 2] + list(range(int(N / 2), int(N)))))[:n]
rnd = random.Random(5)
fam["random in [N,3N]"] = sorted(rnd.sample(range(int(N), int(3 * N)), n))
fam["random in [1,2N]"] = sorted(rnd.sample(range(1, int(2 * N)), n))
for name, V in fam.items():
    if len(V) < n: print(name, "size", len(V)); continue
    print("%-28s n=%d mu=%.2f p=%.2f Phi=%.4f" % (name, len(V), mu, p, Phi(V, mu, p)))
```

---

# Appendix R. Raw outputs

Long minimizer lists are reproduced in full so that every row can be re-checked with `vt.py`. Solver rows with $`H>127`$ were removed (overflow, invalid).

### `t1.py` (band law vs definition; `f_KILL`-lift census)

```text
Kband vs definition: 10584 checks, 0 mismatches
VKILL N=240 C=14/5 |V|=228 (model mass*N=232) H=479
    B0 (0,1) moduli with K>0: 2  total K: 112  first: (160, 64)
    B1low (1,C/2] moduli with K>0: 96  total K: 2168  first: (241, 2)
    B2blocked [2,C] moduli with K>0: 188  total K: 3522  first: (480, 4)
    B2free (C,3) moduli with K>0: 26  total K: 104  first: (673, 6)
VKILL N=480 C=14/5 |V|=459 (model mass*N=464) H=959
    B0 (0,1) moduli with K>0: 2  total K: 224  first: (320, 128)
    B1low (1,C/2] moduli with K>0: 192  total K: 9114  first: (481, 2)
    B2blocked [2,C] moduli with K>0: 381  total K: 14126  first: (960, 12)
    B2free (C,3) moduli with K>0: 51  total K: 252  first: (1346, 2)
VKILL N=240 C=17/6 |V|=226 (model mass*N=230) H=479
    B0 (0,1) moduli with K>0: 2  total K: 128  first: (160, 64)
    B1low (1,C/2] moduli with K>0: 100  total K: 2450  first: (241, 2)
    B2blocked [2,C] moduli with K>0: 198  total K: 3930  first: (480, 6)
    B2free (C,3) moduli with K>0: 21  total K: 82  first: (682, 2)
```

### `t2.py` (census; doubling identity)

```text
V6'': N=24 |V|=24 H=72  p_N=27534373626398239/358478253816772320 (7.6809e-02)
   B0  M<N                moduli=  23  with K>0:    0  total K=     0  first=None
   B1 low  N<=M<=H/2      moduli=  13  with K>0:    0  total K=     0  first=None
   B1 high H/2<M<2N       moduli=  11  with K>0:    0  total K=     0  first=None
   B2 blocked 2N<=M<=H    moduli=  24  with K>0:   17  total K=   110  first=(52, 2)
   B2 free  H<M<3N        moduli=   0  with K>0:    0  total K=     0  first=None
V6'' cut <3N: N=24 |V|=23 H=66  p_N=27534373626398239/358478253816772320 (7.6809e-02)
   B0  M<N                moduli=  23  with K>0:    0  total K=     0  first=None
   B1 low  N<=M<=H/2      moduli=  10  with K>0:    0  total K=     0  first=None
   B1 high H/2<M<2N       moduli=  14  with K>0:    0  total K=     0  first=None
   B2 blocked 2N<=M<=H    moduli=  19  with K>0:   12  total K=    62  first=(52, 2)
   B2 free  H<M<3N        moduli=   5  with K>0:    5  total K=    48  first=(67, 14)
odds<2N: N=24 |V|=24 H=47  p_N=491990359552177/4469517870477660 (1.1008e-01)
   B0  M<N                moduli=  23  with K>0:   11  total K=    55  first=(2, 1)
   B1 low  N<=M<=H/2      moduli=   0  with K>0:    0  total K=     0  first=None
   B1 high H/2<M<2N       moduli=  24  with K>0:    0  total K=     0  first=None
   B2 blocked 2N<=M<=H    moduli=   0  with K>0:    0  total K=     0  first=None
   B2 free  H<M<3N        moduli=  24  with K>0:   10  total K=    56  first=(53, 2)
odds<2N minus {1}: N=24 |V|=23 H=47  p_N=550104658104487/4469517870477660 (1.2308e-01)
   B0  M<N                moduli=  23  with K>0:   11  total K=    55  first=(2, 1)
   B1 low  N<=M<=H/2      moduli=   0  with K>0:    0  total K=     0  first=None
   B1 high H/2<M<2N       moduli=  24  with K>0:    0  total K=     0  first=None
   B2 blocked 2N<=M<=H    moduli=   0  with K>0:    0  total K=     0  first=None
   B2 free  H<M<3N        moduli=  24  with K>0:   22  total K=   100  first=(50, 2)
V6'': N=48 |V|=48 H=144  p_N=78243380270061742294214923847351063/1030489971248013555992074920523405440 (7.5928e-02)
   B0  M<N                moduli=  47  with K>0:    0  total K=     0  first=None
   B1 low  N<=M<=H/2      moduli=  25  with K>0:    0  total K=     0  first=None
   B1 high H/2<M<2N       moduli=  23  with K>0:    0  total K=     0  first=None
   B2 blocked 2N<=M<=H    moduli=  48  with K>0:   37  total K=   450  first=(100, 2)
   B2 free  H<M<3N        moduli=   0  with K>0:    0  total K=     0  first=None
V6'' cut <3N: N=48 |V|=47 H=138  p_N=78243380270061742294214923847351063/1030489971248013555992074920523405440 (7.5928e-02)
   B0  M<N                moduli=  47  with K>0:    0  total K=     0  first=None
   B1 low  N<=M<=H/2      moduli=  22  with K>0:    0  total K=     0  first=None
   B1 high H/2<M<2N       moduli=  26  with K>0:    0  total K=     0  first=None
   B2 blocked 2N<=M<=H    moduli=  43  with K>0:   32  total K=   352  first=(100, 2)
   B2 free  H<M<3N        moduli=   5  with K>0:    5  total K=    98  first=(139, 34)
odds<2N: N=48 |V|=48 H=95  p_N=6337431500214337551688225879/56829919549735860172498992600 (1.1152e-01)
   B0  M<N                moduli=  47  with K>0:   23  total K=   227  first=(2, 1)
   B1 low  N<=M<=H/2      moduli=   0  with K>0:    0  total K=     0  first=None
   B1 high H/2<M<2N       moduli=  48  with K>0:    0  total K=     0  first=None
   B2 blocked 2N<=M<=H    moduli=   0  with K>0:    0  total K=     0  first=None
   B2 free  H<M<3N        moduli=  48  with K>0:   22  total K=   232  first=(101, 2)
odds<2N minus {1}: N=48 |V|=47 H=95  p_N=6719621017654081640567605069/56829919549735860172498992600 (1.1824e-01)
   B0  M<N                moduli=  47  with K>0:   23  total K=   227  first=(2, 1)
   B1 low  N<=M<=H/2      moduli=   0  with K>0:    0  total K=     0  first=None
   B1 high H/2<M<2N       moduli=  48  with K>0:    0  total K=     0  first=None
   B2 blocked 2N<=M<=H    moduli=   0  with K>0:    0  total K=     0  first=None
   B2 free  H<M<3N        moduli=  48  with K>0:   46  total K=   324  first=(98, 2)
V6'': N=96 |V|=96 H=288  p_N=n/a
   B0  M<N                moduli=  95  with K>0:    0  total K=     0  first=None
   B1 low  N<=M<=H/2      moduli=  49  with K>0:    0  total K=     0  first=None
   B1 high H/2<M<2N       moduli=  47  with K>0:    0  total K=     0  first=None
   B2 blocked 2N<=M<=H    moduli=  96  with K>0:   77  total K=  1756  first=(196, 2)
   B2 free  H<M<3N        moduli=   0  with K>0:    0  total K=     0  first=None
V6'' cut <3N: N=96 |V|=95 H=282  p_N=n/a
   B0  M<N                moduli=  95  with K>0:    0  total K=     0  first=None
   B1 low  N<=M<=H/2      moduli=  46  with K>0:    0  total K=     0  first=None
   B1 high H/2<M<2N       moduli=  50  with K>0:    0  total K=     0  first=None
   B2 blocked 2N<=M<=H    moduli=  91  with K>0:   72  total K=  1564  first=(196, 2)
   B2 free  H<M<3N        moduli=   5  with K>0:    5  total K=   192  first=(283, 74)
odds<2N: N=96 |V|=96 H=191  p_N=n/a
   B0  M<N                moduli=  95  with K>0:   47  total K=   923  first=(2, 1)
   B1 low  N<=M<=H/2      moduli=   0  with K>0:    0  total K=     0  first=None
   B1 high H/2<M<2N       moduli=  96  with K>0:    0  total K=     0  first=None
   B2 blocked 2N<=M<=H    moduli=   0  with K>0:    0  total K=     0  first=None
   B2 free  H<M<3N        moduli=  96  with K>0:   46  total K=   928  first=(197, 2)
odds<2N minus {1}: N=96 |V|=95 H=191  p_N=n/a
   B0  M<N                moduli=  95  with K>0:   47  total K=   923  first=(2, 1)
   B1 low  N<=M<=H/2      moduli=   0  with K>0:    0  total K=     0  first=None
   B1 high H/2<M<2N       moduli=  96  with K>0:    0  total K=     0  first=None
   B2 blocked 2N<=M<=H    moduli=   0  with K>0:    0  total K=     0  first=None
   B2 free  H<M<3N        moduli=  96  with K>0:   94  total K=  1116  first=(194, 2)
W32: N=32 |V|=32 H=61  p_N=2879/12019968 (2.3952e-04)
   B0  M<N                moduli=  31  with K>0:    0  total K=     0  first=None
   B1 low  N<=M<=H/2      moduli=   0  with K>0:    0  total K=     0  first=None
   B1 high H/2<M<2N       moduli=  32  with K>0:    1  total K=     2  first=(63, 2)
   B2 blocked 2N<=M<=H    moduli=   0  with K>0:    0  total K=     0  first=None
   B2 free  H<M<3N        moduli=  32  with K>0:    1  total K=     2  first=(91, 2)
E12a: N=12 |V|=12 H=23  p_N=0 (0.0000e+00)
   B0  M<N                moduli=  11  with K>0:    0  total K=     0  first=None
   B1 low  N<=M<=H/2      moduli=   0  with K>0:    0  total K=     0  first=None
   B1 high H/2<M<2N       moduli=  12  with K>0:    0  total K=     0  first=None
   B2 blocked 2N<=M<=H    moduli=   0  with K>0:    0  total K=     0  first=None
   B2 free  H<M<3N        moduli=  12  with K>0:    0  total K=     0  first=None
doubling identity: checks=4788 mismatches=0
```

### `fin.py`

```text
[20]  n=20 k_eff=60492571/4849845 (12.4731)  n/(2k_eff)=0.8017  G(V)=26.797  true gap = 1/21 at t=1/21  => gap*n = 0.9524
P20   n=20 k_eff=5232685201594795649480756921/278970415063349480483707695 (18.7571)  n/(2k_eff)=0.5331  G(V)=6.172  true gap = 1/4 at t=1/4  => gap*n = 5.0000
X20   n=20 k_eff=1125682560609697/73782665016060 (15.2567)  n/(2k_eff)=0.6554  G(V)=12.553  true gap = 4/25 at t=2/25  => gap*n = 3.2000
X32   n=32 k_eff=103236716263010848869811/4192791529828787119080 (24.6224)  n/(2k_eff)=0.6498  G(V)=22.872  true gap = 13/137 at t=7/137  => gap*n = 3.0365
Z16   n=16 k_eff=13645577963/1186463740 (11.5010)  n/(2k_eff)=0.6956  G(V)=11.821  true gap = 1/9 at t=1/9  => gap*n = 1.7778
[1000]: k_eff/k = 0.60816
(1000,2000]: k_eff/k = 0.82397
p=1/20: K_w(1,1)=1 exactly; max of K_w on grid s in {1/20..1}, y in {4/20..4}: 1895/361 = 5.2493 at (s,y)=(1/20,19/10); continuum max (1+2p)/(2+2p) = 0.5238
p=1/4: K_w(1,1)=1 exactly; max of K_w on grid s in {1/20..1}, y in {4/20..4}: 25/16 = 1.5625 at (s,y)=(1/4,8/5); continuum max (1+2p)/(2+2p) = 0.6000
p=1/2: K_w(1,1)=1 exactly; max of K_w on grid s in {1/20..1}, y in {4/20..4}: 185/169 = 1.0947 at (s,y)=(1/2,13/10); continuum max (1+2p)/(2+2p) = 0.6667
pair (10,11), D=1/10, p=1/4: [C(v,u)+C(u,v)]/(2 D^2) = 10/11 = 0.90909
pair (100,101), D=1/100, p=1/4: [C(v,u)+C(u,v)]/(2 D^2) = 100/101 = 0.99010
pair (1000,1001), D=1/1000, p=1/4: [C(v,u)+C(u,v)]/(2 D^2) = 1000/1001 = 0.99900
W32 witness units: M=63: [8, 55]  M=91: [18, 73]
V6'' witness s=3 at M=2N+4 verified for all N = 0 mod 3, 6 <= N <= 3000: 999 values
Prop B2.1 (VKILL explicit witness families): 171907 (M,s) instances verified, 0 failures
Q16 n=16 n/(2k_eff)=0.5721 G/n=0.291 true gap=53/249 at t=5/249 gap*n=3.4056
R12 n=12 n/(2k_eff)=0.5847 G/n=0.347 true gap=23/123 at t=58/123 gap*n=2.2439
```

### `xval.py` (the Python solver was stopped after N=22; all completed rows are shown)

```text
brute N=5 H=9 D=14: brute=4 hs=4 py=4  (1, 2, 3, 4)
brute N=6 H=11 D=17: brute=5 hs=5 py=5  (1, 2, 3, 4, 5)
brute N=7 H=13 D=20: brute=6 hs=6 py=6  (1, 2, 3, 4, 5, 6)
brute N=8 H=15 D=23: brute=7 hs=7 py=7  (1, 2, 3, 4, 5, 6, 7)
N=8 H=15 mode=0 |R|=0: hs=7 py=7 zero-K-check=True
N=8 H=15 mode=1 |R|=3: hs=8 py=8 zero-K-check=True
N=8 H=20 mode=0 |R|=0: hs=7 py=7 zero-K-check=True
N=8 H=20 mode=1 |R|=3: hs=8 py=8 zero-K-check=True
N=10 H=19 mode=0 |R|=0: hs=9 py=9 zero-K-check=True
N=10 H=19 mode=1 |R|=4: hs=10 py=10 zero-K-check=True
N=10 H=25 mode=0 |R|=0: hs=9 py=9 zero-K-check=True
N=10 H=25 mode=1 |R|=4: hs=9 py=9 zero-K-check=True
N=12 H=23 mode=0 |R|=0: hs=11 py=11 zero-K-check=True
N=12 H=23 mode=1 |R|=5: hs=12 py=12 zero-K-check=True
N=12 H=30 mode=0 |R|=0: hs=11 py=11 zero-K-check=True
N=12 H=30 mode=1 |R|=5: hs=12 py=12 zero-K-check=True
N=14 H=27 mode=0 |R|=0: hs=13 py=13 zero-K-check=True
N=14 H=27 mode=1 |R|=6: hs=14 py=14 zero-K-check=True
N=14 H=35 mode=0 |R|=0: hs=13 py=13 zero-K-check=True
N=14 H=35 mode=1 |R|=6: hs=14 py=14 zero-K-check=True
N=16 H=31 mode=0 |R|=0: hs=15 py=15 zero-K-check=True
N=16 H=31 mode=1 |R|=7: hs=17 py=17 zero-K-check=True
N=16 H=40 mode=0 |R|=0: hs=15 py=15 zero-K-check=True
N=16 H=40 mode=1 |R|=7: hs=17 py=17 zero-K-check=True
N=18 H=35 mode=0 |R|=0: hs=17 py=17 zero-K-check=True
N=18 H=35 mode=1 |R|=8: hs=19 py=19 zero-K-check=True
N=18 H=45 mode=0 |R|=0: hs=17 py=17 zero-K-check=True
N=18 H=45 mode=1 |R|=8: hs=19 py=19 zero-K-check=True
N=20 H=39 mode=0 |R|=0: hs=19 py=19 zero-K-check=True
N=20 H=39 mode=1 |R|=9: hs=22 py=22 zero-K-check=True
N=20 H=50 mode=0 |R|=0: hs=19 py=19 zero-K-check=True
N=20 H=50 mode=1 |R|=9: hs=21 py=21 zero-K-check=True
N=22 H=43 mode=0 |R|=0: hs=21 py=21 zero-K-check=True
N=22 H=43 mode=1 |R|=10: hs=23 py=23 zero-K-check=True
```

### `vt.py`

```text
minimiser re-verification: 120 rows OK, 0 rows BAD
```

### `lpdrive.py N 2N-1 3N-1` for N=12,16,20,24,28 and `lpdrive.py 16 31 47 25 27 29 31`

```text
N=12 H=23 D=35 forced=0  LP(float)=9.400000  => total 9.400000 ; exact bracket for LP over unforced part: [47/5, 47/5] = [9.40000, 9.40000]
 primal x (nonzero): 1:2/5 2:3/5 3:2/5 4:3/5 5:2/5 6:3/5 7:2/5 8:3/5 9:2/5 10:3/5 11:2/5 12:2/5 13:1/5 14:2/5 15:1/5 16:2/5 17:1/5 18:3/5 19:1/5 20:2/5 21:1/5 22:3/5 23:1/5
N=16 H=31 D=47 forced=0  LP(float)=12.750001  => total 12.750001 ; exact bracket for LP over unforced part: [51/4, 51/4] = [12.75000, 12.75000]
 primal x (nonzero): 1:1/2 2:1/2 3:1/2 4:1/2 5:1/2 6:1/2 7:1/2 8:1/2 9:1/2 10:1/2 11:1/2 12:3/4 13:1/2 14:1/2 15:3/4 16:1/4 17:1/4 18:1/4 19:1/4 20:1/4 21:1/4 22:1/2 23:1/4 24:1/4 25:1/4 26:1/2 27:1/4 28:1/2 29:1/4 30:1/4 31:1/4
N=20 H=39 D=59 forced=0  LP(float)=16.000001  => total 16.000001 ; exact bracket for LP over unforced part: [16, 16] = [16.00000, 16.00000]
 primal x (nonzero): 1:1/2 2:1/2 3:1/2 4:1/2 5:1/2 6:1/2 7:1/2 8:1/2 9:1/2 10:1/2 11:1/2 12:1/2 13:1/2 14:1/2 15:3/4 16:1/2 17:3/4 18:3/4 19:1/2 20:1/4 21:1/4 22:1/4 23:1/4 24:1/4 25:1/4 26:1/4 27:1/4 28:1/2 29:1/4 30:1/4 31:1/4 32:1/2 33:1/4 34:1/4 35:1/4 36:1/4 37:1/4 38:1/2 39:1/4
N=24 H=47 D=71 forced=0  LP(float)=19.400001  => total 19.400001 ; exact bracket for LP over unforced part: [97777/5041, 97/5] = [19.39635, 19.40000]
 primal x (nonzero): 1:2/5 2:3/5 3:2/5 4:3/5 5:2/5 6:3/5 7:2/5 8:3/5 9:2/5 10:3/5 11:2/5 12:3/5 13:2/5 14:3/5 15:2/5 16:3/5 17:3/5 18:3/5 19:2/5 20:3/5 21:2/5 22:3/5 23:2/5 24:2/5 25:1/5 26:2/5 27:1/5 28:2/5 29:1/5 30:2/5 31:1/5 32:2/5 33:1/5 34:2/5 35:1/5 36:2/5 37:1/5 38:3/5 39:1/5 40:2/5 41:1/5 42:3/5 43:1/5 44:2/5 45:1/5 46:3/5 47:1/5
N=28 H=55 D=83 forced=0  LP(float)=22.750001  => total 22.750001 ; exact bracket for LP over unforced part: [114661/5041, 91/4] = [22.74569, 22.75000]
 primal x (nonzero): 1:1/2 2:1/2 3:1/2 4:1/2 5:1/2 6:1/2 7:1/2 8:1/2 9:1/2 10:1/2 11:1/2 12:1/2 13:1/2 14:1/2 15:1/2 16:1/2 17:1/2 18:1/2 19:1/2 20:1/2 21:1/2 22:3/4 23:1/2 24:1/2 25:3/4 26:1/2 27:1/2 28:1/4 29:1/4 30:1/4 31:1/4 32:1/4 33:1/4 34:1/4 35:1/4 36:1/4 37:1/4 38:1/2 39:1/4 40:1/2 41:1/4 42:1/2 43:1/4 44:1/4 45:1/4 46:1/2 47:1/4 48:1/2 49:1/4 50:1/4 51:1/4 52:1/2 53:1/4 54:1/2 55:1/4
N=16 H=31 D=47 forced=4  LP(float)=11.571429  => total 15.571429 ; exact bracket for LP over unforced part: [81/7, 81/7] = [11.57143, 11.57143]
 primal x (nonzero): 1:4/7 2:3/7 3:4/7 4:4/7 5:4/7 6:3/7 7:3/7 8:3/7 9:2/7 10:3/7 11:2/7 12:4/7 13:2/7 14:4/7 15:4/7 16:1/7 17:2/7 18:2/7 19:2/7 20:1/7 21:2/7 22:5/7 23:3/7 24:3/7 26:5/7 28:3/7 30:3/7
```

### `table.py 5/2 "1,1,1,2;1,2,1,2" ...` (H = floor(5N/2))

```text
mode=1 Q=1 eps=1/2 N=12 H=30 |R|=5 min=12 min-N=0 nodes=39 0.0s V=1 2 3 4 8 18 19 20 21 22 23 24
mode=1 Q=1 eps=1/2 N=16 H=40 |R|=7 min=17 min-N=1 nodes=281 0.0s V=1 2 3 4 5 7 8 11 12 23 25 26 27 28 29 30 31
mode=1 Q=1 eps=1/2 N=20 H=50 |R|=9 min=21 min-N=1 nodes=367 0.0s V=1 2 3 4 5 12 14 29 30 31 32 33 34 35 36 37 38 39 40 41 43
mode=1 Q=1 eps=1/2 N=24 H=60 |R|=11 min=25 min-N=1 nodes=497 0.0s V=1 2 3 4 5 6 7 8 9 17 36 37 38 39 40 41 42 43 44 45 46 47 48 49 51
mode=1 Q=1 eps=1/2 N=28 H=70 |R|=13 min=30 min-N=2 nodes=1950 0.0s V=1 2 3 4 5 6 7 8 9 11 20 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59
mode=1 Q=1 eps=1/2 N=32 H=80 |R|=15 min=34 min-N=2 nodes=3206 0.0s V=1 2 3 4 5 6 7 8 9 10 11 13 22 23 24 47 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 67
mode=1 Q=1 eps=1/2 N=36 H=90 |R|=17 min=39 min-N=3 nodes=11263 0.0s V=1 2 3 4 5 6 7 8 9 10 11 12 26 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 79
mode=1 Q=1 eps=1/2 N=40 H=100 |R|=19 min=43 min-N=3 nodes=8361 0.0s V=1 2 3 4 5 6 7 8 9 10 11 12 13 30 59 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 89
mode=1 Q=1 eps=1/2 N=44 H=110 |R|=21 min=48 min-N=4 nodes=44323 0.0s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97
mode=1 Q=1 eps=1/2 N=48 H=120 |R|=23 min=52 min-N=4 nodes=30595 0.0s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 19 34 35 36 71 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100 101 103
mode=1 Q=2 eps=1/2 N=12 H=30 |R|=3 min=12 min-N=0 nodes=110 0.0s V=1 2 3 19 20 21 22 23 24 25 26 27
mode=1 Q=2 eps=1/2 N=16 H=40 |R|=4 min=17 min-N=1 nodes=681 0.0s V=1 2 3 4 5 7 8 11 12 23 25 26 27 28 29 30 31
mode=1 Q=2 eps=1/2 N=20 H=50 |R|=5 min=21 min-N=1 nodes=1227 0.0s V=1 2 3 4 5 12 14 29 30 31 32 33 34 35 36 37 38 39 40 41 43
mode=1 Q=2 eps=1/2 N=24 H=60 |R|=6 min=25 min-N=1 nodes=1424 0.0s V=1 2 3 4 5 6 7 8 9 17 36 37 38 39 40 41 42 43 44 45 46 47 48 49 51
mode=1 Q=2 eps=1/2 N=28 H=70 |R|=7 min=30 min-N=2 nodes=10290 0.0s V=1 2 3 4 5 6 7 8 9 11 20 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59
mode=1 Q=2 eps=1/2 N=32 H=80 |R|=8 min=34 min-N=2 nodes=27714 0.0s V=1 2 3 4 5 6 7 8 9 10 11 13 22 23 24 47 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 67
mode=1 Q=2 eps=1/2 N=36 H=90 |R|=9 min=39 min-N=3 nodes=72711 0.1s V=1 2 3 4 5 6 7 8 9 10 11 12 26 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 79
mode=1 Q=2 eps=1/2 N=40 H=100 |R|=10 min=43 min-N=3 nodes=82698 0.2s V=1 2 3 4 5 6 7 8 9 10 11 12 13 30 59 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 89
mode=1 Q=2 eps=1/2 N=44 H=110 |R|=11 min=48 min-N=4 nodes=581206 1.3s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97
mode=1 Q=2 eps=1/2 N=48 H=120 |R|=12 min=52 min-N=4 nodes=777679 2.2s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 19 34 35 36 71 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100 101 103
```

### `table.py 5/2 "1,1,1,4;1,2,1,1;1,6,1,1" ...`

```text
mode=1 Q=1 eps=1/4 N=12 H=30 |R|=2 min=12 min-N=0 nodes=236 0.0s V=1 2 3 4 17 18 19 20 21 22 23 24
mode=1 Q=1 eps=1/4 N=16 H=40 |R|=3 min=17 min-N=1 nodes=1928 0.0s V=1 2 3 4 5 7 11 12 23 25 26 27 28 29 30 31 32
mode=1 Q=1 eps=1/4 N=20 H=50 |R|=4 min=21 min-N=1 nodes=2251 0.0s V=1 2 3 5 8 12 13 14 29 30 31 32 33 34 35 36 37 38 39 40 50
mode=1 Q=1 eps=1/4 N=24 H=60 |R|=5 min=25 min-N=1 nodes=4096 0.0s V=1 2 3 4 5 6 7 8 9 17 36 37 38 39 40 41 42 43 44 45 46 47 48 49 51
mode=1 Q=1 eps=1/4 N=28 H=70 |R|=6 min=30 min-N=2 nodes=20387 0.0s V=1 2 3 5 7 8 9 10 11 12 19 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 62 70
mode=1 Q=1 eps=1/4 N=32 H=80 |R|=7 min=34 min-N=2 nodes=50127 0.1s V=1 2 3 4 5 6 7 8 9 11 13 20 23 24 47 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67
mode=1 Q=1 eps=1/4 N=36 H=90 |R|=8 min=39 min-N=3 nodes=136914 0.3s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 31 60 64 65 66 67 68 69 70 71
mode=1 Q=1 eps=1/4 N=40 H=100 |R|=9 min=43 min-N=3 nodes=140288 0.4s V=1 2 3 4 5 6 7 8 9 10 11 12 13 30 59 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 89
mode=1 Q=1 eps=1/4 N=44 H=110 |R|=10 min=48 min-N=4 nodes=548458 1.9s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 78 79 80 81 82 83 84 85 86 87
mode=1 Q=1 eps=1/4 N=48 H=120 |R|=11 min=52 min-N=4 nodes=731361 3.1s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 19 35 36 71 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100 101 102 103
mode=1 Q=2 eps=1/1 N=12 H=30 |R|=6 min=13 min-N=1 nodes=39 0.0s V=2 3 7 8 10 11 13 15 17 18 19 21 23
mode=1 Q=2 eps=1/1 N=16 H=40 |R|=8 min=18 min-N=2 nodes=254 0.0s V=2 4 6 9 10 11 14 15 17 19 21 23 24 25 26 27 29 31
mode=1 Q=2 eps=1/1 N=20 H=50 |R|=10 min=22 min-N=2 nodes=196 0.0s V=2 5 6 8 11 13 14 17 18 19 21 23 25 27 29 30 31 33 35 37 39 48
mode=1 Q=2 eps=1/1 N=24 H=60 |R|=12 min=26 min-N=2 nodes=392 0.0s V=2 6 7 8 10 17 18 25 27 29 31 33 35 37 38 39 40 41 42 43 44 45 46 47 48 49
mode=1 Q=2 eps=1/1 N=28 H=70 |R|=14 min=32 min-N=4 nodes=3235 0.0s V=2 6 8 10 14 15 17 18 19 21 22 25 26 27 29 31 33 35 37 39 40 41 43 45 46 47 48 49 51 53 55 59
mode=1 Q=2 eps=1/1 N=32 H=80 |R|=16 min=36 min-N=4 nodes=3176 0.0s V=2 6 8 10 14 17 18 19 21 22 24 25 26 27 29 30 31 33 35 37 39 41 43 45 46 47 49 51 53 55 56 57 59 61 63 80
mode=1 Q=2 eps=1/1 N=36 H=90 |R|=18 min=41 min-N=5 nodes=15175 0.0s V=2 6 8 9 10 14 19 21 22 24 26 30 31 32 33 34 35 37 39 41 43 45 47 49 50 51 52 53 54 55 56 57 58 59 60 61 63 65 67 69 71
mode=1 Q=2 eps=1/1 N=40 H=100 |R|=20 min=46 min-N=6 nodes=13801 0.0s V=2 6 8 10 12 14 18 20 21 22 23 25 26 27 29 30 32 33 34 35 37 38 39 41 43 45 47 49 51 53 55 56 57 59 61 62 63 65 67 69 71 72 73 75 77 79
mode=1 Q=2 eps=1/1 N=44 H=110 |R|=22 min=50 min-N=6 nodes=8002 0.0s V=2 6 8 10 14 18 22 23 24 25 26 27 29 30 32 33 34 35 37 38 39 40 41 42 43 45 47 49 51 53 55 57 59 61 62 63 65 67 69 71 72 73 75 77 79 81 83 84 85 87
mode=1 Q=2 eps=1/1 N=48 H=120 |R|=24 min=55 min-N=7 nodes=186684 0.1s V=2 6 8 10 12 14 18 22 25 26 27 28 29 30 31 32 34 35 37 38 40 41 42 43 45 46 47 49 51 53 55 57 59 61 63 65 66 67 69 71 72 73 75 77 78 79 81 83 85 87 88 89 91 93 95
mode=1 Q=6 eps=1/1 N=12 H=30 |R|=4 min=12 min-N=0 nodes=64 0.0s V=1 3 4 7 10 11 13 16 17 18 19 23
mode=1 Q=6 eps=1/1 N=16 H=40 |R|=6 min=17 min-N=1 nodes=200 0.0s V=1 4 6 10 11 14 15 17 19 23 24 25 26 27 29 31 37
mode=1 Q=6 eps=1/1 N=20 H=50 |R|=6 min=21 min-N=1 nodes=965 0.0s V=1 4 5 6 7 10 11 12 13 16 17 18 19 23 25 28 29 30 31 35 37
mode=1 Q=6 eps=1/1 N=24 H=60 |R|=8 min=26 min-N=2 nodes=3068 0.0s V=1 4 5 6 7 11 12 13 14 15 16 17 18 19 20 21 22 23 25 29 31 35 37 41 43 47
mode=1 Q=6 eps=1/1 N=28 H=70 |R|=10 min=31 min-N=3 nodes=14154 0.0s V=1 4 5 6 7 8 17 18 19 20 22 26 27 29 31 35 37 41 42 43 45 46 47 48 49 50 51 53 55 59 67
mode=1 Q=6 eps=1/1 N=32 H=80 |R|=10 min=33 min-N=1 nodes=2213 0.0s V=1 4 5 6 7 11 13 16 17 18 19 20 21 22 23 24 25 27 28 29 30 31 35 37 41 43 47 49 52 53 55 59 61
mode=1 Q=6 eps=1/1 N=36 H=90 |R|=12 min=39 min-N=3 nodes=10780 0.0s V=1 4 5 6 7 9 11 13 16 17 19 20 21 23 24 25 26 28 29 30 31 33 34 35 37 41 43 44 47 49 53 54 55 59 61 64 65 67 71
mode=1 Q=6 eps=1/1 N=40 H=100 |R|=14 min=45 min-N=5 nodes=164023 0.3s V=1 4 5 6 7 11 12 13 16 17 18 19 20 21 22 23 25 27 28 29 30 31 34 35 37 38 39 41 43 47 49 52 53 55 59 61 64 65 66 67 71 72 73 77 79
mode=1 Q=6 eps=1/1 N=44 H=110 |R|=14 min=48 min-N=4 nodes=161145 0.4s V=1 4 5 6 7 11 13 16 17 18 19 20 22 23 24 25 26 27 28 29 30 31 35 37 38 39 41 42 43 47 49 53 55 59 61 64 65 66 67 68 71 72 73 77 79 80 83 85
mode=1 Q=6 eps=1/1 N=48 H=120 |R|=16 min=53 min-N=5 nodes=304427 0.8s V=1 4 5 6 7 11 12 13 16 17 18 19 20 23 25 26 27 28 29 30 31 33 35 37 41 42 43 44 45 46 47 49 53 55 59 61 64 65 67 68 71 72 73 76 77 78 79 80 83 85 89 91 95
```

### `table.py 2/1 ... x` (H = 2N-1)

```text
mode=1 Q=1 eps=1/2 N=12 H=23 |R|=5 min=12 min-N=0 nodes=15 0.0s V=1 2 3 5 8 17 18 19 20 21 22 23
mode=1 Q=1 eps=1/2 N=16 H=31 |R|=7 min=17 min-N=1 nodes=24 0.0s V=1 2 3 4 5 7 8 11 12 23 25 26 27 28 29 30 31
mode=1 Q=1 eps=1/2 N=20 H=39 |R|=9 min=22 min-N=2 nodes=196 0.0s V=1 2 3 4 5 7 8 9 12 13 14 29 30 31 32 33 34 35 36 37 38 39
mode=1 Q=1 eps=1/2 N=24 H=47 |R|=11 min=26 min-N=2 nodes=195 0.0s V=1 2 3 4 5 6 7 8 9 10 11 16 34 35 36 37 38 39 40 41 42 43 44 45 46 47
mode=1 Q=1 eps=1/2 N=28 H=55 |R|=13 min=31 min-N=3 nodes=115 0.0s V=1 2 3 4 5 6 7 8 9 10 11 12 13 17 19 20 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55
mode=1 Q=1 eps=1/2 N=32 H=63 |R|=15 min=36 min-N=4 nodes=5345 0.0s V=1 2 3 4 5 6 7 8 9 10 11 13 14 15 19 21 22 24 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63
mode=1 Q=1 eps=1/2 N=36 H=71 |R|=17 min=40 min-N=4 nodes=884 0.0s V=1 2 3 4 5 6 7 8 9 10 11 13 14 15 16 17 24 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71
mode=1 Q=1 eps=1/2 N=40 H=79 |R|=19 min=45 min-N=5 nodes=7452 0.0s V=1 2 3 4 5 6 7 8 9 10 11 12 13 15 16 17 18 19 25 27 28 55 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79
mode=1 Q=1 eps=1/2 N=44 H=87 |R|=21 min=49 min-N=5 nodes=11599 0.0s V=1 3 4 5 7 11 12 13 15 16 17 18 19 20 21 28 47 49 53 55 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87
mode=1 Q=1 eps=1/2 N=48 H=95 |R|=23 min=54 min-N=6 nodes=5581 0.0s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 17 19 20 21 22 23 32 36 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95
mode=1 Q=1 eps=1/2 N=52 H=103 |R|=25 min=58 min-N=6 nodes=1182 0.0s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 19 20 21 22 23 24 25 35 36 71 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100 101 102 103
mode=1 Q=1 eps=1/2 N=56 H=111 |R|=27 min=64 min-N=8 nodes=2358005 1.5s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 19 21 22 23 24 25 26 27 36 37 38 40 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100 101 102 103 104 105 106 107 108 109 110 111
mode=1 Q=1 eps=1/2 N=60 H=119 |R|=29 min=68 min-N=8 nodes=403739 0.3s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 23 24 25 26 27 28 29 40 44 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100 101 102 103 104 105 106 107 108 109 110 111 112 113 114 115 116 117 118 119
mode=1 Q=2 eps=1/2 N=12 H=23 |R|=3 min=12 min-N=0 nodes=19 0.0s V=1 2 3 5 8 17 18 19 20 21 22 23
mode=1 Q=2 eps=1/2 N=16 H=31 |R|=4 min=17 min-N=1 nodes=71 0.0s V=1 2 3 4 5 7 8 11 12 23 25 26 27 28 29 30 31
mode=1 Q=2 eps=1/2 N=20 H=39 |R|=5 min=22 min-N=2 nodes=1553 0.0s V=1 2 3 4 5 7 9 12 13 14 16 29 30 31 32 33 34 35 36 37 38 39
mode=1 Q=2 eps=1/2 N=24 H=47 |R|=6 min=26 min-N=2 nodes=2965 0.0s V=1 2 3 4 5 6 7 8 9 11 13 15 16 17 19 20 36 37 39 41 42 43 44 45 46 47
mode=1 Q=2 eps=1/2 N=28 H=55 |R|=7 min=31 min-N=3 nodes=18797 0.0s V=1 2 3 4 5 6 7 8 9 10 11 13 17 19 20 24 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55
mode=1 Q=2 eps=1/2 N=32 H=63 |R|=8 min=36 min-N=4 nodes=108711 0.1s V=1 2 3 4 5 6 7 8 9 11 13 15 20 24 28 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63
mode=1 Q=2 eps=1/2 N=36 H=71 |R|=9 min=40 min-N=4 nodes=124754 0.1s V=1 2 3 4 5 6 7 8 9 10 11 13 15 17 24 28 32 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71
mode=1 Q=2 eps=1/2 N=40 H=79 |R|=10 min=45 min-N=5 nodes=1119286 1.0s V=1 2 3 4 5 6 7 8 9 10 11 12 13 15 17 19 25 27 28 32 36 55 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79
mode=1 Q=2 eps=1/2 N=44 H=87 |R|=11 min=49 min-N=5 nodes=2925300 3.5s V=1 3 4 5 7 11 12 13 15 16 17 18 19 20 21 28 47 49 53 55 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87
mode=1 Q=2 eps=1/2 N=48 H=95 |R|=12 min=54 min-N=6 nodes=8445702 11.5s V=1 2 3 4 5 6 7 8 9 10 11 12 13 15 17 19 21 23 28 32 36 40 44 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95
mode=1 Q=2 eps=1/2 N=52 H=103 |R|=13 min=58 min-N=6 nodes=17424554 26.9s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 19 21 23 25 35 36 40 44 48 71 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100 101 102 103
mode=1 Q=2 eps=1/2 N=56 H=111 |R|=14 min=64 min-N=8 nodes=275025126 393.2s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 19 21 23 25 27 36 37 38 40 44 48 52 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100 101 102 103 104 105 106 107 108 109 110 111
mode=1 Q=2 eps=1/2 N=60 H=119 |R|=15 min=68 min-N=8 nodes=410694113 724.3s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 19 21 23 25 27 29 36 40 44 48 52 56 61 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100 101 102 103 104 105 106 107 108 109 110 111 112 113 114 115 116 117 118 119
mode=1 Q=2 eps=1/1 N=12 H=23 |R|=6 min=13 min-N=1 nodes=17 0.0s V=2 6 7 8 10 11 13 15 17 18 19 21 23
mode=1 Q=2 eps=1/1 N=16 H=31 |R|=8 min=18 min-N=2 nodes=23 0.0s V=2 6 8 9 10 11 12 13 14 15 17 19 21 23 25 27 29 31
mode=1 Q=2 eps=1/1 N=20 H=39 |R|=10 min=22 min-N=2 nodes=30 0.0s V=2 6 8 10 13 14 18 19 21 23 25 27 29 30 31 32 33 34 35 36 37 39
mode=1 Q=2 eps=1/1 N=24 H=47 |R|=12 min=27 min-N=3 nodes=56 0.0s V=2 6 8 10 13 14 16 18 22 23 25 27 29 31 33 34 35 36 37 38 39 40 41 42 43 45 47
mode=1 Q=2 eps=1/1 N=28 H=55 |R|=14 min=32 min-N=4 nodes=339 0.0s V=2 6 8 10 14 15 16 17 18 19 21 22 23 24 25 26 27 29 31 33 35 37 39 40 41 43 45 47 49 51 53 55
mode=1 Q=2 eps=1/1 N=32 H=63 |R|=16 min=36 min-N=4 nodes=86 0.0s V=2 6 8 10 14 18 21 22 24 26 30 31 33 35 37 39 41 43 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 63
mode=1 Q=2 eps=1/1 N=36 H=71 |R|=18 min=41 min-N=5 nodes=1662 0.0s V=2 6 8 10 14 18 19 20 21 22 23 24 25 26 27 29 30 31 32 33 34 35 37 39 41 43 45 47 49 51 53 55 56 57 59 61 63 65 67 69 71
mode=1 Q=2 eps=1/1 N=40 H=79 |R|=20 min=46 min-N=6 nodes=5227 0.0s V=2 6 8 10 14 18 20 21 22 23 24 25 26 27 29 30 32 33 34 35 37 38 39 41 43 45 47 49 51 53 55 56 57 59 61 62 63 65 67 69 71 72 73 75 77 79
mode=1 Q=2 eps=1/1 N=44 H=87 |R|=22 min=50 min-N=6 nodes=78 0.0s V=2 6 8 10 14 18 22 23 24 25 26 27 28 29 30 31 32 34 35 37 38 39 40 41 42 43 45 47 49 51 53 55 57 59 61 63 65 66 67 69 71 72 73 75 77 79 81 83 85 87
mode=1 Q=2 eps=1/1 N=48 H=95 |R|=24 min=55 min-N=7 nodes=8288 0.0s V=2 6 8 10 14 18 22 24 25 26 27 28 29 30 31 32 33 34 35 38 39 40 41 42 43 45 46 47 49 51 53 55 57 59 61 63 65 67 69 71 72 73 74 75 77 79 81 83 85 87 88 89 91 93 95
mode=1 Q=2 eps=1/1 N=52 H=103 |R|=26 min=60 min-N=8 nodes=85648 0.0s V=2 6 8 10 14 18 22 24 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 45 46 47 49 50 51 53 55 57 59 61 63 65 67 69 71 73 75 77 79 81 83 85 87 88 89 91 93 95 96 97 99 101 103
mode=1 Q=2 eps=1/1 N=56 H=111 |R|=28 min=64 min-N=8 nodes=236 0.0s V=2 6 8 10 14 18 22 24 26 30 32 34 37 38 40 42 46 50 54 55 57 59 61 63 65 67 69 71 73 75 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100 101 102 103 104 105 106 107 108 109 111
mode=1 Q=2 eps=1/1 N=60 H=119 |R|=30 min=69 min-N=9 nodes=134806 0.1s V=2 6 8 10 14 18 22 24 26 30 31 32 33 34 35 36 37 38 39 40 41 42 43 45 46 47 49 50 51 53 54 55 56 57 58 59 61 63 65 67 69 71 73 75 77 79 81 83 85 87 88 89 91 93 95 96 97 99 101 103 104 105 107 109 111 113 115 117 119
```

### `table.py 5/2 "2,1,1,2;2,1,1,4" 12 48 4` (primes forced)

```text
mode=2 Q=1 eps=1/2 N=12 H=30 |R|=2 min=11 min-N=-1 nodes=175 0.0s V=1 3 4 5 7 8 9 11 19 23 30
mode=2 Q=1 eps=1/2 N=16 H=40 |R|=2 min=17 min-N=1 nodes=2820 0.0s V=1 2 3 4 5 7 11 12 23 25 26 27 28 29 30 31 32
mode=2 Q=1 eps=1/2 N=20 H=50 |R|=2 min=21 min-N=1 nodes=5826 0.0s V=1 2 3 5 8 12 13 14 29 30 31 32 33 34 35 36 37 38 39 40 50
mode=2 Q=1 eps=1/2 N=24 H=60 |R|=4 min=25 min-N=1 nodes=5782 0.0s V=1 2 3 4 5 6 7 8 9 17 36 37 38 39 40 41 42 43 44 45 46 47 48 49 51
mode=2 Q=1 eps=1/2 N=28 H=70 |R|=3 min=30 min-N=2 nodes=81642 0.1s V=1 2 3 5 7 8 9 10 11 12 19 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 62 70
mode=2 Q=1 eps=1/2 N=32 H=80 |R|=3 min=33 min-N=1 nodes=133567 0.3s V=1 4 5 6 7 11 13 16 17 18 19 20 21 22 23 24 25 27 28 29 30 31 35 37 41 43 47 49 52 53 55 59 61
mode=2 Q=1 eps=1/2 N=36 H=90 |R|=4 min=39 min-N=3 nodes=596517 1.5s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 59 61 67 70 71
mode=2 Q=1 eps=1/2 N=40 H=100 |R|=5 min=43 min-N=3 nodes=1168738 3.7s V=1 2 3 4 5 6 7 8 9 10 11 12 13 30 59 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 89
mode=2 Q=1 eps=1/2 N=44 H=110 |R|=5 min=48 min-N=4 nodes=7118719 26.0s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 67 71 73 79 83
mode=2 Q=1 eps=1/2 N=48 H=120 |R|=4 min=51 min-N=3 nodes=7549865 38.9s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 73 79 83 89
mode=2 Q=1 eps=1/4 N=12 H=30 |R|=1 min=11 min-N=-1 nodes=232 0.0s V=1 3 4 5 7 8 9 11 19 23 30
mode=2 Q=1 eps=1/4 N=16 H=40 |R|=2 min=17 min-N=1 nodes=2820 0.0s V=1 2 3 4 5 7 11 12 23 25 26 27 28 29 30 31 32
mode=2 Q=1 eps=1/4 N=20 H=50 |R|=1 min=20 min-N=0 nodes=3079 0.0s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 19 36 37
mode=2 Q=1 eps=1/4 N=24 H=60 |R|=2 min=25 min-N=1 nodes=16495 0.0s V=1 2 3 4 5 6 7 8 9 17 36 37 38 39 40 41 42 43 44 45 46 47 48 49 51
mode=2 Q=1 eps=1/4 N=28 H=70 |R|=1 min=28 min-N=0 nodes=30378 0.1s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 53
mode=2 Q=1 eps=1/4 N=32 H=80 |R|=2 min=33 min-N=1 nodes=104381 0.2s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 25 26 27 29 31 48 56 59 60 61
mode=2 Q=1 eps=1/4 N=36 H=90 |R|=2 min=37 min-N=1 nodes=238371 0.8s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 67 70 71
mode=2 Q=1 eps=1/4 N=40 H=100 |R|=3 min=42 min-N=2 nodes=848627 3.4s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 71 73 78 79
mode=2 Q=1 eps=1/4 N=44 H=110 |R|=2 min=45 min-N=1 nodes=1280759 6.5s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 79 83
mode=2 Q=1 eps=1/4 N=48 H=120 |R|=1 min=48 min-N=0 nodes=2227181 14.2s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 89
```

### `table.py 2/1 "2,1,1,2;2,1,1,4" 12 60 4 x` (primes forced; stopped after N=52)

```text
mode=2 Q=1 eps=1/2 N=12 H=23 |R|=2 min=12 min-N=0 nodes=113 0.0s V=1 3 4 7 10 11 13 16 17 18 19 23
mode=2 Q=1 eps=1/2 N=16 H=31 |R|=2 min=17 min-N=1 nodes=1307 0.0s V=1 2 3 4 5 6 7 8 9 10 11 12 13 28 29 30 31
mode=2 Q=1 eps=1/2 N=20 H=39 |R|=2 min=21 min-N=1 nodes=4013 0.0s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 19 31 36 37
mode=2 Q=1 eps=1/2 N=24 H=47 |R|=4 min=26 min-N=2 nodes=14726 0.0s V=1 2 3 4 5 6 7 8 9 11 13 15 16 17 19 20 36 37 39 41 42 43 44 45 46 47
mode=2 Q=1 eps=1/2 N=28 H=55 |R|=3 min=30 min-N=2 nodes=67754 0.1s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 43 47 53
mode=2 Q=1 eps=1/2 N=32 H=63 |R|=3 min=33 min-N=1 nodes=114713 0.1s V=1 4 5 6 7 9 11 13 16 17 19 20 21 22 23 24 25 28 29 30 31 35 37 41 43 47 49 52 53 54 55 59 61
mode=2 Q=1 eps=1/2 N=36 H=71 |R|=4 min=39 min-N=3 nodes=849144 1.0s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 31 32 33 34 35 59 60 61 67 71
mode=2 Q=1 eps=1/2 N=40 H=79 |R|=5 min=44 min-N=4 nodes=4761577 5.5s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 39 61 67 71 73 76 79
mode=2 Q=1 eps=1/2 N=44 H=87 |R|=5 min=48 min-N=4 nodes=19794822 29.9s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 43 67 71 73 79 83 84
mode=2 Q=1 eps=1/2 N=48 H=95 |R|=4 min=51 min-N=3 nodes=18209625 40.0s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 73 79 83 89
mode=2 Q=1 eps=1/2 N=52 H=103 |R|=6 min=57 min-N=5 nodes=253655719 525.8s V=1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 79 83 89 97 100 101 102 103
```

### `drive.py` (small-N details, H = floor(5N/2); includes exact p_N of each minimizer)

```text
N=18 H=45 D=53  free min=17  (0.4s)  p_N=0.00e+00  V=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]
   mode=1 Q=1 eps=1/4 |R|=4  min=19  excess over N-1: 2  (0.0s) p_N=6.87e-03 V=[1, 2, 3, 4, 5, 6, 7, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37]
   mode=1 Q=1 eps=1/2 |R|=8  min=19  excess over N-1: 2  (0.0s) p_N=6.87e-03 V=[1, 2, 3, 4, 5, 6, 7, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37]
   mode=1 Q=1 eps=1/1 |R|=17  min=22  excess over N-1: 5  (0.0s) p_N=0.00e+00 V=[2, 5, 6, 7, 8, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35]
   mode=1 Q=2 eps=1/4 |R|=2  min=19  excess over N-1: 2  (0.0s) p_N=6.87e-03 V=[1, 2, 3, 4, 5, 6, 7, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37]
   mode=1 Q=2 eps=1/2 |R|=4  min=19  excess over N-1: 2  (0.0s) p_N=6.87e-03 V=[1, 2, 3, 4, 5, 6, 7, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37]
   mode=1 Q=2 eps=1/1 |R|=9  min=20  excess over N-1: 3  (0.0s) p_N=3.79e-03 V=[2, 5, 6, 8, 14, 19, 21, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35]
   mode=1 Q=6 eps=1/4 |R|=1  min=18  excess over N-1: 1  (0.0s) p_N=0.00e+00 V=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 32, 35]
   mode=1 Q=6 eps=1/2 |R|=3  min=19  excess over N-1: 2  (0.0s) p_N=5.53e-03 V=[1, 2, 3, 4, 5, 7, 8, 12, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35]
   mode=1 Q=6 eps=1/1 |R|=6  min=20  excess over N-1: 3  (0.0s) p_N=9.07e-03 V=[1, 4, 6, 8, 10, 14, 19, 23, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36]
   mode=2 Q=1 eps=1/4 |R|=0  min=17  excess over N-1: 0  (0.0s) p_N=0.00e+00 V=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]
   mode=2 Q=1 eps=1/2 |R|=2  min=19  excess over N-1: 2  (0.0s) p_N=5.53e-03 V=[1, 2, 3, 4, 5, 7, 8, 12, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35]
   mode=2 Q=1 eps=1/1 |R|=4  min=19  excess over N-1: 2  (0.0s) p_N=0.00e+00 V=[1, 3, 4, 5, 7, 9, 11, 12, 13, 16, 17, 19, 23, 27, 28, 29, 30, 31, 33]
N=20 H=50 D=59  free min=19  (0.0s)  p_N=0.00e+00  V=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]
   mode=1 Q=1 eps=1/4 |R|=4  min=21  excess over N-1: 2  (0.0s) p_N=1.32e-02 V=[1, 2, 3, 5, 8, 12, 13, 14, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 50]
   mode=1 Q=1 eps=1/2 |R|=9  min=21  excess over N-1: 2  (0.0s) p_N=1.01e-02 V=[1, 2, 3, 4, 5, 12, 14, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 43]
   mode=1 Q=1 eps=1/1 |R|=19  min=25  excess over N-1: 6  (0.0s) p_N=0.00e+00 V=[2, 5, 6, 7, 8, 9, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39]
   mode=1 Q=2 eps=1/4 |R|=2  min=21  excess over N-1: 2  (0.0s) p_N=1.32e-02 V=[1, 2, 3, 5, 8, 12, 13, 14, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 50]
   mode=1 Q=2 eps=1/2 |R|=5  min=21  excess over N-1: 2  (0.0s) p_N=1.01e-02 V=[1, 2, 3, 4, 5, 12, 14, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 43]
   mode=1 Q=2 eps=1/1 |R|=10  min=22  excess over N-1: 3  (0.0s) p_N=2.83e-04 V=[2, 5, 6, 8, 11, 13, 14, 17, 18, 19, 21, 23, 25, 27, 29, 30, 31, 33, 35, 37, 39, 48]
   mode=1 Q=6 eps=1/4 |R|=1  min=20  excess over N-1: 1  (0.0s) p_N=0.00e+00 V=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 19, 36, 37]
   mode=1 Q=6 eps=1/2 |R|=3  min=21  excess over N-1: 2  (0.0s) p_N=1.32e-02 V=[1, 2, 3, 5, 8, 12, 13, 14, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 50]
   mode=1 Q=6 eps=1/1 |R|=6  min=21  excess over N-1: 2  (0.0s) p_N=0.00e+00 V=[1, 4, 5, 6, 7, 10, 11, 12, 13, 16, 17, 18, 19, 23, 25, 28, 29, 30, 31, 35, 37]
   mode=2 Q=1 eps=1/4 |R|=1  min=20  excess over N-1: 1  (0.0s) p_N=0.00e+00 V=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 19, 36, 37]
   mode=2 Q=1 eps=1/2 |R|=2  min=21  excess over N-1: 2  (0.0s) p_N=1.32e-02 V=[1, 2, 3, 5, 8, 12, 13, 14, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 50]
   mode=2 Q=1 eps=1/1 |R|=4  min=21  excess over N-1: 2  (0.0s) p_N=0.00e+00 V=[1, 3, 4, 5, 7, 10, 11, 12, 13, 16, 17, 18, 19, 23, 25, 28, 29, 30, 31, 35, 37]
N=22 H=55 D=65  free min=21  (0.0s)  p_N=0.00e+00  V=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21]
   mode=1 Q=1 eps=1/4 |R|=5  min=23  excess over N-1: 2  (0.0s) p_N=9.23e-03 V=[1, 2, 3, 4, 5, 6, 7, 8, 15, 18, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43]
   mode=1 Q=1 eps=1/2 |R|=10  min=23  excess over N-1: 2  (0.0s) p_N=8.55e-03 V=[1, 2, 3, 4, 5, 6, 7, 8, 9, 15, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43]
   mode=1 Q=1 eps=1/1 |R|=21  min=27  excess over N-1: 6  (0.0s) p_N=0.00e+00 V=[2, 5, 6, 7, 8, 9, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43]
   mode=1 Q=2 eps=1/4 |R|=3  min=23  excess over N-1: 2  (0.0s) p_N=9.23e-03 V=[1, 2, 3, 4, 5, 6, 7, 8, 15, 18, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43]
   mode=1 Q=2 eps=1/2 |R|=5  min=23  excess over N-1: 2  (0.0s) p_N=8.55e-03 V=[1, 2, 3, 4, 5, 6, 7, 8, 9, 15, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43]
   mode=1 Q=2 eps=1/1 |R|=11  min=24  excess over N-1: 3  (0.0s) p_N=4.93e-03 V=[2, 5, 6, 7, 8, 15, 18, 23, 25, 27, 29, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43]
   mode=1 Q=6 eps=1/4 |R|=2  min=23  excess over N-1: 2  (0.0s) p_N=9.23e-03 V=[1, 2, 3, 4, 5, 6, 7, 8, 15, 18, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43]
   mode=1 Q=6 eps=1/2 |R|=4  min=23  excess over N-1: 2  (0.0s) p_N=9.23e-03 V=[1, 2, 3, 4, 5, 6, 7, 8, 15, 18, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43]
   mode=1 Q=6 eps=1/1 |R|=8  min=24  excess over N-1: 3  (0.0s) p_N=5.48e-03 V=[1, 4, 5, 6, 7, 11, 13, 17, 18, 19, 23, 25, 29, 31, 35, 37, 40, 41, 42, 43, 45, 47, 48, 49]
   mode=2 Q=1 eps=1/4 |R|=2  min=23  excess over N-1: 2  (0.0s) p_N=9.23e-03 V=[1, 2, 3, 4, 5, 6, 7, 8, 15, 18, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43]
   mode=2 Q=1 eps=1/2 |R|=3  min=23  excess over N-1: 2  (0.0s) p_N=9.23e-03 V=[1, 2, 3, 4, 5, 6, 7, 8, 15, 18, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43]
   mode=2 Q=1 eps=1/1 |R|=6  min=24  excess over N-1: 3  (0.0s) p_N=1.27e-03 V=[1, 2, 3, 5, 8, 9, 11, 12, 13, 14, 15, 17, 19, 20, 23, 29, 31, 32, 33, 37, 41, 42, 43, 54]
N=24 H=60 D=71  free min=23  (0.0s)  p_N=0.00e+00  V=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]
   mode=1 Q=1 eps=1/4 |R|=5  min=25  excess over N-1: 2  (0.0s) p_N=9.28e-03 V=[1, 2, 3, 4, 5, 6, 7, 8, 9, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 51]
   mode=1 Q=1 eps=1/2 |R|=11  min=25  excess over N-1: 2  (0.0s) p_N=9.28e-03 V=[1, 2, 3, 4, 5, 6, 7, 8, 9, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 51]
   mode=1 Q=1 eps=1/1 |R|=23  min=30  excess over N-1: 7  (0.0s) p_N=0.00e+00 V=[2, 6, 7, 8, 9, 10, 11, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47]
   mode=1 Q=2 eps=1/4 |R|=3  min=25  excess over N-1: 2  (0.0s) p_N=9.28e-03 V=[1, 2, 3, 4, 5, 6, 7, 8, 9, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 51]
   mode=1 Q=2 eps=1/2 |R|=6  min=25  excess over N-1: 2  (0.0s) p_N=9.28e-03 V=[1, 2, 3, 4, 5, 6, 7, 8, 9, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 51]
   mode=1 Q=2 eps=1/1 |R|=12  min=26  excess over N-1: 3  (0.0s) p_N=3.94e-03 V=[2, 6, 7, 8, 10, 17, 18, 25, 27, 29, 31, 33, 35, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49]
   mode=1 Q=6 eps=1/4 |R|=2  min=25  excess over N-1: 2  (0.0s) p_N=9.28e-03 V=[1, 2, 3, 4, 5, 6, 7, 8, 9, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 51]
   mode=1 Q=6 eps=1/2 |R|=4  min=25  excess over N-1: 2  (0.0s) p_N=9.28e-03 V=[1, 2, 3, 4, 5, 6, 7, 8, 9, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 51]
   mode=1 Q=6 eps=1/1 |R|=8  min=26  excess over N-1: 3  (0.0s) p_N=0.00e+00 V=[1, 4, 5, 6, 7, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 25, 29, 31, 35, 37, 41, 43, 47]
   mode=2 Q=1 eps=1/4 |R|=2  min=25  excess over N-1: 2  (0.0s) p_N=9.28e-03 V=[1, 2, 3, 4, 5, 6, 7, 8, 9, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 51]
   mode=2 Q=1 eps=1/2 |R|=4  min=25  excess over N-1: 2  (0.0s) p_N=9.28e-03 V=[1, 2, 3, 4, 5, 6, 7, 8, 9, 17, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 51]
   mode=2 Q=1 eps=1/1 |R|=6  min=26  excess over N-1: 3  (0.0s) p_N=9.00e-03 V=[1, 2, 3, 5, 6, 7, 8, 9, 17, 29, 31, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 51]
```

### `phix.py` (each entry: README-faithful / periodic value of (mu-1)+Phi at m=1)

```text
X20   mu=5/4    (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/20,1/10,3/20,1/4,2/5,1/2:  0.7562/0.7562  0.7990/0.7990  0.8494/0.8494  0.9140/0.9140  0.8876/0.8876  0.8824/0.8824
X20   mu=13/10  (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/20,1/10,3/20,1/4,2/5,1/2:  0.8677/0.8677  0.9060/0.9060  0.9620/0.9620  1.0032/1.0032  0.9625/0.9625  0.9552/0.9552
X20   mu=27/20  (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/20,1/10,3/20,1/4,2/5,1/2:  0.9375/0.9375  0.9951/0.9951  1.0449/1.0449  1.0561/1.0561  1.0159/1.0159     --   
X20   mu=7/5    (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/20,1/10,3/20,1/4,2/5,1/2:  1.0267/1.0267  1.0704/1.0704  1.0909/1.0909  1.0812/1.0812  1.0458/1.0458     --   
Y20   mu=5/4    (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/20,1/10,3/20,1/4,2/5,1/2:  0.7885/0.7885  0.8413/0.8413  0.8908/0.8908  0.8963/0.8963  0.8433/0.8433  0.8382/0.8382
Y20   mu=13/10  (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/20,1/10,3/20,1/4,2/5,1/2:  0.9074/0.9074  0.9547/0.9547  0.9979/0.9979  0.9796/0.9796  0.9115/0.9115  0.9034/0.9034
Y20   mu=27/20  (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/20,1/10,3/20,1/4,2/5,1/2:  1.0029/1.0029  1.0619/1.0619  1.0797/1.0797  1.0354/1.0354  0.9639/0.9639     --   
Y20   mu=7/5    (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/20,1/10,3/20,1/4,2/5,1/2:  1.0964/1.0964  1.1212/1.1212  1.1071/1.1071  1.0459/1.0459  0.9823/0.9823     --   
X32   mu=5/4    (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/20,1/10,3/20,1/4,2/5,1/2:  0.7578/0.7578  0.8111/0.8111  0.8675/0.8675  0.9104/0.9104  0.8865/0.8865  0.8850/0.8850
X32   mu=13/10  (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/20,1/10,3/20,1/4,2/5,1/2:  0.8708/0.8708  0.9287/0.9287  0.9828/0.9828  1.0015/1.0015  0.9633/0.9633  0.9586/0.9586
X32   mu=27/20  (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/20,1/10,3/20,1/4,2/5,1/2:  0.9786/0.9786  1.0349/1.0349  1.0653/1.0653  1.0558/1.0558  1.0153/1.0153     --   
X32   mu=7/5    (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/20,1/10,3/20,1/4,2/5,1/2:  1.0579/1.0579  1.0914/1.0914  1.0984/1.0984  1.0761/1.0761  1.0441/1.0441     --   
[20]  mu=5/4    (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/20,1/10,3/20,1/4,2/5,1/2:  0.3467/0.3467  0.3709/0.3709  0.3958/0.3958  0.4441/0.4441  0.5065/0.5065  0.5444/0.5444
[20]  mu=13/10  (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/20,1/10,3/20,1/4,2/5,1/2:  0.4342/0.4342  0.4624/0.4624  0.4873/0.4873  0.5309/0.5309  0.5895/0.5895  0.6240/0.6240
[20]  mu=27/20  (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/20,1/10,3/20,1/4,2/5,1/2:  0.5243/0.5243  0.5504/0.5504  0.5739/0.5739  0.6147/0.6147  0.6689/0.6689     --   
[20]  mu=7/5    (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/20,1/10,3/20,1/4,2/5,1/2:  0.6143/0.6143  0.6362/0.6362  0.6557/0.6557  0.6942/0.6942  0.7452/0.7452     --   
P20   mu=5/4    (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/20,1/10,3/20,1/4,2/5,1/2:  0.7427/0.7427  0.7521/0.7521  0.7644/0.7644  0.7886/0.7886  0.8243/0.8243  0.8416/0.8416
P20   mu=13/10  (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/20,1/10,3/20,1/4,2/5,1/2:  0.7878/0.7878  0.8099/0.8099  0.8220/0.8220  0.8473/0.8473  0.8788/0.8788  0.8968/0.8968
P20   mu=27/20  (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/20,1/10,3/20,1/4,2/5,1/2:  0.8459/0.8459  0.8579/0.8579  0.8691/0.8691  0.8919/0.8919  0.9253/0.9253     --   
P20   mu=7/5    (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/20,1/10,3/20,1/4,2/5,1/2:  0.8797/0.8797  0.8948/0.8948  0.9112/0.9112  0.9359/0.9359  0.9755/0.9755     --   
X20   mu=13/10  (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/1000,1/100,1/50,1/20,3/10,7/20,3/8:  0.8445/0.8445  0.8440/0.8440  0.8513/0.8513  0.8677/0.8677  0.9914/0.9914  0.9752/0.9752  0.9682/0.9682
X20   mu=27/20  (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/1000,1/100,1/50,1/20,3/10,7/20,3/8:  0.8972/0.8972  0.9005/0.9005  0.9095/0.9095  0.9375/0.9375  1.0419/1.0419  1.0269/1.0269  1.0208/1.0208
X20   mu=7/5    (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/1000,1/100,1/50,1/20,3/10,7/20,3/8:  0.9753/0.9753  0.9827/0.9827  0.9946/0.9946  1.0267/1.0267  1.0672/1.0672  1.0546/1.0546  1.0497/1.0497
X20   mu=29/20  (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/1000,1/100,1/50,1/20,3/10,7/20,3/8:  1.0318/1.0318  1.0407/1.0407  1.0469/1.0469  1.0701/1.0701  1.0723/1.0723  1.0642/1.0642  1.0608/1.0608
X32   mu=13/10  (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/1000,1/100,1/50,1/20,3/10,7/20,3/8:  0.8143/0.8143  0.8247/0.8247  0.8382/0.8382  0.8708/0.8708  0.9866/0.9866  0.9715/0.9715  0.9664/0.9664
X32   mu=27/20  (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/1000,1/100,1/50,1/20,3/10,7/20,3/8:  0.9360/0.9360  0.9393/0.9393  0.9467/0.9467  0.9786/0.9786  1.0358/1.0358  1.0223/1.0223  1.0183/1.0183
X32   mu=7/5    (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/1000,1/100,1/50,1/20,3/10,7/20,3/8:  1.0092/1.0092  1.0177/1.0177  1.0272/1.0272  1.0579/1.0579  1.0600/1.0600  1.0500/1.0500  1.0467/1.0467
X32   mu=29/20  (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/1000,1/100,1/50,1/20,3/10,7/20,3/8:  1.0571/1.0571  1.0670/1.0670  1.0752/1.0752  1.0924/1.0924  1.0710/1.0710  1.0645/1.0645  1.0624/1.0624
X20   mu=29/20  (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/10,3/20,1/5,1/4:  1.0887/1.0887  1.0930/1.0930  1.0889/1.0889  1.0816/1.0816
X32   mu=29/20  (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/10,3/20,1/5,1/4:  1.1015/1.1015  1.0986/1.0986  1.0905/1.0905  1.0802/1.0802
Z16   mu=13/10  (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/1000,1/100,1/20,1/10,3/20,1/5,1/4,3/10,7/20,2/5:  0.7682/0.7682  0.7865/0.7865  0.8126/0.8126  0.8667/0.8667  0.9098/0.9098  0.9230/0.9230  0.9161/0.9161  0.9033/0.9033  0.8886/0.8886  0.8762/0.8762
Z16   mu=7/5    (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/1000,1/100,1/20,1/10,3/20,1/5,1/4,3/10,7/20,2/5:  1.0135/1.0135  1.0155/1.0155  1.0345/1.0345  1.0666/1.0666  1.0705/1.0705  1.0594/1.0594  1.0378/1.0378  1.0155/1.0155  0.9988/0.9988  0.9887/0.9887
W20   mu=13/10  (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/1000,1/100,1/20,1/10,3/20,1/5,1/4,3/10,7/20,2/5,9/20:  0.8966/0.8966  0.9033/0.9033  0.9186/0.9186  0.9521/0.9521  0.9669/0.9669  0.9644/0.9644  0.9596/0.9596  0.9520/0.9520  0.9477/0.9477  0.9460/0.9460  0.9441/0.9441
W20   mu=27/20  (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/1000,1/100,1/20,1/10,3/20,1/5,1/4,3/10,7/20,2/5,9/20:  0.9758/0.9758  0.9760/0.9760  0.9923/0.9923  1.0237/1.0237  1.0094/1.0094  1.0016/1.0016  0.9936/0.9936  0.9849/0.9849  0.9807/0.9807  0.9800/0.9800  0.9786/0.9786
X32   mu=7/5    (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/1000000:  1.0081/1.0081
X32   mu=29/20  (mu-1)+Phi_readme/(mu-1)+Phi_per at p=1/1000000:  1.0581/1.0581
```

### `phim.py` (cutoff-level family; entries are T_p(V;mu,m))

```text
X32  mu=7/5    p=1/1000  T at m=3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 0.9908  0.9407  1.0092  1.0916  1.1849  1.3057  1.4773
X32  mu=7/5    p=1/20    T at m=3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.0150  0.9797  1.0579  1.1438  1.2286  1.3181  1.4244
X32  mu=7/5    p=1/4     T at m=3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.0653  1.0453  1.0761  1.0429  1.0001  0.9587  0.9109
X32  mu=7/5    p=7/20    T at m=3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.0763  1.0557  1.0500  1.0079  0.9722  0.9321  0.8967
X32  mu=29/20  p=1/1000  T at m=3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.0540  1.0063  1.0571  1.1432  1.2329  1.3470  1.5801
X32  mu=29/20  p=1/20    T at m=3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.0724  1.0366  1.0924  1.1638  1.2217  1.2739  1.3619
X32  mu=29/20  p=1/4     T at m=3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.0982  1.0676  1.0802  1.0434  0.9981  0.9624  0.9127
X32  mu=29/20  p=7/20    T at m=3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1076  1.0756  1.0645  1.0200  0.9808  0.9398  0.8781
X20  mu=7/5    p=1/1000  T at m=3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 0.9758  0.9204  0.9753  1.0597  1.1486  1.2644  1.4611
X20  mu=7/5    p=1/20    T at m=3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.0003  0.9623  1.0267  1.1159  1.2059  1.2991  1.4269
X20  mu=7/5    p=1/4     T at m=3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.0614  1.0401  1.0812  1.0513  0.9975  0.9497  0.9006
X20  mu=7/5    p=7/20    T at m=3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.0726  1.0512  1.0546  1.0025  0.9582  0.9195  0.8922
X20  mu=29/20  p=1/1000  T at m=3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.0418  0.9876  1.0318  1.1159  1.2052  1.3122  1.5776
X20  mu=29/20  p=1/20    T at m=3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.0643  1.0248  1.0701  1.1462  1.2176  1.2728  1.3585
X20  mu=29/20  p=1/4     T at m=3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.0960  1.0633  1.0816  1.0467  0.9881  0.9443  0.8988
X20  mu=29/20  p=7/20    T at m=3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1055  1.0705  1.0642  1.0104  0.9633  0.9271  0.8705
Z16  mu=7/5    p=1/1000  T at m=3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.0055  0.9738  1.0135  1.0465  1.0958  1.1527  1.2027
Z16  mu=7/5    p=1/20    T at m=3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.0177  0.9895  1.0345  1.0728  1.1329  1.2064  1.3755
Z16  mu=7/5    p=1/4     T at m=3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.0625  1.0574  1.0378  1.0001  0.9603  0.9259  0.8636
Z16  mu=7/5    p=7/20    T at m=3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.0716  1.0556  0.9988  0.9487  0.9047  0.8781  0.8367
Z16  mu=29/20  p=1/1000  T at m=3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.0419  1.0091  1.0478  1.0849  1.1351  1.2067  1.3086
Z16  mu=29/20  p=1/20    T at m=3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.0618  1.0429  1.0997  1.1427  1.1933  1.2689  1.4620
Z16  mu=29/20  p=1/4     T at m=3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1038  1.0932  1.0702  1.0252  0.9775  0.9301  0.8509
Z16  mu=29/20  p=7/20    T at m=3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1114  1.0911  1.0333  0.9815  0.9290  0.8888  0.8283
P20  mu=5/4    p=1/1000  T at m=3/5,4/5,1,11/10,6/5,mu(untruncated): 0.8277  0.7724  0.7440  0.7333  0.7211  0.7049
P20  mu=5/4    p=1/4     T at m=3/5,4/5,1,11/10,6/5,mu(untruncated): 0.8533  0.8090  0.7886  0.7830  0.7599  0.7549
P20  mu=7/5    p=1/1000  T at m=3/5,4/5,1,11/10,6/5,mu(untruncated): 0.9586  0.8829  0.8619  0.8591  0.8534  0.8478
P20  mu=7/5    p=1/4     T at m=3/5,4/5,1,11/10,6/5,mu(untruncated): 1.0019  0.9479  0.9359  0.9350  0.9324  0.9524
[20] mu=5/4    p=1/1000  T at m=3/5,4/5,1,11/10,6/5,mu(untruncated): 0.7124  0.5297  0.3318  0.2318  0.1318  0.0818
[20] mu=5/4    p=1/4     T at m=3/5,4/5,1,11/10,6/5,mu(untruncated): 0.7549  0.6051  0.4441  0.3554  0.2600  0.2100
[20] mu=7/5    p=1/1000  T at m=3/5,4/5,1,11/10,6/5,mu(untruncated): 0.9207  0.7672  0.5982  0.5038  0.4043  0.2043
[20] mu=7/5    p=1/4     T at m=3/5,4/5,1,11/10,6/5,mu(untruncated): 0.9529  0.8243  0.6942  0.6263  0.5585  0.4263
Q16  mu=7/5    p=1/1000  T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1294  1.0487  0.9991  0.9841  0.9843  1.0065  1.0393  1.0680
Q16  mu=7/5    p=1/20    T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1380  1.0657  1.0245  1.0175  1.0217  1.0455  1.0753  1.1043
Q16  mu=7/5    p=1/10    T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1430  1.0740  1.0357  1.0304  1.0347  1.0532  1.0780  1.1064
Q16  mu=7/5    p=1/4     T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1509  1.0867  1.0544  1.0538  1.0590  1.0772  1.0955  1.1114
Q16  mu=7/5    p=7/20    T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1547  1.0947  1.0673  1.0722  1.0777  1.0901  1.1079  1.1305
Q16  mu=7/5    p=3/8     T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1557  1.0966  1.0708  1.0759  1.0824  1.0939  1.1134  1.1352
Q16  mu=29/20  p=1/1000  T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1768  1.1022  1.0594  1.0505  1.0544  1.0747  1.1131  1.1747
Q16  mu=29/20  p=1/20    T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1768  1.1022  1.0583  1.0469  1.0492  1.0636  1.0886  1.1297
Q16  mu=29/20  p=1/10    T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1768  1.1029  1.0612  1.0516  1.0541  1.0667  1.0894  1.1331
Q16  mu=29/20  p=1/4     T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1795  1.1116  1.0766  1.0755  1.0818  1.0973  1.1152  1.1477
Q16  mu=29/20  p=7/20    T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1828  1.1195  1.0910  1.0979  1.1068  1.1182  1.1352  1.1761
Q16  mu=29/20  p=3/8     T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1836  1.1216  1.0949  1.1035  1.1132  1.1243  1.1430  1.1831
R12  mu=7/5    p=1/1000  T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.0668  0.9566  0.8774  0.8245  0.8093  0.7917  0.7410  0.6410
R12  mu=7/5    p=1/20    T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.0861  1.0105  0.9807  0.9830  0.9926  1.0040  1.0257  0.9466
R12  mu=7/5    p=1/10    T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1117  1.0488  1.0192  1.0212  1.0357  1.0516  1.0766  1.0184
R12  mu=7/5    p=1/4     T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1423  1.0826  1.0593  1.0720  1.0871  1.0924  1.0976  1.0936
R12  mu=7/5    p=1/3     T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1496  1.0919  1.0676  1.0745  1.0799  1.0841  1.0806  1.1023
R12  mu=7/5    p=7/20    T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1506  1.0935  1.0689  1.0732  1.0796  1.0827  1.0763  1.1007
R12  mu=29/20  p=1/1000  T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1804  1.1117  1.0847  1.0876  1.1050  1.1224  1.1308  1.0370
R12  mu=29/20  p=1/20    T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1870  1.1222  1.0949  1.0951  1.1065  1.1185  1.1364  1.0864
R12  mu=29/20  p=1/10    T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1893  1.1255  1.0961  1.0954  1.1177  1.1398  1.1654  1.1467
R12  mu=29/20  p=1/4     T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1941  1.1291  1.1101  1.1156  1.1326  1.1431  1.1456  1.1586
R12  mu=29/20  p=1/3     T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1956  1.1349  1.1133  1.1149  1.1246  1.1305  1.1262  1.1577
R12  mu=29/20  p=7/20    T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.1959  1.1361  1.1140  1.1147  1.1244  1.1292  1.1228  1.1538
R12  mu=37/25  p=1/1000  T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.2019  1.1354  1.1115  1.1165  1.1361  1.1556  1.1723  1.0857
R12  mu=37/25  p=1/20    T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.2019  1.1337  1.1036  1.1024  1.1209  1.1434  1.1726  1.1323
R12  mu=37/25  p=1/10    T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.2033  1.1354  1.1063  1.1108  1.1369  1.1624  1.1927  1.1917
R12  mu=37/25  p=1/4     T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.2072  1.1428  1.1262  1.1285  1.1434  1.1528  1.1584  1.1810
R12  mu=37/25  p=1/3     T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.2101  1.1506  1.1294  1.1287  1.1376  1.1441  1.1435  1.1800
R12  mu=37/25  p=7/20    T at m=2/5,3/5,4/5,1,11/10,6/5,13/10,mu(untruncated): 1.2106  1.1521  1.1303  1.1275  1.1368  1.1421  1.1408  1.1782
S20  mu=7/5    p=1/1000  T at m=4/5,1,6/5,mu(untruncated): 0.9120  0.9046  1.0098  1.2629
S20  mu=7/5    p=1/10    T at m=4/5,1,6/5,mu(untruncated): 0.9833  0.9991  1.0816  1.1505
S20  mu=7/5    p=1/4     T at m=4/5,1,6/5,mu(untruncated): 1.0257  1.0466  1.0253  0.9754
S20  mu=7/5    p=7/20    T at m=4/5,1,6/5,mu(untruncated): 1.0414  1.0482  1.0078  0.9830
S20  mu=29/20  p=1/1000  T at m=4/5,1,6/5,mu(untruncated): 0.9902  0.9911  1.0786  1.3729
S20  mu=29/20  p=1/10    T at m=4/5,1,6/5,mu(untruncated): 1.0369  1.0503  1.1072  1.1222
S20  mu=29/20  p=1/4     T at m=4/5,1,6/5,mu(untruncated): 1.0652  1.0781  1.0553  1.0058
S20  mu=29/20  p=7/20    T at m=4/5,1,6/5,mu(untruncated): 1.0785  1.0819  1.0424  1.0086
X32  mu=13/10  p=1/1000  T at m=4/5,1,6/5,mu(untruncated): 0.8040  0.8143  0.8321  0.8229
X32  mu=13/10  p=1/4     T at m=4/5,1,6/5,mu(untruncated): 0.9392  1.0015  0.9404  0.8801
X32  mu=13/10  p=2/5     T at m=4/5,1,6/5,mu(untruncated): 0.9753  0.9633  0.8917  0.8534
X20  mu=13/10  p=1/1000  T at m=4/5,1,6/5,mu(untruncated): 0.8240  0.8445  0.8879  0.8991
X20  mu=13/10  p=1/4     T at m=4/5,1,6/5,mu(untruncated): 0.9298  1.0032  0.9398  0.8770
X20  mu=13/10  p=2/5     T at m=4/5,1,6/5,mu(untruncated): 0.9692  0.9625  0.8793  0.8473
Y20  mu=13/10  p=1/1000  T at m=4/5,1,6/5,mu(untruncated): 0.8327  0.8699  0.9061  0.9066
Y20  mu=13/10  p=1/4     T at m=4/5,1,6/5,mu(untruncated): 0.9414  0.9796  0.8796  0.8029
Y20  mu=13/10  p=2/5     T at m=4/5,1,6/5,mu(untruncated): 0.9692  0.9115  0.8241  0.7888
W20  mu=13/10  p=1/1000  T at m=4/5,1,6/5,mu(untruncated): 0.8847  0.8966  0.9029  0.9000
W20  mu=13/10  p=1/4     T at m=4/5,1,6/5,mu(untruncated): 0.9614  0.9596  0.9361  0.9100
W20  mu=13/10  p=2/5     T at m=4/5,1,6/5,mu(untruncated): 0.9654  0.9460  0.9186  0.9013
P20  mu=13/10  p=1/1000  T at m=4/5,1,6/5,mu(untruncated): 0.7998  0.7762  0.7666  0.7983
P20  mu=13/10  p=1/4     T at m=4/5,1,6/5,mu(untruncated): 0.8598  0.8473  0.8253  0.8194
P20  mu=13/10  p=2/5     T at m=4/5,1,6/5,mu(untruncated): 0.8896  0.8788  0.8652  0.8758
[20] mu=13/10  p=1/1000  T at m=4/5,1,6/5,mu(untruncated): 0.6158  0.4250  0.2250  0.1250
[20] mu=13/10  p=1/4     T at m=4/5,1,6/5,mu(untruncated): 0.6812  0.5309  0.3624  0.2707
[20] mu=13/10  p=2/5     T at m=4/5,1,6/5,mu(untruncated): 0.7163  0.5895  0.4682  0.4255
```

### `phim5.py`

```text
Q16 mu=29/20: 48 grid points, README-count min T = 1.046929 at (p,m)=(1/20,1); README count == periodic count at every point: True
R12 mu=29/20: 48 grid points, README-count min T = 1.037008 at (p,m)=(1/1000,29/20); README count == periodic count at every point: True
R12 mu=37/25: 48 grid points, README-count min T = 1.085654 at (p,m)=(1/1000,37/25); README count == periodic count at every point: True
Q16 mu=7/5: 16 grid points, README-count min T = 0.984147 at (p,m)=(1/1000,1); README count == periodic count at every point: True
X32 mu=7/5: 16 grid points, README-count min T = 0.896728 at (p,m)=(7/20,7/5); README count == periodic count at every point: True
```

### `phi.py` (n=40 and n=80, p=1/4; m=1 and untruncated)

```text
[n], n=40                mu=1.07 p=0.25  Phi_trunc=0.0516  (mu-1)+Phi=0.1216  | untruncated Phi=0.0516
[n], n=40                mu=1.30 p=0.25  Phi_trunc=0.2030  (mu-1)+Phi=0.5030  | untruncated Phi=0.2330
[n], n=40                mu=1.50 p=0.25  Phi_trunc=0.3163  (mu-1)+Phi=0.8163  | untruncated Phi=0.5352
primes<=173 (40)         mu=1.07 p=0.25  Phi_trunc=0.5237  (mu-1)+Phi=0.5937  | untruncated Phi=0.5826
primes<=173 (40)         mu=1.30 p=0.25  Phi_trunc=0.5588  (mu-1)+Phi=0.8588  | untruncated Phi=0.8705
primes<=173 (40)         mu=1.50 p=0.25  Phi_trunc=0.5721  (mu-1)+Phi=1.0721  | untruncated Phi=1.1657
g[N,2N]-type: 41..80     mu=1.07 p=0.25  Phi_trunc=0.3939  (mu-1)+Phi=0.4639  | untruncated Phi=0.4450
g[N,2N]-type: 41..80     mu=1.30 p=0.25  Phi_trunc=0.5187  (mu-1)+Phi=0.8187  | untruncated Phi=0.8126
g[N,2N]-type: 41..80     mu=1.50 p=0.25  Phi_trunc=0.5336  (mu-1)+Phi=1.0336  | untruncated Phi=1.1003
[n] n=80                 mu=1.07 p=0.25  Phi_trunc=0.0515  (mu-1)+Phi=0.1215  | untruncated Phi=0.0515
[n] n=80                 mu=1.30 p=0.25  Phi_trunc=0.2080  (mu-1)+Phi=0.5080  | untruncated Phi=0.2369
[n] n=80                 mu=1.50 p=0.25  Phi_trunc=0.3272  (mu-1)+Phi=0.8272  | untruncated Phi=0.5425
random 40 in [1,2000]    mu=1.07 p=0.25  Phi_trunc=0.5322  (mu-1)+Phi=0.6022  | untruncated Phi=0.6015
random 40 in [1,2000]    mu=1.30 p=0.25  Phi_trunc=0.5575  (mu-1)+Phi=0.8575  | untruncated Phi=0.8931
random 40 in [1,2000]    mu=1.50 p=0.25  Phi_trunc=0.5757  (mu-1)+Phi=1.0757  | untruncated Phi=1.1883
```

### `phiscan.py` (float)

```text
intervals [A,A+n), n=60 mu=1.300 p=0.25: max Phi=0.5995 at A=235 (A/N=5.09); need Phi < 2-mu=0.700; all: 0.20 0.37 0.43 0.43 0.49 0.54 0.53 0.51 0.53 0.53 0.55 0.57 0.57 0.56 0.56 0.56 0.57 0.60 0.60 0.59 0.58
intervals [A,A+n), n=60 mu=1.200 p=0.25: max Phi=0.5917 at A=270 (A/N=5.40); need Phi < 2-mu=0.800; all: 0.13 0.34 0.42 0.41 0.47 0.53 0.52 0.51 0.53 0.53 0.54 0.57 0.57 0.55 0.55 0.56 0.57 0.59 0.59 0.58 0.58
intervals [A,A+n), n=60 mu=1.200 p=0.50: max Phi=0.6766 at A=300 (A/N=6.00); need Phi < 2-mu=0.800; all: 0.24 0.43 0.51 0.51 0.57 0.60 0.59 0.59 0.62 0.63 0.64 0.66 0.66 0.65 0.66 0.67 0.66 0.67 0.67 0.67 0.68
intervals [A,A+n), n=60 mu=1.071 p=0.50: max Phi=0.6457 at A=302 (A/N=5.39); need Phi < 2-mu=0.929; all: 0.15 0.36 0.48 0.48 0.53 0.58 0.57 0.56 0.59 0.60 0.61 0.62 0.63 0.63 0.64 0.64 0.64 0.63 0.65 0.64 0.64
evens-ish 2*[A..]            n=60 mu=1.30 p=0.25 Phi=0.4304
two dilates 2,3 of [N/2..]   n=60 mu=1.30 p=0.25 Phi=0.4346
multiples of 6 + odd         n=60 mu=1.30 p=0.25 Phi=0.3557
smooth: 2^a3^b5^c7^d         n=60 mu=1.30 p=0.25 Phi=0.1441
[N,2N] cap odd + [N/2,N] size 46
random in [N,3N]             n=60 mu=1.30 p=0.25 Phi=0.4814
random in [1,2N]             n=60 mu=1.30 p=0.25 Phi=0.3874
```

### Hill-climb results (float; BEST = phisearch.py, BESTMIN = phimin.py, BEST2 = phimm.py)

```text
BEST n=20 Hmax=60 mu=1.300 p=0.25: Phi=0.7032 (mu-1+Phi=1.0032) V=[2, 3, 4, 5, 6, 7, 8, 10, 23, 27, 29, 31, 52, 53, 54, 55, 56, 57, 58, 59]
BEST n=24 Hmax=400 mu=1.300 p=0.25: Phi=0.6716 (mu-1+Phi=0.9716) V=[182, 256, 261, 272, 289, 304, 320, 323, 336, 340, 357, 361, 368, 370, 373, 374, 378, 380, 385, 390, 391, 396, 399, 400]
BEST n=32 Hmax=500 mu=1.300 p=0.25: Phi=0.6506 (mu-1+Phi=0.9506) V=[90, 204, 228, 247, 273, 299, 325, 338, 344, 351, 352, 368, 376, 377, 384, 388, 392, 394, 400, 403, 404, 410, 412, 413, 415, 416, 424, 432, 445, 464, 481, 496]
BEST n=32 Hmax=96 mu=1.300 p=0.25: Phi=0.7015 (mu-1+Phi=1.0015) V=[2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 14, 16, 37, 41, 43, 47, 49, 51, 82, 83, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96]
BEST n=20 Hmax=60 mu=1.150 p=0.15: Phi=0.6100 (mu-1+Phi=0.7600) V=[1, 2, 3, 4, 5, 7, 8, 9, 11, 27, 29, 31, 32, 33, 34, 35, 37, 38, 58, 59]
BEST n=20 Hmax=60 mu=1.250 p=0.15: Phi=0.6548 (mu-1+Phi=0.9048) V=[1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 25, 27, 29, 31, 32, 54, 56, 57, 58, 59]
BEST n=20 Hmax=60 mu=1.350 p=0.15: Phi=0.7297 (mu-1+Phi=1.0797) V=[1, 2, 3, 4, 5, 6, 7, 8, 10, 27, 29, 31, 52, 53, 54, 55, 56, 57, 58, 59]
BEST n=20 Hmax=60 mu=1.150 p=0.40: Phi=0.6484 (mu-1+Phi=0.7984) V=[13, 14, 16, 17, 18, 19, 22, 23, 25, 46, 47, 49, 50, 51, 52, 53, 54, 57, 58, 59]
BEST n=20 Hmax=60 mu=1.250 p=0.40: Phi=0.6701 (mu-1+Phi=0.9201) V=[4, 5, 7, 8, 10, 11, 23, 25, 26, 27, 29, 31, 32, 33, 34, 51, 54, 57, 58, 59]
BEST n=20 Hmax=60 mu=1.350 p=0.40: Phi=0.6902 (mu-1+Phi=1.0402) V=[1, 2, 4, 5, 6, 7, 8, 23, 25, 27, 29, 31, 47, 50, 52, 53, 54, 56, 57, 58]
BEST n=20 Hmax=60 mu=1.150 p=0.60: Phi=0.6996 (mu-1+Phi=0.8496) V=[22, 26, 32, 34, 37, 38, 39, 40, 41, 42, 43, 46, 47, 50, 51, 53, 54, 57, 58, 59]
BEST n=20 Hmax=60 mu=1.250 p=0.60: Phi=0.7229 (mu-1+Phi=0.9729) V=[10, 14, 22, 33, 37, 39, 41, 43, 46, 47, 48, 49, 50, 51, 52, 53, 54, 57, 58, 59]
BEST n=20 Hmax=60 mu=1.350 p=0.60: Phi=0.7520 (mu-1+Phi=1.1020) V=[10, 14, 33, 39, 41, 43, 44, 45, 46, 47, 48, 50, 51, 52, 53, 54, 56, 57, 58, 59]
BEST n=20 Hmax=60 mu=1.150 p=1.00: Phi=0.7815 (mu-1+Phi=0.9315) V=[22, 26, 32, 33, 34, 37, 38, 39, 41, 42, 43, 45, 46, 47, 48, 50, 51, 53, 57, 59]
BEST n=20 Hmax=60 mu=1.250 p=1.00: Phi=0.8183 (mu-1+Phi=1.0683) V=[22, 26, 28, 30, 32, 33, 34, 37, 38, 39, 41, 42, 43, 45, 46, 47, 51, 53, 57, 59]
BEST n=20 Hmax=60 mu=1.350 p=1.00: Phi=0.8508 (mu-1+Phi=1.2008) V=[31, 33, 37, 39, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57, 58, 59]
BEST n=20 Hmax=60 mu=1.450 p=0.05: Phi=0.6714 (mu-1+Phi=1.1214) V=[1, 2, 3, 4, 5, 6, 7, 8, 10, 25, 27, 29, 31, 52, 53, 54, 55, 56, 57, 58]
BEST n=20 Hmax=60 mu=1.400 p=0.02: Phi=0.6764 (mu-1+Phi=1.0764) V=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 29, 31, 33, 53, 54, 55, 56, 57, 58, 59]
BEST n=20 Hmax=60 mu=1.400 p=0.05: Phi=0.6974 (mu-1+Phi=1.0974) V=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 27, 29, 31, 53, 54, 55, 56, 57, 58, 59]
BEST n=20 Hmax=60 mu=1.400 p=0.30: Phi=0.6930 (mu-1+Phi=1.0930) V=[1, 2, 4, 5, 6, 7, 8, 10, 23, 25, 27, 29, 46, 50, 51, 52, 53, 54, 56, 57]
BESTMIN n=16 Hmax=48 mu=1.300: min_p[(mu-1)+Phi_p]=0.8738 V=[2, 4, 5, 6, 7, 8, 10, 19, 23, 25, 27, 29, 44, 46, 47, 48]
BESTMIN n=16 Hmax=48 mu=1.400: min_p[(mu-1)+Phi_p]=1.0155 V=[1, 2, 3, 4, 5, 6, 8, 10, 19, 21, 41, 42, 43, 44, 46, 48]
BESTMIN n=20 Hmax=200 mu=1.350: min_p[(mu-1)+Phi_p]=0.9760 V=[6, 9, 12, 13, 14, 15, 16, 17, 19, 21, 22, 46, 50, 81, 87, 93, 106, 171, 174, 196]
BESTMIN n=20 Hmax=60 mu=1.300: min_p[(mu-1)+Phi_p]=0.8585 V=[13, 14, 15, 16, 17, 18, 19, 22, 23, 25, 26, 46, 47, 48, 49, 50, 51, 53, 54, 58]
BESTMIN n=20 Hmax=60 mu=1.350: min_p[(mu-1)+Phi_p]=0.9070 V=[11, 13, 14, 15, 16, 17, 18, 19, 20, 22, 23, 39, 43, 46, 47, 49, 50, 51, 53, 54]
BESTMIN n=20 Hmax=60 mu=1.400: min_p[(mu-1)+Phi_p]=0.9740 V=[1, 2, 11, 12, 13, 14, 15, 16, 17, 18, 19, 23, 41, 43, 44, 46, 47, 49, 50, 58]
BEST2 n=12 Hmax=120 mu=1.480: min_{p,m} T=1.1046 V=[1, 7, 8, 9, 10, 11, 24, 26, 27, 43, 75, 112]
BEST2 n=12 Hmax=36 mu=1.480: min_{p,m} T=1.0247 V=[2, 3, 5, 7, 13, 14, 15, 19, 31, 32, 34, 36]
BEST2 n=16 Hmax=160 mu=1.450: min_{p,m} T=1.0495 V=[22, 23, 24, 26, 28, 66, 67, 68, 70, 72, 74, 75, 78, 89, 114, 160]
BEST2 n=16 Hmax=48 mu=1.300: min_{p,m} T=0.8592 V=[11, 12, 13, 14, 15, 16, 17, 18, 19, 34, 37, 38, 40, 41, 43, 46]
BEST2 n=16 Hmax=48 mu=1.400: min_{p,m} T=0.9791 V=[4, 8, 10, 11, 13, 14, 16, 17, 19, 33, 36, 37, 38, 39, 42, 46]
BEST2 n=16 Hmax=48 mu=1.450: min_{p,m} T=0.9865 V=[2, 4, 5, 6, 7, 8, 17, 19, 21, 29, 41, 43, 45, 46, 47, 48]
BEST2 n=20 Hmax=60 mu=1.400: min_{p,m} T=0.9413 V=[2, 4, 5, 8, 10, 12, 13, 14, 16, 17, 19, 41, 46, 47, 50, 53, 54, 56, 57, 58]
BEST2 n=20 Hmax=60 mu=1.450: min_{p,m} T=1.0002 V=[1, 2, 4, 5, 7, 10, 14, 19, 23, 27, 33, 51, 52, 53, 54, 56, 57, 58, 59, 60]
```
