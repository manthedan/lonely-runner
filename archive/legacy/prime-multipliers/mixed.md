# A restricted coefficient in the trilinear test

[Main results and proof index](README.md)

Use [the assumptions of Lemma 3](projection.md), and choose multiplier scales $`[M_i]=\alpha`$ in all three positions. Write $`M=\max_i M_i`$. Let $`\psi`$ be even, smooth and nonnegative, supported on $`1/4\le |x|\le2`$ and at least one on $`1/2\le|x|\le1`$.

For $`i=2,3`$ use

```math
G_i(t)=\frac1N\sum_{v\in V_i}\sum_{m\in\mathbb Z}
\psi(m/M_i)e(mvt).
```

In position one put

```math
G_1^*(t)=\sum_{m\in\mathcal M} c_m F(mt),
  \qquad |c_m|\le1,
```

using $`P=M`$ in Lemma 3. Thus $`F`$ uses weights of absolute value at most one, and the nonzero multipliers have absolute size $`\asymp_*M`$ and uniformly subpower prime factors. We claim that for some fixed $`\eta>0`$

```math
\int |G_1^* G_2 G_3|\ll N^{-\eta} M/N. \tag{7}
```

## 1. Removing one center

Expand $`G_i=Z_i+R_i`$ for $`i=2,3`$ as in [the one-list setup](../relative-heights/inputs.md#1-one-list). Explicitly, choose $`0<\theta<\alpha/20`$ with $`4\theta+2\alpha<1`$. For each $`t`$, $`Z_i(t)`$ is zero or the part on labels divisible by $`q`$ for an available reduced fraction $`a/q`$ with

```math
q\le h_i M_i N^\theta,\qquad
\|t-a/q\|\le N^\theta/(Y_i M_i).
```

Choose measurably to minimize $`|R_i|=|G_i-Z_i|`$.

All factors are $`\lesssim M`$ pointwise and have square integrals $`\lesssim M/N`$. For $`G_i,G_1^*`$ this follows by Parseval and the subpower multiplicity of each nonzero product $`mv`$. Also $`|R_i|\le |G_i|`$ and $`|Z_i|\le 2|G_i|`$.

By the [two-center bound](../relative-heights/centers.md#2-expansion-and-localization), using just the pointwise bound for the first factor,

```math
\int |G_1^* Z_2 Z_3|
  \lesssim N^{4\theta} M^3/N^2 + M^2/\max(Y_2,Y_3).
```

Indeed that estimate uses the two available arcs, sums over divisors of each label and the cross gcd condition for coincident centers. Its two terms save fixed powers by $`4\theta+2\alpha<1`$ and $`\mu>1+\alpha`$.

Use the normalized raw counts $`X_i,C_i,T_i`$ of Lemma 3 with $`P=M`$ and $`B=N^{o(1)}`$ sufficiently large. We have

```math
\begin{aligned}
  |R_i|+|Z_i| &\lesssim X_i+N^{-10},\\
  |R_i| &\lesssim T_i+N^{-\theta}.
\end{aligned} \tag{8}
```

By Poisson summation a label contributes $`O(M/N)`$ to $`G_i`$ and the total absolute contribution from labels with $`\|vt\|>B/M`$ is at most $`N^{-10}`$, choosing $`B`$ by rapid decay with successively higher fixed orders and absorbing the ratios $`M/M_i`$. This proves the first estimate.

For the second, if there is a hit take the center $`a/q`$ giving $`C_i`$, in reduced form. Then $`\|t-a/q\|\le 2B/(Y_i M)`$. If available, omitting all labels divisible by $`q`$ removes that center. Otherwise $`q>h_i M_i N^\theta`$ and $`C_i\le M h_i/q\lesssim N^{-\theta}`$. The minimizing rule proves (8) in either case.

## 2. The other three terms

Suppose (7) fails, so after possibly interchanging the unmasked positions we have on a subsequence

```math
\int |G_1^* W_2 R_3|\gtrsim M/N,\qquad
W_2\in\{R_2,Z_2\}.
```

We may retain $`|R_3|\gtrsim1`$ by Cauchy with the square integrals of the first two factors, taking the subpower cutoff sufficiently slowly. The retained set $`S`$ has measure $`\lesssim M/N`$. In particular

```math
|G_1^*|\le H_M,\qquad \int_S H_M^2\lesssim M/N
```

by [(6) in the projection lemma](projection.md#2-the-least-scale).

Use dyadic restrictions, grouping levels below $`N^{-10}`$ together, always retaining the lower bound and passing to limiting exponents. If $`T_3`$ grows by a fixed power, (8) gives a lower bound $`\gtrsim M/N`$ for the integral of $`H_M X_2 T_3`$ there. This contradicts Lemma 3. We may therefore suppose $`T_3\lesssim1`$, so $`|R_3|\lesssim1`$ too.

Use the first estimate of (8) for $`W_2`$. In $`X_2=C_2+T_2`$ any level of $`C_2`$ growing by a fixed power is negligible by the [large-center square estimate](projection.md#2-the-least-scale) and Cauchy with $`H_M`$ on $`S`$. For $`T_2`$ growing by a fixed power use $`|R_3|\lesssim X_3+N^{-10}`$ and Lemma 3 with the roles reversed. Thus we are left with

```math
\int_S H_M\gtrsim M/N.
```

The square estimate shows that we may restrict to $`H_M\asymp_*1`$ on a set of measure $`\gtrsim M/N`$. Indeed above $`N^\epsilon`$ the cost saves a fixed power for each fixed $`\epsilon>0`$, as it does below $`N^{-\epsilon}`$ by the measure bound. Let $`\epsilon`$ decrease slowly to zero.

Now apply [the assignment transfer for a large residual](assignment.md#2-sources-of-the-assignment-condition) with $`P_0=M_3`$ and $`X=Y_1 M`$, $`K=h_1 M^2`$. On a retained half the assignment condition holds and the integral lower bound persists. This contradicts [Theorem 2](README.md#2-absolute-harmonic-tests), taking any sufficiently large fixed $`m`$ for the height of the first list. The proof of (7) is complete.
