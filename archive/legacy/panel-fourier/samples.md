# Divisor samples in broad windows

Use the hypotheses of [Theorem 2](README.md#1-statements). Fix $`\ell`$ equal to the characteristic of $`\mathbb F_q`$ and use the primes $`\mathcal P`$ from [the index obstruction](primes.md). All limits at fixed radii below are along one common subsequence in $`N`$. Further diagonal extraction for countably many extra observations, including all the radii $`R/p`$ with $`p\in\mathcal P`$, preserves the original laws.

Write $`X_R`$ for the limiting count of elected hits and $`\Theta_R`$ for the number of ordered triangles. We use

```math
\mathbb E X_R=\mu R,\qquad \operatorname{Var}X_R=\mu R,\qquad
\mathbb E\Theta_R=\tau R^2,\qquad \tau>0. \tag{8}
```

Here $`\mu\le2`$. These are the [rank law](../divisibility-panels/rank.md#2-the-rank-and-its-moments) and [the quadratic triangle law](../panel-lines/scaling.md). The rank law also bounds the number of completions of any pair to a triangle by $`C_a=1/a-1`$ in each limiting configuration.

## 1. Zeros of the numerator

At finite $`N`$ lift uniform time to $`[0,N!)`$ and let $`r_v(n)`$ be the indicator that $`v`$ wins the center $`n/v`$. It depends on $`\gcd(v,n)`$ and is nonincreasing in divisibility. Record $`p\mid n`$ on each elected hit for each fixed prime, taking joint limits. Write $`U_p`$ for the set of hits at radius $`R`$ so marked, and $`\Theta_R(U_p)`$ for their ordered triangles. The radius is implicit in each sampled set.

Put

```math
\delta_p=\lim_N\frac1N\sum_{v\in V}
\mathbb E_{n\bmod v}\big[r_v(n)-r_v(p n)\big].
```

These nonnegative limits can all be assumed to exist. For any finite set of primes $`F`$ we have

```math
\sum_{p\in F}\frac{\delta_p}p
  \le\sqrt{\sum_{p\in F}1/p}. \tag{9}
```

Indeed for a Haar integer $`n`$, meaning uniform residues on all finite moduli, conditioning on $`p\mid n`$ gives the distribution of $`pn`$ before conditioning. Thus the contribution of one label to the sum before dividing by $`N`$ is

```math
\mathbb E\,r_v(n)\sum_{p\in F}(1/p-1_{p\mid n}).
```

Apply Cauchy–Schwarz and use independence of divisibilities.

After division of the lifted time by $`p`$, the set $`U_p`$ is exactly the list of hits at radius $`R/p`$ with masks $`r_v(pn)`$ in place of $`r_v(n)`$. These are a subset of the usual elected hits, and the time is still uniform modulo one. The panel probabilities on the labels have not changed. In the joint comparison with the usual count at radius $`R/p`$, the expected number lost is $`2(R/p)\delta_p`$ in the limiting law. This follows from the finite first moment and uniform integrability, for instance by the [uniform square theorem](../cluster-pairs/README.md#1-the-theorems). The two configurations and their inclusion pass to a joint limit on further extraction. If $`s=R/p`$ and $`B`$ counts the losses, then $`0\le B\le X_s`$ and

```math
\mathbb E(\Theta_s-\Theta_R(U_p))
  \le 3 C_a\,\mathbb E[B X_s]
  \le 3 C_a\big(2\mu s^2\delta_p+
  \sqrt{((\mu s)^2+\mu s)\mu s}\big).
```

Indeed the first inequality charges a missing triangle to a lost point, another point and a completion. The second uses (8) and Cauchy–Schwarz on $`X_s-\mu s`$. In particular for each fixed prime,

```math
\liminf_{R\to\infty}\frac{p^2}{R^2}\mathbb E\Theta_R(U_p)
  \ge \tau-6 C_a\mu\delta_p. \tag{10}
```

No convergence of finite third moments is used.

## 2. Removing the bias in divisibility

We will enlarge the sets $`U_p`$ to $`Z_p`$ in such a way that as $`R\to\infty`$,

```math
|Z_p|/R\to\mu/p,\qquad
|Z_p\cap Z_r|/R\to\mu/(pr)\quad(p\ne r) \tag{11}
```

in probability for each fixed pair. This uses only domination by independent divisibilities on a single label and the marked pair formula.

First record any finite list of primes. At finite $`N`$ and a fixed label $`v`$ use the distribution of a Haar integer $`n`$ conditioned on $`r_v(n)=1`$. The vector of bits $`1_{p\mid n}`$ under this conditioning is stochastically dominated coordinatewise by independent Bernoulli bits of means $`1/p`$. To see it, expose the bits in any fixed order. Given any earlier bits the success probability for the next prime after conditioning is at most $`1/p`$. Indeed the win test decreases in the valuation at that prime and the valuations before the win test are independent. Using a fresh uniform random number for this conditional probability and for the comparison bit at each step constructs the coupling. Labels with zero winning probability can be ignored.

Mix these couplings with weights $`2\mathbb E r_v(n)/N`$. This is a finite measure of mass tending to $`\mu`$. Its lower-bit marginal gives the expected counts per unit radius of the different bit patterns on elected hits by the uniform time lift. Take limits of these measures for all finite initial segments in one ordering of the primes. In the limit the upper-bit marginal is $`\mu`$ times the product distribution. One may take consistent joint measures since the sequential construction has consistent restrictions to initial segments.

For each fixed finite pattern, its number of occurrences in the limiting window has mean $`R`$ times its lower marginal mass and variance equal to that mean. Indeed first moments follow as above. The [pair calculation with fixed residues](../panel-lines/scaling.md#1-common-primes-in-matched-families) gives the square of this mean for its second factorial moment, with uniform integrability of squares on passage to the limit. The required distinct-center condition is automatic for two different winners. The same conclusion for a pattern excluding some divisibilities follows also by inclusion-exclusion in the marked pair formula. Thus the empirical pattern counts divided by $`R`$ converge in probability to the lower marginal masses.

Enlarge each point's bits by sampling the upper bits conditionally on the lower ones in the limiting coupling, independently over points. For this step one can first use a fixed finite initial segment, doing so for increasingly long segments sufficiently slowly as $`R\to\infty`$. Indeed at any fixed length all normalized lower pattern counts concentrate as just proved. Under the additional sampling each upper pattern count has conditional variance at most $`X_R`$, and the limiting expected proportions are the product marginal. The diagonal choice therefore gives (11) for every fixed pair. For primes not yet included simply keep $`U_p`$. We have $`U_p\subseteq Z_p`$ always, and so (10) remains a lower bound with $`Z_p`$.

## 3. Applying the sampling theorem

Suppose Theorem 2 fails. Pass to radii tending to infinity with $`D_q(R)/R^2\to0`$ in probability, and in each configuration choose an assignment attaining the minimum. This can be done by finite enumeration at each cardinality, taking the first optimum. For every projective point use all its $`q-1`$ nonzero scalar representatives in a vector space over $`\mathbb F_q`$. Write $`D`$ for the resulting set and $`D_p`$ for the representatives from $`Z_p`$. Regard the ambient additive groups as vector spaces over $`\mathbb F_\ell`$.

With $`T`$ as in [the sampling theorem](fourier.md#1-a-sampling-theorem), we have

```math
T(D)=(q-1)\Theta_R+O_q(D_q(R)+X_R),\qquad
T(D_p)=(q-1)\Theta_R(Z_p)+O_q(D_q(R)+X_R). \tag{12}
```

Indeed for three distinct projective points the equation $`x+y=z`$ has exactly $`q-1`$ choices of representatives if the points are collinear and none otherwise. If two of the three projective points coincide, so does the third, giving at most $`(q-1)^2`$ choices per point. Each error bound applies to every restriction of the assignment.

Take a joint distributional limit of the normalized counts

```math
T(D)/R^2,\qquad p^2 T(D_p)/R^2\quad(p\in\mathcal P),
```

calling the limits $`b,b_p`$. Include the sizes of the sets and their pairwise intersections divided by $`R`$. They converge in probability to the constants of (2) with $`d=(q-1)\mu`$ by (8) and (11). These joint limits exist along a further subsequence by tightness for each of countably many real coordinates. Also $`(X_R/R)^2`$ is uniformly integrable since $`X_R/R\to\mu`$ in $`L^2`$. Thus expectations of the displayed counts pass to the limit at each fixed prime by the elementary upper bound $`T(D)\le |D|^2`$. By (8), (10) and (12),

```math
\mathbb E b=(q-1)\tau,\qquad
\mathbb E b_p\ge(q-1)(\tau-6 C_a\mu\delta_p).
```

For (12) one may equivalently use $`D_q(R)\le (C_a+q-1)X_R^2`$, so the normalized errors tend to zero in mean.

Almost surely the limiting coordinates satisfy the deterministic conclusion (3). To see this, take a point in the support of the joint limiting law with the specified size coordinates. Each neighborhood fixing finitely many coordinates within positive tolerances has positive probability along sufficiently late indices, by weak convergence. Nested neighborhoods give a deterministic sequence realizing all the indicated limits, to which (3) applies. The support has full measure by the countable base of the product topology.

We have $`0\le b_p\le d^2`$ for every $`p`$ simultaneously by the same deterministic bound on the sizes. Apply the upper Fatou inequality to (3), and (9) to the lower bound on the expectations. The result is

```math
(q-1)\tau\le \limsup_{Y\to\infty}
[\mathbb E b_p]_Y\le (1-\epsilon)(q-1)\tau,
```

contradicting $`\tau>0`$ and proving Theorem 2.
