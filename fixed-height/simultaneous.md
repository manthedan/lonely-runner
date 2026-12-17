# Simultaneous divisibility and a canonical choice of sublist

[Main results and proof index](README.md)

Let $`L=\log N`$, $`R=\log L`$, $`P=L\exp(-\sqrt R)/R^3`$ and

```math
M_N=\prod_{p<P}p^{\lfloor 2R^3/\log p\rfloor}
```

where the product is over primes. Thus $`D_N(g)=\gcd(g,M_N)`$ in [Theorem 2](README.md). All small-order errors below are for $`N\to\infty`$.

**Theorem 3.** Suppose $`V`$ is an almost cover. Fix $`0<\epsilon<1/2`$ and a positive integer $`B`$. Both the list and $`B`$ may vary with $`N`$. Suppose at most $`(1/2-\epsilon)N`$ speeds exceed $`B`$. Let

```math
\mathcal G=\{g\in\mathbb Z_{>0}:
\#\{v\in V:g\nmid v\}\le(1/2-\epsilon)N\},
  \qquad Q=\operatorname{lcm}_{g\in\mathcal G}g.
```

For any $`R_N\to\infty`$ the following list still almost covers.

```math
S=\{v\in V:v\le R_N B,\quad Q/\gcd(Q,M_N)\mid v\}. \tag{1}
```

The least common multiple is over a finite family for large $`N`$. Indeed the union bound gives $`|V|\ge(1/2-o(1))N`$, so each qualifying integer divides at least one speed. The theorem allows the number of qualifying integers and the number of prime divisors of $`Q`$ to grow without any prescribed bound.

### Proof

First apply [the speed cutoff](scales.md) to keep only the speeds at most $`R_N B`$. Its proof requires just the stated upper bound on the number above $`B`$. This leaves an almost cover. We will use [the divisor transfer](fibers.md) a bounded number of times on successive sublists, always with the original $`N`$.

The divisor transfer needs only that at most $`(1/2-\epsilon')N`$ of the current speeds fail divisibility by the given divisor, for any fixed $`\epsilon'>0`$. Indeed that is the count used in the last union bound. We also use a smaller relaxation per step. Put

```math
J=\lceil R^{3/2}\rceil,\qquad
E=\prod_{p<P}p^{\lfloor 2R^3/(J\log p)\rfloor}.
```

