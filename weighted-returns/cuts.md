# Simultaneous restrictions by shared centers

[Main results and proof index](README.md)

At each center $`z`$ modulo one let $`\ell_z(V)`$ be the length $`2/(Nv)`$ from the least speed $`v\in V`$ giving that center, or zero if there is none. Put

```math
M(V)=\sum_z\ell_z(V),\qquad
\Delta(V,S)=M(V)-M(S)\quad(S\subset V).
```

All sums of lengths here use the original $`N`$. A speed added to $`S`$ increases $`M`$ by at most $`2/N`$, and increasing $`S`$ can only decrease $`\Delta(V,S)`$. For a fixed real $`b\ge1`$ we will use the charge

```math
C_b(V,S)=\sum_{z:\,b\ell_z(S)<\ell_z(V)}\ell_z(V).
```

This too is nonincreasing in $`S`$. A least speed $`v`$ at $`z`$ costs nothing if a speed of $`S`$ at most $`bv`$ shares that center. Also

```math
M(V)\le C_b(V,S)+b M(S),\qquad
C_b(V,S)\le \Delta(V,S)+2/b.
```

For the second bound, at each charged center the part that could have been deducted using $`\ell_z(S)`$ is at most $`\ell_z(V)/b`$, and $`M(V)\le2`$. We prove [the simultaneous assertion](README.md) for $`C_b`$ with a constant independent of $`b`$.

## 1. What changes at a prime power

Use $`M_V(U)`$ for the sum of lengths won by speeds of $`U`$ in the full list $`V`$. Then

```math
C_b(V,S)\le M_V(V\setminus S).
```

The possible difference is the sum of $`\ell_z(V)`$ over uncharged centers where the winner lies outside $`S`$. At each of these $`\ell_z(V)\le b\ell_z(S)`$.

Suppose $`S`$ consists of all multiples in $`V`$ of $`G=p^l`$ with $`p`$ prime. Take $`W\subset V\setminus S`$ with $`G/\gcd(G,v)\ge D`$ on $`W`$. We claim

```math
M_V(W)\le C_b(V,S)+2b/D. \tag{8}
```

In fact project the centers to $`x=Gz`$ modulo one. At the $`G`$ lifts of each fixed $`x`$ the value of $`\ell_z(S)`$ is constant. The proportion of lifts that are centers of even one speed in $`W`$ is at most $`1/D`$. Indeed for $`x=a/q`$ reduced, such a speed with $`d=G/\gcd(G,v)`$ must have $`(q,d)=1`$, and its lift index $`j`$ must satisfy $`qj+a\equiv0\bmod d`$. All such $`d`$ are powers of the same prime, so all tests imply the one for the smallest available $`d`$. The sum of $`\ell_z(S)`$ at original wins of $`W`$ is thus at most $`M(S)/D\le2/D`$, proving (8). No assumption on the number of speeds in $`(V\setminus S)\setminus W`$ is needed.

## 2. Applying the two-time comparison

Take $`\delta_c>0`$ less than half the allowance in [the comparison for retained intervals](../projection-cuts/turnover.md#1-a-comparison). Suppose $`V`$ almost covers, and

```math
C_b(V,\{v\in V:v\le B\})\le1+\delta_c,\qquad
C_b(V,\{v\in V:q\mid v\})\le1+\delta_c
```

for each specified $`q`$, with the set notation denoting sublists of $`V`$. At a speed cutoff every winning interval of the smaller speeds persists, so the first condition is exactly the original winning mass condition for the larger speeds. By [the speed comparison](../projection-cuts/turnover.md#2-a-speed-cutoff), for every $`R_N\to\infty`$ more than $`.51N`$ speeds are eventually at most $`\sqrt{R_N}B`$.

For any prime power $`p^e`$ dividing a specified $`q`$ we have the same upper bound for the cut to multiples of $`p^e`$ by inclusion, also at every lower power. Let $`A_N`$ be any integer sequence eventually divisible by every fixed positive integer. We show that more than $`.51N`$ speeds are divisible by $`p^e/\gcd(p^e,A_N)`$, uniformly in the allowed prime powers.

As in [the single-prime proof](../projection-cuts/turnover.md#3-one-prime-power), argue on a failing sequence. If $`p\to\infty`$, use $`G=p^e`$, its multiples as the core and $`W`$ all outsiders, with $`D=p`$ in (8). For a fixed prime put $`a=\nu_p(A_N)`$. If $`e\le a`$, the relaxed condition is vacuous. Otherwise among the disjoint strips of length $`\lfloor\sqrt a\rfloor`$ in the valuation interval $`[e-a,e)`$ one has $`o(N)`$ speeds. Discard those speeds, setting $`G`$ equal to $`p`$ raised to the upper endpoint of that strip. The core is all multiples of $`G`$, and every remaining outsider has denominator at least $`D=p^{\lfloor\sqrt a\rfloor}`$. In either case (8) bounds the original winning mass of these remaining outsiders by $`1+\delta_c+o(1)`$. The single-prime comparison applies, giving more than $`.51N`$ core speeds. All meet the relaxed condition, a contradiction.

Take $`A_N^2\mid L_N`$ with $`A_N`$ eventually divisible by each fixed integer. The relaxed maximal prime powers of the specified lcm $`Q`$ have lcm $`Q/\gcd(Q,A_N)`$. Each of their raw failure counts is below $`.49N`$, as is the failure count for the enlarged speed cutoff above. Using the [simultaneous count theorem](../uniform-turnover/README.md#1-simultaneous-restrictions) with additional losses $`\sqrt{R_N}`$ and $`A_N`$ gives an almost cover with speeds at most $`R_N B`$ divisible by $`Q/\gcd(Q,A_N^2)`$, hence by $`Q/\gcd(Q,L_N)`$. This proves the assertion.
