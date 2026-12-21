# Bounds and saturation

[Main results and proof index](README.md)

Use [the notation of Theorem 1](README.md#1-setting) and put

```math
\Lambda=P/(N A^3),\quad \Omega=R^2 L/N,\quad
K=NA/P.
```

We prove (3)–(4). The [raw tail estimate](../raw-center-tail/tail.md#1-statement) gives $`|S|\lesssim\Lambda`$ as in [the prime case](../large-divisors/bands.md#2-saturation-on-an-assignment-free-set). For each positive integer $`g`$ put $`\mu_g=N^{-1}\#\{v\in V:g\mid v\}`$, so $`\sum_g\mu_g\lesssim1`$ by the divisor bound.

## 1. Two centers of large multiplicity

Fix $`0<\epsilon<(1-\alpha)/4`$. Discard times supporting at least two distinct centers each with more than $`K N^{-\epsilon}`$ hits. At such a center its reduced denominator $`q`$ satisfies

```math
N\mu_q>K N^{-\epsilon},\qquad
q\le Y N^\epsilon/K.
```

The center is within $`2B/(YP)`$ of the time. The sum of the lengths of all candidate arcs is

```math
\lesssim\frac1{Y P}\sum_{q} q
  \lesssim \frac{N^{1+2\epsilon}}{P K^2}
  =\frac{P N^{2\epsilon}}{N A^2}
```

where the sum is over the indicated denominators, using the bound on $`\sum\mu_q`$. The [unequal-fraction estimate](../prime-product/terminal.md#2-intersections-of-center-arcs) gives measure at most the square of this bound up to subpowers.

The inner double sum in (3) is bounded up to subpowers by

```math
H_P(t)=\sum_{n\asymp_*P}|F(nt)|
```

by the divisor bound. On $`S`$ its squared integral is $`\lesssim P/N`$ by [the weak square estimate](../prime-multipliers/projection.md#2-the-least-scale). This proof uses $`[P]<1/2`$ and bounded coefficients and needs no hypothesis on energy. Hence by Cauchy the cost of discarding the times in question is at most

```math
\lesssim (P/N)^{3/2}N^{2\epsilon}
```

in (3), saving a power. On the remaining times use the hits off a largest center. There are $`\asymp_* K`$ such hits, and the cap of [Lemma 3](overlap.md) holds on them.

## 2. Summing over common factors

For each allowed $`(b,t)`$ now choose $`g\mid b`$ such that $`\gtrsim K`$ of these hits have $`(v,b)=g`$, by the divisor bound. Each choice is made before summing in $`m`$. Even after dropping the largest center again inside this sublist there are still $`\gtrsim K`$ such hits by the cap. Thus at fixed $`g`$ the union of the corresponding source times has measure $`\lesssim\mu_g^2\Lambda`$ by the raw tail bound on the list of multiples of $`g`$, as in [the prime case](../large-divisors/classes.md#2-at-the-projected-count).

Write $`r_g(u)`$ for the number of branches at angle $`u=bt\bmod1`$ assigned this value of $`g`$. By (5) and $`du=b\,dt`$,

```math
r_g\lesssim\max(g,R),\qquad
\int r_g\lesssim D^2\mu_g^2\Lambda/g. \tag{11}
```

For the second inequality there are $`O(D/g)`$ choices of $`b`$.

Suppose $`I\gtrsim P/N`$. Write $`H(u)=\sum_{m\asymp_*L}|F(mu)|`$. We may restrict to $`H(u)\ge\lambda`$ with a sufficiently small cutoff $`\lambda\asymp_*1/R`$, retaining half the lower bound by $`|S|\lesssim\Lambda`$. Then

```math
\int_{H\ge\lambda}H^2\lesssim L/N
```

by [the lower cutoff estimate](../large-divisors/bands.md#1-weak-square-estimate). Cauchy and (11) bound the remaining contribution at fixed $`g`$ by

```math
\ll \frac{A^2}{D}\int_{H\ge\lambda} H r_g
  \lesssim \frac{A^2}{D}
  \left(\frac{L D^2\mu_g^2\Lambda\,\max(g,R)}{N g}\right)^{1/2}
  =\frac P N\frac{\mu_g}{\sqrt{\min(g,R)}}.
```

Summing proves (3). It also shows that in testing saturation we may restrict to $`g\lesssim1`$, choosing a sufficiently large subpower cutoff.

## 3. Images at saturation

We finish as in [Expansion](../large-divisors/expansion.md), detailing the change for composite divisors. After the restrictions of §2, let $`r=\sum_g r_g`$. By (11)

```math
r\lesssim R,\qquad
\int r\lesssim D^2\Lambda=R\Omega.
```

Thus [Expansion §1](../large-divisors/expansion.md#1-saturation) gives a set $`U`$ of measure $`\asymp_*\Omega`$. For $`u\in U`$, if $`w_m(u)`$ denotes the number of remaining branches allowing multiplier $`m`$, then

```math
\sum_{m:w_m(u)\gtrsim R}|F(mu)|\gtrsim1/R.
```

Moreover each subset of $`U`$ of measure $`\gtrsim\Omega`$ receives $`\gtrsim D`$ dilates $`bt`$ per $`t`$ for $`t`$ in a subset of $`S`$ of measure $`\gtrsim\Lambda`$. These arguments need only $`O(D)`$ choices of $`b`$ each with Jacobian comparable to $`D`$.

Write $`Z=Nh`$. If the assignment bound at $`X_*=ZL,\ K_*=h(P/A)^2`$ fails on $`U`$, the argument by [common fractions](../large-divisors/expansion.md#2-common-fractions) gives on $`\gtrsim\Lambda`$ measure of times $`t`$ a common reduced fraction of denominator $`r_0`$, arising from $`\gtrsim D`$ different divisors $`b`$.

For each such $`b`$ there is an assigned denominator $`q`$ with $`r_0\mid bq`$, and the common fraction is within $`M_q/(ZP)`$ of $`t`$, with the assignment cost $`\sum q M_q\lesssim K_*`$ and $`M_q\ge1`$. In particular $`r_0`$ is polynomial. Among the $`\gtrsim D`$ choices there is one with $`\gcd(b,r_0)\lesssim1`$ by the divisor bound, since at most $`2D/e`$ choices can be multiples of $`e\mid r_0`$. Hence $`r_0\mid e q`$ for such an $`e\lesssim1`$. Add every denominator $`e q`$ for $`e`$ up to the common subpower bound, with the same $`M_q`$. This preserves the cost up to subpowers, using the maximum radius if a denominator repeats.

Now [Expansion §3](../large-divisors/expansion.md#3-expanding-the-set-of-times) gives a contradiction. It uses all auxiliary primes at a smaller scale independently of the $`b`$ here. Its estimate for the square of the largest center uses only $`q\mu_q\le Y/N`$ and $`\sum\mu_q\lesssim1`$, so no pruning is needed.

Finally apply [the graph argument](../large-divisors/bands.md#2-saturation-on-an-assignment-free-set) using $`3\alpha-d-2a\le1`$. By [Expansion §4](../large-divisors/expansion.md#4-returning-to-the-harmonics) this gives one multiplier per retained branch with the required amplitude as well as (4), completing Theorem 1.
