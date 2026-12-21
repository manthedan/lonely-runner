# A missing agreement

[Results](README.md) · [Alignment](alignment.md) · [Fresh choices](fresh.md) · [Last change](compression.md)

Use the parameters in [Theorem 2](README.md#1-the-test). Split the root sum $`R_\epsilon`$ for each prime $`l`$ according as a qualifying partner can be chosen with $`l\mid a`$ or no such choice is possible. Denote the latter sum by $`R_l^-`$. Formula (1) is used also with an $`l`$-dependent integrand. We prove at fixed $`H,\delta`$ with $`0<\delta<1/8`$,

```math
\limsup_{N\to\infty}\Psi(R_l^-)
  \le 16\left\langle1_{\{H/2\le h\le2H\}}P_\epsilon\right\rangle. \tag{14}
```

## 1. A fixed auxiliary prime

Fix a sequence $`N\to\infty`$ realizing the upper limit and pass to a subsequence with the weak limits of [Alignment §2](alignment.md#2-a-weak-limit) for $`\nu`$. For now take $`N`$ and $`l\in\mathcal P_N`$ fixed. Apply [the root identity (6)](../mixed-neighbors/compare.md#2-the-changes-at-an-ordered-pair) with $`p\in\mathcal P_T`$, taking $`T\to\infty`$ first through the same subsequence, and $`q`$ a uniform prime with $`p<q\le (1+\epsilon)p`$. The target test uses $`1_{\{H\le h\le2H\}}1_{E_l} R_l^-`$ and also requires $`q\mid a`$ for the earliest qualifying partner of each root.

With the resulting weights, the target integral is

```math
m_T\left\langle1_{\{H\le h\le2H\}}1_{E_l} R_l^-\right\rangle
  +o_T(1),\qquad m_T\ge1/4,
```

by [the normalization (11)–(12)](../finite-neighbors/transfer.md#2-restricting-the-tests), using $`L_x\le b`$. On the source side count the passing roots with weight $`L_x/A_T`$ for each $`p`$, averaging over $`q`$ and the new residue. Every success requires $`H/2\le h\le 2H`$ and a source pair counted in $`P_\epsilon`$ with

```math
p\mid a,\qquad l\nmid a. \tag{15}
```

Indeed each time is divided by a number in $`[1,1+\epsilon]`$ on pulling back, the labels at $`l`$ are changed by a unit, and the new common residue at $`q`$ pulls back to the common residue at $`p`$.

We can use (9) with defined directions at $`p,q`$ for both the ordinary and exceptional estimates below, with integrated errors $`o_T(1)`$ as in [Alignment §3](alignment.md#3-positive-agreement-forces-full-agreement). We can also apply [Fresh choices §2](fresh.md#2-the-empirical-estimate) and require $`p,q\notin J_l`$. Indeed failures of eventual assertions on samples and widths have negligible cost by bounding all terms there by the pair count subject to $`p\mid a`$ with normalized weights $`1/A_T`$. Replace the normalized agreement count by one in $`L^1(\nu)`$ on the fixed box, then use dominated convergence on the extension. This argument is before multiplication by constants depending on $`l`$.

For primes without an old index, apply the first fraction bound to each such root, estimating their number by all candidate pairs at the source subject to $`p\mid a`$. By the same replacement, this part costs at most

```math
\frac{4B}{l^n}
  \left\langle1_{\{H/2\le h\le2H\}}P_\epsilon\right\rangle
  +o_T(1).
```

After division by $`m_T`$ and normalization in (1) this gives the right side of (14).

## 2. The bound for an old index

Take one old index $`i`$, using $`w_i=c_{r_i}\delta^{r_i}`$. On the source let $`\mathcal V`$ be the line indices in this factor with $`|v_u|<\delta`$. For successful choices, (13) holds for some $`u\in\mathcal V`$ with intrinsic indicators. The fraction of such choices at each $`p`$ is at most $`2B/(w_i l^{n-1})`$. After applying (1), including the summand $`l^{n-1}`$ there, we therefore have an upper bound using coefficient $`8/(w_i A_N)`$ per $`l`$, before summing

```math
\frac1{A_T}\sum_{p\in\mathcal P_T} H_p(u) H_l(u) \tag{16}
```

over $`u\in\mathcal V`$, times the admissible source-root count with weights $`L_x`$. The count in this expression may depend on $`p,l`$. We always keep $`H/2\le h\le 2H`$. The coefficient $`8/w_i`$ is fixed when taking $`N\to\infty`$ and we show the remaining bound tends to zero.

Define

```math
C_N=\sum_{u\in\mathcal V}G_N(u).
```

In sample and width integration on the fixed range, without counting pairs,

```math
C_N\longrightarrow |\mathcal V|\quad\text{in }L^1. \tag{17}
```

Indeed given the ordinary lattice and base, for each primitive line the expectation of the inclusion after filling every undefined hyperplane is $`1/l+O_r(l^{-r})`$, independently over primes for that line. The mean absolute error of the normalized sum from one tends to zero uniformly by its variance. Multiply by the integrable count of lines, using [the primitive mean (5)](../sharp-lines/primitive.md#1-the-haar-normalization). For omissions, use that the conditional probability of being deleted for a given line at a given prime is at most the indicator of nondefinition times $`1/l`$. Nondefinition is recorded in the base with vanishing harmonic probability and the ordinary lattice is independent of it on each width slice. This proves (17).

Choose a cutoff $`D`$. On $`\{|\mathcal V|>D\}\cup\{C_N>D\}`$ bound the weighted count in (16) by all roots in $`[-M,M]`$ with the length weights, dropping all partner requirements. The line tests and cutoff here are intrinsic. By [the first intensity](../mixed-neighbors/measure.md#1-a-restricted-measure) the conditional mean of this enlarged count is bounded by $`2Mm`$. For fixed $`N,l`$, the sum over $`u`$ in (16) thus uses

```math
\sum_{u\in\mathcal V} G_T(u) H_l(u).
```

In the upper bound we may replace $`G_T(u)`$ by one with error tending to zero in mean. This follows from the same proof as (17), summing absolute errors per line.

After summing over $`l`$ with coefficient $`1/A_N`$ the remaining line bound is $`C_N`$. Its integral on the discarded set tends uniformly to zero as $`D\to\infty`$ by (17).

## 3. Using the pair measure after truncation

On $`|\mathcal V|, C_N\le D`$ use the pairs in (15) instead. The averaged sum over $`p`$ in (16) with $`p\mid a`$ uses $`D_T(u)`$. At fixed $`N,l`$ pass to the weak limit on the pair measure to replace this by $`\rho_u`$. One can enumerate lines by increasing primitive length, breaking ties measurably, in each factor so that this uses at most $`\lceil D\rceil`$ indices there. The other factors of the integrand are bounded on the fixed pair window. In particular $`L_x\le b`$.

After summing over $`l`$ with $`l\nmid a`$, the resulting line bound on the retained set is

```math
\sum_{u\in\mathcal V}\rho_u
\big(G_N(u)-D_N(u)\big).
```

It tends to zero in measure by (10) on the chosen subsequence. It is bounded by $`C_N\le D`$ here, so its integral on the pair window tends to zero. We have taken $`T\to\infty`$ first and $`N\to\infty`$ second. Let $`D\to\infty`$ and sum over the fixed finite tuple. The old contributions all vanish, proving (14).
