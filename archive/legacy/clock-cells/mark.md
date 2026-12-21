# A single marked line and the covariance kernel

[Main results and proof index](README.md)

## 1. Marked incidence

Use the [single-column incidence and rational action](../marked-fiber/incidence.md) and [its extension](../marked-fiber/extended.md), with hypothesis (2) of [the statement](README.md#1-counts). The marked column has position $`(x,z)`$, vertical coordinate $`z=N(vt-n)`$ and profinite horizontal and vertical coordinates $`(u,l)`$. Let $`P=P(u)`$ be the primes where $`su+h^Tk`$ is a unit, omitting also prime divisors of the content of $`k`$ for $`k\ne0`$. Almost surely the complement has finite reciprocal sum. Put $`\tau_p=l_p/(su+h^Tk)_p`$ on $`P`$ and zero elsewhere. For $`p\in P`$ the rational time action $`\mathcal T_p`$ is

```math
t\longmapsto p(t-\tau)+\tau,\qquad z\longmapsto pz.
```

It preserves the horizontal mark and the joint incidence law with density $`1/|z|`$. In particular the original incidence measure $`\mu`$ satisfies

```math
\int G\circ\mathcal T_p\,d\mu=p^{-1}\int G\,d\mu
```

on the invariant set $`p\in P`$.

For each cell under consideration choose an integer $`M'`$ divisible by all clock denominators times the tested residue modulus $`M`$. Use only primes $`p\equiv1\bmod M'`$. On these primes

```math
X_A\circ\mathcal T_p = X_A(pt) \tag{10}
```

where the right side uses the original clocks with time multiplied by $`p`$. Indeed the recentering in each clock is a multiple of $`M`$ using any integer representative of $`\tau`$, so it preserves every election and numerator restriction, shifting the pulled-back centers together.
 The finite-clock counts, including all their intersections, can be retained in the incidence construction by joint extraction. To apply the change-of-variables proof there at any prescribed finite levels, fix a representative of $`\tau`$ as in that proof and include the periods of the finitely many clock counts. They have fixed integral periods dividing a common multiple of the denominators times $`M`$. All transformations of their centers are exact at finite $`N`$. Counts are discrete, and one uses bounded tests first on compact charts. Exhaustion proves (10) and the integral identity for these tests as well.

## 2. Batches of primes

By linearity take $`A`$ a nonempty intersection, with one fixed anchor clock $`q`$. Write $`X_p=X_A(pt)`$, also using this notation at $`p=1`$. Their common limiting mean is $`m_A`$, by periodicity. By [Theorem 1](README.md#1-counts) in the limiting law,

```math
\mathbb E[X_p\mid Z]=\operatorname{Var}(X_p\mid Z)=m_A,
  \qquad \operatorname{Cov}(X_p,X_{p'}\mid Z)=m_{p,p'}
```

where $`m_{p,p'}`$ is the limiting mean of the intersection of the cells with clocks multiplied by $`p,p'`$ respectively. Thus it counts shared **pulled-back** centers. These conditional identities hold also on the ordinary incidence, since its columns are specified by ordinary data.

For distinct primes in this progression,

```math
m_{p,p'}\le 2K\big(\Delta_p^*+\Delta_{p'}^*+1/p\big), \tag{11}
```

using limits $`\Delta_p^*`$ of (8) after extraction. Indeed the anchors at such a center satisfy $`n/(p v)=n'/(p'w)`$ after cancelling $`q`$. If $`v>w`$ the label $`v`$ ceases to win at numerator $`p'n`$ because $`v\mid p'nw`$. Its expected loss in the full window is at most $`2K\Delta_{p'}^*`$, and it has at most one completion.
 The opposite order incurs $`2K\Delta_p^*`$. Equal labels require $`p\mid n`$, costing at most $`2K/p`$ under uniform time over full periods. This is [the dilate collision argument](../pair-sparse/dilations.md#2-batches-of-dilates).

Fix $`\epsilon>0`$. Exclude all $`p`$ with $`1/p>\epsilon`$ or $`\Delta_p^*>\epsilon`$. The excluded set has finite reciprocal sum by [the divisor discrepancy bound](lifts.md#1-losses-at-the-source). Write $`H_L`$ for the reciprocal sum through $`L`$ in the remaining progression, still divergent. For any batch of at most $`k_0`$ distinct such primes and coefficients $`|c_p|\le1`$ measurable on ordinary incidence,

```math
\mathbb E\left[\left|\sum_p c_p(X_p-m_A)\right|
  \,\middle|\,\omega\right]
  \ll_K\sqrt{k_0}+k_0\sqrt\epsilon \tag{12}
```

by the conditional covariance formula and (11).

## 3. The marked conditional mean

Use a bounded ordinary incidence test $`F`$ supported on a bounded window of $`(x,z)`$ with $`|F|\le1`$, and a weight $`r\in[0,1]`$ given by the mark. We show

```math
\int r F (X_1-m_A)\,d\mu=0.
```

Insert the average $`H_L^{-1}\sum_{p\le L,\ p\in P}1/p`$ using only the progression retained above. This multiplier is bounded by one and tends to one almost everywhere. The absolute integrand without the multiplier is integrable by (1) and finite incidence on bounded windows. The change of variables and (10) give the modified expression

```math
\frac1{H_L}\int r
\sum_{p\le L}1_{\{p\in P\}}F(\mathcal T_p\omega)
(X_p-m_A)\,d\mu,
```

where the indicator gives a zero coefficient outside the domain of $`\mathcal T_p`$.

Group primes in each dyadic block $`Q\le p<2Q`$ into batches of size $`k_0`$ with at most one incomplete batch. For each batch sum first, then take absolute values and drop $`r`$. Every coefficient is ordinary and supported on the same bounded horizontal window with $`|z|\ll_F 1/Q`$. This window has incidence $`O_F(1/Q)`$ by the column intensity. Apply (12) to get a cost $`O_{K,F}((\sqrt{k_0}+k_0\sqrt\epsilon)/Q)`$ per batch before normalization. Summing, the incomplete batches cost a bounded amount at fixed parameters, and the complete batches cost $`O_{K,F}(H_L(1/\sqrt{k_0}+\sqrt\epsilon))`$. Let $`L\to\infty`$, $`\epsilon\downarrow0`$ and $`k_0\to\infty`$. This proves the identity, hence Theorem 2 by testing continuous functions of the horizontal mark and exhausting the incidence.

## 4. The covariance kernel

Theorem 2 for $`A,B,A\cap B`$ gives

```math
\mathbb E[(r-\gamma_\omega)B_A B_B\mid\omega]
  =\mathbb E[(r-\gamma_\omega)Y_{A,B}\mid\omega].
```

Nonnegativity of $`Y_{A,B}`$ and (1) give (3).

Here is a simultaneous interpretation. Take a countable family of tests and its countable ring of cells. Record one bit per test at each center and use the measurable space of nonzero bit strings. There is a $`\sigma`$-finite Borel measure $`\nu`$ giving each cell its mass $`m_A`$.
 Indeed on the compact set where some one of the first $`n`$ tests holds the finite-dimensional distributions form a consistent finite measure system by additivity of the counts. Their extensions agree on overlaps, so increase $`n`$.

At almost every $`\omega`$ the map $`1_A\mapsto B_A`$ defines a conditional isometry from $`L^2(\nu)`$ by (1). For the sesquilinear form

```math
\mathbb E[(r-\gamma_\omega)B_f\overline{B_g}
\mid\omega]
```

the resulting operator is a contraction on $`L^2(\nu)`$ by conditional Cauchy–Schwarz. Moreover it is represented by a kernel of absolute value at most one against $`\nu\times\nu`$ on $`f,g\in L^1(\nu)\cap L^2(\nu)`$. In fact (3) holds on all rectangles of cells simultaneously. On finite sums of rectangle indicators, refine to disjoint products of cells and use (3) to bound the functional by the $`L^1(\nu\times\nu)`$ norm. Those functions are dense, proving the claim by duality. Joint measurability can be obtained by taking pointwise martingale limits over increasing finite test partitions on each bounded piece. On that piece use the rectangle entry divided by the product mass, with value zero for a zero mass.

In particular the form is bounded by $`\|f\|_1\|g\|_1`$. This estimate concerns bilinear tests. The operator need not map all of $`L^1(\nu)\cap L^2(\nu)`$ into $`L^1(\nu)`$ by this reasoning.
