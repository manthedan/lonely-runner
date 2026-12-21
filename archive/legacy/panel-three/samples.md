# Numerator samples at products of primes

[Results](README.md) · [Sampling lemma](iteration.md)

Use a sequence with divisibility frequency $`1/3`$ as in [the statement](README.md#1-theorem), and suppose that for every fixed $`J>0`$

```math
\#\{(v,w)\in V^2:\max(v,w)/\gcd(v,w)\le JN\}
  =o_J(N^2).
```

Take joint limiting laws of the elected hits as in [the quadratic triangle law](../panel-lines/scaling.md), first at any chosen countably many fixed radii including one. We allow all their further projections and marginal laws. We may include all positive integer radii and their quotients by finite squarefree products by further extraction. Use $`R\to\infty`$ through the positive integer radii only after taking the limits in $`N`$.

Write $`X_R`$ for the limiting count with mean $`\mu R`$, variance $`\mu R`$, and $`\Theta_R`$ for the limiting ordered triangle count with mean $`\tau R^2`$ as given by that law. We show $`\tau=0`$. Suppose instead $`\tau>0`$, so $`\mu>0`$. By [the rank law](../divisibility-panels/rank.md#2-the-rank-and-its-moments), the limiting hit configurations carry matroids satisfying (1) of [the chart lemma](charts.md). The events realizing (1) are provided by the limiting joint panel probabilities on each finite cardinality stratum. The rank-two flats have at most four points, so $`B=2`$ bounds the number of completions per ordered pair. Thus the chart hypothesis of [the sampling lemma](iteration.md#1-assumptions-and-conclusion) holds for the fixed field $`\mathbb F_3`$.

## 1. Joint sampling

Take the corrected numerator samples of [the finite-field obstruction](../panel-fourier/samples.md#2-removing-the-bias-in-divisibility). At time lifted uniformly modulo $`N!`$ the original samples $`U_p`$ keep elected numerators divisible by $`p`$. The enlarged samples $`Z_p\supseteq U_p`$ have, for every fixed squarefree $`m`$,

```math
\frac{|S_m|}{R}\ \longrightarrow\ \frac{\mu}{m}
  \quad\text{in probability},\qquad
S_m=\bigcap_{p\mid m} Z_p.
```

Indeed the cited construction gives convergence of the empirical pattern counts in units of $`R`$ for every finite family of upper bits, with limiting measure $`\mu`$ times the independent Bernoulli law of parameters $`1/p`$. In its diagonal choice impose the comparisons for all patterns on the initial segment in use. This corrects the election bias, which may be present for every prime. Since $`X_R/R`$ converges to $`\mu`$ in $`L^2`$ and dominates these normalized counts, the convergence also holds in $`L^2`$. This proves (3) of the sampling lemma.

## 2. Triangle lower bounds

For the winning indicator $`r_v(n)`$ set

```math
\delta_m=\lim_N\frac1N\sum_{v\in V}
\mathbb E_{n\bmod v}[r_v(n)-r_v(mn)]
```

on a further diagonal subsequence. The terms are nonnegative by monotonicity of election. We have $`\delta_1=0`$ and $`[\delta_p]_Y\to0`$ by [the prime loss estimate (9)](../panel-fourier/samples.md#1-zeros-of-the-numerator). Moreover

```math
\delta_{mp}\le\delta_m+m\delta_p.
```

For the additional loss after multiplication by $`m`$, use the distribution of $`mn`$ for a Haar integer $`n`$. It is the distribution conditioned on divisibility by $`m`$, so the expectation of the nonnegative loss at $`p`$ is at most $`m`$ times its original expectation.

The intersection of the original samples over $`p\mid m`$ consists exactly of the elected hits with numerators divisible by $`m`$. Dividing the lifted time by $`m`$ gives the window at radius $`R/m`$ with masks $`r_v(mn)`$, a restriction of the elected hits there. Apply [the single-prime calculation leading to (10)](../panel-fourier/samples.md#1-zeros-of-the-numerator) with this fixed $`m`$ in place of $`p`$. In detail, put $`s=R/m`$ and use joint limits with the smaller window at the divided time. The number of lost hits $`L`$ has mean $`2s\delta_m`$ and $`L\le X_s`$. Missing triangles cost at most $`3B L X_s`$. By Cauchy–Schwarz and the variance formula,

```math
\mathbb E[L X_s]\le 2\mu s^2\delta_m+
  \sqrt{((\mu s)^2+\mu s)\mu s}.
```

The same comparison holds as a lower bound on the triangle count after enlarging the samples. Thus

```math
\liminf_{R\to\infty} (m/R)^2\,\mathbb E\Theta_R(S_m)
  \ge\tau-6B\mu\delta_m.
```

This is (4) of the sampling lemma with $`D=6B\mu`$. Its contradiction proves $`\tau=0`$. All comparisons use true moments of limiting laws. There is no assertion of convergence of finite cubic moments.