We may replace $`M_N`$ by $`E`$ in that transfer. In [Fibers §1](fibers.md#1-exposing-a-divisor) take $`T`$ in $`[R^3/J,2R^3/J]`$. The strip of width $`6R`$ still discards $`O(NJ/R^2)=o(N)`$ speeds and the residual small-prime power still exceeds $`L^6`$. Everything else is unchanged. Thus for any qualifying divisor $`g`$ of the current list in the above sense we can restrict to multiples of $`g/\gcd(g,E)`$ and preserve almost coverage. Note that $`E^J\mid M_N`$.

Write $`k_p=\nu_p(Q)`$ and $`e_p=\nu_p(E)`$ for $`p\mid Q`$, and set

```math
Q_j=Q/\gcd(Q,E^j)=\prod_{p\mid Q}p^{(k_p-j e_p)_+}.
```

The factor $`p^{k_p}`$ itself belongs to $`\mathcal G`$. Cut first at individual primes. As long as there is a $`p`$ such that more than $`2N/9`$ current rows are not multiples of $`p^{(k_p-e_p)_+}`$, apply divisor transfer with $`g=p^{k_p}`$. Its outside count is still at most $`(1/2-\epsilon)N`$. Every such step removes more than $`2N/9`$ speeds. After these steps each single condition at level $`j\ge1`$ fails on at most $`2N/9`$ current speeds.

### One ordering works for every subsequent cut

Order the primes of $`Q`$. For speed $`v`$, call $`p`$ a violation at level $`j`$ if $`\nu_p(v)<k_p-j e_p`$. We claim that some order and some $`1\le j<J`$ have the following property. For all but $`o(N)`$ speeds of the **original** $`V`$, the first violation at level $`j`$ is also the first at level $`j+1`$, treating absence as a separate value.

To see this, give each prime a lifetime, depending on $`v`$. For $`e_p>0`$ use

```math
l_p=\left\lceil (k_p-\nu_p(v))_+/e_p\right\rceil.
```

For $`e_p=0`$ use infinity if $`\nu_p(v)<k_p`$ and zero otherwise. A violation at level $`j`$ is exactly $`l_p>j`$. In the order of the primes, every finite lifetime causing the first violation to change as $`j`$ increases must be a strict record, greater than all preceding lifetimes. Infinite lifetimes never expire. In particular each change consumes a strict record in the order restricted to the primes with $`e_p>0`$.

In a uniform random ordering of $`a`$ objects with prescribed values the expected number of strict records is at most $`\sum_{i=1}^a1/i`$, since the last of each prefix of length $`i`$ is its unique largest with probability at most $`1/i`$. There are at most $`P`$ primes with $`e_p>0`$. Thus the expected total number of changes is $`O(N(1+\log P))=O(NR)`$. Averaging also over $`1\le j<J`$ proves the claim.

For this order and $`j`$, in **every** prefix, on **every** sublist, the numbers failing the level $`j`$ and level $`j+1`$ conditions differ by $`o(N)`$ at most. Indeed a discrepancy requires the first violation to change.

### Combining the primes

Whenever more than $`2N/9`$ current speeds violate level $`j`$ somewhere, take the first prefix where this threshold is exceeded. At most $`4N/9`$ violate in this prefix, by the individual prime bounds. Use divisor transfer on the part of $`Q_j`$ supported on that prefix. The surviving speeds meet the corresponding conditions of $`Q_{j+1}`$ there. Thus at least $`2N/9-o(N)`$ speeds are removed. Taken together with the individual-prime cuts, at most four such removal steps can occur for all sufficiently large $`N`$.

At termination apply transfer to $`Q_j`$ itself, since at most $`2N/9`$ speeds fail its condition. We have obtained an almost cover contained in the multiples of $`Q_{j+1}`$, hence also of $`Q/\gcd(Q,M_N)`$, proving (1). All the successive uses on varying lists are legitimate by padding to a fixed number of steps with the identity divisor.

## A canonical polynomial-height sublist

Take $`m=\lfloor 0.51 N\rfloor+1`$. For all sufficiently large $`N`$ an almost cover has at least $`m`$ speeds, by [Polynomial height, Theorem 1](../polynomial-height/README.md). Let $`B_0`$ be the $`m`$-th smallest speed, $`g_0`$ the largest integer dividing at least $`m`$ speeds, and $`Q`$ the least common multiple of **all** integers dividing at least $`m`$ speeds. The sublist in (1) with $`B=B_0`$, $`R_N=\log N`$ and this $`Q`$ almost covers. Indeed the same proof works for any subfamily of $`\mathcal G`$, here with $`\epsilon=1/100`$.

The earlier theorem at tolerance $`1/10`$ supplies $`\ge m`$ speeds of normalized height at most $`N^{C_0}`$. Their maximum is at least $`B_0`$ and their gcd is at most $`g_0`$. Hence $`B_0/g_0\le N^{C_0}`$. Since $`Q\ge g_0`$, the canonical sublist has normalized height at most $`M_N(\log N) N^{C_0}=N^{C_0+o(1)}`$. In addition it too must have at least $`m`$ speeds, so

```math
\frac Q{\gcd(Q,M_N)}\le g_0,\qquad
  \frac Q{g_0}\le M_N=N^{o(1)}. \tag{2}
```

This bounds the growth from the largest qualifying divisor to the least common multiple of the entire family, whatever the heights of the other speeds.

## Computation without factoring the speeds

The integer $`Q`$ is easy to compute even when the prime factors of the speeds are unknown. Take a sorting network on the speeds and replace each comparison of $`a,b`$ by the pair $`\gcd(a,b),\operatorname{lcm}(a,b)`$ in the order that would have returned the smaller and larger inputs. For every prime simultaneously this sorts the valuations. The output at the $`m`$-th largest **position** is $`Q`$ since its valuation at each prime is the $`m`$-th largest input valuation there. All intermediate integers divide the lcm of the input list and thus have bit length at most the sum of the input bit lengths.

The [implementation](extract.py) uses the fixed comparison schedule of insertion sort. To avoid real-valued cutoffs it uses a slightly larger relaxation. Let $`b`$ be the bit length of $`N`$, $`r`$ the bit length of $`b`$, and put

```math
A=\left\lfloor b/2^{\lfloor\sqrt r\rfloor}\right\rfloor,\qquad
M'=(A!)^{4r^3}.
```

It keeps the original speeds at most $`b B_0`$ divisible by $`Q/\gcd(Q,M')`$. For sufficiently large $`N`$, we have $`b\ge\log N`$, $`A\ge P`$ and $`4r^3\ge 2R^3/\log 2`$, hence $`M_N\mid M'`$. Indeed $`b\sim L/\log 2`$ and $`r\sim R/\log 2`$, so $`\lfloor\sqrt r\rfloor\log 2\sim\sqrt{R\log 2}`$, strictly smaller in leading constant than $`\sqrt R`$. Also $`\log M'=O(r^3 A\log b)=o(L)`$. Thus this implementation returns a superset of (1) with normalized height still at most $`N^{C_0+o(1)}`$ along every almost cover.

Call `extract(N, speeds)` to get the unnormalized sublist. For lists shorter than $`m`$ it simply returns the input in sorted order. Running the file checks the order statistic against enumeration of divisors and verifies the integer extraction on sample lists. Its output for a single finite instance is not a certificate of almost coverage or of a lonely time.
