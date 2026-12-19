# Two height choices in the inverse logarithm example

[Main results and proof index](README.md)

The [fiber construction](sharp.md) can also have additive energy $`o(N^3)`$ with all but $`o(N^2)`$ reduced pair heights exceeding $`N`$ by a factor tending to infinity. Even with these requirements and speed ratio less than two, one may impose either

1. $`\max v\le NT_N`$ for any prescribed $`T_N\to\infty`$, or
2. $`\max v\le N^\gamma`$, with all but $`o(N^2)`$ pairs of reduced height at least $`N^{\gamma-o(1)}`$, for any fixed $`\gamma>1`$.

## 1. Separation

Use the notation and equation numbers of [the construction](sharp.md). In selecting the scale require $`W\ge S/m^3`$. Removing smaller values over the $`O(m^2)`$ support costs $`O(S/m)`$ in (2). Use $`[D/c,1.5D/c)`$ for the prime bands $`\mathcal B_c`$ throughout, which changes no estimates.

Write $`a=cb`$. For a uniform label and fixed prime $`s\mid M`$,

```math
\Pr(s\mid a)\ll(D/n)\sum_{c\in\mathcal C,\ s\mid c}1/c
  \ll m^4/s.
```

Indeed $`D/n\ll m^3/S`$ and conditional on a chosen band in the reciprocal law of $`c`$ the chance is at most $`1/(s\min w_i)`$. Given $`c`$, any single prime $`b`$ has probability exponentially small in $`\sqrt m`$. Hence two independent labels $`a,a'`$ are coprime except with probability $`o(1)`$ by testing the $`k+1`$ primes of $`a`$. Moreover $`n/D\ll S\log m`$ tends to zero faster than any inverse power of $`m`$ since $`S\le(\sum_i w_i)^k/k!`$.

## 2. Multipliers

Take $`h`$ distinct positive integers $`l`$ in $`[H,1.1H]`$, each coprime to $`MQ`$ with $`\phi(l)/l\ge1/4`$. Put

```math
v_{a,l}=l MQ/a,\qquad N=4nh.
```

These are distinct with unchanged defects by coprimality, and the ratio of speeds is less than two. If $`(a,a')=1`$, the reduced pair height is at least $`DH/(l,l')`$. In the energy equation $`l_1/a_1+l_2/a_2-l_3/a_3=l_4/a_4`$, if $`a_1,a_2,a_3`$ are pairwise coprime they all divide $`a_4`$, impossible by size. Here one may multiply the equality by the four denominators and reduce modulo each of the first three, since $`(l_i,a_i)=1`$. The first three speeds determine the fourth, so energy is $`o(N^3)`$.

For $`E`$ take arcs of radius $`D/(1.1HNM)`$ about all $`x/(lM)`$ with $`(x,l)=1`$, $`(x,M)\in\mathcal R(u)`$. The reduced denominator $`lM/r`$ determines $`l,r`$ since $`(l,M)=1`$. The lower bound on the totient ratio and the new $`N`$ preserve (4) and its second moment argument. On each such arc use the tests $`b\mid x+lMj`$ for $`c\mid x`$ as before. For the reverse bound count all centers $`x/(lM)`$ with some used $`c\mid x`$ in a window of radius $`2D/(HNM)`$ around the tested point, adding over $`l`$ with multiplicity. The mean is again $`O(m)`$ by the new $`N`$, so the lower bound for the conditional miss is unchanged.

## 3. Choosing the multipliers

For condition 1, for each $`m`$ take $`H`$ arbitrarily large. Integers coprime to $`MQ`$ have density $`\gg m^{-3}`$ by the bounded reciprocal mass of primes of $`M`$ and the Euler product bound $`\prod_{p\le2e^{4m}}(1-1/p)^{-1}\ll m^3`$, obtained by comparing with $`\zeta(1+1/(5m))^e`$ up to an absolute constant. Conditional on coprimality the limiting mean of $`\sum_{p\mid l}1/p`$ as $`H\to\infty`$ is at most $`\sum_{n=2}^\infty1/n^2<.65`$. For this use CRT on fixed primes, then estimate the unconditional mean tail above $`Z`$ by $`O(1/Z+\log H/H)`$ before dividing by the fixed coprime density. Keep all coprime multipliers with this sum at most $`.75`$. By Markov we have $`h\gg H/m^3`$, and $`\phi(l)/l\ge1/4`$. Counting multiples of each integer above $`m^8`$ yields $`\Pr((l,l')>m^8)\ll m^{-2}`$. Thus §1 gives the pair-height assertion. At fixed $`m`$ the ratio $`\max v/N`$ stays bounded independently of $`H`$, proving condition 1.

For condition 2 choose $`h`$ arbitrarily large and set $`H=h^\gamma D/(2MQ)`$. Use $`h`$ primes in $`[H,1.1H]`$, all greater than $`MQ`$, possible by the prime number theorem. Take $`\log(nMQ)=o(\log h)`$ along the sequence. Then $`\max v\le .55h^\gamma\le N^\gamma`$ and $`H=N^{\gamma-o(1)}`$. Distinct multipliers are coprime and equal ones occur with probability $`1/h`$.
