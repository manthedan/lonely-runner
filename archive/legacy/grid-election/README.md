# Changes of winning intervals on a grid

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Keep only the longest interval at each center of a finite speed list. When one deletes competitors, new intervals of the surviving speeds can be exposed. How large can this gain be on a grid? We give the sharp logarithmic asymptotic, with an exact second term for grids whose length divided by the speed budget is polynomial in the defect threshold. We impose no almost-covering requirement.

The [earlier threshold](../election-loss/README.md) uses the number of available speeds. Here the grid length plays a different role. The proof is elementary apart from the prime number theorem used for the examples.

## 1. Statement

Use $`N\ge3`$ and a set $`V`$ of at most $`N`$ distinct positive integer speeds. A hit of $`v`$ is $`\|vt\|\le1/N`$ for time $`t`$ on the circle with uniform probability. At each center $`n/v`$ modulo one the smallest speed giving that center wins. Its interval contains every other interval there.

Choose a positive integer $`g`$ and a real $`C\ge1`$. We observe the winners in a subset

```math
S\subseteq V\cap g[1,CN].
```

Delete a set $`W\subseteq V\setminus S`$ of competitors and repeat the election on $`V\setminus W`$. Other labels may be present in both elections. For a real $`B\ge2`$ put $`q_w=g/\gcd(g,w)`$ and require

```math
|\{w\in W:q_w=q\}|\le N/B
  \qquad(1\le q<B). \tag{1}
```

For example the following two hypotheses each suffice.

* Every deleted label has defect $`q_w\ge B`$.
* Delete the nonmultiples of $`g`$, when for each prime $`p\mid g`$ at most $`N/B`$ speeds fail divisibility by $`p^{\nu_p(g)}`$.

Write $`\Delta`$ for the total length of the newly won intervals of $`S`$, counting all their lengths even when they overlap at distinct centers. Thus if $`\omega_v(E)`$ is the fraction of centers of $`v`$ won in a set $`E`$,

```math
\Delta=\frac2N \sum_{v\in S}
(\omega_v(V\setminus W)-\omega_v(V)).
```

Write $`\Gamma`$ for the increase in the measure covered by winning intervals of $`S`$ in the two elections. We have $`0\le\Gamma\le\Delta`$ because every original winning interval of $`S`$ survives.

Let $`F(B,C)`$ be the supremum of either $`\Delta`$ or $`\Gamma`$ over the choices above, including $`N,g`$. Use natural logarithms and put

```math
U=e^2+\log(C B^3),\qquad R=\frac{\log B}{\log U}.
```

**Theorem.** For both quantities the following conclusions hold as $`B\to\infty`$.

1. We have $`F(B,C)\to0`$ exactly when $`R\to\infty`$. In this range

```math
\log F(B,C)=-(1+o(1))R\log R. \tag{2}
```

   In particular the criterion is $`\log\log(e^2 C)=o(\log B)`$.
2. For every fixed $`A\ge0`$,

```math
\begin{aligned}
  \log F(B,B^A)
  &=-\log B+\big(f(A)+o(1)\big)\frac{\log B}{\log\log B},\\
  f(A)&=(A+2)\log(A+2)-(A+1)\log(A+1).
\end{aligned} \tag{3}
```

   In particular $`f(0)=2\log 2`$.

Both conclusions still hold if the examples allowed in the supremum are required to satisfy **both** bulleted hypotheses, with $`V=S\sqcup W`$ and squarefree $`g`$. Every deleted speed in our lower bounds has a single prime defect.

For instance $`\log C=(\log B)^a`$ at fixed $`a>1`$ gives $`F(B,C)=B^{-1/a+o(1)}`$. At $`C=\exp(B^\epsilon)`$ for fixed $`\epsilon>0`$ a positive gain can persist. The supremum allows $`N`$ to vary. A separate hypothesis relating defects to $`N`$ can give a further bound by the earlier threshold.

## 2. Application to almost covers

