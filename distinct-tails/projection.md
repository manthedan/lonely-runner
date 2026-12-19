# When the occupied centers are spread over valuations

[Main results and proof index](README.md)

## 1. The projected means

Fix a prime $`P\le p<2P`$ as in the proof of Theorem 1. Write $`V_j=\{v\in V:\nu_p(v)=j\}`$. Let $`Y_j`$ count distinct centers at radius $`R/N`$ using the list $`V_j`$ alone. This gives $`Y_j\ge X_j^{(p)}`$, including at centers where the elections on some other classes also give a return.

For $`v\in V_j`$ put $`u_v=v/p^j`$. At a numerator $`n`$ the center is $`n/v`$ and the least-speed test on $`V_j`$ is

```math
c_v(n)=1_{\{u_v\nmid n u_w\text{ for every }w\in V_j,\ w<v\}}.
```

This depends only on $`\gcd(n,u_v)`$. In particular $`Y_j`$ is measurable with respect to $`\mathcal F_j=\sigma(p^j t\bmod1)`$. These fields increase as we read the classes from large $`j`$ down to zero. The conditional mean given the preceding field is

```math
\begin{aligned}
  C_j(t)&=\mathbb E[Y_j\mid\mathcal F_{j+1}] (t)\\
  &=\frac1p\sum_{v\in V_j}\sum_{m\in\mathbb Z}
    c_v(m)\,1_{\{|p v t-m|\le pR/N\}}.
\end{aligned} \tag{1}
```

Indeed average $`Y_j(t+k/p^{j+1})`$ over $`0\le k<p`$. In the term for $`v`$, $`m=pn-k u_v`$ visits every integer once and $`c_v(m)=c_v(n)`$. This also proves (1) across the cut of the circle by period one.

We will use [the weighted variance bound](../projection-cuts/scales.md). For a sum of indicators of intervals about reduced fractions, with the same lists of radii and weights at all numerators of any one reduced denominator $`q`$, suppose the radii are at most $`1/(2q)`$ and the nonnegative weights sum to at most $`a`$ per center. With mean $`m_0`$ the variance is

```math
\ll_\delta a m_0+a^{1-\delta}m_0^{1+\delta}. \tag{2}
```

In $`C_*=\sum_j C_j`$ split (1) by

```math
d=\min(\nu_p(m),j+1),\qquad \nu_p(0)=+\infty.
```

For a center $`m/(p v)`$ with reduced denominator $`q`$ one has $`\nu_p(q)=j+1-d`$. Thus the center together with $`d`$ determines $`j`$. In a fixed class at this center at most one speed can have positive mask, by the same least-speed test applied to $`pV_j`$. Each piece therefore has weight sum at most $`1/p`$ per center. The data are constant over reduced numerators as required in (2), since $`d`$ and $`c_v(m)`$ are read from $`\gcd(m,p v)`$. The radius $`R/(Nv)`$ is at most $`1/(2q)`$ by $`2pR<N`$.

The piece at $`d`$ has mean at most $`\mu p^{-d}`$ since $`p^d\mid m`$ and $`p^d\mid p v`$. By (2), summing centered norms over $`d\ge0`$ gives

```math
\mathbb E C_*\le\mu,\qquad
\operatorname{Var} C_*\ll_\delta \mu^2 L^{-1+\delta}.
\tag{3}
```

For the variance use $`p\asymp L/\mu`$, so the variance of the piece at $`d`$ is $`O_\delta(\mu^2 L^{-1+\delta}p^{-d})`$. For the mean use $`\sum_j\mathbb E Y_j\le\mu`$ directly. No bound on the number of nonempty valuation classes is used.

## 2. Truncating the new centers at each step

The count $`X_R`$ satisfies

```math
\mathbb E[X_R(X_R-1)]\le\mu^2. \tag{4}
```

Indeed fix two speeds and use the grid of differences between their centers with step the reciprocal lcm. Each grid value occurs with multiplicity the gcd. At a real difference the overlap length of the two intervals is even and nonincreasing with the absolute difference. With the zero term omitted, its sum over the grid, including all translates, is bounded by the lcm times its integral. That integral is the product of the two interval lengths, giving $`(2R/N)^2`$ after multiplying by the gcd. Restoring the least-speed assignments can only decrease the result.

The assignment by largest active valuation counts new centers at each step as the classes are read downwards. In particular $`X_j^{(p)}`$ is the increment in the number of distinct returns on the classes of valuation at least $`j`$. It is $`\mathcal F_j`$-measurable, since translating time by $`1/p^j`$ translates all these centers and preserves the tests. Set $`Z_j=\min(X_j^{(p)},L)`$ and $`Z=\sum_j Z_j\le X_R`$. Convexity on $`[0,1]`$ gives

```math
\mathbb E[\exp(Z_j/L)\mid\mathcal F_{j+1}]
  \le\exp((e-1)C_j/L).
```

Conditionally on any initial segment of the class observations, the expected exponential of the sum of $`(Z_j-(e-1)C_j)/L`$ over the remaining classes is at most one. This follows by successive conditional expectations, and holds also at any stopping index by partitioning according to its value.

Stop the first time the partial sum reaches $`L`$. The probability of stopping is at most $`\mu^2/(L(L-1))`$ by (4). The sum so far is at most $`2L`$. If $`x\ge8L`$ then on $`Z\ge x`$ and $`C_*\le x/4`$ the remaining sum of $`Z_j-(e-1)C_j`$ is at least $`x/4`$. The conditional estimate and Markov's inequality therefore give

```math
\Pr(Z\ge x,\ C_*\le x/4)
  \le \frac{\mu^2}{L(L-1)} e^{-x/(4L)}.
```

For $`K`$ sufficiently large in terms of $`M,\delta`$, we have $`K/2\ge8L`$ and $`K/8\ge2\mathbb E C_*`$. Integrating the tails, including the lower endpoint term, gives

```math
\begin{aligned}
  \mathbb E[Z^2 1_{\{Z\ge K/2\}}]
  &\ll \mathbb E[C_*^2 1_{\{C_*\ge K/8\}}]
    +\mu^2(K/L)^2 e^{-K/(8L)}\\
  &\ll_{M,\delta} \mu^2 L^{-1+\delta}.
\end{aligned} \tag{5}
```

The last line uses (3) and $`K/L=K^\delta`$. When at least half the centers are assigned to classes of size less than $`L`$, we have $`Z\ge X_R/2`$. Thus (5) proves the required estimate on $`X_R\ge K`$ with this assignment condition.
