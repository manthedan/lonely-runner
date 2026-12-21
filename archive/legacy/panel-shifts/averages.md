# Correlations, cubes and independence from other tests

[Results](README.md) · [Poisson representation](mixture.md)

Use [the shifted theorem](README.md#1-several-observations) with all its hypotheses.

## 1. Counts and misses

Write $`X_j`$ for the count in observation $`j`$ summed over colors, and $`F_j=\mathbf1_{\{X_j=0\}}`$. Use $`m_j=\mathbb E X_j`$. In a limiting record, let $`L`$ be the sum of the intensities of the types meeting both observations 1 and 2. Thus $`0\le L\le m_*=\min(m_1,m_2)`$, now using limiting means. Directly from the mixture,

```math
\begin{aligned}
  \operatorname{Cov}(X_1,X_2)&=\mathbb E L,\\
  \operatorname{Cov}(X_1,F_2)&=-e^{-m_2}\mathbb E L,\\
  \operatorname{Cov}(F_1,F_2)&=e^{-m_1-m_2}\mathbb E(e^L-1).
\end{aligned}
```

Indeed the common Poisson count contributes its conditional mean to the first covariance, and must vanish in a miss. The individual conditional means are deterministic in all three formulas.

By uniform integrability of squares the finite covariances converge along the same subsequence. Consequently at finite $`N`$, writing $`C=\operatorname{Cov}(X_1,X_2)`$ and using the actual means, we have

```math
\begin{aligned}
  C&\ge-o(1),\qquad
    \operatorname{Cov}(X_1,F_2)=-e^{-m_2} C+o(1),\\
  e^{-m_1-m_2}C-o(1)
  &\le\operatorname{Cov}(F_1,F_2)
    \le e^{-m_1-m_2}\frac{e^{m_*}-1}{m_*}\,C+o(1),
\end{aligned}
```

with the quotient at zero interpreted by continuity. The bounds on $`e^L-1`$ are the tangent at zero and the chord to $`m_*`$. The errors are uniform in deterministic shifts by subsequence extraction. Taking the two observations identical apart from independent shifts of a given law and averaging gives [the variance comparison](README.md#2-correlations-and-additive-cubes).

A further consequence for any fixed number of observations is that

```math
\operatorname{Cov}(X_j,X_k)=o(1)\quad(j\ne k)
  \quad\Longrightarrow\quad
\text{all the color counts are asymptotically independent Poisson}.
```

The comparison is in total variation to the product at their finite means. Indeed no type can then have positive intensity at two observations in any limit. Discrete convergence gives total variation, also for the product law. For random shifts independent of time, if each covariance tends to zero on averaging over the shifts, the same result holds in **expected conditional** total variation given the shifts. The covariances for fixed shifts are uniformly bounded below by $`-o(1)`$, so they tend to zero in probability. One can require them all to be uniformly small except on a set of vanishing probability, applying the deterministic assertion to any choices outside that set.

## 2. Cubes with prescribed shifts

Take one observation with color vector $`\mathbf X(t)`$ and total count $`X(t)`$. Take a complex function $`g`$ of the vector with $`|g|\le1`$ and write $`f(t)=g(\mathbf X(t))-\mathbb E g(\mathbf X)`$. The function can vary with $`N`$. Take a fixed positive integer $`r`$ and arbitrary shift laws $`\sigma_i`$ on $`\mathbb R/M\mathbb Z`$ such that

```math
\operatorname{Var}(P_{\sigma_i} X)=o(1)
  \quad(1\le i\le r). \tag{10}
```

Independently draw pairs $`u_i,u_i'`$ with both entries independent of law $`\sigma_i`$. Write $`h_i=u_i'-u_i`$, and use $`\mathcal C`$ for complex conjugation. Then

```math
\mathbb E_{t,h}\prod_{\omega\in\{0,1\}^r}
\mathcal C^{|\omega|} f\left(t+\sum_i\omega_i h_i\right)
  =o(1). \tag{11}
```

In fact any two distinct vertices differ by a sum of signed independent differences over a nonempty set of indices. Their averaged count covariance is the variance of the corresponding iterated shift average of $`X`$, using $`\sigma_i`$ or its reflection. It is $`o(1)`$ since translated averages are commuting $`L^2`$ contractions and reflection preserves the norm of the centered average. The latter follows by swapping the two independent shifts in the squared norm. Use §1 on these vertices. Under the product Poisson comparison the expectation of each factor tends to zero by the individual total variation law. This proves (11). Taking every $`\sigma_i`$ uniform on the circle proves the assertion about every fixed Gowers norm.

For a fixed number of bounded tests $`B_i`$ on the time circle satisfying $`|B_i|\le1`$ and

```math
\mathbb E_{t,u_i}|B_i(t+u_i)-B_i(t)|=o(1)
  \quad(1\le i\le r) \tag{12}
```

we have

```math
\mathbb E_t f(t)\prod_i B_i(t)=o(1). \tag{13}
```

To see this, translate the integrand by $`u_1`$ and average. Replace $`B_1(t+u_1)`$ by $`B_1(t)`$ at cost $`o(1)`$. Cauchy–Schwarz removes it, and expanding the squared average introduces the difference $`h_1`$ after absorbing the first shift in $`t`$. The other tests now occur in products at two translates, still bounded by one and satisfying (12) for their own shift laws with error at most doubled for every fixed $`h_1`$. Repeat, taking Cauchy–Schwarz also in all earlier differences, as in [the subgroup argument](../poisson-rows/shifts.md#4-several-rational-scales). At the end the $`2^r`$ power of the absolute correlation is bounded by (11) plus $`o(1)`$. This proves (13).

## 3. Products of quotient observations

For example, take $`\sigma_i`$ uniform on the subgroup of order $`G_i`$. Then (12) holds for arbitrary functions of $`G_i t\bmod M`$ bounded by one. Given $`G_1t\bmod M`$ alone, (10) implies the conditional law of the color vector tends in expected total variation to the product of its Poisson marginals at their actual means. Indeed use (13) for the indicator of any count vector and the sign of its conditional probability error. Sum over a bounded count range and use the first moments for the tails.

Here is a sufficient condition on the unit circle for (10). In the notation of [the projection theorem](../projection-cuts/README.md#1-the-projection-theorem) require for each $`i`$ that

```math
\sup_{A>0}\Pr_{j\bmod G_i}
  \left(\exists v\in (A,2A]\text{ in the observation}:
  \ G_i/\gcd(G_i,v)\mid j\right)=o(1).
```

The theorem applies to the kept intervals since the rule at $`M=1`$ uses only the speed and the gcd. Split into the bounded number of interval components and apply the variance estimate separately. This condition also suffices after dropping $`o(N)`$ labels. Indeed we may simply work with the retained lists throughout if we keep the original election, since the omitted events have probability $`o(1)`$.

In particular let $`H`$ satisfy (1) of [the statement](README.md#1-several-observations) for its ordinary elected hits at radius $`1/N`$ and take arbitrary additional lists $`Y_i`$ consisting of multiples of $`G_i`$. Under (10) for these subgroups,

```math
p_N(H\cup Y)=e^{-m}p_N(Y)+o(1),\qquad
Y=\bigcup_iY_i,\qquad m=\mathbb E X.
```

Use (13) with the miss on $`H`$ centered by its mean and the individual misses on $`Y_i`$. In the same argument one can replace the subgroup condition by (10) for arbitrary shift laws satisfying

```math
\sum_{v\in Y_i}\mathbb E_{u_i}
\min(1/N,\|v u_i\|)=o(1)
  \quad(1\le i\le r).
```

Indeed the probability of changing a single hit under the translation is at most four times the indicated summand, giving (12). None of these assertions imposes an ordering on the speed scales.