Suppose $`p_N(V)`$, the probability of avoiding every speed of $`V`$, tends to zero. For positive integers $`g`$ assume that the largest fraction of the budget failing divisibility by one prime power in $`g`$ tends to zero. Then the exact multiples $`V_0=V\cap g\mathbb Z`$ still almost cover by [simultaneous divisibility](../digit-avoidance/README.md#1-the-estimate-for-speeds).

Write $`1/B`$ for any positive upper bound tending to zero on the exceptional fractions. Suppose all but $`o(N)`$ of $`V_0`$ are in $`g[1,CN]`$, with $`\log\log(e^2 C)=o(\log B)`$. Their **original** winning intervals alone still almost cover. Indeed use $`W=V\setminus V_0`$ and $`S=V_0\cap g[1,CN]`$. The newly won intervals have total length $`o(1)`$ by (2), and the remaining labels in $`V_0`$ contribute total length $`o(1)`$. This applies in particular with fixed $`C`$ or $`C`$ at most any fixed power of $`B`$. The conclusion still holds when the proportion of $`V_0`$ outside $`g[1,CN]`$ tends uniformly to zero as a fixed $`C`$ goes to infinity, by using (2) for each $`C`$ first.

The grid for observing $`S`$ can also be $`g'[1,CN]`$ with any positive integer $`g'`$. In fact take the grid step $`\operatorname{lcm}(g,g')`$ for the observation, since speeds divisible by both fit there with the same length bound. Each deleted label's new defect is a multiple of its old one. For $`q<\sqrt B`$ all labels at this exact new defect had an old defect dividing $`q`$. There are at most $`q`$ possibilities, each occurring at most $`N/B`$ times. Apply (1) with $`\sqrt B`$ in place of $`B`$, which preserves the criterion of (2).

Both results also describe the full overlap at shared centers. Write $`\ell_z(A)`$ for the longest raw interval length among labels of $`A`$ at center $`z`$, with value zero if there is none. Under the hypotheses of §1,

```math
\sum_z\min(\ell_z(S),\ell_z(W))
```

obeys the same upper bound (2), since one may replace $`C`$ by $`CB`$ there without changing the asymptotic rate. In detail, at centers whose smallest label in $`W`$ exceeds $`CBNg`$ the minimum costs at most $`1/B`$ of the interval length on the $`S`$ side, hence $`2/B`$ in total. Else charge to the smallest $`w`$ in $`W`$ there as in [the first estimate](upper.md#1-charging-the-old-winners). The same factor $`\min(1,(n,b)/q)`$ bounds the overlap divided by the interval length of $`w`$, whether or not $`w`$ is the smaller of the two speeds. This gives (4) with the bound on $`b`$ changed to $`b\le CBNq`$, so the proof applies. The lower bound follows from $`\Delta`$ in the constructions. For the sharper (3), use that an overlap on the numerator $`n`$ requires $`(n,b)\ge b/(CN)`$ by the same divisibility. On the dyadic range $`L CNq < b\le2L CNq`$ with $`L\ge1`$ use (7) of [the upper bounds](upper.md#4-high-moments-for-polynomial-grid-lengths) with just the divisors $`d>Lq`$. Then

```math
\sum_{d\mid b,\ d>Lq}1/d\le (Lq)^{s-1} H_s(b).
```

The estimate for $`b\le CNq`$ stays unchanged. On each further dyadic range the proof of (9) and the estimate for small $`q`$ therefore gain a factor $`L^{s-1}(2L)^{1/k}`$, since (8) is uniform in the size of the interval. These factors sum to $`O(1)`$ for large $`B`$. This proves (3) for full overlap as well.

## 3. Proof and checks

* [Upper bounds](upper.md) charge each newly won interval to the old winner. Its length is bounded in terms of a numerator gcd. Exponential moments of the large prime factors give (2), and high moments of a weighted divisor sum give the coefficient $`f(A)`$ in (3).
* [Lower bounds](lower.md) use many divisors of one product of small primes for (3). For (2) over longer grids, exchanging several prime factors for one fresh factor and a defect prime gives the logarithmic rate even when $`R`$ grows arbitrarily slowly.
* Run `python3 -IB check_grid.py` with Python 3.10 or later. The [finite checks](check_grid.py) verify the charging argument, the arithmetic formulas behind the upper bounds, and the prime exchanges in the lower bounds. They include 4,830 gcd identities, 2,718 prime-power expansions, 11,033 charged centers, 2,112 denominator tests in 11 lists based on products of consecutive primes, and 2,920 exchange witnesses with 1,454 retained prime bands on compressed finite examples. The general upper bounds and the use of the prime number theorem are separate from these checks.
