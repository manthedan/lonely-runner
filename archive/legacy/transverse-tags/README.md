# Small prime tags and angular Fourier sums

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We bound an angular sum on events where multiplication by a small prime sends the angle into a prescribed small set. The prime can vary with the angle. The result requires an exclusion of rational approximations on the event, and coprimality of both the multipliers and the labels with the tag. Individual Fourier coefficients may be large. There is no assumption on the additive energy of the labels.

## 1. Main result

Use polynomial scales as $`N\to\infty`$ and $`\lesssim,\gtrsim,\asymp_*`$ allowing uniform subpower factors $`N^{o(1)}`$. Fix $`\epsilon>0`$. Take

```math
P,D\ge N^\epsilon,\qquad D^2\le h N^{-\epsilon},
  \qquad P^2 D^2\le N^{1-\epsilon},
  \qquad Y=Nh,\quad X=YP,\quad K=hP^2.
```

Thus $`P`$ can be any positive power strictly below $`N^{1/2}`$, with suitable $`D,h,\epsilon`$.

Use a set of primes $`\mathcal P\subset[D,2D]`$. Let $`V`$ consist of at most $`N`$ distinct positive integers $`\le Y`$ and write

```math
F(s)=N^{-1}\sum_{v\in V}c_v e(vs),\qquad
e(u)=\exp(2\pi i u),\qquad |c_v|\le1.
```

Assume $`p\nmid v`$ for every $`p\in\mathcal P,\ v\in V`$.

For measurable $`E`$ on the circle assume, for some fixed $`c>0`$, that

```math
|E\cap\mathcal C|\ \lesssim\
N^{-c}\frac{K+\sum_{q,U} qU}{X}, \tag{1}
```

where $`\mathcal C`$ is the union of the arcs of radius $`U/X`$ about all fractions of denominator $`q`$, for any finite family of pairs of integers $`q\ge1`$ and reals $`U\ge1`$.

**Theorem 1.** Let $`\mathcal Z`$ be a union of $`\lesssim K/D^2`$ arcs of length $`\lesssim D/X`$. Use any measurable coefficients with $`|b_{p,m}(z)|\le1`$. For some fixed $`\xi>0`$, eventually

```math
\int_E
\max_{\substack{p\in\mathcal P\\pt\in\mathcal Z}}
  \left|\sum_{m\asymp_*P,\ p\nmid m} b_{p,m}(pt) F(mt)\right|\,dt
\ \le\ N^{-\xi}\frac{P}{N}. \tag{2}
```

Use zero for the maximum over the empty set. Integer multipliers range over any common support at the indicated scale, using $`|m|`$ for comparisons.

For example $`\mathcal Z`$ can depend on a first angular sum at lengths $`P/p`$, with (2) testing a second sum at length $`P`$. The theorem addresses nonzero correlations away from rational arcs. It leaves other parts of the triple-count problem and the Lonely Runner conjecture open.

## 2. A discrete estimate

Take $`\lesssim K/D^2`$ points $`z`$ on the circle at spacing $`\gtrsim D/X`$, using representatives in $`[0,1)`$. For $`p\in\mathcal P,\ 0\le j<p`$ integral use the angle

```math
x=(z+j)/p.
```

Give each such triple $`(z,p,j)`$ a complex coefficient $`a_{z,p,j}`$ of modulus at most one. Require that the multiset of angles with nonzero coefficients has $`\lesssim1`$ points in every arc of length $`1/X`$, and satisfies

```math
\#\{x\in\mathcal C\}\lesssim N^{-c}(K+\sum qU) \tag{3}
```

with multiplicities for the families of (1).

**Lemma 2.** Under these conditions, for arbitrary complex coefficients $`|b_{z,p,m}|\le1`$, one has

```math
\left|\sum_{z,p,j}a_{z,p,j}
\sum_{m\asymp_* P,\ p\nmid m}b_{z,p,m} F(mx)\right|
  \le K N^{-\xi} \tag{4}
```

for some fixed $`\xi>0`$ and sufficiently large $`N`$.

