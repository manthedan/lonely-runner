# Counting grids by growth of reduced denominators

[Main results and proof index](README.md)

These estimates hold for arbitrary positive integer speeds, without a height cutoff. Let $`V`$ be a set of $`n\le N`$ such speeds. For $`d,L\in\mathbb N`$ and $`r>0`$ put

```math
m_d(L)=|V\cap d[L]|,\qquad
R_r=\max_{d,L}\frac{m_d(L)^r}{L}.
```

The maximum exists by discreteness and the decay for $`L\to\infty`$. For $`V\ne\varnothing`$ one has $`R_r\ge1`$. The interesting range is $`r>1`$.

**Theorem 1.** For each fixed $`r>0`$,

```math
\sum_{v\in V}\frac1v
\sum_{d\mid v}\varphi(d)\,m_d(v/d)^r\le n R_r N^{o(1)}. \tag{1}
```

Here and below a subpower loss is uniform over the sets. In particular for every fixed integer $`k\ge2`$,

```math
\sum_{v_1,\ldots,v_k\in V}
  \frac{\gcd(v_1,\ldots,v_k)}{\max(v_1,\ldots,v_k)}
  \le n R_{k-1} N^{o(1)}. \tag{2}
```

Indeed assign a tuple to a position of its largest speed $`v`$ and use $`\sum_{d\mid g}\varphi(d)=g`$.

If $`V`$ has polynomial height, (1) is immediate by bounding each summand by $`R_r`$ and counting divisors of $`v`$. The same applies after removing an arbitrarily large common factor, by the rational-center interpretation in Section 2. Indeed the integrality test for a numerator modulo each speed just passes to the quotient speed, and the maximum over grids for the quotient cannot exceed the original maximum. In general there can be many different large factors and many divisors even after such cancellation. We prove (1) using only divisor estimates for **short products of ratios along paths**.

## 1. A bound on the number of incidences

We may restrict to $`V\ne\varnothing`$. For fixed $`A>0`$ and integers $`1\le L\le N^A`$, $`1\le M\le n`$ let

```math
\mathcal D=\{d:M\le m_d(L)<2M\},\qquad
I=\sum_{d\in\mathcal D}m_d(L).
```

Then

```math
I\le n\frac{L R_r}{M^r}N^{o(1)}. \tag{3}
```

To see this, write $`F=LR_r/M^r`$, so $`F\ge1`$ if any such grid exists. Suppose $`I>n F N^\epsilon`$ for fixed $`\epsilon>0`$. Use the bipartite graph of incidences $`v=db`$ with $`v\in V`$, $`d\in\mathcal D`$, $`1\le b\le L`$. Iteratively delete left vertices of current degree below $`I/(4n)`$ and right vertices of current degree below $`M/4`$. At most $`I/4+M|\mathcal D|/4\le I/2`$ edges are deleted.

On surviving left vertices take a step by selecting a uniform surviving neighbor $`d`$ and then one of its uniform surviving neighbors $`w`$, allowing $`w=v`$. Write $`P(v,w)`$ for the step probabilities. This chain is reversible for the unnormalized weights $`\pi(v)`$ equal to the surviving left degrees. Indeed $`\pi(v)P(v,w)`$ is the sum of reciprocal degrees over common neighbors.

Fix a left root $`v_0`$. Let $`S_j`$ be the ball of at most $`j`$ steps from it. Take fixed $`K`$ large as specified below. For every $`v\in S_K`$ write $`v/v_0=a/b`$ in reduced form, with $`a,b\le L^K`$ by multiplying the step ratios. Denote this denominator by $`b(v)`$. Choose $`\sigma>0`$ with $`(1+2r)\sigma<\epsilon/2`$.

At each $`v\in S_K`$, except for a proportion $`O(N^{-\sigma/2})`$ of steps, we have

```math
b(w)> b(v). \tag{4}
```

First write $`d=v/c`$ at the chosen neighbor. The reduced denominator of $`d/v_0`$ is

```math
b'=b(v)\frac{c}{\gcd(c,a)}\le L^{K+1}.
```

For any prescribed $`c/\gcd(c,a)`$ there are at most $`\tau(a)=N^{o(1)}`$ choices of $`c`$. Consequently, except for a proportion $`O(N^{-\sigma/2})`$,

```math
b'\ge b(v) \pi(v) N^{-\sigma}.
```

Next write $`w=de`$. If $`g\mid b'`$, the choices with $`g\mid e`$ number at most

```math
m_{dg}(\lfloor L/g\rfloor)
  \le (R_r L/g)^{1/r},
```

