# Consecutive values of the retained count

[Main results and proof index](README.md)

Use the count $`X`$, retained fractions $`\alpha_v`$ and mean $`M`$ from [the weighted change bound](weighted.md). Let $`p_j=\Pr(X=j)`$. The masks need only have the properties stated there.

## 1. A quantitative bound

Suppose there is a number $`B>0`$ with

```math
\sum_v v\le C N B,\qquad
\#\{v:v<\eta B\}\le C\eta N\quad(0<\eta\le1) \tag{1}
```

for some fixed $`C\ge1`$. Then for every nonnegative integer $`j`$,

```math
\boxed{\displaystyle
  \Pr(X\le j)\Pr(X>j)\ll_C (p_j+N^{-1})^{1/200000}.} \tag{2}
```

This applies, for instance, to arbitrary heights in $`[B,CB]`$, or whenever $`\max v/\gcd(V)\le CN`$ by taking $`B=N\gcd(V)`$. In the latter case use the distinctness of the integer multiples of $`\gcd(V)`$ for the second condition of (1).

Write $`A(t)=\mathbf1_{X(t)>j}`$, $`\tau=p_j+N^{-1}`$ and $`\gamma=1/10000`$. We may assume $`\tau`$ sufficiently small in terms of $`C`$. Put

```math
L=\tau^{-\gamma/4},\quad m=\lceil\tau^{-1/2}\rceil,
  \quad h=L/(NB).
```

For $`u`$ uniform on $`[h,2h]`$, a change of $`A`$ between $`t`$ and $`t+u/m`$ either has $`X=j`$ at one of those times or requires at least two changes of retained interval membership. The raw parameter $`S`$ of [the change bound (1)](weighted.md) at scale $`h/m`$ is at most $`CL/m\le1`$ by (1). Hence stationarity and the triangle inequality give

```math
\begin{aligned}
  \mathbb E_{t,u}|A(t+u)-A(t)|
  &\le m\mathbb E_{t,u}|A(t+u/m)-A(t)|\\
  &\ll_C m p_j+L^{1+\gamma} m^{-\gamma}+N^{-\gamma} L
    \ll_C \tau^{\gamma/5}.
\end{aligned}\tag{3}
```

Here $`L^{1+\gamma}m^{-\gamma}\le\tau^{\gamma(1-\gamma)/4}`$ and $`N^{-1}\le\tau`$. We have $`\mathbb E X^2\le6`$ since each pair of speeds contributes at most $`4/N^2`$ at different centers by [the unshifted pair bound](../short-relations/moments.md#1-two-nearby-times), and the diagonal costs $`M\le2`$. Thus (3) and Cauchy give

```math
\left|\mathbb E_t A(t)X(t)-\mathbb E_{t,u}A(t) X(t+u)\right|
  \ll_C\tau^{\gamma/10}. \tag{4}
```

We next show that $`X_h(t)=\mathbb E_u X(t+u)`$ satisfies

```math
\|X_h-M\|_1\ll_C L^{-1/5}. \tag{5}
```

Set $`\eta=L^{-1/5}`$. The speeds outside $`[\eta B,LB]`$ contribute $`O_C(\eta+1/L)`$ in mean by (1). Leave these out. Each remaining interval, averaged over the displacement, gives a trapezoid symmetric about its center translated by $`-3h/2`$, of maximum height at most

```math
\ell_v/h\le2/(\eta L).
```

Write it as a nonnegative mixture of centered intervals by integrating its superlevel sets. The radii are at most $`(h+\ell_v)/2`$, and at denominator $`q\mid v`$ we have

```math
q(h+\ell_v)\le (L^2+2)/N\le1
```

for large $`N`$, since $`L\le N^{\gamma/4}`$.

There is at most one retained interval per center, and the masks ensure identical radial profiles at every reduced numerator of a given denominator. After undoing the common translation, [the weighted variance estimate](../fixed-height/scales.md) gives variance $`O((\eta L)^{-1/2})`$ for this remaining sum, since its mean is at most two. For the mixtures one may first take finite sums and pass to the limit by bounded convergence at fixed $`N`$. Taking a square root and restoring the discarded tails proves (5).

Finally $`\operatorname{Cov}(A,X)\ge\Pr(X\le j)\Pr(X>j)`$, since the two conditional means of $`X`$ differ by at least one whenever both events have positive probability. By (4) and (5) the covariance is at most

```math
O_C(\tau^{\gamma/10}+L^{-1/5})=O_C(\tau^{\gamma/20}),
```

which proves (2).

## 2. Implications for almost covers

For any almost cover use the widest interval at each actual center, so that $`p_0=p_N(V)\to0`$ and $`1-o(1)\le M\le2`$. Even without (1), there is an absolute positive lower bound for $`p_1`$ and for $`\Pr(X\ge2)`$ along every such sequence for large $`N`$. Indeed by [the adjacent count result](weighted.md#5-two-consecutive-counts), two consecutive counts each have probability at least an absolute $`\delta>0`$. Their smaller member is at least one for large $`N`$, so $`\Pr(X\ge2)\ge\delta`$. If their smaller member is at least two, use

```math
\Pr(X\ge3)\le\mathbb E(X-2)_+\le2p_0+p_1
```

to see $`p_1\ge\delta-o(1)`$. If it is one the bound already holds.

Under (1) we thus have $`p_2`$ bounded below in terms of $`C`$ as well. Otherwise there is a subsequence with $`p_2\to0`$ and both sides of the threshold at two having probabilities bounded below, contrary to (2). More generally the support of any weak limit of the counts has no missing integers between two values of positive probability.
