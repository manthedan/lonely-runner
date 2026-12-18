# Mixing a count against bounded tests

[Main results and proof index](README.md)

A character on $`\mathbb T^m`$ means a map $`x\mapsto a\cdot x\bmod1`$, with $`a\in\mathbb Z^m\setminus\{0\}`$. Two characters are parallel if their coefficient vectors are rationally proportional.

Fix $`C\ge1`$ and a fixed number $`k`$ of tests. Take at most $`N`$ distinct positive integers $`v\le N^C`$. On the circle put

```math
Z(t)=\sum_v\sum_{j=0}^{v-1} a_v(\gcd(j,v))
\mathbf1_{I_v}(t-j/v), \tag{1}
```

where $`|a_v|\le1`$ and $`I_v`$ is any interval of length at most $`2/(Nv)`$. Its position may depend on $`v`$. Endpoint conventions do not affect integrals. One may also take convex mixtures of (1), using the same available list of speeds.

**Mixing theorem.** Assume $`\|Z\|_2=O(1)`$. If $`L_0,\ldots,L_k`$ are pairwise nonparallel characters, then for arbitrary measurable $`1`$-bounded $`B_i`$,

```math
\int_{\mathbb T^m}
  \left(Z(L_0(x))-\int_{\mathbb T} Z\right)
\prod_{i=1}^k B_i(L_i(x))\,dx=o(1). \tag{2}
```

This is uniform in the characters, the dimension $`m`$ and all the indicated data subject to the fixed bounds. The same conclusion holds on replacing $`Z`$ by

```math
\mathcal P_s Z(u)=\frac1s
\sum_{j=0}^{s-1} Z((u+j)/s) \tag{3}
```

for any positive integer $`s`$. The sizes of the coefficients and of $`s`$ are unrestricted.

## 1. Sampling the count

