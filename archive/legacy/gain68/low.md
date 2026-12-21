# The low-speed cutoff

[Statement and proof map](README.md)

Use the [common notation](caps.md) and divide each regular speed by $`G`$, calling the resulting integer $`u`$. As in Section 6 of gain55.md let $`\ell`$ be the mass of regular integers $`u\le4N/3`$ and $`h`$ the mass above that cutoff. Thus

```math
h+\ell+z=\mu,\qquad
C_L=\sum_{u\ \mathrm{low}}c_{Gu},\qquad
C_L^+=\sum_{u\ \mathrm{low}}c_{Gu}^+.
```

We show $`\ell<0.47`$. The additional arithmetic is in [check_low.py](check_low.py).

## 1. Grouping low speeds by divisors of 120

We claim

```math
\min(C_L,2C_L^+)\ \ge\ \frac4{15}\ell-\frac{41}{324}-o(1). \tag{L1}
```

Factor each low integer $`u=m a`$ with $`a\mid120`$ by taking the exponents of $`2,3,5`$ in $`a`$ to be the respective remainders of their exponents in $`u`$ modulo $`4,2,2`$. This groups the low integers by $`m`$.

At a time with $`k\ge2`$ hits in one group, at least $`k-1\ge k/2`$ of its speeds have a slower hit present. The full and slower-hit charges can each be bounded below by counting only intragroup overlaps. Thus it suffices to sum, over all groups, their total hit masses minus their measures of points with exactly one hit in that group.

Divide the speeds in each group by $`Gm`$, preserving the individual hit counts in distribution and the ordering inside that group. Its resulting list is a subset $`A`$ of the divisors of $`120`$. At an exact center with reduced denominator $`d\mid120`$ the intervals present are nested, of lengths $`1/(Na)`$ for $`a\in A`$ divisible by $`d`$. With $`a_1(d),a_2(d)`$ the two least such multiples and reciprocals of missing multiples set to zero, the group has unique-hit measure at most

```math
\frac1N\sum_{d\mid120}\varphi(d)
(1/a_1(d)-1/a_2(d)).
```

Indeed only the largest interval at that center can contribute, outside the second largest one.

Let $`a_i^*`$ be the divisors of $`120`$ in increasing order. Put $`H_0=0`$. For $`i\ge1`$ maximize

```math
120\sum_{d\mid120}\varphi(d)
(1/a_1(d)-1/a_2(d))-88|A|
```

over all subsets of the first $`i`$ divisors to obtain $`H_i`$. Enumerating all $`65536`$ subsets gives

```math
(H_1,\ldots,H_{16})=
  (32,32,32,32,32,32,34,40,44,58,58,58,58,58,60,62).
```


The allowed $`m`$ have density

```math
\prod_{(p,e)\in\{(2,4),(3,2),(5,2)\}}\frac{1-1/p}{1-1/p^e}
  =\frac13.
```

Indeed count by fixed exponent patterns using coprimality of the three successive prime powers, then truncate the geometric tails. For a given $`m`$ use $`H_i`$ up to the largest $`i`$ with $`m a_i^*\le4N/3`$. Grouping the increments, the total unique-hit measure across the groups is at most

```math
\frac{88}{120}\ell+
  \frac43\cdot\frac13\sum_{i=1}^{16}
  \frac{H_i-H_{i-1}}{120a_i^*}
  +o(1)
  =\frac{11}{15}\ell+\frac{41}{324}+o(1).
```

Subtracting from $`\ell`$ proves (L1).

## 2. Asymptotic mixed sums

Use (20b) of gain55.md with the same profiles and these improved constants, in millionths.

```math
\begin{array}{c|rrrr|r}
  r_0 &0.55&0.60&0.65&0.70&0.58\ \mathrm{(auxiliary)}\\ \hline
  10^6 e&8435&3726&1265&218&6800
\end{array} \tag{L2}
```

No $`0.05/N`$ term is needed for sufficiently large $`N`$.

Indeed the same proof in Section 10 restricts to seven fixed rectangles or four for the auxiliary profile. On each, the nonnegative summand is bounded and Riemann integrable, with the axis immaterial. The normalized sum over coprime pairs tends to $`1/\zeta(2)`$ times its integral. Expand the coprimality indicator by Möbius inversion, use a Riemann sum at each fixed common divisor $`d`$, and bound the tail by $`O(\sum_{d>D}d^{-2})`$. The ordinary integrals are bounded by the enlarged integrals in the original continuous calculation. Its density factor $`2/3`$ can therefore be replaced in the limit by $`1/\zeta(2)<0.608`$. Multiplying the original upper bounds $`9247,4085,1387,239,7435`$ by $`0.912`$ gives strict upper bounds below (L2), as checked in *prelim* in [core.py](core.py).

## 3. Two tests on high rows

Let $`A_0=1.001\mu-1=0.069068`$ and $`R_0=1.0004\mu-1=0.0684272`$ locally. Use the first bound on the right in (22) of gain55.md with the mixed estimate just proved. It comes from the second test of (4) on **all** speeds above $`4GN/3`$ with the auxiliary profile. Their charge is at most $`\eta+\delta-C_L^+`$ by (1).

Use also the first test of (4) with the main profile on the regular high speeds only. The internal symmetric kernel is at most $`1.0004`$, the exceptional partners cost at most $`1.475`$, and the mixed cost is at most $`0.55 h\ell+0.008435`$. The charge is at most $`C_0-C_L`$. Since $`J\ge0`$ these two tests give

```math
\begin{aligned}
  0.421h\ell-0.0068 &\le A_0(\mu-\ell)+\eta+\Delta-C_L^+,\\
  0.4504h\ell-0.008435 &\le h(R_0+0.4746z)+0.136001-cz+\Delta-C_L.
\end{aligned} \tag{L3}
```

The error allowance $`\Delta`$ includes the $`\delta`$ in the first charge.

For the final interpolation combine (L1) and (L3) with the estimates from [mixed pairs counted from the low partner](force.md). This proves the claimed cutoff and supplies a lower bound for $`z`$ in terms of $`\ell`$ for use in [the final calculation](entropy.md).
