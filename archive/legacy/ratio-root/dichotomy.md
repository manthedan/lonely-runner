# Either almost every pair agreement includes the third point, or almost none does

[Statement and proof index](README.md)

Use the stationary process and pair assumptions of [the pair normalization](palm.md). Put $`L(P)=\sum_{p\le P}1/p`$, and say $`x,y`$ agree at $`p`$ when their finite difference belongs to $`p\mathbb Z_p`$ in that coordinate.

**Dichotomy.** Almost surely, simultaneously at every triple of different points $`x,y,z`$,

```math
\frac{\#\{p\le P:x,y,z\text{ agree at }p\}}{L(P)}
```

tends either to zero or to one. The second case is exactly lying on one [line](lines.md#1-lines-defined-by-prime-agreement). There is no hypothesis on any third moment.

## 1. A sum over ordered pairs of primes

Work in $`B_t=[0,t]\times H`$ with $`H=\widehat{\mathbb Z}`$ and $`t>0`$. Let $`X_t`$ be its point count. Average over increasing or decreasing ordered pairs inside $`B_t`$, including both orders, with normalization $`c^2t^2`$. This is a probability law by the pair assumption. Let $`I_p`$ indicate that the selected pair agrees at $`p`$. These indicators are independent with means $`1/p`$.

For an integer $`h\ge1`$ let $`N_h`$ count other points of $`B_t`$ whose finite coordinates agree with both base points modulo $`hH`$, taking zero if the pair disagree. Fix an integer $`K\ge1`$ and write $`M_h=\min(K,N_h)`$. Put

```math
F(t)=\frac{\mathbb E(X_t)_2\min(K,(X_t-2)_+)}{c^2t^2}.
```

Here the expectation includes the entire product in the numerator. We have $`0\le F(t)\le K`$ and $`t^2 F(t)`$ is nondecreasing. By partitioning into the $`h`$ finite residue cells, translating and dilating by $`1/h`$,

```math
\mathbb E_{\mathrm{pair}} M_h=\frac1h F(t/h).
```

For $`q<p`$ primes, $`I_q M_p-M_{pq}\ge0`$. We claim

```math
\mathbb E_{\mathrm{pair}}\sum_{q<p\le P}(I_q M_p-M_{pq})
\ \ll\ K(1+L(P))^{3/2}. \tag{1}
```

Indeed $`M_p\le K I_p`$ and

```math
\mathbb E_{\mathrm{pair}}\left[M_p
  \left|\sum_{q<p}(I_q-1/q)\right|\right]
  \le\frac Kp\sqrt{L(p)}
```

by independence and the second moment. What remains is

```math
\sum_{q\le P}\frac1q\sum_{q<p\le P}\frac1p
\big(F(t/p)-F(t/(pq))\big). \tag{2}
```

The inner sum is $`O(K)`$, uniformly in $`q,P,t`$. We give details to avoid any rate assumption on $`F`$. Use

```math
L(e^u)=\log u+C+O(u^{-2})\quad(u\ge1),
```

from the classical prime number theorem with remainder by partial summation. An explicit bound of this order is [display (15) here](https://arxiv.org/pdf/1812.06566#page=6). On any interval of length at most one, $`G(u)=F(te^{-u})`$ has variation $`O(K)`$, since $`e^{-2u}G(u)`$ is nonincreasing and $`G`$ is bounded. The same is true of its translates. On each unit interval of positive $`u`$ starting at $`j\ge1`$, replacing the prime sum for either function by integration against $`du/u`$ costs $`O(K/j^2)`$ by summation by parts. The bounded initial part costs $`O(K)`$. The two integrals to compare are

```math
\int_{\log q}^{\log P} G(u)\,\frac{du}{u},
  \qquad
\int_{\log q}^{\log P} G(u+\log q)\,\frac{du}{u}.
```

Translation by $`\log q`$ changes these truncated densities by total variation $`O(1)`$, directly by integrating the difference on the overlap and the two end pieces. This proves the stated bound for the inner sum in (2), hence (1).

## 2. The pathwise conclusion

Take cutoffs with $`L(P_j)=2^j+o(1)`$. By (1) the nonnegative sum divided by $`L(P_j)^2`$ tends to zero almost surely, by summability of the expectations. Monotonicity of the numerator extends this to all $`P`$. This holds for all fixed integer $`K`$ simultaneously. In the actual finite window take $`K\ge X_t`$. Now each term is exactly the number of third points agreeing with the pair at $`p`$ and failing agreement at $`q`$ when the pair agree there.

List the pair agreement primes in increasing order. Their count through $`P`$ is $`(1+o(1))L(P)`$ almost surely by the variance argument. Mark them by bits indicating agreement of a fixed third point. Among the first $`n`$ bits the number $`J_n`$ of occurrences of a zero preceding a one is $`o(n^2)`$. This forces the fraction of ones to converge to zero or one. Indeed, if the fraction of zeros is at least $`\delta`$ at any arbitrarily late cutoff $`n`$, with $`0<\delta<1/2`$, then the number of new ones through $`2n`$ is at most $`J_{2n}/(\delta n)=o(n)`$. At the doubled cutoff the fraction of zeros is still at least $`\delta`$ for large $`n`$. Iterating gives convergence of the fraction of ones to zero on the doubling sequence, since at each step it is at most half the preceding fraction plus a term tending to zero. Interpolation gives the same convergence everywhere. Otherwise the fraction of zeros tends to zero.

Exhaust the full space by translated and rationally dilated windows. These transformations change each agreement pattern at only finitely many primes. A null set for the pair probability means no exceptional pair in the fixed window almost surely. The result follows by countable exhaustion.