First let $`\Psi`$ be any bounded-complexity nilsequence as in [the inputs](inputs.md#1-one-integer-variable). Take $`P\ge N^K`$ as in [the sampling lemma](sampling.md), independently of the choice of $`Z`$. For the samples $`Z_P(n)=Z(n/P)`$ on $`[P]`$ we have

```math
\left|\mathbb E_{[P]} Z_P(n)\Psi(n)
  -\left(\int Z\right)\mathbb E_{[P]}\Psi(n)\right|=o(1).
\tag{4}
```

This estimate needs no second moment bound.

For one summand in (1), the Möbius expansion uses

```math
a_v(\gcd(j,v))=\sum_{d\mid v,\ d\mid j} c_{v,d},
  \qquad c_{v,d}=\sum_{e\mid d}\mu(d/e)a_v(e).
```

Thus $`|c_{v,d}|\le\tau(v)`$, where $`\mu`$ is the Möbius function and $`\tau`$ the positive divisor count. The term at $`d`$ is the full grid of denominator $`q=v/d`$ translated by the interval $`I_v`$. Write $`\ell=|I_v|`$. The total mean of this grid is $`q\ell\le2/(Nd)`$.

Ignoring an endpoint discrepancy of $`O(q/P)`$ in normalized sums, the samples on the grid are

```math
\lfloor jP/q+b\rfloor+z \pmod P,
  \quad 0\le j<q,\quad 1\le z\le\lfloor P\ell\rfloor,
```

where $`b\in[0,P/q)`$ is $`P`$ times the left endpoint of $`I_v`$, reduced modulo $`P/q`$. This follows by taking the mesh points in each translated interval, with at most a bounded number of changes per interval. The length is at most $`P/q`$. If it is below $`P/N^{C+2}`$, the grid contributes $`O(q/N^{C+2}+q/P)`$. Otherwise for all good $`q`$ the sampling lemma gives error $`O(q\ell/M_0+q/P)`$ in (4). With $`D_N=\max_{v\le N^C}\tau(v)`$ all these errors together cost

```math
O\big(D_N^2(N^{-1}+N^{C+1}/P+M_0^{-1})\big)=o(1).
```

For one exceptional $`q`$, the distinctness of the $`v`$ gives at most one $`v=qd`$ for each $`d`$. Thus apart from mesh errors already allowed, this $`q`$ costs

```math
O\left(\frac{D_N}{N}
  \sum_{d\le N^C}\frac1d\right).
```

There are $`N^{o(1)}`$ such $`q`$, simultaneously for all offsets and lengths. This proves (4), including convex mixtures by linearity.

The same proof gives (4) for shifted counts $`Z_P(n+c)`$ on the cyclic mesh. More generally after partitioning the speeds into any number of sublists, one may sample their separate counts at arbitrary shifts of $`n`$ and sum their errors in absolute value. Indeed each bound above was summed absolutely and the exceptional set is unchanged. This last statement uses a single common $`\Psi`$.

## 2. Approximation of the bounded factors

On a prime cyclic group write $`\|f\|_{U^k}^{2^k}`$ for

```math
\mathbb E_{x,h_1,\dots,h_k}
\prod_{\omega\in\{0,1\}^k}
\mathcal C^{|\omega|} f(x+\omega\cdot h)
```

with $`\mathcal C`$ complex conjugation. For fixed $`k\ge2`$ and $`\epsilon>0`$, every $`1`$-bounded $`B`$ admits a $`1`$-bounded approximation $`S`$ with

```math
\|B-S\|_{U^k}\le\epsilon \tag{5}
```

on all sufficiently large prime cyclic groups. Here $`S`$ is a bounded Lipschitz combination of boundedly many cyclic nilsequences from [the inverse theorem](inputs.md#2-cyclic-groups), with bounds depending only on $`k,\epsilon`$.

Indeed start at $`S=0`$. If (5) fails apply the inverse theorem to $`(B-S)/2`$. Rotating the output by a unit complex number, and conjugating if needed, gives a $`1`$-bounded nilsequence $`\psi`$ with

```math
\operatorname{Re}\mathbb E(B-S)\overline\psi
  \ge c(k,\epsilon)>0.
```

Add $`c\psi`$ to $`S`$ and project pointwise to the closed unit disc. The mean square error drops by at least $`c^2`$ since the projection cannot increase distance to $`B`$. The process stops after boundedly many steps, and the projection is $`1`$-Lipschitz.

On a vector space over this prime field, for any pairwise nonparallel forms $`L_0,\ldots,L_k`$ and $`1`$-bounded factors except possibly $`f_i`$,

```math
\left|\mathbb E_x\prod_{j=0}^k f_j(L_j(x))\right|
  \le\|f_i\|_{U^k}. \tag{6}
```

For each $`j\ne i`$ take a vector $`y_j`$ with $`L_j(y_j)=0`$ and $`L_i(y_j)=1`$. Average over shifts of $`x`$ by multiples of $`y_j`$ and use Cauchy–Schwarz to remove the factors indexed by $`j`$, which are invariant under those shifts. Squaring and translating back introduces a uniform difference variable in that direction. Repeating for all $`k`$ directions leaves the displayed cube average to bound the $`2^k`$th power. This proves (6).

## 3. Return to the torus

If $`k\le1`$, (2) follows immediately from the Haar law of any nonzero character or of a pair of nonparallel characters. Suppose $`k\ge2`$. For each $`N`$ approximate the tests in $`L^2`$ within $`N^{-1}`$ by continuous $`1`$-bounded functions, using continuous approximation followed by projection to the unit disc. Their replacement costs $`o(1)`$ by Cauchy–Schwarz and the second moment assumption.

For each fixed $`N`$ then take the prime $`P`$ arbitrarily large. We can keep all forms nonzero and pairwise nonparallel after reduction modulo $`P`$ by preserving finitely many nonzero entries and minors. The mesh averages converge to the integrals, also for $`|Z|^2`$. In fact $`Z`$ has bounded variation for each $`N`$, including for mixtures by the uniform variation bound $`2\sum_v v`$. Its discontinuity set is null and so is the pullback by any of our characters. Riemann integration therefore suffices. Make all these errors smaller than $`N^{-1}`$. The centered mesh factor $`f_0=Z_P-\int Z`$ now has bounded second moment.

Truncate $`f_0`$ to zero on $`|f_0|>T`$, at cost $`O(1/T)`$ in $`L^1`$. Apply (5) to the $`k`$ sampled continuous tests, replacing them one at a time. By (6) each error costs at most $`T\epsilon`$. Restore the original $`f_0`$ at further cost $`O(1/T)`$. The remaining average is

```math
\mathbb E_x f_0(L_0(x))
\prod_{i=1}^k S_i(L_i(x)).
```

Fix a vector $`y`$ with $`L_0(y)=1`$ and parametrize $`x=x'+ny`$ with $`x'\in\ker L_0`$. For each $`x'`$ the product is a nilsequence in $`n\in[P]`$ of complexity bounded in terms only of $`k,\epsilon`$, by the [affine restrictions](inputs.md#2-cyclic-groups). Thus (4) bounds the last average by $`o_{k,\epsilon}(1)`$. We take $`P`$ large enough for this complexity, which is known before making the approximations. The sampling estimate is uniform in $`x'`$ and the prime. Taking $`\epsilon`$ small at fixed $`T`$, and $`T`$ arbitrarily large, proves (2).

Finally in the integral with (3) substitute $`x=s y`$. This preserves Haar measure and gives

```math
\mathcal P_s Z(sL_0(y))
  =\frac1s\sum_{j=0}^{s-1}Z(L_0(y)+j/s).
```

For each summand translate $`y`$ by a point mapping to $`-j/s`$ under $`L_0`$. This recovers (2) for $`Z`$ with the test forms $`sL_i`$ and arbitrary translations of their outputs. The error is uniform, so averaging over $`j`$ proves the projection assertion.
