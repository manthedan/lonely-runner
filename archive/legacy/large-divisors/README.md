# Projecting by primes larger than the hit count

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

In [the projection of a mixed integral](../prime-multipliers/projection.md#3-projecting-across-the-lists) we project a time $`t`$ to $`pt`$ with $`p`$ just smaller than the normalized hit count. A large count then survives at the new scale. For larger primes this can fail. We bound the resulting low-count contribution using just one hit list. Saturation requires much of the square integral of an independent Fourier sum to be carried at a **specific level**, which can be polynomially small.

## 1. Setting

Write $`[z]=\lim\log_N |z|`$ on subsequences. Use $`\lesssim,\gtrsim,\asymp_*`$ to allow uniform factors $`N^{o(1)}`$. Consider polynomial scales

```math
[P]=\alpha<1/2,\qquad [A]=a,\qquad [D]=d,\qquad
0<a<d<\alpha,\qquad L=P/D,\quad R=D/A.
```

Use primes $`p\in[D,2D]`$ and assume

```math
d\le 2a,\qquad \alpha+2d-a<1,\qquad
3\alpha-d-2a\le1. \tag{1}
```

A hit list $`V`$ has at most $`N`$ positive integers in $`(Y/2,Y]`$, with $`[Y]=\mu`$ and

```math
1<\mu<2-\alpha+a.
```

Assume along no subsequence does a translate of an arithmetic progression of length $`\lesssim N`$ contain $`\gtrsim N`$ labels. Put $`\mu_q=N^{-1}\#\{v\in V:q\mid v\}`$. As in [the pruning bound](../relative-heights/centers.md#1-deleting-highly-populated-progressions), suppose for some fixed $`\delta>0`$

```math
q\mu_q>(Y/N)N^{-\delta}
  \qquad\Longrightarrow\qquad P\mu_q\lesssim1. \tag{2}
```

For a real lift of $`t`$ count hits $`|vt-n|\le B/P`$ for $`v\in V`$, $`n\in\mathbb Z`$, where $`1\le B\lesssim1`$. Normalize the count by multiplying by $`P/N`$, writing $`X(t)`$ for the result and $`T(t)`$ for the same count after dropping one most populated center $`n/v`$. For $`u=pt\bmod1`$ define $`X'(u),T'(u)`$ in exactly the same way with multiplier scale $`L`$ and width parameter $`2B`$.

Take a measurable $`S`$ in the circle with $`T(t)\asymp_* A`$ on $`S`$. For each $`t\in S`$ allow any primes $`p`$ as above for which $`T'(pt)\lesssim1`$, using measurable choices with uniform bounds. We denote the allowed set by $`\mathcal P(t)`$.

Independently take any set $`W\subset[1,Z]`$ of at most $`N`$ integers with $`[Z]>1`$, and put

```math
F(s)=\frac1N\sum_{w\in W} b_w e^{2\pi i w s},
  \qquad |b_w|\le1.
```

All scales are polynomial in $`N`$. In each term below use any positive integers $`m\asymp_* L`$, again with uniform bounds. The choices may depend measurably on $`p,t`$.

## 2. A test on prime dilations

**Theorem 1.** In this setting

```math
I=A^2\int_S\sum_{p\in\mathcal P(t)}
\sum_m |F(mpt)|\,dt\ \lesssim\ P/N. \tag{3}
```

If $`I\gtrsim P/N`$ then

```math
\big|\{s:|F(s)|\asymp_*1/R\}\big|\gtrsim R^2/N. \tag{4}
```

Here and in the next conclusion one may choose common subpower tolerance factors. In fact we may restrict the sum to terms at this level and keep $`I\gtrsim P/N`$, using only one $`m`$ per $`p,t`$. On a subset of $`S`$ of measure $`\gtrsim P/(N A^3)`$ there are $`\gtrsim D`$ such primes per $`t`$. Furthermore there are $`\gtrsim R^2/N`$ measure of $`s`$ in (4) such that

* $`\gtrsim L^2`$ pairs $`(m,j)`$, $`0\le j<m`$, give $`u=(s+j)/m`$,
* each such $`u`$ arises as $`pt\bmod1`$ on $`\gtrsim R`$ distinct branches $`(p,t)`$ of the restricted sum.

One may therefore save a fixed power in (3) by excluding the level (4) even on subsequences. For example it suffices that $`E(W)\le N^{3-\xi}`$ with $`\xi>2(d-a)`$, since then $`\int|F|^4\le E(W)/N^4`$ is too small. Here $`E(W)`$ is the number of ordered coincidences of pair sums in $`W`$.

**Scope.** The estimate allows arbitrary phases on individual labels and upper bounds the absolute sum also with either sign of the multipliers by conjugation. When two hit counts in a mixed integral are at most $`\lesssim A`$ with the indicated test using one of them, (3) applies to the low projected part at this divisor scale. It does not estimate terms with a power-large projected count or exclude (4) in general. It leaves the single-grid question open.

## 3. Proof guide

* [Harmonic estimates](bands.md) control the absolute sum at the projected angle down to the level $`1/R`$. For a saturated set with sufficiently few rational approximations, the graph theorem in Dense Completion forces a single multiplier to reach this level.
* [Simultaneous classes](classes.md) bound the number of contributing preimages of one angle by $`\lesssim R`$. The count uses classes at several primes sharing primitive vectors in a short strip. A separate argument discards centers of high multiplicity.
* [Expansion](expansion.md) proves (3) and checks the rational approximation condition. The primes $`p`$ first bring the approximations back to the original times. A fresh family of smaller primes then expands the set of those times enough for the many-hit test.

## 4. Finite checks

Run `python3 -IB check.py` in this directory. The [script](check.py) uses only integer and rational arithmetic. Expected output includes

* 147,137 exponent tests on meshes of denominator through 25, including 9,984 at the extreme center multiplicity,
* 18,895 projected centers, 29,414 intersections of two classes and 1,564 of three classes with at least two primitive vectors each,
* 7,628 projected ordered pairs testing the inverse congruence and branch count,
* 13,343 common approximants at several primes. Of these, 10,706 have all the participating primes dividing the reduced denominator. This last exceptional case explains the use of a power-growing number of primes in [Expansion §2](expansion.md#2-common-fractions).

These checks cover the finite arithmetic only.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
