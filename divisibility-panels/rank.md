# Divisibility tests give a matroid on the hits

[Theorem and notation](README.md) · [Growth and triangles](growth.md) · [Transport](transport.md)

## 1. Sampling divisors

Fix $`R>0`$. Elect the least speed at each center $`n/v`$, and let $`r_v(n)`$ be the indicator that $`v`$ wins there. This depends only on $`v`$ and $`\gcd(n,v)`$, since the competing labels are precisely the multiples of $`v/\gcd(n,v)`$. The indicator is nonincreasing under divisibility of the gcd. Each label has at most one hit at any time for $`N>2R`$. Put

```math
\alpha_v=\frac1v\sum_{0\le n<v} r_v(n),\quad
X=X_R=\sum_{v,n} r_v(n)1_{\{|N(vt-n)|\le R\}},\quad
M_R=\frac{2R}N\sum_v\alpha_v.
```

Order the hits by increasing speed and record all their subset probabilities $`d(S)`$, including $`d(\varnothing)=1`$. We can pass to a subsequential limit of this marked random set, with $`M_R\to m`$. Indeed, $`X`$ is tight by its mean, and at fixed cardinality all marks belong to a compact cube. We use the same letters for the limiting objects. By [uniform integrability of squares](../cluster-pairs/README.md#1-the-theorems), $`\mathbb E X=m`$ in the limit and second moments pass to it as well.

Almost surely in the limit,

```math
d(\{i\})=a,\qquad d(\{i,j\})=a^2\quad(i\ne j).
\tag{4}
```

Indeed the single-label probabilities of hitting are at most $`2R/N`$, and each pair of distinct labels hits at distinct centers with probability at most $`4R^2/N^2`$. For the latter bound, the displacements of the centers have spacing $`1/\operatorname{lcm}(v,w)`$ with multiplicity $`\gcd(v,w)`$. The interval overlap kernel is even and decreases away from zero. Omit zero and bound the two sums by the integrals times the reciprocal spacing. Apply (2) of the [statement](README.md). Also the limiting $`d(S)`$ are simultaneous intersection probabilities of events $`A_i`$ on a probability space. At each cardinality this is a closed condition, the image of the simplex of laws of a subset under a linear map.

Draw $`s\ge1`$ divisors independently with the law in the statement. Let $`G`$ be their lcm and $`K`$ the subconfiguration of hits whose speeds are multiples of $`G`$, retaining their order and induced marks. Conditional on the marked hits, the chance that any subset $`S`$ is retained is $`d(S)^s`$. These numbers determine the law by inclusion-exclusion, so that this description persists in the limit.

**Projection identity.** For every bounded Borel function $`F`$ of the retained configuration, in the limit

```math
\mathbb E\big[(X-|K|)F(K)\big]
  =m(1-a^s)\,\mathbb E F(K).
\tag{5}
```

First work at finite $`N`$, conditional on the divisors. For speeds outside the multiples of $`G`$, every reduced denominator relative to $`G`$ has some prime divisor of $`G`$. Thus the divisor-union probability in the [projection theorem](../projection-cuts/README.md#1-the-projection-theorem) is at most $`\sum_{\ell\mid G,\ \ell\ \mathrm{prime}}\ell^{-1}=o(1)`$, uniformly for fixed $`s`$. Retain the masks from the original list. The conditional expectation of $`X-|K|`$ given $`Gt\bmod1`$ differs in $`L^2`$ from

```math
M_R-\frac{2R}N\sum_{G\mid v}\alpha_v
```

by $`o(1)`$. The second term, as a function of the sampled divisors, tends in $`L^2`$ to $`ma^s`$. Its first two moments follow by inserting $`d(\{v\})^s`$ and $`d(\{v,w\})^s`$ respectively and using (2).

For the inside configuration only, evaluate the election masks after dropping all prime factors of $`G`$ from the gcd argument. This modified configuration is measurable in $`Gt\bmod1`$, since translations by $`j/G`$ add $`jv/G`$ to the numerator and preserve every other part of the gcd. The chance of any change is bounded by

```math
\frac{2R}N\sum_{G\mid v}\ \sum_{\ell\mid G,\ \ell\ \mathrm{prime}}1/\ell=o(1),
```

by counting raw hits with numerators divisible by a sampled prime factor. In a bounded test we may therefore make the replacement and undo it, at cost $`o(1)`$ even against $`X-|K|`$ by Cauchy–Schwarz. This proves the desired comparison before passage to the limit. Test first by bounded continuous functions on each cardinality stratum, using uniform integrability for the tails. Equality of the resulting finite measures gives (5) for bounded Borel tests and then for nonnegative tests by monotone convergence.

## 2. The rank and its moments

Here all expectations refer to the limiting law. Let $`S`$ range over ordered tuples of $`k`$ different hits, and write $`S+y`$ for adjoining $`y`$. For any nonnegative Borel weight $`f`$ determined by the tuple and its own marks, apply (5) to the sum of the weights of tuples in $`K`$. The result is

```math
\mathbb E\sum_S f(S)\sum_{y\notin S}
\big(d(S)^s-d(S+y)^s\big)
  =m(1-a^s)\mathbb E\sum_S f(S)d(S)^s.
\tag{6}
```

This use of unbounded tests occurs entirely **after** taking the limit. No convergence of high moments of the original counts is needed.

Induct on $`k`$, starting with the empty tuple. Suppose that the expected number of tuples is finite and that $`d(S)\ge a^k`$. Substitute $`f(S)=h(S)/d(S)^s`$ for bounded nonnegative $`h`$. Put $`b=d(S+y)/d(S)\in[0,1]`$. Sending $`s\to\infty`$ by monotone convergence gives

```math
\mathbb E\sum_S h(S)\#\{y\notin S:b<1\}
  =m\mathbb E\sum_S h(S).
\tag{7}
```

By subtraction, on extensions with $`b<1`$ the expected sum of $`b^s`$ is $`a^s`$ times their expected number, taking $`h=1`$. The cases $`s=1,2`$ show that the expected sum of $`(b-a)^2`$ there is zero. Thus each extension has $`b=a`$ or $`b=1`$.

To finish the induction, the number of extensions with $`b=1`$ is bounded deterministically. Write $`B=\bigcap_{i\in S}A_i`$, of probability $`d=d(S)`$. All such extensions, as well as the points of $`S`$, give events containing $`B`$ up to null sets. By (4) the centered indicators of all $`A_i`$ are orthogonal with squared norm $`a(1-a)`$. Bessel's inequality applied to $`1_B-d`$ gives at most

```math
\frac{a(1-d)}{(1-a)d}
\tag{8}
```

events containing $`B`$, since each has centered inner product $`d(1-a)`$ with it. Together with (7) this bounds the expected tuple count of the next order, and $`d(S+y)\ge a^{k+1}`$.

Set $`r(S)=\log_a d(S)`$. It starts at zero, has increments zero or one, and a zero increment persists on passing to a superset since it means containment of the intersection in the new event. These are the rank axioms in diminishing-increments form. By (4) the resulting matroid is simple. For tuples with $`r(S)=k`$, the extensions in (7) are exactly the independent extensions. Taking $`h`$ to be that independence indicator proves recursively that the expected number of independent ordered $`k`$-tuples is $`m^k`$ for every $`k\ge0`$. In particular $`\mathbb E X^2=m^2+m`$.
