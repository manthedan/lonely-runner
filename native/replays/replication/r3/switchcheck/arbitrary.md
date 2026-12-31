# Arbitrary new speeds at the even holes

**Strongest candidate, for independent review.** There is no common multiplier bound, no requirement that the insertions be multiples of holes, and no assignment of insertions to holes. The proof needs the original arithmetic cells X2, binary limit Y and **only the fixed-cap part H1–9** of [heights.md](heights.md). It is independent of the large-height arguments H10–12 and U3–6. The positive-residual estimate in A3 also appears in [U2](unbounded.md). [Review](blueprint.md) and [rational certificate](verify.py).

**A1. Statement.** Let $`N=2n,\ m\to\infty,\ m=o(N)`$, and $`q_l=N-2l`$ for $`1\le l\le m`$. Delete all these speeds from $`[1,N-1]`$ and insert **any set S of m distinct integers at least N**. Thus exactly $`N-1`$ distinct speeds remain, and every deleted speed really is absent. Let p be the length of times clearing all speeds strictly at radius $`1/N`$, and $`P=N^2p/(2m^2)`$.
For each row l define its effective multiplier by

```math
r_l=\min\{V/q_l: V\in S,\ q_l\mid V\},\qquad \min\varnothing=\infty,\quad 1/\infty=0.
```

Use $`y_l=l/m,\ W_l=\prod_{3\le p\le6m,\ p\mid n-l}(1-1/p)`$ over primes, $`c_l=\mathbf1_{3\nmid n-l}`$. Let $`b_l=3`$ if $`r_l\ge3,\ y_l<1/3`$, otherwise 2. Write $`P(b)`$ for the actual race with insertions $`b_l q_l`$. Uniformly over S,

```math
P(S)\ge P(b)+\frac1{300m}\sum_{l:r_l\ne b_l}y_l W_l-o(1). \tag{A}
```

Consequently $`\inf_S P(S)`$ has **the same leading term** as in Y6, namely the all-double limit multiplied by one minus Y's saving, a saving between 114030 and 114031 millionths. No finite-N attainment of the infimum is assumed.

**A2. Exact near-optimality criterion.** Write $`s_l^*=2+\mathbf1_{y_l<\theta_{c_l}}`$ for Y's threshold multipliers, where

```math
(\log(3/2)-1/6-c/36)\theta_c=\gamma_c G(\theta_c),\quad
\gamma_0=1/2,\quad\gamma_1=1/3,\qquad
G(y)=(1-3y)/6+(2y/3)\log((1-y)/(2y))
```

on $`(1/9,1/3)`$. Define

```math
R_l(v)=\sum_{\substack{2l\le F<N\\ \gcd(F,q_l)=1}}\big(2l/F-1/v\big)_+,\qquad E=\{l:r_l\ne s_l^*\}.
```

Then

```math
P(S)-\inf P=o(1)\quad\Longleftrightarrow\quad
|E|=o(m)\quad\text{and}\quad \sum_{l\in E}R_l(r_l)=o(m^2).
```

In particular all but $`o(m)`$ of the predicted speeds must occur. Matching almost all predicted speeds alone is insufficient.

**A3. Every positive residual costs bounded length.** By X2 there can be only one original hit on retained-speed success, since the holes are all even. Its row l has the cells $`2l\le F<N,\ (F,q_l)=1,\ 0<z<2l/F`$ with weight $`w_l/m^2=N/(q_l m^2)`$ per unit z in P. Indeed the nearest fraction is reduced and a second hit would have to be F, coprime to $`q_l`$. The derivation uses no height assumption on S.
For a speed V put $`u=V/N\ge1`$. A hit occurs precisely when

```math
|Vz-Nj|\le q_l,\qquad jF\equiv V\pmod{q_l},\qquad 0\le j\le u+1.
```