The proof uses [the compressed frequencies](levels.md), [transfer of rational covers](covers.md) and [the final correlation](correlation.md) via [Digit Graphs Theorem 1](../digit-graphs/README.md#1-the-result). The discrete coefficient $`b`$ depends on the base point and the prime but has no dependence on the branch $`j`$.

## 3. From discrete to continuous

Here and below we use the [projection bound](../double-angles/compression.md#1-a-shortest-label-scale)

```math
\sum_y n_y^2\lesssim J L^2(1+J L/T), \tag{5}
```

where the inputs are $`\lesssim J`$ points on the circle at spacing $`\gtrsim 1/T`$, the outputs $`y`$ have spacing $`\gtrsim L/T`$ and $`n_y`$ counts input and positive integer multiplier pairs with multiplier $`\asymp_* L`$ landing within $`\lesssim L/T`$ of $`y`$. Assume $`L/T`$ saves a power. We may also allow $`\lesssim1`$ inputs per interval of length $`1/T`$ by coloring into subpower many separated sets and using Cauchy–Schwarz.

For a partition at width $`\asymp1/Y`$,

```math
\sum_I\sup_I |F|^2\lesssim h. \tag{6}
```

Indeed this follows from $`\int(|F|^2+Y^{-2}|F'|^2)\ll 1/N`$ by the one-dimensional Sobolev inequality. It holds also after translation of $`F`$.

It suffices to consider positive $`m`$, splitting signs and conjugating coefficients for the other half. Partition $`[0,1)`$ into equal cells of length $`s\asymp D/X`$, keeping all those meeting $`\mathcal Z`$. There are $`\lesssim K/D^2`$ cells. Their lifts cover the support in (2) by $`\lesssim K`$ intervals of length $`O(1/X)`$. On any such union we have

```math
\int S(t)^2\,dt\lesssim K/X,\qquad
S(t)=\sum_{m\asymp_*P}|F(mt)|.
```

To see this, cover by cells of a fixed partition at width $`\asymp1/X`$ and choose any $`\lesssim J`$ sample points, at most one per such cell, for $`1\le J\lesssim K`$. The sum of $`S`$ on these samples is $`\lesssim\sqrt{JP^2h}=\sqrt{JK}`$ up to subpowers by (5) at $`L=P,T=X`$, Cauchy–Schwarz and (6). We used $`K/Y`$ power-small. Ordering the suprema decreasingly gives the square bound by harmonic summation.

Suppose now that the left of (2) is $`\gtrsim P/N=K/X`$ along a subsequence. Assign each contributing point to one prime attaining the maximum, hence to one lifted cell. Keep only the assigned portions of measure at least $`\gtrsim1/X`$, choosing the common threshold small enough to preserve at least half our integral. Indeed we may pay any sufficiently small subpower multiple of $`K/X`$ in total discarded measure by the square bound and Cauchy–Schwarz. Use phases to realize absolute values.

Parametrize a base cell by $`z=z_0+u s,\ 0\le u<1`$. At common $`u`$ use the points $`x=(z+j)/p`$ in the retained portions. The measure element is $`(s/p)\,du`$, with $`s/p\asymp1/X`$. Consequently for some $`u`$ these terms, with phases and normalized Jacobians absorbed into $`a`$, give absolute value $`\gtrsim K`$ on the left of (4).
Each sample has a disjoint assigned portion of measure $`\gtrsim1/X`$ within $`O(1/X)`$ of it. This gives the multiplicity bound, and (1) on the portions gives (3) after bounded enlargement of $`U`$. The base points are separated as required, so this contradicts Lemma 2.

## 4. Further versions and checks

We give [an assignment condition at the tag scale](tagged.md#1-all-lifts-of-assigned-tags), and [versions with prime-dependent exclusions and all tags](tagged.md#2-prime-dependent-label-exclusions).

Run the [checker](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The script tests the integer reductions and distinct-center counting, including 17,789 denominator divisibilities. It also checks 30,436 lifted images, 14,240 centered permutations and 236 orthogonality formulas. These are tests of finite identities. The asymptotic savings use the proof.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
