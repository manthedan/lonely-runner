# Almost covers in planar boxes of arbitrary side lengths

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Suppose an almost cover by at most $`N`$ positive integer speeds lies in a centered two-generator progression of volume $`N^{1+o(1)}`$. Then either a common grid of length $`N^{1+o(1)}`$ contains a positive fraction of the labels, or one bounded three-term equation holds on the coefficient vectors for a positive fraction of pairs. The second outcome forces additive energy of order $`N^3`$.

We remove the side-length hypotheses of the [narrower-box theorem](../narrow-boxes/README.md#1-theorem) in the plane. In particular the result applies to translated one-dimensional progressions at every height, including the range near $`N^2`$.

## 1. Theorem

Fix $`0<\delta<1`$. There are constants $`0<c_*<1`$, $`B_*<\infty`$ and $`N_0`$ depending only on $`\delta`$ with the following property. Let $`V`$ be a set of at most $`N`$ distinct positive integers with $`N\ge N_0`$ and uncovered probability

```math
p_N(V)=\Pr_t(\|v t\|>1/N\text{ for every }v\in V)<c_*.
```

Here $`t`$ is uniform modulo one and $`\|\cdot\|`$ denotes distance to the nearest integer. Take a primitive integer vector $`n=(A,B)`$ and integral half-lengths $`1\le I\le J`$. For each $`v\in V`$ choose an integral row $`b_v`$ in $`[-I,I]\times[-J,J]`$ with $`v=n\cdot b_v`$. Put

```math
K=IJ/N,\qquad H=\max(|A|I,|B|J)/N.
```

Assume

```math
\log H\ge(\log N)^\delta,\qquad K\le\min(N,H)^{c_*}.
```

Then at least one of the following holds.

1. At least $`c_*N`$ labels belong to $`|B|\{1,\ldots,J\}`$.
2. Some primitive integral $`a=(a_1,a_2,a_3)`$ with nonzero entries and $`\|a\|_\infty\le B_*`$ gives at least $`c_*N^2`$ ordered triples of distinct labels satisfying

```math
\sum_i a_i b_{v_i}=0,\qquad
\min_{i<j}H(v_i,v_j)\ge N\sqrt H,\qquad
H(v,w)=\frac{\max(v,w)}{\gcd(v,w)},
```

with every pair of the coefficient rows independent.

The second alternative implies $`\sum_i a_i v_i=0`$ on the same triples and

```math
E(V)=\#\{(v_1,v_2,v_3,v_4)\in V^4:v_1+v_2=v_3+v_4\}
  \ge c_*^2 N^3
```

by [Cauchy on scaled differences](../dense-boxes/README.md#2-consequences).

## 2. Consequences

Call a sequence an almost cover if $`p_N(V)\to0`$ as $`N\to\infty`$. Suppose only that $`IJ\le N^{1+o(1)}`$. Take $`\delta=1/2`$ in the theorem. If the height or volume hypothesis fails then $`H\le N^{o(1)}`$, so the whole set lies in $`[1,2NH]`$. Otherwise the first alternative supplies a common grid of length at most $`NK`$, or the second gives the bounded equation. This proves the opening assertion for each sufficiently large $`N`$, with uniform positive fractions. The equation may be chosen from a fixed finite list.

In particular any such almost cover with $`E(V)=o(N^3)`$ has a common grid of length $`N^{1+o(1)}`$ containing $`\gg N`$ labels. The [common-grid criterion](../grid-inverse/README.md#the-equivalence) then gives a raw third moment of at least $`N^{1-o(1)}`$ for the number of hits at radius $`1/N`$. A common factor of the two generators can always be divided out before applying these conclusions, then restored by scaling the grid.

For a translated progression take

```math
V\subseteq A+B([-J,J]\cap\mathbb Z),\qquad B\ne0,\qquad
\gcd(A,B)=1,\qquad J=N^{1+o(1)},\qquad
W=\max(|A|,|B|J).
```

For any fixed $`\epsilon>0`$ an almost cover with $`W\ge N^{1+\epsilon}`$ has a translation-invariant three-term equation of bounded coefficients with $`\gg N^2`$ solutions among the selected indices, and energy $`\gg N^3`$. Here $`I=1`$ and the rows are $`(1,j)`$, forcing $`a_1+a_2+a_3=0`$. For $`|B|\ge2`$ no label is on the unshifted grid by coprimality. For $`|B|=1`$ all labels exceed $`J`$ eventually by the bound on $`W`$. Thus the first alternative is excluded in either case.

It follows that for an almost cover in such a progression with $`E(V)=o(N^3)`$ one must have $`W=N^{1+o(1)}`$. This removes the [quadratic range left by the narrower-box estimate](../narrow-boxes/README.md#2-consequences). The results here assume a box for the entire almost-covering set and leave separation for arbitrary sets open.

## 3. Proof of the theorem

If the assertion failed, take counterexamples with $`c_*=1/j`$, $`B_*=j`$ and $`N\to\infty`$ as $`j\to\infty`$. Then $`|V|\ge(1-o(1))N/2`$ by the union bound. Hence $`K\gg1`$ by counting all box rows and $`K=\min(N,H)^{o(1)}`$. Reflect axes so $`A,B>0`$, since a zero entry would give $`H\le K`$ by primitivity. The minimum scaled sup norm of a nonzero kernel vector is $`\lambda=H/K\to\infty`$. Proportional nonzero rows have reduced speed ratio of height at most $`J\le NK<N\sqrt H`$, by writing them as multiples of a primitive row. Only $`o(N)`$ rows have zero first coordinate, so remove them at $`o(1)`$ cost in uncovered probability.

Take $`\sigma=10^{-14}`$. On a subsequence with $`J\ge H^{1+\sigma/2}`$ apply the [narrower-box theorem](../narrow-boxes/README.md#1-theorem) with exponent $`\sigma/2`$ and the given $`\delta`$. Its equation holds on the rows with independent pairs since $`\lambda`$ eventually exceeds three times its fixed coefficient bound. This contradicts the assumed failures on any such infinite subsequence.

When $`H\le N^{1.0001}`$ and $`J<H^{1+\sigma/2}`$ use the new transverse estimates.

* For $`N^{.9999}\le H\le N^{1.0001}`$ the [comparison at quadratic height](critical.md) counts integer multipliers by reducing to one congruence in determinants. The bilinear form estimate of [Bettin and Chandee](https://arxiv.org/pdf/1502.00769#page=2) controls the resulting discrepancy.
* For $`H\le N^{.9999}`$ the [remaining planar comparison](all-boxes.md) uses two frequency coordinates at once. On [regular arcs](unit.md) the unit groups separate the main term. Elsewhere a [progression average](sample.md) controls the off-diagonal terms in the square of each multiplier sum. We combine this with [local estimates](local.md) near short primal or dual vectors and [clipping at separated thresholds](clip.md) on the rest of the torus.

In either range pass to a subsequence with that fixed choice of $`\rho`$, make the preliminary $`o(N)`$ deletions in the transverse estimate and apply [the score argument](../dense-boxes/argument.md#2-choosing-scores). Its hypotheses hold. The speeds are polynomial in $`N`$, and apart from $`O(N^2 H^{-\rho/2+o(1)})`$ pairs the scaled velocities are at least $`H^{-\rho}`$ and the speed gcds at most $`H^\rho`$, by the same pair cuts as in the comparison. Thus the reduced pair heights are at least $`NH^{1-2\rho}`$ on the remaining pairs. The score argument gives, after the cuts, an integrated score at least $`1/100-o(1)`$ on hits with $`\sum_i h_i b_i=0`$, where $`h`$ is the cross product of the reduced speed triple and the hit numerators.

To bound the primitive relation use [the arbitrary-side argument for central scores](../no-kernel/geometry.md#4-consequence-for-central-scores) with $`Q=\max(K,\log N)`$ and the axes reversed. There are $`\gg N`$ rows before scoring. All are shifted in that argument. For each score pattern take a pair of retained hits when all hits are retained, and the discarded hit and one retained hit in a mixed pattern. These pairs have absolute completion loads at most eight. The primitive relation obtained from $`h`$ has every entry nonzero by distinct centers and annihilates both the coefficient rows and the numerators. Its height is at most $`Q^{30}=N^{o(1)}`$ after losing $`o(1)`$ score. The pair determinants are nonzero by the preliminary cuts. Now [exact recovery on vector equations](../dense-boxes/vector-recovery.md#3-bounded-equations-in-hit-scores) applies as in [the dense-box deduction](../dense-boxes/argument.md#4-recovering-a-bounded-equation), since $`NH^{1-2\rho}`$ exceeds both $`N\sqrt H`$ and $`N\exp((\log N)^{\delta/2})`$. It gives a fixed bounded equation with $`\gg N^2`$ triples on a subsequence, contradicting failure.

For $`H>N^{1.0001}`$ the minimum $`\lambda`$ exceeds $`12\cdot10^{10}N`$ eventually. Apply [Theorem B for boxes with no short kernel vector](../no-kernel/README.md#1-results) with $`Q=\max(K,\log N)`$ and the axes reversed. Only its equation alternative is possible after our removal. On the resulting $`\gg N^2`$ triples every pair is independent, since the rank is two and all equation coefficients are nonzero.

When $`H\le N^4`$, the [pair incidence bound](../no-kernel/geometry.md#1-reduced-pair-heights) at polynomial threshold $`R=N\sqrt H`$ gives at most

```math
N^{o(1)} R/\lambda=N^{1+o(1)}/\sqrt H=o(N)
```

independent partners per anchor below this threshold. Each bad pair determines at most one completion in fixed roles, so only $`o(N^2)`$ triples are lost. For $`H>N^4`$ an independent pair gives a nonzero kernel vector

```math
\frac{w b_v-v b_w}{\gcd(v,w)}
```

of scaled sup norm at most $`2H(v,w)`$. Thus $`H(v,w)\ge\lambda/2>N\sqrt H`$. This proves the contradiction also in the last range.

## 4. Finite checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_critical.py
python3 -IB check_orbits.py
python3 -IB check_sampling.py
python3 -IB check_scales.py
```

* [The determinant script](check_critical.py) checks 24,446 determinant fibers and 39,844 phase identities, including both signs and composite moduli.
* [The unit-group script](check_orbits.py) checks 8,900 subgroup phase expansions, 832 operators on units, and 15,600 offset identities.
* [The sampling script](check_sampling.py) checks 1,532,476 progression samples, 65,600 off-diagonal indices and 412,224 local Fourier identities.
* [The power-margin script](check_scales.py) checks the region bounds and all 216 choices of the three clipping ranges.

All four scripts use exact arithmetic. The asymptotic proofs are independent of these checks.
