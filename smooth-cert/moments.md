# Transfer to counts and Fourier tests

[Main results and proof index](README.md)

Use the assumptions of [Theorem 1](README.md#1-the-harmonic-requirement). If the assertion fails, we may take a subsequence, a subpower sequence $`B_N\to\infty`$ and deletions with $`\sum_{(v,k)\in\mathcal D}m_v^2=o(1)`$ leaving total record weight $`o(1)`$ in (2) at this cutoff. Indeed take $`B=1,2,\ldots`$ with $`c=1/B`$, choosing counterexamples sufficiently far out at each step. We may symmetrize all deletions in the harmonic sign.

## 1. The cells

By the union bound $`m\ge1-p_N`$. Choose a lag $`0\le\Delta\le1`$ such that

```math
\sum_{v\in V}|A_v\setminus (A_v-v\Delta)|=31/100.
```

Indeed the sum is continuous in $`\Delta`$, vanishes at zero and has average $`m-\sum m_v^2=m-o(1)>31/100`$ for large $`N`$. Put $`A'_v=A_v-v\Delta`$ and take as $`f_{1,v},f_{2,v},f_{3,v}`$ the respective indicators of

```math
A_v\setminus A'_v,\qquad A_v\cap A'_v,\qquad
A'_v\setminus A_v.
```

Each is a union of at most $`4K`$ intervals up to null sets. Define

```math
X_i=\sum_{v\in V}f_{i,v}(vt),\qquad
d'_i=\mathbb E X_i.
```

Then

```math
X_1+X_2=X(t),\qquad X_2+X_3=X(t+\Delta),
  \qquad d'=(31/100,m-31/100,31/100).
```

Each of the two inequalities in (3) of [the shifted-count test](pencil.md) fails with probability $`p_N\le10^{-9}+o(1)`$.

We have

```math
\mathbb E X_i X_j=d'_i d'_j+\delta_{ij}d'_i+o(1).
```

For distinct labels, the possible matching nonzero frequencies of their two indicators are multiples, in absolute value, of $`w/\gcd(v,w)`$ and $`v/\gcd(v,w)`$ respectively.

The $`O(1/|k|)`$ coefficient bound at frequency $`k`$ makes the covariance $`O(\gcd(v,w)^2/(v w))`$ by Parseval. This is negligible after summing by (1). Within a label the cells are disjoint and each product of means is $`O(m_v^2)`$, giving the formula.

## 2. The restricted sums

Use $`W_{i,v}`$ for the restricted Fourier sum at each label, dropping also all deleted pairs $`(v,k)`$. With $`s=1+\log\varpi`$, put

```math
Z_i=\frac1s\sum_{v\in V} W_{i,v}(vt).
```

The sum over labels of squared $`L^2`$ norms of the deletions is $`o(1)`$ since each coefficient has magnitude at most $`m_v`$. The corresponding sum of squared norms before deleting is bounded by Parseval. Use (6) of [the restriction calculation](restriction.md#2-separated-sets-of-arcs) with $`R_v=1/\max(m_v,1/N)`$, so $`R_v=N^{1+o(1)}\le N`$ uniformly and $`\sum_v1/R_v\le1+m`$. Divide (6) by $`R_v`$ and sum over labels. The total error tends to zero by uniformity. Both summed conclusions survive our deletions by Cauchy–Schwarz, since all the indicators are bounded by one.

Clearly $`\mathbb E Z_i=0`$. Distinct-label orthogonality is exact when one side is restricted to the cutoff, by the frequency matching just used and $`\mu>2`$. So by (6) and the orthogonality following it,

```math
\mathbb E X_i Z_j=s\,\mathbb E Z_i Z_j
  =\delta_{ij}d'_i+o(1).
```

For the third moment evaluate

```math
\mathbb E (X_k-d'_k) Z_i Z_j.
```

The factor $`X_k-d'_k`$ can use all its harmonics, since for each product of the two finite sums only one frequency at a given third label is tested. Terms with three distinct labels cost $`o(1)`$ by the assumed record bound, since the three coefficients have product bounded in magnitude by the record weight. Indeed both restricted sums use surviving pairs, and the third harmonic automatically has absolute value at most $`2B_N N\max(V)/\min(V)`$.

Terms with exactly two labels vanish. Either the single occurrence is a restricted nonzero harmonic or the repeated occurrences combine into one harmonic of magnitude at most $`2B_N N`$. Either way matching is impossible by (1), including when the combined harmonic is zero because the remaining single term is centered.

For one label the mean subtraction in $`X_k`$ costs $`O(\max_v m_v)`$ in total, using the bounded sum of squared norms of the restricted terms. Under each $`f_{k,v}`$ the two corresponding terms $`W_{i,v}/s,W_{j,v}/s`$ can be replaced by $`f_{i,v},f_{j,v}`$ with summed error $`o(1)`$ by (6) and Cauchy–Schwarz. The cells are disjoint, so

```math
\mathbb E (X_k-d'_k) Z_i Z_j
  =\mathbf1_{i=j=k}d'_i+o(1).
```

## 3. Completing the mean

Let $`\lambda=2-m`$. We may add to the middle cell an independent Poisson variable $`P`$ of mean $`\lambda`$ and to its test an appropriate centered variable. Explicitly replace

```math
X_2\longmapsto X_2+P,\qquad
Z_2\longmapsto Z_2+P-\lambda+\sqrt{\lambda(1/s-1)}\,\epsilon
```

where $`\epsilon`$ is an independent symmetric sign. This only increases the counts in the two covering tests.

The centered moment identities of orders two and three add for independent centered vectors. The two increments after centering have covariance $`\lambda`$ and variances $`\lambda,\lambda/s`$. The centered mixed third moment with two copies of the second increment and one of the first is $`\lambda`$, by the third centered moment of a Poisson variable. Thus we have exactly (4) of [the shifted-count test](pencil.md#1-the-conditions) in the limit, with $`d'_2`$ replaced by $`d_2=169/100`$. The contradiction proves Theorem 1.
