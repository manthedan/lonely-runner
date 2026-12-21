# Resonant hits with numerator masks

[Main results and proof index](README.md)

Use the [thinned masks](credit.md#3-the-masks-to-count-at-a-rational-approximation) on $`v\in O`$, writing

```math
\beta_v=\frac1{cv}\sum_{0\le n<cv} f^*_{cv}(n).
```

Here $`X\to\infty`$, $`X=N^{o(1)}`$, $`\log J+\log\log N=o(\log X)`$ and $`\alpha=c\theta`$.

## 1. Averages over the lifts

Use [the gap and multiplier](../weighted-returns/resonant.md#1-a-gap-for-denominators-and-errors) unchanged. This gives $`H=\lfloor H^*\rfloor`$, $`Y`$, $`A`$, $`P`$ and $`D`$, in particular

```math
\log J+\log\log N=o(\log A),\qquad
\log A=o(\log Y),\qquad Y\le H^{1/2},\qquad D=A^{o(1)}.
```

Here $`P`$ is the prime cutoff of that argument. Write $`\vartheta=D\alpha`$ and use the same core $`C`$, resonant outsiders $`W_r`$, far speeds $`W_f`$ and $`o(N)`$ discarded speeds. Every speed in $`W_r\cup W_f`$ fails the tolerance. On $`W_r`$ we have

```math
v r_v=a_v'/q_v\quad\text{in lowest terms},\quad
1<q_v\le A,\quad v|\vartheta-r_v|\le D/(NH^*Y^2).
```

Any $`q_v`$ with a prime below $`P`$ has a power above $`(\log A)^6`$ of some prime below $`P`$. Also

```math
\sup_{d\le A}\sum_{p\mid d,\ p\ge P}1/p=o(1).
```

Use independent uniform variables $`t\in[0,1)`$, $`j\bmod c`$ and integer $`0\le m'<H`$. Actual time on $`U`$ is

```math
T=(t+m'\vartheta+j)/c.
```

This is uniform modulo one. Let $`h\ge0`$ be displacement in the normalized variable, so the other actual time is $`T+h/c`$. We use only ordinary core tests in the base variable $`t`$. Replacing $`t+m'\vartheta`$ by $`t+m'r_v`$ on any resonant row, including core rows, costs $`O(D/Y^2)=o(1)`$ in total probability. This follows by translation of each interval by at most $`D/(NvY^2)`$ in normalized time. It holds also for membership of both times in one retained interval, which means membership of their midpoint in the contracted interval about its center.

At a fixed $`t,m'`$, for a speed $`cv`$ in $`cO`$ and the center at $`n/v`$ in normalized time, average the mark over $`j`$ to get

```math
g_v(n)=\mathbb E_{j\bmod c} f^*_{cv}(n+jv).
```

Its mean on residues modulo $`v`$ is $`\beta_v`$. It depends only on $`\gcd(n,v)`$ and is nonincreasing under divisibility of this gcd. At each prime the input valuation capped at $`\nu_p(cv)`$ is fixed below $`\nu_p(v)`$, while on divisibility by $`p^{\nu_p(v)}`$ its distribution is that of a uniform higher lift of zero. The primes are independent. This proves both assertions by monotonicity. At a common center $`z`$, using the same $`j`$ for every row preserves the bound

```math
\sum_{v:vz\in\mathbb Z}g_v(vz)\le1.
```

The [far estimate, including §4](../weighted-returns/far.md), holds with masks $`g_v`$ and retained fractions $`\beta_v`$. Its proof uses only these mask properties. In particular the [determinant estimate](../period-grid/power.md) and [projection onto low orders](../period-grid/exposure.md) allow precisely such fractional weights. In the [exact alignment estimate](../period-grid/frame.md#2-the-exact-alignment-term), the sum of the marks at a common center has square bounded by that sum since the total is at most one. The sieve argument only uses this far estimate and the second moment at most six, still valid by the same bound and the distinct-center estimate.

## 2. Averaged profiles

At $`v\in W_r`$ and a prospective projected center

```math
z=k/(q_v v),\qquad k\in\mathbb Z,
```

the congruence and the numerator at a match are

```math
m'a_v'\equiv-k\bmod q_v,\qquad
n=(k+m'a_v')/q_v.
```

Use $`*`$ for the ideal residue law of $`m'`$ at all finite moduli. Put

```math
\lambda_{v,z}=\mathbb E_*(g_v(n)\mid m'a_v'\equiv-k\bmod q_v).
```

This value is the same at all reduced numerators of a given denominator of $`z`$. Indeed on the matching class the argument of $`g_v`$ runs uniformly through a fixed class modulo $`\gcd(a'_v,v)`$ inside $`\mathbb Z/v\mathbb Z`$. Since $`q_v`$ is a unit modulo $`\gcd(a'_v,v)`$, the class depends on $`k`$ through $`k/q_v`$ there. Its distribution of gcds with $`v`$ thus depends only on $`\gcd(k,\gcd(a_v',v))`$, determined by the denominator of $`z`$.

At midpoint $`x`$ call $`(v,z)`$ active for displacement $`h`$ if $`x`$ lies in the centered interval at $`z`$ of length $`(2/(Nv)-h)_+`$. Omit zero lengths and use all real lifts. Put

```math
p_{z,h}(x)=\sum_{v\ \mathrm{active}}\frac{\lambda_{v,z}}{q_v},
  \qquad c_{z,h}(x)=\sum_{v\ \mathrm{active}}\frac1{q_v}.
```

At each fixed $`m'`$ the matching centers at $`v`$ are a translate of the grid of spacing $`1/v`$ with marks $`g_v`$. Hence

```math
\begin{aligned}
  \int_0^1\sum_z p_{z,h}(x)\,dx
  &=\sum_{v\in W_r}\beta_v(2/N-vh)_+,\\
  \int_0^1\sum_z c_{z,h}(x)\,dx
  &=\sum_{v\in W_r}(2/N-vh)_+.
\end{aligned} \tag{5}
```

Both are sums of nonnegative profiles. By the [same clipping calculation](../weighted-returns/resonant.md#5-clipping-the-profiles), for $`0<\lambda\le1`$,

```math
\operatorname{Var}_x\sum_z
\min(\lambda,p_{z,h}(x))\ll\lambda^{1/2}. \tag{6}
```

Indeed each shape is symmetric nonincreasing, identical across all reduced numerators of one denominator, and the radius at denominator $`l\mid q_v v`$ is at most $`1/(2l)`$.

Discard the set of $`t`$ of measure $`o(1)`$ where distinct slopes are active at the same center at $`h=0`$, as in the cited calculation. Otherwise at any one center the tests at $`t`$ for $`h=0`$ use a single compatible tower of residues at each prime. Activity at $`t+h/2`$ for displacement $`h`$ implies activity there at the first time $`t`$ for displacement zero.

## 3. Conditioning on avoidance

Fix $`K>1`$ and $`0<\lambda\le1`$. Restrict $`t`$ to any measurable set outside the exceptional set just discarded with $`\sum_z c_{z,0}(t)\le K`$. Call $`z`$ heavy if $`c_{z,0}(t)>\lambda`$, and light otherwise. There are at most $`K/\lambda`$ heavy centers. Let $`B(t,m')`$ require the restriction on $`t`$ and avoidance of every active congruence at every heavy center whose modulus has no prime below $`P`$. Here the restriction on prime factors concerns each congruence. Write $`b_*(t)`$ for its ideal probability. On the restricted set we have $`b_*(t)\ge e^{-4K}`$ by [the conditional tower bound (3)](../weighted-returns/towers.md#1-comparing-by-deleting-prime-matches). By the [interval comparison](../weighted-returns/towers.md#2-passing-to-consecutive-integers), $`\Pr(B)=\int b_*+o(1)`$.

All other active congruences at heavy centers have combined probability $`o(1)`$. For each such center and $`p<P`$ use the first power exceeding $`(\log A)^6`$ in its common tower at $`p`$. This costs

```math
O\big((K/\lambda) P((\log A)^{-6}+1/H)\big)
```

under the interval law. This bounds their possible hits even after narrowing.

Use the same decision at both times, with

```math
B_h(t,m')=B(t,m')\cap B(t+h,m').
```

This requires at most $`2K/\lambda`$ towers per prime, so its interval probability also agrees with its integrated ideal probability up to $`o_{K,\lambda}(1)`$ uniformly for $`h\ge0`$. Write $`b_{*,h}(t)`$ for this ideal probability at $`t`$.

Our main estimate, uniform for $`h\ge0`$, is

```math
\begin{aligned}
  &\Pr(B_h,\ \text{a retained resonant outside interval covers }
    T\text{ and }T+h/c)\\
  &\qquad\le
    \Pr(B_h)\sum_{v\in W_r}\beta_v(2/N-vh)_+
    +O(\lambda^{1/4})+o_{K,\lambda}(1).
\end{aligned} \tag{7}
```

The requirement is one real interval at both times. The implicit constant of the first error is independent of $`K`$ and $`\lambda`$.

Require the time restrictions at $`t`$ and $`t+h`$. Each narrowed interval active at midpoint $`t+h/2`$ is active before narrowing at both times. We can omit the centers heavy at **either** time, with error $`o_{K,\lambda}(1)`$ by the heavy-center estimates. Fix such a $`t`$ and, for each remaining light $`(v,z)`$ active at the midpoint, abbreviate $`q=q_v`$. We need to sum

```math
\mathbb E_{m'} B_h\,1_{\{m'a_v'\equiv-k\bmod q\}}g_v(n)
\tag{8}
```

over these tests, using §1. The unweighted sum of their $`1/q`$ is at most $`K`$. In each (8) we can pass to the ideal law with error $`o_{K,\lambda}(1)/q`$. To see this, prescribe the matching class and write $`m'=m_0+q l`$. The mask has input $`n=n_0+a_v' l`$, so it is determined by a single compatible tower at each prime dividing $`v`$. For each prime remove the common power in the coefficient and constant when requesting divisibility. Discard requests of residual modulus above $`L_0^4`$, where $`L_0=2+J+\log N`$. This costs $`o(1)`$ conditionally under either law, since $`\log v\ll L_0`$, the first discarded request per prime costs $`O(L_0^{-4}+q/H)`$ and $`L_0=A^{o(1)}`$. Each earlier tower determining $`B_h`$ becomes at most one tower per prime after the substitution. Now the interval comparison cited above applies to all of these towers at once. It allows an arbitrary function with values in $`[0,1]`$ by integrating its superlevel indicators. This proves the passage including the error $`O(1/H)`$ for the initial prescription.

Still for this one test, delete from $`B_h`$ the avoidances whose moduli share any prime with $`q`$, writing $`\widetilde B`$ for the relaxed decision. Then

```math
\Pr_*(\widetilde B)\le b_{*,h}(t)+o_{K,\lambda}(1).
```

Indeed the deleted tests are blocked by avoiding at most $`2K/\lambda`$ first digits at each $`p\mid q`$ above or equal to $`P`$. Their total probability cost is $`o_{K,\lambda}(1)`$ by §1. The decision $`\widetilde B`$ is independent of $`m'\bmod q`$.

## 4. The covariance with a numerator mask

Under the ideal law conditioned on the prescribed class modulo $`q`$, the mean of $`g_v(n)`$ is $`\lambda_{v,z}`$. We compare the expectation of $`\widetilde B g_v(n)`$ to the product of means. Replace in the mask one prime at a time shared with the tests for $`\widetilde B`$, using fresh independent copies. Every such prime $`p`$ is at least $`P`$, divides $`v`$ and does not divide $`q`$.

As in [the coordinate replacement](remainder.md#3-replacing-the-high-prime-coordinates), the difference in expectations at this step is half the expectation of

```math
(\widetilde B-\widetilde B')(g_1-g_2),
```

where $`\widetilde B'`$ uses just the fresh $`p`$ coordinate and the two mask values use the earlier replacements, with old and fresh $`p`$ respectively. By symmetry and the bound one, an upper estimate is the probability that $`\widetilde B=0,\ \widetilde B'=1`$ and $`g_1<g_2`$. In that event some heavy test at $`(w,z')`$ with $`p\mid q_w`$ matches on the original coordinates and $`p\mid n`$ at the light test. For the latter, the loss of mask value requires a larger $`p`$ valuation on the old coordinate. Since $`p\nmid q`$, the value of $`n`$ modulo $`p`$ there agrees with its original value.

It follows that the sum of (8) is at most

```math
b_{*,h}(t)\sum_z\min(\lambda,p_{z,h}(t+h/2))
  +o_{K,\lambda}(1)
```

plus pair errors. Indeed the raw weight of the narrowed tests at any originally light center is at most $`\lambda`$, and the mask covariances after all replacements vanish. Each pair error is the ideal probability of both original congruences and $`p\mid n`$, with $`p\ge P`$ dividing $`v`$ and $`q_w`$, and $`q_v,q_w`$ coprime. This includes the factor $`1/q`$ for the first prescription.

The combined request is a set of classes modulo $`q_v q_w\le A^2`$ since $`p\mid q_w`$. Its ideal probability is at most twice its interval probability for large $`N`$, by counting points in each residue class. This multiplicative comparison costs no factor for the number of tests. Sum and integrate the resulting pair errors in $`t`$, separating the two times for the heavy test.

For fixed $`m'`$, the two matched centers in the time variable $`t+m'\vartheta`$ are

```math
z+m'r_v=n/v,\qquad z'+m'r_w=n'/w.
```

Use the time $`t`$ or $`t+h`$ where the second center was heavy. Both intervals were active at that time, since the first was active after narrowing. By the shift error these centers lie within $`2/(Nv)`$ and $`2/(Nw)`$ respectively of the chosen time plus $`m'\vartheta`$. As $`p\mid n`$, the first center belongs to the grid of $`v/p`$. Distinct centers therefore cost $`O(1/(pN^2))`$ for each $`v,w,p`$, by the decreasing overlap bound with the enlarged radii. This includes the sum over the matching $`z,z'`$ because the real centers uniquely specify them at fixed $`m'`$. The sum over $`p\mid q_w`$, $`p\ge P`$ and the speed pairs is $`o(1)`$ by §1.

Equal centers in this last display imply $`r_v\ne r_w`$, since a light and a heavy center cannot be the same $`z`$. Hence

```math
\gcd(v,w)\le \frac{D q_v q_w(v+w)}{NH^*Y^2}
```

by rational separation. Each common center costs $`O(1/(N\max(v,w)))`$, and there are $`\gcd(v,w)`$ per period. Even including the $`O(\log A)`$ prime choices per pair, the integrated error is

```math
O\left(\frac{D A^2\log A}{H^*Y^2}\right)=o(1).
```

The pair errors are thus negligible. Now (5) and (6) bound the integral of the clipped term by the right side of (7), proving the estimate.