Here j is integral, by substituting the center numerator h satisfying $`hF=-1\bmod q_l`$. Clearing all $`j=0`$ contacts is **exactly** $`z>1/r_l`$.
For $`j>0`$ set $`d=(V,q_l)`$. Since F is a unit, $`(j,q_l)=d`$. There are at most $`(u+1)/d`$ choices of j, each giving at most d values of F in the interval of exactly $`q_l`$ consecutive integers. Each interval has w-weighted length at most $`2N/V`$. Thus **one speed on one row** costs at most $`2+2/u\le4`$ from all positive j together. In particular

```math
Q(S)-4\le P(S)\le Q(S),\qquad Q(S)=m^{-2}\sum_l w_l R_l(r_l).
```

This uses the union bound and no assumption of disjointness between different insertions.

**A4. Bounded length forces bounded multipliers on most rows.** If $`P(S)=O(1)`$, then

```math
\lim_{B\to\infty}\limsup_{m\to\infty}m^{-1}\#\{l:r_l>B\}=0. \tag{T}
```

For each fixed integer B, Y3's residue calculation gives

```math
R_l(B)/m=y_l W_l(\log B+1/B-1)+e_l,\qquad m^{-1}\sum_l |e_l|\to0.
```

Indeed $`2Bl<N`$ eventually, and the integral in $`F/(2l)`$ is $`\int_1^B(1/x-1/B)dx`$. First truncate prime tests at fixed D, then count discarded pairs through $`2Bm`$ by $`O_B(\sum_{D<p\le 2Bm}(1+m/p)^2)`$ and remove the product tail as in Y3. If a proportion $`\eta>0`$ of rows had $`r_l>B`$, their average contribution to $`m^{-1}\sum y_lW_l`$ would be bounded below independently of B by Y4, deleting the bottom $`\eta/2`$ fraction first. Since $`R_l`$ increases with its argument, A3 would force a lower bound growing with $`\log B`$, proving (T). This is an iterated limit. No uniformity of the counting error in B is needed.

**A5. Replace only unmatched speeds.** Fix $`B\ge315`$. For every $`r_l\le B`$ keep the actual speed $`r_l q_l\in S`$. These are distinct for large N by the disjoint multiplier intervals of X1, since $`2Bm<N`$. Thus there are exactly $`k=\#\{l:r_l>B\}`$ other insertions. Replace those by $`Bq_l`$ on the remaining rows, obtaining the fixed-cap race $`t_l=\min(r_l,B)`$.
On each success of this new race, $`z>1/t_l\ge1/r_l`$, so all former zero-residual tests clear. The only losses in returning to S come from positive j of the k discarded speeds. A3 gives

```math
P(S)\ge P(t)-4k/m.
```

Apply H1–9 to the fixed-cap race. Both its projection b and its set of disagreements with b are independent of B. Take the lower limit with B fixed, then send B to infinity using (T). This proves (A) along every sequence with bounded P. Any sequence violating the uniform lower bound by a fixed amount would have bounded P on the violating subsequence, since $`P(b)=O(1)`$ by the binary formula and the displayed penalty is bounded. Hence (A) is uniform. The reverse bound on the infimum follows by using the threshold race itself.

**A6. Stability.** For a near optimum, (A) forces $`P(b)`$ to be binary near-optimal and the displayed penalty to vanish. By Y4 this implies only $`o(m)`$ differences of r from b. Y5 gives $`o(m)`$ differences of b from $`s^*`$. Conversely, whenever E is small, every row outside E supplies the actual speed $`s_l^*q_l`$ in both lists, with no duplicates. Pair these common sources. Each list has only $`|E|`$ unpaired sources. Drop positive j contacts of unpaired sources on all rows and of all sources on E. By A3 this costs $`O(|E|/m)`$ in P. On the other rows both the remaining contacts and the zero-residual cutoffs agree. The threshold race has effective multipliers exactly $`s_l^*`$ since no speed can simultaneously be a multiple of two holes with quotients 2 or 3. Its raw terms on E cost $`O(|E|/m)`$. Therefore

```math
P(S)-P(s^*)=m^{-2}\sum_{l\in E}w_l R_l(r_l)+O(|E|/m).
```

Since $`1\le w_l\le1+o(1)`$ and all summands are nonnegative, this proves A2 in both directions.

