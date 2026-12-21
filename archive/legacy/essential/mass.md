# A positive proportion of times have exactly one raw hit

[Main results and proof index](README.md)

**Theorem.** For absolute $`c,\epsilon_0>0`$, all sufficiently large $`N`$ and at most $`N`$ distinct positive integer speeds $`V`$, let $`K(t)=\#\{v\in V:\|vt\|<1/N\}`$ at uniform time on the circle. Then

```math
\Pr(K=0)\le\epsilon_0\quad\Longrightarrow\quad\Pr(K=1)\ge c.
```

In particular at least $`cN/4`$ labels have private mass at least $`c/(2N)`$, since an individual label has mass at most $`2/N`$.

Suppose otherwise along a sequence $`N\to\infty`$. Write $`\epsilon=\Pr(K=0)\to0`$, $`\eta=\Pr(K=1)\to0`$. Since $`\mathbb E K\le2`$,

```math
\mathbb E |K-2|\le 4\epsilon+2\eta=o(1). \tag{1}
```

## 1. Dense grids force triple overlaps

Suppose at least $`\delta N`$ of the speeds lie among the multiples $`g[AN]`$ for fixed $`A,\delta>0`$ along a subsequence. By the measure-preserving substitution $`u=gt`$ it suffices to work with their quotients $`W\subseteq[AN]`$.

Choose a fixed finite set $`\mathcal P`$ of primes such that $`\prod_{p\in\mathcal P}(1-1/p)<\delta/(16A)`$. This is possible by divergence of the harmonic series and the finite Euler product expansion. By periodicity fewer than $`\delta N/8`$ positive integers through $`AN`$ are coprime to all of $`\mathcal P`$ for large $`N`$. Write every $`w\in W`$ uniquely as $`q s`$ where $`q`$ avoids these primes and $`s`$ is supported on them. Since $`\sum_s1/s<\infty`$ over these $`s`$, a fixed bound $`s\le L`$ omits at most $`\delta N/4`$ labels by taking $`A\sum_{s>L}1/s<\delta/4`$.

The remaining labels in groups of at most two with equal $`q`$ number at most $`\delta N/4`$. Thus at least $`\delta N/(2L)`$ different $`q`$ have three or more remaining labels. A positive fraction of these have $`q\gg_{A,\delta} N`$ and $`\varphi(q)\gg_{A,\delta}N`$. Indeed discard very small $`q`$, then use

```math
\sum_{q\le AN}\frac q{\varphi(q)}
  \le AN\prod_p\left(1+\frac1{p(p-1)}\right)\ll AN
```

by expanding over squarefree divisors.

For each such $`q`$ and each reduced numerator modulo $`q`$, the interval of radius $`c_A/N^2`$ centered at that fraction is covered by all three corresponding labels when $`c_A<1/A`$. All these intervals are mutually disjoint if $`2c_A<1/A^2`$, since distinct reduced fractions of denominators at most $`AN`$ have circular separation at least $`1/(AN)^2`$. There are $`\gg_{A,\delta}N^2`$ centers. This contradicts (1). We have proved

```math
\sup_{g\ge1}|V\cap g[AN]|=o_A(N)
  \qquad\text{for every fixed }A. \tag{2}
```

## 2. Departures and arrivals

Use [the speed-scale theorem](../scale-mass/README.md). Under (2), §2 there permits pruning so the remaining list satisfies

```math
\#\{(v,w):H(v,w)\le L N\}=o_L(N^2),\qquad
H(v,w)=\max(v,w)/\gcd(v,w)
```

for every fixed $`L`$. The removed labels by themselves hit on a set of measure $`o(1)`$, by the same within-family merging estimate used there. Indeed that estimate counts all distinct centers of each removed family and assigns the largest possible interval length inside that family, before any assignment to a global list. Thus both $`\epsilon`$ and $`\eta`$ change by $`o(1)`$ and (1) remains valid. We now use this pruned list. By Theorem 1 there and (2), some $`I=V\cap[B,CB]`$ has more than $`.53N`$ labels for an absolute $`C`$.

Set $`\tau=1/(100NCB)`$. Let $`R`$ count labels in $`I`$ hitting at $`t`$ and missing at $`t+\tau`$. Let $`S`$ count all labels missing at $`t`$ and hitting at $`t+\tau`$. Then

```math
\mathbb E R=\tau\sum_{v\in I}v>.0053/C,\qquad
\mathbb E RS\le\left(\tau\sum_{w\le CB}w+\frac2N\#\{w>CB\}\right)
\mathbb E R+o(1)\le .95\,\mathbb E R+o(1). \tag{3}
```

For the second bound a departure and arrival cannot use the same center, since the distance to it would have to increase and decrease. For $`v\in I`$ each departure interval has length $`\tau`$ just inside the right endpoint of its hit interval. For $`w\le CB`$ take arrival intervals of length $`\tau`$ just before the left endpoints. For $`w>CB`$ enlarge the arrivals to all hits at $`t+\tau`$, still counting only pairs of different centers.

Here is the unmarked pair comparison in detail. For a pair $`v,w`$ the overlap as a function of center displacement is the periodization of a translate of the real interval overlap. Its integral is the product of the two interval lengths and its total variation is $`O(1/(N\max(v,w)))`$. The grid of displacements has step $`1/\operatorname{lcm}(v,w)`$ and multiplicity $`\gcd(v,w)`$. Hence the difference from the integral times $`vw`$, omitting identical centers, is at most $`O(1/(N H(v,w)))`$ by the variation estimate and the maximum of the overlap. Also the overlap kernel has circular support within distance $`O(1/(N\min(v,w)))`$ of zero because $`\tau\le1/(Nv)`$. The nonzero grid points in this range number $`O(\operatorname{lcm}(v,w)/(N\min(v,w)))`$. Thus the sum at these points with multiplicity, and also the main term, are $`O(1/N^2)`$. Split at $`H=L N`$, use the pruned pair condition for the lower range and the variation estimate for the upper range, then send $`L`$ to infinity. The total error is $`o(1)`$, proving (3).

Finally $`\mathbb E(R-RS)\le\mathbb E(K(t)-K(t+\tau))_+`$ since when $`S=0`$ the drop is at least $`R`$ and otherwise $`R-RS\le0`$. Stationarity bounds the right side by $`\mathbb E|K-2|`$, contradicting (1) and (3). This proves the theorem.
