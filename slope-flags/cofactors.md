# Common factors and horizontal coefficients

[Main results and proof index](README.md)

Work in [Theorem 2](README.md#1-results) with the [basic cuts of the dual sieve](../slope-dual/geometry.md). In particular we have a primitive witness $`h`$ in the fixed ball of radius $`R`$, with horizontal index $`j`$. Write $`z=b j`$. At each fixed $`q`$ we can exclude occurrences where $`z=0`$ or the witness center coincides with either sparse center, at vanishing weighted mass.

Make a unimodular horizontal basis change once, choosing a reduced basis for $`B\mathbb Z^d`$. Keep the notation $`B,b`$ after the change. Write $`1/L_i`$ for the new basis lengths. All $`L_i\to\infty`$, $`\prod_i L_i\asymp N`$, and the coordinates of $`j`$ satisfy $`|j_i|\ll_R L_i`$. Each $`b_i\ne0`$ eventually, by the kernel hypothesis. Call a horizontal coordinate tiny if $`L_i\le L_*=(\log X)^4`$, and put

```math
b_*=\gcd\{|b_i|: L_i>L_*\},\qquad G_*=(r,b_*).
```

There is a non-tiny coordinate, since $`X`$ and $`N`$ have comparable logarithms.

**Claim.** At the cost of arbitrarily small weighted mass in the prescribed limits, we may assume

```math
r/G_*\le(\log X)^A \tag{1}
```

for a sufficiently large fixed $`A`$ depending on the error.

## 1. What a witness can satisfy

We can charge any specified set of horizontal indices for $`h`$ at a fixed first label $`v`$, without dependence on the other label. A set of $`m(v)`$ indices at $`v`$ costs in total at most

```math
O_{K,R}(N^{-2}\sum_v m(v)) \tag{2}
```

by the [distinct-center bound](../progressions/coincidence.md) for that label and the structural speed and the cap on the number of partners. We use this also for sums of nonnegative weights by linearity.

We may require $`\gcd(j_1,\ldots,j_d)\le C_1`$ for a fixed large $`C_1`$. In fact the indices on one shortest horizontal line number $`O_R(\max_i L_i)=o(N)`$. Elsewhere the count with $`u\mid j`$ coordinatewise is $`O_R(N/u^2)`$. Divide by $`u`$ and count in a ball of radius $`R/u`$. At least two successive minima are at most this radius if a point off the shortest line occurs. Thus two factors of the product bound save $`1/u`$ each. Apply (2) and sum over $`u>C_1`$.

For every prime $`p`$ let

```math
L(p)=\min(p^4,L_*),\qquad
b(p)=\min_{L_i>L(p)}\nu_p(b_i)\le\nu_p(b_*).
```

The valuation $`\nu_p(z)`$ at any witness takes only boundedly many possible values **below** $`b(p)`$, uniformly in $`p,N`$. In fact these values come from the subsum on $`L_i\le L(p)`$, with $`|j_i|\ll_R p^4`$. If more than $`d`$ attained values were mutually separated by more than a sufficiently large fixed $`C_2`$, choose corresponding short coordinate tuples. There is a nontrivial integral dependence on them with coefficient heights $`O_{d,R}(p^{4d})`$ by minors. Use only nonzero coefficients in this dependence. Applying the row of the subsum, the terms after multiplication would have distinct valuations since every coefficient has valuation less than $`C_2`$. Their sum cannot vanish. This bounds the number of mutually separated values, hence all values in question.

For integer $`k\ge1`$ the number of $`j`$ in the window with $`\nu_p(z)\ge b(p)+k`$ is at most

```math
O_{R,d}\big(N(p^{-k}+1/L_{i(p)})\big), \tag{3}
```

where $`i(p)`$ is any index attaining the minimum defining $`b(p)`$. Indeed fixing the other coordinates leaves at most one residue there modulo $`p^k`$. We can therefore require simultaneously

```math
\begin{aligned}
  \nu_p(z)&\le b(p)+J_0\quad(p\mid v),\\
  \sum_{p\mid v}(\nu_p(z)-b(p))_+\log p&\le C_4\log\log X
\end{aligned} \tag{4}
```

at arbitrarily small loss, with large fixed $`J_0,C_4`$.

For the first inequality, the sum of $`p^{-1-J_0}`$ over primes tends to zero as $`J_0\to\infty`$. For $`p\le\log X`$ the other error term $`1/L_{i(p)}`$ is at most $`p^{-4}`$ and tends to zero at each fixed prime. Above $`\log X`$ there are $`O(\log X)`$ prime divisors of $`v`$ and this error is at most $`(\log X)^{-4}`$. For the second inequality truncate the excess at $`J_0`$ and use (2)–(3). The sum of the weighted inverse-length errors is bounded since $`\log v=O(\log X)`$, and

```math
\sum_{p\mid v}\frac{\log p}{p-1}\ll\log\log X
```

by the [prime estimate](../grid-pairs/entropy.md#elementary-prime-estimates-and-fourier-decay) through $`\log X`$ and the trivial bound on the rest. Markov's inequality proves (4).

## 2. A single prime power on an orbit

Fix a small lower bound $`\eta_1>0`$ on $`\|h\|`$. Fix a large $`T_1`$ and require also that no structural lattice vector independent of $`h`$ have length at most $`T_1`$. These conditions cost $`O_K(\eta_1^s)`$ and $`O_{K,R,T_1}(1/q)`$ respectively after the $`N`$ limit, by [the two-line bound](../cusp-pairs/witness.md#2-construction-and-absolute-continuity). Here $`T_1`$ will be chosen independently of $`q`$.

Fix a pair and $`p^a\parallel r`$, $`a>0`$, using $`a`$ locally for the prime exponent. Shift time by $`i/p^a`$ for all $`i\bmod p^a`$. The raw pair hits at distinct centers are invariant. For a fixed possible valuation $`b_1=\nu_p(z)<a`$ write $`u=p^{a-b_1}`$. Let $`\epsilon_1>0`$ be fixed. By the [uniform superlattice estimate](../slope-common/cofactors.md#1-a-uniform-superlattice-bound), taking $`T_1`$ sufficiently large in terms of $`d,R,\eta_1,\epsilon_1`$, if

```math
u>T_1 q C_1, \tag{5}
```

the fraction of this orbit with a retained witness of this valuation is at most $`\epsilon_1`$.

Indeed take any one such starting time if present. Every translated witness with this valuation gives, at the starting time, a point in the ball of radius $`R`$ of the superlattice

```math
\mathcal L(t)+\mathbb Z(0,qN)/u.
```

For each point the horizontal coordinate fixes the index, and its vertical coordinate prescribes at most one shift modulo $`u`$ because the shift order for this structural speed is $`u`$. Thus the fraction is bounded by the number of those points divided by $`u`$. At the starting time the hypotheses of that estimate hold since $`u/(u,j_1,\ldots,j_d)\ge u/C_1>T_1`$. This gives the assertion.

By §1 there are boundedly many possible valuations at this $`p`$, under (4), including those below $`b(p)`$. The total cost at this pair for (5) at any retained valuation is therefore at most a fixed multiple of $`\epsilon_1`$ times the whole raw distinct-center cost. No assertion about preservation of winners by these shifts is needed.

## 3. The product of the prime powers

For a pair violating (1) put $`u_p=(\nu_p(r)-\nu_p(b_*))_+`$. Choose $`p`$ with probabilities $`u_p\log p/\log(r/G_*)`$, which depend only on the labels. At a retained occurrence the probability that the shift order $`p^{(\nu_p(r)-\nu_p(z))_+}`$ exceeds $`T_1 q C_1`$ is at least $`1/2`$ for large $`N`$ at fixed $`q`$, provided $`A`$ was chosen sufficiently large. Indeed the total weight before normalization on primes with $`p^{u_p}\le(T_1 q C_1)^2`$ is bounded in terms of $`T_1,q,C_1`$. For any other selected prime where the order is too small,

```math
(\nu_p(z)-b(p))_+\ge u_p/2.
```

Their total weight is at most $`2C_4\log\log X`$ by (4), while the normalizing logarithm exceeds $`A\log\log X`$.

Sum the orbital estimates with these probabilities. The sum of raw distinct-center costs over the pairs is bounded absolutely. This proves (1) by choosing the preliminary errors small, then $`\epsilon_1`$ small for the finite valuation bound, then $`T_1`$ large and taking the limits in the stated order.

## 4. Two other divisors

We can increase $`A`$ and simultaneously require

```math
P,e\le(\log X)^A. \tag{6}
```

Here $`P`$ is from [the multiplier factorization](../slope-dual/geometry.md#3-displacements-and-common-lifts) and $`e`$ from [the long-coordinate extraction](../slope-dual/long.md#1-a-basis-independent-of-the-multiplier), using any split with at least one long axis. In particular $`C_*`$ in that extraction is fixed for each pair, $`P`$ and $`\theta`$, and $`\log C_*=O(\log X)`$ on the retained choices. If a choice has no retained occurrence it can simply be ignored.

For $`P`$, the average $`\log P`$ over $`1\le D\le 2H`$ is at most $`\sum_{p\mid r}(\log p)/(p-1)\ll\log\log X`$. Keep the asserted restriction on $`P`$ first. For $`e`$, at a given $`P,\theta`$ and prime $`p\le Z`$ dividing $`C_*`$ but prime to $`r`$, the number of eligible $`E\le2H/P`$ with $`p\mid E`$ is at most

```math
\frac{2H}{Pp}\frac{\varphi(r)}r+\tau(r)
```

by inclusion-exclusion, where $`\tau`$ counts divisors. Multiply by $`\log p`$ and sum those primes. The contribution to the bound for the sum of $`\log e`$ from the principal term is $`O((H/P)(\varphi(r)/r)\log\log X)`$ by the same prime estimate. The error is $`O(\tau(r)\log X)=X^{o(1)}`$. Average over the $`r`$ choices of $`\theta`$ and sum over the retained $`P`$. Their reciprocal sum is at most $`r/\varphi(r)`$, and their number is polylogarithmic. After division by $`H=X^{1+o(1)}`$ the error is negligible. Markov's inequality gives (6). The exponent $`A`$ can be fixed independently of the small power cutoff defining the long axes and of $`q`$.