**A7. Boundaries.** H12 gives one genuine exceptional speed with cost at least $`1/4-o(1)`$ in P. Its row m has $`q_m=2^{2m+10}`$, so no other threshold speed can be divisible by it, as $`0<2s_i^*(m-i)<q_m`$ for $`i<m`$. The Z8 family still defeats exact binary optimality. Reinserting deleted speeds is excluded, since restoring the entire original progression gives zero strict length. A closed witness at $`1/N`$ fails exactly when a multiple of N is inserted, but (A) and the positive Y6 limit guarantee positive strict length eventually for these even-hole families. They do not settle arbitrary deletion patterns or general Lonely Runner.

## A cap reduction for irregular holes, independent of the threshold theorem

**A8. Statement.** Fix $`C\ge1`$. Take any m distinct integer depths $`1\le d_i\le Cm`$, $`q_i=N-d_i`$, $`m\to\infty,\ m=o(N)`$, with no parity or common-factor requirement. Again replace those m speeds by any m distinct integers $`\ge N`$. Let $`M_{\mathrm{free}}=\inf_S P(S)`$, and $`M_B`$ be the minimum when each $`q_i`$ is instead replaced by $`t_i q_i,\ 2\le t_i\le B`$. For each fixed B these are genuine races eventually. Uniformly over these depth patterns,

```math
\lim_{B\to\infty}\limsup_{m\to\infty}(M_B-M_{\mathrm{free}})=0.
```

Moreover any family with bounded P must contain distinct multiples of all but a vanishing fraction of its deleted speeds, with the needed multiplier cap increasing arbitrarily slowly. This result needs only X2 and the elementary counts below. It does not identify the optimal choices for irregular holes.

**A9. Two cell types.** Define $`r_i`$ as in A1, and Q as in A3 replacing $`2l`$ by $`d_i`$ in both the F range and the numerator. On single-hit cells A3 gives $`P\ge Q-4`$. Each double cell of X2 carries at most $`w_i/(2m^2)\le1/m^2`$ and there are at most $`m^2`$, so $`P\le Q+1`$. All doubles as multipliers give $`Q=O_C(1)`$ since only $`F<2d_i`$ contribute, hence the free infimum stays bounded.
For (T) use $`W_i'=\prod_{p\le m,p\mid q_i}(1-1/p)`$, including 2. The mean of $`-\log W_i'`$ is bounded in terms of C by counting at most $`1+Cm/p`$ depths in any residue. For fixed B the normalized raw length at B equals $`(d_i/m)W_i'(\log B+1/B-1)`$ in mean absolute error $`o(1)`$. This follows as in A4, since the discarded pairs for each prime through BCm number at most $`(1+Cm/p)(1+BCm/p)`$. Indeed, at fixed prime cutoff D the density of F is the truncated product by counting full periods, with normalized error $`O_{C,B,D}(1/m)`$. The mean product tail is bounded by $`\sum_{D<p\le m}(1/m+C/p)/p`$. Any positive fraction of indices has positive average weight $`(d_i/m) W_i'`$ over the full set, discarding small depths first by distinctness. Thus (T) holds unchanged.

**A10. Truncation across double cells.** Repeat A5 with these holes. On a success with positive original hit i, the multiplier $`t_i`$ forces $`z>1/t_i`$, even if there is a second original hit. Hence every discarded zero-residual test clears in this orientation. For fixed i,F the single and double portions have disjoint z ranges, and the double weight is smaller. The interval $`[d_i,N)`$ comprises exactly $`q_i`$ integers, so A3's positive-j bound 4 covers both portions **together**. Reflection in the single portion is legitimate because every speed has identical clearance at reflected times. Consequently $`0\le M_B-M_{\mathrm{free}}\le4k/m+o(1)`$ along assignments within $`o(1)`$ of the free infimum, where k counts $`r_i>B`$. Apply (T). For matching with any diverging cap, first keep representatives for fixed B, then let B increase. There is no interchange of limits and no stability assertion for a prescribed irregular binary rule.
