# The simultaneous cut and the two ratios

[Main results and proof index](README.md)

Let $`V`$ be a sequence of almost covers with at most $`N`$ distinct positive integer speeds, using the original $`N`$ on sublists. Let $`\kappa`$ be the absolute constant from [the common comparison](transfer.md#1-a-common-comparison) and put $`b=1/2+\kappa`$. Write $`Q:L=Q/\gcd(Q,L)`$.

## 1. Combining the conditions

Suppose at most $`bN`$ speeds exceed $`B`$ and let $`Q`$ be the lcm of any family of positive integers each having at most $`bN`$ nonmultiples in $`V`$. The family is finite for large $`N`$, since the [common-start bound](../torus-lines/README.md#the-direction-that-almost-covers) gives $`|V|>.51N>bN`$. Take $`Q=1`$ for an empty family. For any $`R_N\to\infty`$ and any admissible $`L_N`$, we have

```math
p_N\big(\{v\in V:v\le R_N B,\ (Q:L_N)\mid v\}\big)\to0. \tag{1}
```

First apply [the speed cutoff](transfer.md#2-a-speed-cutoff). Each original failure count can only decrease on this sublist. For the divisor conditions use the [prime ordering argument](../tight-divisor/strength.md#2-arbitrarily-many-divisors), with the following details on the thresholds.

Choose $`k=k_N\to\infty`$ so slowly that $`(k!)^k\mid L_N`$. Put $`D=k!`$ and $`Q_j=Q:D^j`$. A cut at $`g`$ means retaining only multiples of $`g:D`$. By [the single divisor estimate](transfer.md#3-a-common-divisor), any bounded number of successive cuts preserves almost coverage if at each step at most $`bN`$ current speeds fail divisibility by $`g`$ before the relaxation. This follows by induction, using the identity cut as needed.

Whenever more than $`2N/9`$ current speeds fail a prime-power requirement $`p^{\nu_p(Q_1)}\mid v`$, cut at $`g=p^{\nu_p(Q)}`$. This is allowed since $`g`$ divides a member of the original family. Each such cut removes more than $`2N/9`$ speeds. Now each individual prime requirement at any level $`j\ge1`$ fails on at most $`2N/9`$ current speeds.

As in the cited ordering argument, one can choose an order on the primes and a level $`1\le j<k`$ for which the identity of the first failed prime changes on only $`o(N)`$ original speeds between $`Q_j`$ and $`Q_{j+1}`$. Indeed only primes $`p\le k`$ can be lost. At fixed speed $`v`$, such a prime can be lost as first failure only when the first level at which it stops failing is a strict upper record in the restricted order. The expected number of those records under a random order is at most $`1+\log k`$. Average over $`j`$ and all speeds. This choice bounds the difference in failure counts for every prefix on every sublist by $`o(N)`$.

While the total failure count at level $`j`$ exceeds $`2N/9`$, take the first prefix exceeding $`2N/9`$. Cut at the part of $`Q_j`$ on this prefix. At most $`4N/9<bN`$ speeds fail before the cut, and at least $`2N/9-o(N)`$ are removed by the level comparison. Repeat until at most $`2N/9`$ fail and cut at $`Q_j`$ itself. The bounded number of cuts leaves an almost cover of multiples of $`Q_{j+1}`$ and therefore of $`Q:L_N`$. This proves (1) by inclusion.

## 2. Uniform ratios

Put

```math
m=\lfloor .51N\rfloor+1,\qquad m_0=|V|-\lfloor bN\rfloor.
```

For large $`N`$ and sufficiently small $`p_N(V)`$, the common-start bound ensures $`1\le m_0\le m\le|V|`$. Let $`B_0,B_*`$ be the speeds at increasing ranks $`m_0,m`$, respectively. Let $`Q`$ be the lcm of all integers dividing at least $`m_0`$ speeds and $`g_*`$ the largest integer dividing at least $`m`$ speeds. In particular $`g_*\mid Q`$.

There are absolute constants $`C_0,\eta>0`$ such that for sufficiently large $`N`$ with $`p_N(V)\le\eta`$,

```math
B_*/B_0\le C_0,\qquad Q/g_*\le C_0. \tag{2}
```

If these bounds failed we could find almost covers on which the larger ratio tends to infinity. Use (1) with $`B=B_0`$ and $`R_N=L_N=k_N!`$ growing to infinity more slowly than this ratio. The result contains at least $`m`$ speeds. Hence $`B_*\le L_N B_0`$ and $`Q:L_N\le g_*`$. Both ratios are then at most $`L_N`$, a contradiction.

For any $`B,g`$ with the two individual failure counts at most $`bN`$ and any $`W_N\to\infty`$, (1) also gives a sublist still almost covering with

```math
\frac{\max v}{\gcd\{v\}}\le W_N B/g.
```

Indeed take $`Q=g`$ and $`R_N=L_N=k_N!`$ with $`k_N\to\infty`$ and $`(k_N!)^2\le W_N`$.
