# Eliminating groups of speeds

[Theorem 2](README.md#2-the-profile-theorem) · [Conditioning identities](absence.md) · [Separated tests](packing.md)

Take an almost cover and the converging measures of Theorem 2. Fix the groups $`Z`$ and $`C`$ tracking frequencies zero and one as in [the limiting records](marks.md#1-limiting-records). Here $`C`$ denotes a group of labels. When using two times we refer to the three types by name. All counts use the original winners. We have the [absolute miss bound](../projection-cuts/turnover.md) $`p_*>0`$ for any set of at most $`.51N`$ labels, even counting all of their ordinary hits.

## 1. Frequency zero

Suppose $`m_0<1`$. In any single-time limiting law take the event of absence of all positive frequencies. By [equation (8)](absence.md#3-conditioning-on-absence), if this event has positive probability, the conditional mean of the remaining count is $`m_0<1`$. This contradicts almost coverage, which requires at least one hit almost surely in the limit. Thus the list after removal of $`Z`$ still almost covers by the retained winners.

We next rule out $`1\le m_0\le1+c`$ for a sufficiently small absolute $`c>0`$. The complement of $`Z`$ has at most $`(.5+o(1))N`$ labels. Let $`F`$ be its event of no winning hits, of probability at least $`p_*`$, and $`F_u=F\cap(F-u)`$. Write $`A_Z`$ for the number of common winning intervals of $`Z`$ at the two times. Let

```math
M_Z=\frac2N\sum_{v\in Z}\alpha_v,\qquad
S(u)=\sum_{v\in Z}\alpha_v\min(vu,2/N).
```

For each $`h>0`$ with $`h=O(1/N)`$, averaging uniformly in $`u\in[h,2h]`$, we have

```math
\mathbb E_{u,t}[1_{F_u} A_Z]
  =\mathbb E_u[(M_Z-S(u))\Pr_t(F_u)]+o(1).
\tag{9}
```

Indeed in every further two-time limit, the event $`F_u`$ is absence of all positive frequencies at both times. Apply (8) to one extension at zero of the common type. The finite means on the right pass to the conditional means uniformly in $`u/h`$ after extraction by (3) and the atom tracking. The left side passes by uniform integrability. This proves (9) by subsequences.

We include the [turnover argument](../projection-cuts/turnover.md#1-a-comparison) to emphasize that an averaged identity suffices. Choose a fixed integer $`J>2/p_*`$ and take $`h`$ with $`S(h)=2c`$, possible with $`h\le2/N`$ since $`S(2/N)=M_Z`$. Let $`K_u`$ count retained intervals of $`Z`$ covering exactly one time. On $`F_u`$ each endpoint has a hit in $`Z`$ apart from an event of probability $`o(1)`$. If there is no common interval, there are then at least two changes. Hence for $`1\le j<J`$, applying (9) on $`[jh,2jh]`$ gives

```math
c\,\mathbb E_{u\in[h,2h]}\Pr_t(F_{ju})
  \le \tfrac12\mathbb E_{u,t} K_{ju}(K_{ju}-1)+o(1)
  \ll 2Jc(2Jc)^\gamma+o(1),
```

using $`S(jh)\in[2c,2Jc]`$, $`M_Z\le1+c+o(1)`$ and [the retained change bound](../uniform-turnover/product.md) with $`\gamma=1/10000`$. On the other hand $`R=\sum_{j=0}^{J-1}1_F(t+ju)`$ satisfies $`R(R-1)\ge2(R-1)`$, so

```math
2(Jp_*-1)\le \mathbb E R(R-1)
  \ll J^3(2Jc)^\gamma+o(1).
```

Choosing $`c`$ sufficiently small gives the contradiction. Thus either the first alternative holds or $`Z`$ can be removed.

## 2. The interior

Continue with the second possibility. In any one-time limit, partition the interior frequencies into finitely many Borel groups of $`\mu`$-mass at most one, together with at most one exceptional atom of mass above one. Such a partition exists since the mass is at most two. For instance separate the atoms of mass above $`1/3`$, then take consecutive groups of mass between $`1/3`$ and $`2/3`$ from the remainder until at most $`1/3`$ is left.

Remove the groups of mass at most one in succession within this limiting law. Indeed, condition on all other remaining groups missing, including frequency one. If this has positive probability, the group's count must be at least one there. By (8) and simplicity its conditional first and second falling factorial moments are its mass and the square of that mass. This is impossible for mass below one. At equality the count would always be one there, so the second falling factorial moment would be zero. Thus each removal preserves coverage almost surely.

If there is no exceptional atom, this proves sufficiency of $`\{1\}`$ since every subsequence has such a further limit. Otherwise write $`b`$ for the atom and $`W`$ for its tracking sublist. We have proved that $`W\cup C`$ almost covers with original winners. Put $`m=m_b>1`$, so $`|C|\le(.5+o(1))N`$. The frequency-one group has miss probability at least $`p_*`$.

## 3. The reciprocal of the exceptional atom

Suppose $`1/b`$ is not a prime power. For $`m\le3/2`$, condition in a one-time limit on absence of frequency one. The first three falling factorial moments of the count from $`W`$ are $`m,m^2,m^3`$ by [the third-moment assertion](absence.md#4-third-moments). Its conditional miss probability is at least

```math
1-m+m^2/2-m^3/6\ge 1/16
```

by the cubic Bonferroni inequality. This contradicts coverage.

For $`m>3/2`$, the total winning mass from $`C`$ is at most $`2-m+o(1)<1/2`$. Its absence at both endpoints has probability at least $`2m-3-o(1)`$ at every displacement. For $`W`$ choose $`h`$ as in Section 1 but now with

```math
\sum_{v\in W}\alpha_v\min(vh,2/N)=s_0=(6-m)/17.
```

Take $`u/h`$ uniform on $`[1,1+\theta]`$ for fixed $`0<\theta<1`$. In a two-time limit condition on this ratio and the absence of frequency one at both endpoints. For almost every ratio, the common, departing and arriving counts from $`W`$ have means $`m-s,s,s`$ for $`s_0\le s\le(1+\theta)s_0`$. Their second falling factorial and mixed second moments are the products of the corresponding means by (8). The two individual endpoint totals are positive almost surely and each has third falling factorial moment $`m^3`$.

Apply [the one-displacement integer inequality (3)](../short-relations/moments.md#2-an-integer-inequality) in this conditional law. The capped third counts are at most the uncapped ones, and the lower bound uses just the displayed first and second moments, averaging over the two endpoints. As in [its evaluation](../short-relations/moments.md#3-proof-of-the-theorem), this gives

```math
m^3\ge 18-18m+\frac{13}2m^2
  +\frac{(6-m)^2}{34}-O(\theta)
  \ge m^3+\frac8{17}-O(\theta).
```

The error is uniform by the range of $`s`$. Taking $`\theta`$ small proves the desired contradiction.

## 4. The amount of mass required

It remains to show $`(1-b)m>1+c`$, decreasing the absolute $`c`$ if necessary. Suppose the reverse. Take $`s`$ independent draws from the law in Theorem 2 with $`b^s<1/200`$. For each draw the original winning mass on $`W\cup C`$ missing divisibility is $`(1-b)m+o(1)`$ in probability, by (2) applied to its weighted first and second moments. Moreover the lcm of the draws divides $`b^s|W|+o(N)`$ labels in $`W`$ in probability, by the same argument with the containment probabilities raised to power $`s`$. Fix choices satisfying these estimates.

Apply [the simultaneous cuts theorem](../projection-cuts/README.md#2-simultaneous-restrictions-by-winning-mass) on $`W\cup C`$ with its inherited masks, with the speed cutoff at the maximum. Take $`c`$ below half the margin in that theorem. The allowed losses can be chosen coprime to the sampled divisors by taking sufficiently slowly growing factorials. The conclusion gives ordinary almost coverage on at most $`|C|+b^s |W|+o(N)<.51N`$ labels, contradicting the common-start bound. This proves the mass inequality, which in particular rules out $`b=1/2`$. Theorem 2 follows.
