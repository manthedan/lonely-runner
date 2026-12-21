# Common factors on divisibility triangles

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We study triangle counts in limiting laws of visits to intervals of radius $`R/N`$. We prove two necessary conditions for an almost cover with a divisibility frequency. The pair determinants of every limiting triangle share an unbounded common divisor. The limiting mean number of triangles is exactly quadratic in $`R`$, with positive coefficient. Consequently at large fixed radii, excesses of order $`R`$ above the mean have probability of order $`1/R`$.

## Assumptions

Take $`V_N`$ of at most $`N`$ distinct positive integer speeds. Use the [divisibility panel hypotheses](../divisibility-panels/README.md) with some fixed $`a\in(0,1)`$, including both single and pair conditions. In addition assume the large-pair condition

```math
\#\{(v,w):\max(v,w)/(v,w)\le J N\}=o_J(N^2)\qquad(J>0\text{ fixed}).
```

There is no upper height restriction. We do not require almost coverage. For application to almost covers the large-pair condition follows after [pruning labels of negligible total original winning mass and electing again](../divisibility-panels/README.md#3-deducing-the-theorem). At each rational center elect the least speed, and count its intervals at any fixed radius $`R/N`$ as in Divisibility panels.

Call an ordered triple of elected hits at different centers a triangle if its panel probability satisfies

```math
d(\{v_1,v_2,v_3\})>(a^2+a^3)/2.
```

All numerators use a common real lift of time. Write

```math
D_{ij}=\frac{|v_i n_j-v_j n_i|}{(v_i,v_j)},\qquad
k=\gcd(D_{12},D_{13},D_{23}).
```

These integers are positive.

**Theorem 1.** For every fixed positive integer $`K`$, the probability that there is a triangle with $`k\le K`$ tends to zero.

By the [common-factor dichotomy](../common-factors/limits.md), this places all these triangles on the common-frequency-one side. The proof below is independent of that dichotomy.

[Theorem 2](scaling.md) deduces the exact quadratic formula for the mean number of limiting triangles from Theorem 1 and the dichotomy. For almost covers [the capped one-displacement bound](../divisibility-panels/README.md#3-deducing-the-theorem) gives $`\mathbb E\Theta_1\ge 8/17`$ in any limit including radius one, where $`\Theta_1`$ counts ordered triangles. Indeed the capped third moment passes to the limit by uniform integrability of squares and is bounded above by the true third factorial moment there. The latter is the cube of the limiting mean plus $`\mathbb E\Theta_1`$. The lower probability bound of Theorem 2 is then of the indicated order, by the matching upper bound from the variance.

The results leave open almost coverage at a single frequency such as $`1/3`$ and the general [single-grid question](../mixed-subcover/README.md).

## 1. Deterministic cuts on a dependent triple

The limit statements in [Divisibility panels, Rank](../divisibility-panels/rank.md) allow arbitrary bounded marks on the labels alongside the original panel probabilities. We recall one detail about colors. Given any deterministic sublist $`U`$, let $`X_U`$ count the elected hits of labels from $`U`$ in the full election. Pass to a limiting configuration recording this sublist membership with both mean counts converging to $`m_U,m_{U^c}`$. For $`S`$ an ordered pair of distinct hits in $`U`$, the expected number of extensions $`y`$ in $`U^c`$ with
$`d(S+y)<d(S)`$ is $`m_{U^c}`$ in the pair-weighted average. In other words the integrated number is $`m_{U^c}\mathbb E(X_U)_2`$. Indeed apply the projection identity (5) there with outside summands restricted to $`U^c`$. The conditional mean computation is unchanged, since one can restrict the projection theorem and the panel concentration estimate to that sublist. Thus (6) there holds with the extension summed only on $`U^c`$, and $`m`$ replaced by $`m_{U^c}`$. Divide the tuple weight by $`d(S)^s`$ as in (7) and send $`s\to\infty`$.

Now let $`G=G_N`$ be **one deterministic integer**, with
$`\sum_{p\mid G}1/p=o(1)`$ over its prime divisors. Take $`U`$ the multiples of $`G`$ among the labels. The same projection theorem gives

```math
\mathbb E (X_U)_2 X_{U^c}
  =m_{U^c}\mathbb E (X_U)_2
```

in the limiting count law. Indeed one can test any bounded function of $`X_U`$ against $`X_{U^c}`$, removing the primes of $`G`$ in the inside election masks at negligible cost as in (5) there. Pass first with truncated inside counts, using uniform integrability of the outside counts, then take monotone limits. The two displayed expectations are therefore exhausted by the independent extensions above. Since a dependent extension is exactly a limiting triangle, with the finite threshold test almost surely continuous in the limit, we conclude

```math
\Pr(\text{some triangle has exactly two labels divisible by }G)=o(1).
\tag{1}
```

This argument on any convergent subsequence gives (1) on the whole sequence.

For any prime sequence $`p=p_N\to\infty`$, the probability of a triangle with a **unique** minimum of $`\nu_p(v_i)`$ is consequently $`o(1)`$. To see this, for fixed $`\epsilon>0`$ partition the levels in increasing order into $`O(1/\epsilon)`$ successive blocks, each a singleton or carrying at most $`2\epsilon N`$ labels. One may keep as singletons the levels having more than $`\epsilon N`$ labels and greedily group the rest. If the smallest and second smallest levels are in different blocks use (1) at the corresponding threshold power of $`p`$. Otherwise this is a pair in the same small block, costing altogether $`O_R(\epsilon)`$ by the distinct-center bound $`4R^2/N^2`$ per label pair. Send $`\epsilon\to0`$. In particular if $`b_N(p)`$ denotes this bad probability, then

```math
\lim_{A\to\infty}\limsup_N \sup_{p\ge A} b_N(p)=0. \tag{2}
```

## 2. A choice of multipliers

Suppose the theorem fails on a subsequence. For some fixed $`K`$ we may select just one ordered source triangle with $`k\le K`$ whenever possible on an event of probability bounded below by a positive constant. We may require

```math
|d(\{v_i\})-a|,\ |d(\{v_i,v_j\})-a^2|,\
|d(\{v_1,v_2,v_3\})-a^2|\le\epsilon_0 \tag{3}
```

for a sufficiently small fixed $`\epsilon_0=\epsilon_0(a)>0`$, by the limiting rank theorem; here and throughout take different indices for the pair inequalities.

Take a large integer $`H`$ and the finite prime block

```math
\mathcal P=\{p:\sqrt H\le\log\log p<\sqrt H+H\},\qquad
\sum_{p\in\mathcal P}1/p=H+o(1).
```

First let $`N`$ tend to infinity at fixed $`H`$. Use $`\omega`$ for the number of distinct prime factors in this block. Fix a sufficiently small constant $`\epsilon>0`$ to be chosen in §4.

We may assume

```math
(1-\epsilon)H\le \omega(D_{ij})\le 2H \tag{4}
```

on all three pairs. Indeed for a given pair of labels let $`B=\max(v_i,v_j)/(N(v_i,v_j))`$. Each nonzero $`D_{ij}\le 2RB`$ costs $`O_R(1/(N^2 B))`$ by [the fixed determinant count](../divisibility-panels/transport.md#3-summing-over-primes). For $`B`$ large enough depending on the fixed block, the count of prime factors of a uniform integer up to $`2RB`$ has mean $`H+O(1)`$ and variance $`O(H)`$ by counting multiples of one or two distinct primes. Smaller $`B`$ cost $`o(1)`$ in total by the large-pair assumption. Summing the exceptions proves (4) at cost $`O_R(1/(\epsilon^2 H))+o(1)`$.

By (2) and Markov, discard also the source configurations where a unique minimum occurs for a total reciprocal weight over $`\epsilon H`$. For fixed $`H`$ restrict each prime's minimum when tied to one of a bounded number of values, possibly depending on $`N`$. Indeed the event of a tie at a level containing fewer than $`\delta N`$ labels costs $`O_R(\delta)`$ per prime by the same distinct-center pair bound. Take $`\delta`$ sufficiently small depending on this finite block and the original positive source probability. After these changes the remaining source still has positive probability bounded below uniformly in large $`H`$ and sufficiently large $`N`$.

At each remaining source choose a position $`z`$ of the triple attaining a tied minimum for a reciprocal sum of primes of weight at least $`\frac23(1-2\epsilon)H`$. This is possible by summing the weights over the three positions. Denote the other two ordered positions by $`i,j`$. Exclude the primes dividing $`D_{ij}`$, of negligible reciprocal weight by (4). The remaining eligible sum is at least $`bH`$ where $`b=2/3-2\epsilon`$.

Use as multipliers $`d`$ all products of exactly $`2H`$ distinct eligible primes. Then pointwise

```math
\sum_{\text{eligible }d}\frac1d
  \ge (1-o(1))\frac{(bH)^{2H}}{(2H)!}. \tag{5}
```

Indeed the chance of a repeated prime among $`2H`$ choices with probabilities proportional to reciprocals is $`o(1)`$ by the lower endpoint of the block. All possible $`d`$ lie in a family of at most $`\exp(H+o(H))`$ dyadic intervals, since
$`\log d\le2H\exp(\sqrt H+H)`$.

## 3. Cost of all lifts in one dyadic interval

For $`T\le d<2T`$, lift each contributing source to radius $`2TR`$ by

```math
t'=dt+j_0/G\bmod1,\qquad
G=\prod_{p\mid d}p^{\nu_p(v_z)},\qquad
j_0\text{ uniform modulo }G.
```

The integer $`G`$ divides all three labels since $`z`$ attains the minimum for these primes. Numerators become $`n'_l=d n_l+j_0 v_l/G`$, up to the common correction for reducing time modulo one. The pair determinants and their gcd are all multiplied by $`d`$, with centers still distinct. Off the primes of $`d`$, the electing gcd of $`z`$ is unchanged. At any prime $`p\mid d`$ also dividing $`v_z`$, the new numerator is a unit unless $`j_0=0\bmod p`$. Thus by monotonicity of election the new $`z`$ is a winner with probability $`1-o(1)`$ uniformly in $`d`$, where the error is at most $`2H/\min\mathcal P`$. We do **not** test election on $`i,j`$ at the target. We have

```math
\omega(D'_{ij})\ge(3-\epsilon)H. \tag{6}
```

At the target discard times where two elected hits have joint panel probability differing from $`a^2`$ by more than $`\epsilon_0`$, or an elected hit has its single probability differing from $`a`$ by more than $`\epsilon_0`$. This costs $`o_N(1)`$ in transported mass, at fixed $`H`$. Indeed the target event has measure $`o_N(1)`$ by the one- and two-label assumptions and the fixed-radius pair bound, and for each $`d`$ there are only boundedly many choices of $`G`$ by §2. With $`d,G`$ fixed the full lift of uniform time is uniform. We transport at most one ordered source triple per time per multiplier, so no integrability of raw hit products in the target is needed.

At a remaining target and a fixed ordered raw pair $`i,j`$ there are $`O_a(1)`$ eligible winning choices for $`z`$. To see this, for one panel draw let $`A_l`$ be the indicator of the panel event on label $`v_l`$. Each $`A_z-\mathbb E A_z`$ has inner product at least $`a^2(1-a)/2`$ with $`A_iA_j`$ by (3) and a sufficiently small choice of $`\epsilon_0`$. Different such centered indicators have cross inner product at most $`3\epsilon_0`$ in absolute value. Squaring the inner product with the sum of $`M`$ such centered indicators gives

```math
M^2 a^4(1-a)^2/4\le M+3\epsilon_0 M^2,
```

as asserted.

For each such target triple there are at most $`K`$ possible $`d`$ since $`k'=dk`$ with $`1\le k\le K`$. At a fixed $`d`$ the label $`v_z`$ specifies $`G`$. In the inverse lifts with

```math
t=(t'+r/G)/d\bmod1,\qquad
r\bmod dG,\quad j_0=-r\bmod G,
```

one needs $`d\mid n'_z+r v_z/G`$. Exactly $`1/d`$ of the lifts qualify as $`(d,v_z/G)=1`$. They have density $`1/(dG)`$ each before the test. Thus each target raw pair receives density at most $`O_a(K/T)`$ after summing over $`d`$ in the dyadic interval.

## 4. Comparison

By the same fixed determinant count as in (4), the expected number of ordered target raw pairs satisfying (6) is at most

```math
O_R(T^2)\exp\big((2-(3-\epsilon)\log3)H+o(H)\big).
```

Indeed for all $`B'>0`$ one has

```math
\sum_{1\le n\le B'}3^{\omega(n)}
  \le B'\prod_{p\in\mathcal P}(1+2/p)\le B'\exp(2H+o(1))
```

by expanding in squarefree divisors. Here each pair has $`B'=4TR B`$ with $`B`$ as in §2, and each nonzero determinant costs $`O_R(T/(N^2 B))`$.

Consequently the upper limit of the total transported harmonic mass in this dyadic interval, multiplying each push by $`1/d`$, is

```math
O_{a,K,R}(1)\exp\big((2-(3-\epsilon)\log3)H+o(H)\big).
```

Sum over the dyadic intervals from §2. By (5), the positive source probability and Stirling's formula, the resulting exponential rates must satisfy

```math
2+2\log(b/2)\le3-(3-\epsilon)\log3.
```

At $`\epsilon=0`$ the left side minus the right side is $`\log3-1>0`$. Choosing $`\epsilon`$ sufficiently small gives a contradiction. All choices of the finite prime block, multipliers and radius precede the upper limit in $`N`$. This proves Theorem 1.

## 5. A direct lower bound on the number of shared primes

The proof also gives some information on the common primes directly. With $`\omega`$ from §2,

```math
\lim_{H\to\infty}\limsup_{N\to\infty}
\Pr\big(\text{there is a triangle with }\omega(k)\le H/1000\big)=0.
```

To see this, suppose there are arbitrarily large $`H`$ where the inner upper limit is bounded below by a positive constant. Use this new condition on the selected triangle throughout §§2–4. At a target triple, $`\omega(k')\le 2H+\lfloor H/1000\rfloor`$. Thus the number of possible $`d`$ on that triple is bounded by

```math
\binom{2H+\lfloor H/1000\rfloor}{2H}
  \le \exp\left(\frac{1+\log 2001}{1000}H\right).
```

Here use $`\binom nr\le(en/r)^r`$ with $`r=\lfloor H/1000\rfloor`$ and monotonicity of $`x\log(e(2H+x)/x)`$ for positive $`x`$. This replaces $`K`$ in the upper bound. Take $`\epsilon=1/1000`$ in §§2–4. The remaining gap

```math
2+2\log(b/2)-3+(3-\epsilon)\log3-\frac{1+\log 2001}{1000}
```

is still positive, as follows for example by $`\log 3>1.09`$, $`\log 3<2`$, $`\log 2001<8`$ and $`\log(1-3/1000)>-4/1000`$. This proves the direct bound.

## 6. Finite checks

Run [the exact checks](check_lifts.py) with Python 3.10 or later and assertions enabled. They test the inverse densities, determinant changes, digit conditions, the completion argument on finite vector spaces and the exponential margin of §5. The asymptotic proof is independent of their range.
