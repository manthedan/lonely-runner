# Assignment-free sets after lifting

[Main estimate](README.md#1-main-result)

## 1. All lifts of assigned tags

Use the [scales of Theorem 1](README.md#1-main-result) and $`\mathcal P\subset[D,2D]`$ as there. Write $`T_0=X/D,\ M_0=K/D^2`$. Suppose $`\mathcal Z`$ lies within distance $`\lesssim1/T_0`$ of $`\lesssim M_0`$ centers $`z`$ of spacing $`\gtrsim1/T_0`$. Require that the centers satisfy [the assignment bound (3)](README.md#2-a-discrete-estimate) at scales $`T_0,M_0`$, with some fixed power saving.

**Corollary 3.** The full event $`E=\{t:p t\in\mathcal Z\text{ for some }p\in\mathcal P\}`$ satisfies (1), and hence (2) under the other conditions of the theorem.

**Proof.** If the assignment bound fails for every fixed saving, pass to an instance sequence where $`\gtrsim K/X`$ measure of this event has a cover of cost $`\lesssim K`$. Use dyadic widths, reduce all fractions at subpower cost by divisors and keep for each denominator only its largest width. Thus each assigned $`t`$ is within $`U/X`$ of a reduced $`a/q`$ for a family $`(q,U)`$ of cost $`\lesssim K`$. We may take $`U`$ common up to factors of two, by pigeonholing. For a tag $`p`$ at $`t`$ we have some $`z`$ with

```math
\|p t-z\|\lesssim1/T_0,\qquad
\|z-p a/q\|\lesssim U/T_0.
```

One case $`p\nmid q`$ or $`p\mid q`$ accounts for the measure up to subpowers. For every triple $`(z,p,j)`$ the lift $`t=(z+j)/p+O(N^{o(1)}/X)\bmod1`$ has available measure $`\lesssim1/X`$. Thus $`\gtrsim M_0`$ different $`z`$ require $`\gtrsim D^2`$ lifted pairs $`(p,j)`$ apiece, taking $`0\le j<p`$.

If $`p\nmid q`$, the numerator of $`p a/q\bmod1`$ is determined by $`q,z`$, since $`q U/T_0\lesssim K D/X=P D/N`$ saves a power. Hence $`a\bmod q`$ is determined given $`p`$, and then so is the choice of $`j`$ since $`U D/X`$ saves a power. Thus $`\gtrsim D`$ distinct reduced denominators $`q`$ are needed at each such $`z`$. On their $`1/T_0`$ neighborhoods this gives $`\gtrsim D`$ distinct-center hits by speeds $`q`$ at radii $`C q U/T_0`$, $`C\lesssim1`$ sufficiently large. By the [distinct-center pair bound](../raw-center-tail/tail.md#2-the-variance-and-an-arithmetic-bound),

```math
(M_0/T_0)D^2\lesssim (K/T_0)^2,
```

contradicting $`K/T_0`$ power-small.

If $`p\mid q`$, put $`r=q/p`$. Sort projected denominators $`r`$ by a dyadic number $`B\lesssim D`$ of possible primes $`p`$ with $`q=p r`$ in the given family. Each $`q`$ is used at most boundedly many times, so on each band

```math
\sum_r r U\lesssim K/(D B).
```

Take a band retaining $`\gtrsim M_0`$ centers with $`\gtrsim D^2`$ pairs each. The pairs at each center use $`\gtrsim D/B`$ distinct $`r`$, since each $`p`$ contributes at most $`p`$ digits. The corresponding fractions $`p a/q=a/r`$ are reduced. If $`D/B`$ grows by a power, the same pair estimate at the centers gives

```math
(M_0/T_0)(D/B)^2\lesssim(K/(D B T_0))^2,
```

contrary to $`M_0/T_0`$ power-small. Otherwise on a subsequence $`B\asymp_*D`$ and these fractions give a cover of cost $`\lesssim M_0`$, again impossible.

## 2. Prime-dependent label exclusions

Take the data of Theorem 1, omitting the assumption $`p\nmid v`$ on the list itself. In (2) replace $`F`$ by

```math
F_p(s)=N^{-1}\sum_{v\in V,\ p\nmid v} c_{p,v} e(vs),
  \qquad c_{p,v}=\mathbb E_\omega u_p(\omega)c_v(\omega),
  \qquad |u_p|,\ |c_v|\lesssim1.
```

Then (2) still holds. Indeed choose each prime independently with probability $`1/2`$. Keep the selected primes in $`\mathcal P`$, and the labels divisible by none of the selected primes. Give such a label an extra factor $`2^{1+\nu(v)}`$, where $`\nu(v)`$ counts the primes in the original pool dividing it. This factor is bounded since $`v\le Y`$ and $`D`$ grows by a power. In expectation the contribution to the pair $`p,v`$ is retained with multiplier $`1_{\{p\nmid v\}}`$. Thus (2) follows by the triangle inequality applied to both averages, absorbing the prime-dependent scalar into $`b`$ and rescaling subpower bounds.

There is also a bound with a sum in place of the maximum. Denote the absolute value inside (2) by $`L_p(t)`$, using this $`F_p`$. Then

```math
\int_E\sum_{p\in\mathcal P: pt\in\mathcal Z}
\min(1,L_p(t))\,dt
  \le N^{-\xi'} P/N \tag{16}
```

for some fixed $`\xi'>0`$. To see this, for $`k(t)=\#\{p\in\mathcal P:p t\in\mathcal Z\}`$ we have

```math
\int k(t)^2\,dt\lesssim P/N.
```

Indeed cover the $`p`$-preimages by $`\lesssim K`$ cells of width $`\asymp1/X`$. The sum of $`k`$ over one sample each from any $`J`$ such cells is $`\lesssim D\sqrt{J M_0}`$ by (5) at $`X,D`$, as $`\mathcal Z`$ lies in $`\lesssim M_0`$ output bins.
Sort the suprema and sum their squares to get $`\lesssim D^2 M_0\lesssim K`$. This proves the integral bound. Apply Cauchy–Schwarz with (2) to obtain (16).
