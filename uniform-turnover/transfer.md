# Excluding a hole in the retained list

[Main results and proof index](README.md)

We use a comparison at several times, with the [departure and arrival estimate](departures.md) in place of the estimate for lists with sparse short progressions. This will handle all three restrictions in the main statements.

## 1. A common comparison

Write $`p_N(U)`$ for the probability that uniform time on the circle misses every hit $`\|vt\|\le1/N`$, $`v\in U`$. Fix $`0<p_*<1`$ such that for all sufficiently large $`N`$ every set of at most $`.51N`$ distinct positive integers has $`p_N(U)\ge p_*`$. This is possible by the [common-start measure bound](../torus-lines/README.md#the-direction-that-almost-covers).

**Lemma.** There is an absolute $`0<\kappa<.001`$ for which the following situation is impossible along any sequence $`N\to\infty`$.

* There is a probability space with a measure-preserving translation action $`\tau_u`$ of the reals and a uniform time $`T`$ modulo one satisfying $`T(\tau_u\omega)=T(\omega)+u`$ modulo one.
* A list $`W`$ of distinct positive integer speeds has mass $`\beta=2|W|/N\le1+2\kappa`$. On an event $`F`$ there is a hit from $`W`$ at $`T`$ except on a set of probability $`o(1)`$. There is an event $`E\subset F`$ with $`\Pr(E)\ge p_*/2-o(1)`$.
* Write $`E_u=E\cap \tau_u^{-1} F`$. Let $`Z_u`$ indicate that some single interval of the list $`W`$ contains both $`T`$ and $`T+u`$, with the same real lift of its center. Uniformly for $`0\le u\le4/N`$ we have

```math
\begin{aligned}
  \Pr(E_u,\ Z_u=1)&\le(\beta-S(u))\Pr(E_u)+o(1),\\
  S(u)&=\sum_{v\in W}\min(vu,2/N).
\end{aligned}\tag{1}
```

All actions and tests in this comparison are measurable, including in the displacement parameter.

**Proof.** Let $`C`$ be an absolute implied constant in [the departure and arrival theorem](departures.md), and choose an integer $`J>4/p_*`$. Decrease $`\kappa>0`$ until

```math
4J\kappa<1/2,\qquad 2\kappa<p_*/2,\qquad
2C J(J-1)(4J\kappa)^{1/1000}< 2(J p_*/2-1).
```

Taking $`u=0`$ in (1) shows $`\beta\ge1-o(1)`$. For general $`u`$, on $`E_u`$ both times have a hit from $`W`$ up to a total exceptional probability $`o(1)`$ by invariance. If $`Z_u=0`$ and both have hits, there must be at least one departure and one arrival. Let $`D,A`$ be the two counts as in the theorem, with all the intervals in $`W`$. From (1) we obtain

```math
(S(u)-2\kappa)\Pr(E_u)\le\mathbb E D A+o(1). \tag{2}
```

Take $`h>0`$ so that $`S(h)=4\kappa`$, possible since $`S`$ is continuous and $`S(2/N)=\beta`$. For $`1\le j<J`$, concavity and monotonicity give

```math
4\kappa\le S(jh)\le4j\kappa<1/2,\qquad jh<2/N.
```

Now take $`u`$ uniform on $`[h,2h]`$. Apply (2) at $`ju`$ and average. Since $`ju`$ is uniform on $`[jh,2jh]`$, $`S(ju)-2\kappa\ge S(jh)/2`$, and $`E\cap\tau_{ju}^{-1}E\subset E_{ju}`$, the departure and arrival bound gives

```math
\mathbb E_u\Pr(E\cap\tau_{ju}^{-1}E)\le
  2C(4J\kappa)^{1/1000}+o(1).
```

The integer $`R=\sum_{j=0}^{J-1}\mathbf1_E(\tau_{ju}\omega)`$ satisfies $`R(R-1)\ge2(R-1)`$. Taking expectations and using stationarity therefore gives

```math
2(Jp_*/2-1)\le 2CJ(J-1)(4J\kappa)^{1/1000}+o(1).
```

This contradicts the choice of $`\kappa`$, proving the lemma.

## 2. A speed cutoff

Let $`V`$ consist of at most $`N`$ distinct positive integers and satisfy $`p_N(V)\to0`$. Suppose at most $`(1/2+\kappa)N`$ of them exceed $`B>0`$. For any $`R_N\to\infty`$,

```math
p_N(V\cap[1,R_N B])\to0. \tag{3}
```

Indeed use the [speed separation argument](../fixed-height/scales.md) with an integer $`j\to\infty`$ slowly enough that $`j^j\le R_N`$. Remove a least populated band $`(j^k B,j^{k+1}B]`$ among $`0\le k<j`$, at cost at most $`2/j`$ in coverage. The slow speeds are now at most $`B'=j^kB`$ and the remaining fast speeds $`W`$ exceed $`jB'`$. Use the time circle itself, with $`E=F`$ the set of times missed by the slow list.

We check (1) uniformly in $`u`$. Write $`\ell_v=2/(Nv)`$. An interval of $`v`$ covers both times if and only if $`t+u/2`$ lies in the interval with the same center of length $`(\ell_v-u)_+`$, up to null sets. At each center keep the widest such interval among fast speeds. The total length $`M`$ of the retained intervals is at most

```math
\sum_{v\in W}v(\ell_v-u)_+=\beta-S(u).
```

Enlarge these intervals about their centers by the factor $`K=\min(\sqrt j,\sqrt N)`$ and weight them by $`1/K`$. The count has mean $`M`$ and variance $`o(1)`$ by [the weighted variance bound](../fixed-height/scales.md), uniformly since $`M\le2`$. The retained radius depends only on the reduced denominator of the center, and even after enlargement it is at most $`1/(2q)`$ at denominator $`q`$.

The set $`E_u+u/2`$ has at most $`4NB'`$ boundary points. Every retained interval meeting this set enlarges inside its $`2K/(NjB')`$-neighborhood. This neighborhood has measure at most $`\Pr(E_u)+O(K/j)`$. Integrating the enlarged weighted count there bounds the original covered portion above by $`M\Pr(E_u)+o(1)`$, giving (1).

If (3) failed we could take a subsequence with $`\Pr(F)`$ bounded away from zero. Almost coverage implies $`\Pr(F)\le\beta\Pr(F)+o(1)`$ by (1) at zero. Thus $`\beta\ge1-o(1)`$, and the slow speeds number at most $`(1/2+o(1))N`$. Consequently $`\Pr(E)\ge p_*`$. All hypotheses of the lemma hold, a contradiction.

## 3. A common divisor

Call $`L_N`$ admissible if every fixed positive integer divides it eventually. Write $`g:L=g/\gcd(g,L)`$. If $`V`$ is as in §2 and at most $`(1/2+\kappa)N`$ speeds fail divisibility by $`g`$, then

```math
p_N\big(V\cap (g:L_N)\mathbb Z\big)\to0. \tag{4}
```

Suppose otherwise. Apply [the single divisor construction](../tight-divisor/proof.md#1-removing-small-prime-powers) with the admissible $`L_N`$ and the [heavy mass estimate](../tight-divisor/strength.md#1-keeping-the-heavy-mass). We detail why the bounds needed here hold without a restriction on short progressions. Delete $`o(N)`$ labels and write $`G=g/D`$ for the relaxed divisor with $`D\mid g`$ and $`D\mid L_N`$. Its multiples form the core. Write uniform time as $`T=(x+y)/G`$, with $`x`$ uniform on $`[0,1)`$ and $`y`$ independently uniform modulo $`G`$. Use translations of $`T`$ on the circle. The set $`F`$ missed by the core depends only on $`x`$ and has probability $`P`$ bounded away from zero along our subsequence since $`g:L_N`$ divides $`G`$.

Take $`W`$ to be the remaining speeds outside the core, so $`\beta\le1+2\kappa`$. Use the event $`E`$ called $`A`$ in [the two-time divisor argument](../near-half/divisor.md#1-the-core-and-the-outside-intervals). It requires $`F`$, a cutoff on the sum of the projected weights from the good short rough speeds, and avoidance of the congruences at their heavy projected centers. For some $`0\le h_*\le\beta`$ the construction gives

```math
\begin{aligned}
  \Pr(E)&\ge P e^{-h_*/P}-o(1),\\
  \Pr(E,\ \text{a hit from }W)&\le(\beta-h_*)\Pr(E)+o(1).
\end{aligned}\tag{5}
```

These are the bounds (3) in that argument, with no initial pruning of the list here. Indeed they are precisely the heavy mass estimate with the actual outside mass and $`h_*`$ the integral of the projected weights on heavy centers. The small-prime exposure, clipping estimate for short rows and Fourier estimate for long rows there use no pair restriction. All outside sums and reciprocal bounds are applied with $`\beta\le2`$.

Since $`P`$ is bounded below, the first probability is bounded below. On $`F`$ some outside interval hits except for a set of measure $`o(1)`$ by almost coverage. Hence $`h_*\le\beta-1+o(1)\le2\kappa+o(1)`$. In particular $`\beta\ge1-o(1)`$, so the core has at most $`(1/2+o(1))N`$ speeds. Thus $`P\ge p_*`$ and

```math
\Pr(E)\ge P-h_*-o(1)\ge p_*/2-o(1).
```

Finally (1) is [the narrowed interval bound (6)](../near-half/divisor.md#2-intervals-covering-both-times) with this event. Its proof also precedes the use of any pair restriction. In detail, conditioning additionally on a core miss at $`T+u`$ depends only on $`x`$, since the new core coordinate is $`x+Gu`$ modulo one. A narrowed test has the same congruence and a smaller interval centered at the midpoint in time. It entails the original test at $`T`$, so the same heavy exclusions apply. The clipped profile bound and long-row count are uniform in $`u`$, now with total uncut length $`\beta-S(u)`$. This checks (1). The lemma gives the contradiction proving (4).