using zero when $`g>L`$. Hence the proportion with $`\gcd(e,b')>F N^{2r\sigma}`$ is $`O(N^{-\sigma/2})`$, by $`\tau(b')=N^{o(1)}`$ and the degree lower bound $`M/4`$. Outside the two exceptional parts,

```math
b(w)=\frac{b'}{\gcd(b',e)}
  \ge b(v)\frac{\pi(v)N^{-\sigma}}{F N^{2r\sigma}}
  >b(v)N^{\epsilon/2}/4.
```

This proves (4), using only the standard subpower divisor bound for polynomial arguments.

All increasing steps from $`S_j`$ end in $`S_{j+1}`$ and reverse to decreasing steps. By reversibility, for $`0\le j<K`$,

```math
(1-O(N^{-\sigma/2}))\pi(S_j)
  \le O(N^{-\sigma/2})\pi(S_{j+1}).
```

Thus the volume grows by at least $`N^{\sigma/3}`$ per step for large $`N`$. But $`\pi(S_0)\ge1`$ and $`\pi(S_K)\le n L\le N^{1+A}`$. Taking $`K>3(1+A)/\sigma`$ gives a contradiction, proving (3).

## 2. Averaging over rational centers

Fix $`v\in V`$ and take an integer $`j`$ uniformly modulo $`v`$. Let $`C(v,j)`$ be the number of $`w\in V`$ with $`w\le v`$ and $`wj/v`$ integral. Then

```math
\mathbb E_j C(v,j)^r=\frac1v\sum_{d\mid v}\varphi(d)\,m_d(v/d)^r
```

by grouping the fractions $`j/v`$ by reduced denominator. Take the integer $`k=\lceil r\rceil`$. On $`M\le C(v,j)<2M`$ for dyadic $`M`$ use

```math
C(v,j)^r\le M^{r-k} C(v,j)^k.
```

Expand the integer power into ordered $`k`$-tuples of neighbors, allowing repetitions. For any such tuple, let $`d`$ be the gcd of $`v`$ and the tuple entries. All the required integrality events together are equivalent to $`(v/d)\mid j`$, with probability $`d/v`$. On this event,

```math
m_d(v/d)\le C(v,j).
```

Consequently on the desired range we need only include tuples with $`m_d(v/d)<2M`$. For $`v/d>N^{k+2}`$ the total contribution for this $`v,M`$ is at most $`N^k/N^{k+2}`$. Otherwise sort $`v/d`$ into dyadic intervals $`(L/2,L]`$, including $`L=1`$. At each $`L`$, after summing over $`v`$, the upper bound for this dyadic range is

```math
\frac{2 M^{r-k}}{L}
\sum_{d}\sum_{v\in V\cap d[L]}
\min(2M,m_d(L))^k.
```

Indeed all tuple entries are among the $`m_d(v/d)`$ eligible labels, each counted in $`m_d(L)`$. We bound the contribution for a fixed incidence $`(v,d)`$ by zero if the additional restriction fails, and by the displayed upper bound otherwise.

Restrict to $`H\le m_d(L)<2H`$ for dyadic $`H`$. By (3) the last bound on this part is

```math
\le 2^{k+1} n R_r N^{o(1)} M^{r-k}\frac{\min(M,H)^k}{H^r}
  \le 2^{k+1} n R_r N^{o(1)}.
```

Summing over $`O_k((\log N)^3)`$ ranges proves (1), including for nonintegral $`r`$. Expansion into bounded tuples is needed when the speeds are unbounded, since an individual $`v`$ can have almost all its center mass on divisors $`d`$ with $`v/d>N^{k+2}`$.

## 3. Simultaneous hits at exactly one center

For $`T>2`$ and uniform time $`t`$ modulo one, call $`v\in V`$ a hit if $`\|vt\|\le1/T`$. Count the hit at center $`m/v`$ modulo one, where $`m`$ is the nearest integer to $`vt`$ for a real lift of $`t`$. Write $`Y_u(t)`$ for the number of hits at center $`u`$, summing only over centers in the finite union of all speed grids. For each $`p>1`$,

```math
\mathbb E_t\sum_u Y_u(t)^p
  \le\frac{2p n}{T} R_{p-1} N^{o(1)}. \tag{5}
```

At a given center the intervals are nested in decreasing order by speed. Add them from slowest to fastest. A speed $`v`$ at center $`j/v`$ adds at most $`p C(v,j)^{p-1}`$ throughout its interval of length $`2/(Tv)`$ by the mean value theorem. Summing over all centers and speeds and applying (1) gives (5).
