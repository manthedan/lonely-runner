# Excluding rational assignments to the images

[Main results and proof index](README.md)

## 1. Saturation

Use [the notation of Theorem 1](README.md#1-setting) and [the harmonic bound](bands.md). Write

```math
\Lambda=\frac{P}{NA^3},\qquad
\Omega=\frac{R^2 L}{N}=D A\Lambda.
```

Thus $`|S|\lesssim\Lambda`$ and $`\Omega^2`$ saves a power against $`\Lambda`$ by $`\alpha+2d-a<1`$. We need only consider (3) at size $`\gtrsim P/N`$.

Make the deletions in [Classes §§2–3](classes.md#2-at-the-projected-count). Let $`r(u)`$ count the remaining branches at $`u`$. Then

```math
r\lesssim R,\qquad
\int r\ll D^2 |S|\lesssim R\Omega.
```

Consequently the retained part of (3) is at most

```math
\ll (A^2/D)\int_{H\ge\lambda} H r
  \lesssim (A^2/D)(L/N)^{1/2} R\sqrt\Omega=P/N
```

by Cauchy and (6). This proves (3), since these deletions preserved a fixed fraction of the assumed lower bound.

We can therefore work at equality up to subpowers. Denote by $`w_m(u)`$ the number of branches permitting multiplier $`m`$, so the sum inside the transformed integral, before bounding by $`Hr`$, is

```math
W_0(u)=\sum_m w_m(u)|F(mu)|.
```

The Jacobian may vary by a factor two. In particular

```math
\int W_0\gtrsim\Omega.
```

If $`r`$ is smaller than $`R`$ by a power, Cauchy on that set saves a power by the first display for $`r`$. If $`H`$ is larger than $`1/R`$ by a power, the same saving follows from (6) by bounding $`r\lesssim R`$.

Use dyadic bands of $`r`$ and $`H`$ carrying the lower bound. Thus $`r\asymp_* R`$, $`H\asymp_*1/R`$ and the band has measure $`\asymp_*\Omega`$, using $`W_0\le Hr`$ and (6). On a subset $`U`$ of this order of measure we have $`W_0\gtrsim1`$. Therefore for suitable common subpower tolerances

```math
\sum_{m:w_m(u)\gtrsim R}|F(mu)|\gtrsim1/R
  \qquad(u\in U). \tag{9}
```

Indeed the terms with $`w_m`$ below the cutoff contribute at most this cutoff times $`H`$ to $`W_0`$.

At every $`u\in U`$ there are $`\gtrsim R`$ branches $`(p,t)`$. Consequently any measurable subset $`U_1\subseteq U`$ of measure $`\gtrsim\Omega`$ has $`\gtrsim D`$ primes at each of a set of times $`t\in S`$ of measure $`\gtrsim\Lambda`$ with $`pt\in U_1`$. In fact integration of the branch count with Jacobian $`1/p`$ gives a total incidence measure $`\gtrsim R\Omega/D=D\Lambda`$, and each $`t`$ has at most $`2D`$ primes. This argument also applies when a subset of $`\gtrsim R`$ branches per $`u`$ has been specified.

## 2. Common fractions

We prove the [assignment bound](../prime-multipliers/assignment.md) on $`U`$ at $`X_*=Z L,\ K_*=h(P/A)^2`$, with $`K_*/X_*=\Omega`$. Suppose it fails along a subsequence. On $`U_1`$ as in §1 we may choose approximants at denominators from a finite family $`\mathcal D`$ with

```math
\sum_{q\in\mathcal D} q M_q\lesssim K_*,
  \qquad M_q\ge1,
```

using arcs of radius $`M_q/X_*`$ for each denominator, allowing unreduced fractions.

At a contributing $`(p,t)`$ we obtain an approximant to $`t`$ of denominator $`p q`$ at radius $`M_q/(p X_*)`$. For each $`p`$ the total measure cost of these arcs is $`O(\sum q M_q/X_*)\lesssim\Omega`$. For each pair $`p,p'`$ the [unequal-fraction estimate](../prime-product/terminal.md#2-intersections-of-center-arcs) therefore gives measure $`\lesssim\Omega^2`$ where both pullbacks occur with different fractions.

Summing over pairs of primes costs $`\lesssim D^2\Omega^2`$, negligible compared with the $`\gtrsim D^2\Lambda`$ ordered pairs of incidences from §1. Hence on a subset $`S_1\subseteq S`$ of measure $`\gtrsim\Lambda`$ the same pulled-back fraction occurs for $`\gtrsim D`$ different primes. Indeed at each $`t`$ the number of equal pairs is at most $`2D`$ times the largest multiplicity there.

The reduced denominator of that fraction is polynomial, hence for at least one such prime $`p`$ it is prime to $`p`$. It therefore divides the associated $`q`$. We have proved that on $`S_1`$ there are assignments of the form

```math
\|t-b/q\|\le M_q/(ZP),\qquad q\in\mathcal D. \tag{10}
```

## 3. Expanding the set of times

Choose $`E\asymp_*A`$ small enough up to subpowers that $`T(t)/(EB)\to\infty`$ uniformly on $`S_1`$. Take **all** primes $`e\in[E,2E]`$ and write

```math
S_2=\bigcup_e e S_1\bmod1,\qquad P_2=P/E.
```

Here $`eS_1`$ denotes multiplication by $`e`$. At each image $`u=e t\bmod1`$, define $`X_2,T_2`$ using this same list $`V`$ at scale $`P_2`$ with width parameter $`2B`$.

We have $`T_2(u)\ge T(t)/E`$ since the projection preserves distinct centers. In particular $`T_2/B\to\infty`$ uniformly on $`S_2`$. Moreover

```math
|S_2|\gtrsim P_2/N. \tag{11}
```

To see this, at any $`t\in S_1`$ use all ordered pairs of hits at distinct centers, numbering at least $`(N/P)^2T(t)^2`$. For each pair use all the primes $`e`$ except those dividing the first label, thus $`\gtrsim E`$ choices by the prime number theorem. Each projected pair has subpower many preimages over all $`e`$ by the determinant and first congruence argument of [Classes §2](classes.md#2-at-the-projected-count). Using $`du=e\,dt`$ gives

```math
\int_{S_2} X_2 T_2\gtrsim
(P_2/N)^2 E^2(NA/P)^2 |S_1|
\gtrsim P_2/N.
```

On the other hand $`\int_{S_2} T_2^3\lesssim P_2/N`$ by [the raw tail estimate](../raw-center-tail/tail.md#1-statement) and dyadic summation. The largest normalized center $`X_2-T_2`$ has square integral $`\lesssim P_2/N`$ by the same-fraction estimate of [Classes §3](classes.md#3-centers-of-high-multiplicity) with all $`q`$ allowed. Indeed $`\sum_q q\mu_q^2\lesssim Y/N`$ by $`q\mu_q\le Y/N`$ and the divisor bound. Thus Hölder applied to $`T_2^2`$ and $`(X_2-T_2)T_2`$ proves (11).

By (10) every point of $`S_2`$ lies within $`2M_q/(Z P_2)`$ of some fraction of denominator $`q`$ in the original family. The total cost $`\sum_q 2qM_q\lesssim K_*\asymp_* h P_2^2`$ and (11) contradict [the many-hit assignment bound](../prime-multipliers/assignment.md#2-sources-of-the-assignment-condition), using scale $`P_2`$ and resolution $`Z P_2`$. Here $`0<[P_2]<1/2`$, $`[Y]>1`$, $`[Z]>1`$ and the progression exclusion is assumed only for the hit list. This proves the claimed assignment bound for $`U`$.

## 4. Returning to the harmonics

Apply [Bands §2](bands.md#2-saturation-on-an-assignment-free-set) to (9). Thus at each of a set of $`u`$ of measure $`\gtrsim\Omega`$ we can select one multiplier $`m=m(u)`$ with

```math
w_m(u)\gtrsim R,\qquad
|F(mu)|\asymp_*1/R.
```

These choices and the corresponding branches retain $`\gtrsim P/N`$ in (3), by the change of variable with Jacobian $`1/p`$. The claim on the number of primes at each $`t`$ follows by §1.

Finally write $`s=mu\bmod1`$. The number of pairs $`(m,j)`$ in the theorem per $`s`$ is at most $`\lesssim L^2`$ and its integral is $`\gtrsim L\Omega=L^2 R^2/N`$. The available $`s`$ have measure $`\lesssim R^2/N`$ by Parseval. Thus on a set of measure $`\gtrsim R^2/N`$ the count is $`\gtrsim L^2`$, proving the remaining claims.
