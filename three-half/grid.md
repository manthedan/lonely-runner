# A fixed grid at all sufficiently small return radii

[Main results and proof index](README.md)

For $`r\in\mathbb Q`$ and real $`\theta`$, let

```math
U_r(\theta,\rho)=\{v\in V:vr\in\mathbb Z,\ |v(\theta-r)|\le\rho\}.
```

Write $`\mathcal R_\rho`$ for the set of $`\theta`$ for which at most three such sets together leave an exception list $`E`$ with $`M(E)\le1+\delta`$. Use the [main theorem's definitions](README.md#1-three-directions). This is a periodic set of real times, viewed modulo one. Write $`\mathcal N_a`$ for the closed $`a`$-neighborhood.

**Corollary.** There are absolute $`\delta,\eta,c,\lambda>0`$ and positive integers $`D,K`$ such that, for all sufficiently large $`N`$ and all $`V`$ with $`p_N(V)\le\eta`$, the following holds. Take

```math
m=\lfloor .51N\rfloor+1,\quad B=\text{the }m\text{-th smallest speed},
  \quad g=\text{the largest integer dividing at least }m\text{ speeds}.
```

These quantities exist. With $`g'=g/\gcd(g,D)`$, for every $`0\le\rho\le c/N`$ one has

```math
\mathcal N_{\rho/(DB)}\big((g')^{-1}\mathbb Z\big)
\ \subseteq\ \mathcal R_\rho
\ \subseteq\ \mathcal N_{K\rho/B}\big((Kg)^{-1}\mathbb Z\big).
```

At any $`\theta\in\mathcal R_\rho`$ the nearest point $`r`$ of the last grid is unique and satisfies

```math
M(U_r(\theta,\rho))\ge\lambda,
  \qquad |U_r(\theta,\rho)|\ge\lambda N/2.
```

Moreover $`r`$ belongs to every witnessing set of at most three rationals. For $`\rho>0`$ the measure of $`\mathcal R_\rho`$ in one period is comparable to $`\rho g/B`$ by absolute factors.

**Proof.** Use the [occupancy bound](../uniform-turnover/README.md#3-the-number-of-occupied-intervals) to take $`\tau>0`$ such that every almost-covering sequence has $`M(V)\ge1+\tau`$ eventually. Use $`\lambda=\tau/2`$ and take $`\delta<\tau/2`$ small enough for both the [main theorem](README.md#1-three-directions) and [simultaneous restrictions by winning mass](../projection-cuts/README.md#2-simultaneous-restrictions-by-winning-mass). The [common-start bound](../torus-lines/README.md#the-direction-that-almost-covers) gives existence of $`m`$ speeds for small enough $`\eta`$ and large $`N`$. At least $`2m-N`$ multiples of $`g`$ are at most $`B`$, so $`B/g>N/50`$.

For the upper inclusion and the success claims suppose there are counterexamples with $`K=i!`$, $`\eta=c=1/i`$ and $`N>K^2`$ tending to infinity as $`i\to\infty`$. Take a witnessing set of rational directions, choosing one violating the claim about witnesses if that is the failure. Apply the main theorem with $`X=i`$, increasing the tolerance to $`1/(Ni)`$ in its hypotheses. We obtain an almost-covering sublist $`W`$ and one of the witnesses $`r`$. Every speed in $`W`$ meeting any of the witnessing conditions at radius $`\rho`$ must then belong to $`U_r(\theta,\rho)`$. In fact it is near, and the prescribed integer equals its nearest integer. Thus

```math
W\setminus U_r(\theta,\rho)\subseteq E,\qquad
M(U_r(\theta,\rho))\ge M(W)-M(E)\ge\tau/2
```

eventually. The cardinality estimate follows.

Let $`s`$ be the denominator of $`r`$. Nonmultiples of $`s`$ in $`W`$ have winning mass at most $`M(E)`$. The same holds for speeds above $`\rho/|\theta-r|`$ if $`\theta\ne r`$, in which case $`\rho>0`$ by the success estimate. Apply simultaneous restrictions to $`W`$ with speed multiplier $`i`$ and divisor loss $`L_i=\lfloor\sqrt i\rfloor!`$, using a vacuous speed cutoff when $`\theta=r`$. At least $`m`$ speeds remain because the restricted list almost covers. Consequently $`B|\theta-r|\le i\rho`$, and $`s/\gcd(s,L_i)`$ divides the least common multiple $`Q`$ of all integers dividing at least $`m`$ speeds of $`V`$.

By [the uniform ratios](../uniform-turnover/simultaneous.md#2-uniform-ratios), $`Q/g`$ is a bounded integer. Hence $`s\mid L_i Q\mid Kg`$ eventually since $`K/L_i`$ is eventually divisible by each fixed integer. And $`K\rho/B<1/(2Kg)`$ for large $`i`$ by the bound on $`B/g`$. Thus $`r`$ is the unique nearest grid point and all the desired inequalities hold, a contradiction.

For the reverse inclusion, use the [common sublist in the fixed-grid argument](../uniform-turnover/grid.md#3-the-reverse-inclusion), decreasing $`\eta`$ as needed. For some absolute $`D`$ at least $`m`$ speeds are multiples of $`g'`$ and at most $`DB`$. All satisfy the condition for one rational at times in the lower neighborhood. The remaining list has mass at most $`2(N-m)/N<1`$. The two grid spacings and $`B/g>N/50`$ give the measure assertion by counting disjoint intervals for large $`N`$.
