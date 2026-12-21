# Comparison of the hit probabilities

[Main results and proof index](README.md)

All words “active” and all sets $`D_c`$ refer to the **original** frame of the [input law](input.md#3-a-singular-input-law). For each $`P`$ make the [changes of variables](perturb.md), with $`L=L(P)`$ large enough that the expected number in §4 there is at most $`1/P`$.

## 1. Summability of the contributions of multiples

We claim that

```math
\mathbb E\sum_{c\ {\mathrm{active,\ primitive}}}
\sum_{a\ge1:\ a x_c>T}
G(a x'_c,aJ'_c,T_a Z'_c)\longrightarrow0
  \qquad(T\to\infty) \tag{1}
```

uniformly in $`P`$, also when all primes on the variables are omitted. We allow all positive multiples in this estimate even if some are outside the vertical window.

Indeed $`x'_c\ge x_c/2`$ and $`x'_c\ge\delta/2`$. Apply [the sum bound](perturb.md) to the primitive base and then substitute $`t=a x'`$, $`I=aJ'`$. The factor $`1/a`$ from the real change cancels the density $`a\,1_{\{a\mid I\}}`$ on the profinite side apart from the indicator, and $`T_a`$ preserves the one-variable Haar measure. Thus the expression is bounded by a constant times

```math
\int_{t>T/2} G(t,I,z)
\sum_{\substack{a\mid I\\a\le2t/\delta}} w(t/a)
\,dt\,dI\,d\nu(z). \tag{2}
```

Here and below $`a\mid I`$ means $`I\in a\widehat{\mathbb Z}`$. Since $`t/a\ge\delta/2`$, we have $`w(t/a)\ll_\delta w(t)/a`$.

For large $`t`$ put $`R=2t/\delta`$, $`B=(\log R)^2`$. Except on a set of $`dI`$-measure at most $`R^{-5}`$,

```math
\sum_{\substack{a\mid I\\a\le R}}\frac1a
  \le\prod_{\substack{p\mid I\\p\le R}}\frac1{1-1/p}
  \ll (1+\log B)^3\ll_\gamma\log^{\gamma/2}(2+t). \tag{3}
```

To check the small primes put $`s=1+1/\log B`$. Then

```math
\sum_{p\le B}1/p\le e\sum_{p\le B}p^{-s}
  \le e\log\left(\sum_{n\ge1}n^{-s}\right)\le e\log(1+\log B),
```

by the finite Euler product and integral comparison. This bounds the logarithm of the small-prime product up to an additive constant by summing $`O(1/p^2)`$ errors. The larger primes cost only a constant if at most $`B`$ of them divide $`I`$. With $`b=\lfloor B\rfloor+1`$, independence at distinct primes bounds the exceptional probability by

```math
\frac1{b!}\left(\sum_{p\le R}\frac1p\right)^b
  \le\left(\frac{e(1+\log R)}b\right)^b\le R^{-5}
```

eventually, using the integral bound on $`\log(b!)`$. On this exceptional set use $`1+\log R`$ in place of (3) and $`G\le1`$. Elsewhere integrate $`G`$ over the two compact variables to get $`F(t)`$. Thus the tail (2) tends to zero by [the stated moment](README.md#1-statement). This proves (1). The bounded-height part of each sum is finite by compactness and the minimum horizontal coordinate.

## 2. The product

For every original active primitive $`c`$ use the conditional probability of avoiding $`D_c=\{a\ge1:|a y_c|<1\}`$ at the perturbed data. Put

```math
Q_P=\prod_{c\ {\mathrm{active,\ primitive}}} H_{D_c}(x'_c,J'_c,Z'_c).
```

The original active lines are distinct, since at most one sign has positive horizontal coordinate. All still have $`x'_c>0`$. Given the original and perturbed data, sample the selection by its ordinary conditional law at the perturbed data alone. The product is exactly the probability of missing the indicated positions by conditional independence and decreasing limits. The selected points almost surely hit the new strip by [the marking input](input.md#2-the-marking-input). Every candidate through $`x'\le L`$ is among the indicated positions by [the real change](perturb.md#3-real-change). Thus

```math
\mathbb E Q_P\le 1/P. \tag{4}
```

Let $`Q`$ be the same product evaluated at the original data. We have $`\mathbb E Q_P\to\mathbb E Q`$. Indeed truncate both products to $`a x_c\le T`$, with the old coordinates used in both truncations. The omitted terms change each expectation by at most (1), by consistency of the single-line probabilities and the union bound using (4) of the input chapter. This applies also to the original data, since the active marginals are absolutely continuous by the input bound.

For fixed $`T`$ only a bounded set of columns and finite multiplier patterns remain. Each $`H_D`$ for these patterns can be replaced on the relevant compact horizontal window by a continuous function into $`[0,1]`$ with arbitrarily small $`L^1(d\sigma)`$ error. The uniform bounds for the active marginals make the expected error arbitrarily small in both products by telescoping. The continuous comparisons converge because the perturbations vanish and the same columns and patterns are used on both sides, even at contacts. Taking $`T`$ to infinity proves the convergence.

But $`Q>0`$ almost surely. Every factor is positive by [the construction](input.md#3-a-singular-input-law), and the sum of the deficits from one is almost surely finite by (1) and the union bound, including the bounded part of the sum. Taking logarithms on the tail now gives the assertion. This contradicts (4) and proves the theorem.
