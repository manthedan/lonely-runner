# A conditional Poisson law for varying denominators

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

## 1. The law

Let $`V`$ consist of at most $`N`$ distinct positive integers. For $`O(N)`$ labels enlarge $`N`$ by a fixed factor and multiply the error intervals by the same factor, which leaves the tests unchanged. Use uniform time $`t`$ modulo one. At each label choose a set of allowed numerators modulo $`v`$, with indicator $`f_v(n)`$ depending only on $`\gcd(n,v)`$. At most one label may be allowed at each rational center. In particular the smallest label at every center may be elected in the entire list or a containing list. Write

```math
Z_v(t)=\sum_{n\in\mathbb Z} f_v(n)\,\mathbf1\{N(vt-n)\in I_v\},
  \qquad X=\sum_{v\in V}Z_v,\qquad m=\mathbb E X.
```

The $`I_v`$ are intervals in $`[-R,R]`$ for fixed $`R`$. They can also be unions of a bounded number of intervals in this range. We allow them to depend on $`\gcd(n,v)`$ too, writing $`I_v`$ for the appropriate choice at $`n`$. Endpoint choices are immaterial.

Take $`G=G_N\le N^C`$ a positive integer for fixed $`C`$ and set $`d_v=G/\gcd(G,v)`$. Suppose

```math
\max_v d_v=N^{o(1)},\qquad
\#\{v\in V:d_v\mid L_N\}=o(N)\quad
\text{for every sequence of integers }1\le L_N=N^{o(1)}. \tag{1}
```

For example, under the additional bound $`v/G\le N^{1+o(1)}`$, the second condition follows if no grid $`g[1,N^{1+o(1)}]`$ contains a positive proportion, by using the grid step $`G/\gcd(G,L_N)`$. The speeds themselves have no height bound in (1).

**Theorem.** There is a divisor $`H`$ of $`G`$ with $`G/H=N^{o(1)}`$ such that

```math
\mathbb E\,d_{\mathrm{TV}}\big(\mathcal L(X\mid Ht\bmod 1),\mathrm{Pois}(m)\big)
  \longrightarrow0. \tag{2}
```

One can take the same $`H`$ for all the admitted tests. The conclusion therefore holds also with $`Gt`$ as observation. In particular, with the internal election and radius $`1/N`$, ordinary avoidance has probability $`e^{-m}+o(1)`$. Here $`m`$ uses the election, and coincident centers must only be counted once.

We give the argument using projections onto the successive prime-power components of $`H`$. It uses the [marked pair estimate](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) and the fact that at each center the total retained weight stays small after projection on a missing prime. A label may depend on many of the same primes as other labels. No sparsity of the graph of all pairs sharing a prime is assumed.

The [shifted argument](shifts.md) proves independence for several rational scales at once. The [marked extension](mixed.md) gives a product upper bound for triples. Two roles may lie near one rational scale, and the third list can then be arbitrary. We explain the resulting [restriction on the proportion of near pairs](pairs.md).

## 2. Choosing the divisor

Write $`h_p=\nu_p(H)`$. We arrange

```math
\begin{aligned}
  &\min_{p\mid H:\,\exists v,\ p^{h_p}\nmid v}p\to\infty,\qquad
    \delta=\max_{p\mid H}\frac{1}{N}\#\{v:p^{h_p}\nmid v\}\to0,\\
  &E_N=\frac1N\sum_{p\mid H}\ \sum_{v:\,p^{h_p}\mid v}
    p^{-(\nu_p(v)-h_p+1)}\to0.
\end{aligned}\tag{3}
```

Use zero for empty sums and maxima, and infinity for an empty minimum. The last condition permits control of the marks even when the phase $`vt\bmod1`$ is unchanged by changing $`t`$ by a multiple of $`1/p^{h_p}`$.

First put $`D=\max(1,\max_v d_v)`$ and choose $`\theta\to0`$ so slowly that $`\log D/\theta=o(\log N)`$. For each $`p\mid G`$ lose the largest exponent $`e`$ with $`p^e\mid d_v`$ on at least $`\theta N`$ labels, or zero if there is no positive such exponent. The logarithm of the lost divisor is at most $`\theta^{-1}\sum_v(\log d_v)/N`$. This gives $`\delta\le\theta`$ after any further losses. Put $`T=\log N`$. For all primes up to $`\theta^{-1/2}`$ lose any additional powers required to absorb the largest exponent in any $`d_v`$. The logarithmic loss is at most $`\theta^{-1/2}\log D=o(T)`$. These small primes then have no phase dependence at all, but residual high powers can still affect the masks.

To get the last estimate in (3) set $`a=1/\sqrt{\log T}`$ and $`z=T^{1-a}`$. For $`p>z`$ dividing $`G`$, the sum of $`1/p`$ tends to zero. Indeed between $`z`$ and $`T`$ this follows from the prime harmonic sum, and beyond $`T`$ there are $`O(T/\log T)`$ such primes by the size of $`G`$. For $`p\le z`$ with remaining exponent at most $`T^{a/2}`$ discard that entire power, at logarithmic cost $`O(z T^{a/2}\log T)=o(T)`$. At a larger remaining exponent $`s`$ choose $`h_p`$ uniformly between $`s-\lfloor s T^{-a/4}\rfloor`$ and $`s`$. The total logarithmic loss here is at most $`T^{-a/4}\log G=o(T)`$. For any fixed $`v`$ the expectation of the summand of $`E_N`$ before normalization, including the divisibility indicator, is at most

```math
\frac{1}{(p-1)T^{a/4}},
```

by summing a geometric series. Summing over these primes costs $`o(1)`$, so some choice works. This gives (3).

Delete the multiples of $`H`$, an $`o(N)`$ set by (1) at $`L_N=G/H`$. Further, no grid $`b[1,C' N]`$ for fixed $`C'`$ contains $`\gg N`$ labels. Indeed writing $`q=G/\gcd(G,b)`$, an index $`j\le C'N`$ on this grid must have $`q/\gcd(q,j)\le D`$. Its possible values of $`j`$ are in at most $`D`$ sets of multiples with steps $`\ge q/D`$, giving at most $`C'ND^2/q`$ possibilities. A positive fraction forces $`q=N^{o(1)}`$, and every such label has $`d_v\mid q`$, contrary to (1).

The [deletion argument](../scale-mass/README.md#2-reduction-to-large-reduced-ratios) therefore leaves a list with

```math
\#\{(v,w):\max(v,w)/\gcd(v,w)\le JN\}=o_J(N^2)
  \qquad\text{for every fixed }J.
```

The argument uses only the cap of one at every center in bounding the deleted mass, so it works with the stated masks and costs $`o(1)`$ in expected hits even at radius $`R/N`$. We never re-elect. Such errors do not change (2), by coupling and the corresponding change in the Poisson means. We retain our notation on the remaining list. The marked pair estimate gives

```math
\mathbb E X^2=m+m^2+o(1). \tag{4}
```

Indeed the off-diagonal tests are intersection lengths as functions of the difference of centers. Use both orientations and divide the length by the shorter of $`1/(Nv),1/(Nw)`$. On scaling the difference by the longer, these tests have bounded support and bounded variation uniformly. For intervals depending on the gcd, use a fixed finite mesh of endpoints after rounding inwards and outwards. Partition each mask on the finitely many resulting interval patterns, using the marked estimate on every pair, then send the mesh size to zero. The means differ by $`O_R(\text{mesh size})`$ with the number of pieces fixed. Different selected centers never coincide, and every $`Z_v`$ is an indicator for large $`N`$.

The deleted counts also have second moments $`o(1)`$. In the [variance bound for reduced centers](../projection-cuts/scales.md) use the enclosing interval $`[-R,R]`$, the original masks, scales $`1/(Nv)`$ and weight bound one at each center. Its total scale mass is the sum of the retained fractions divided by $`N`$, which is $`o(1)`$ on the deleted labels. Thus (4) also holds before deletions. After the Poisson convergence is proved, equality of the limiting second moments gives uniform integrability of $`X^2`$ by taking subsequences with convergent $`m`$.

## 3. Projection estimates

For a divisor $`D'`$ of $`H`$ let $`P_{D'}`$ be conditional expectation given $`D't`$ modulo one, that is, averaging over the subgroup of order $`D'`$. Use the [projected centers](../projection-cuts/projection.md#1-repeated-centers). A row with label $`v`$ has new integer frequency $`b=v/\gcd(v,D')`$ and denominator $`q=D'/\gcd(v,D')`$. The projected centers are $`n/b`$ for integral $`n`$, each with weight at most $`1/q`$, and the new radii are at most $`qR/(Nb)`$. Use real lifts including multiplicities.

We will repeatedly use two bounds.

1. The contribution to the integral of a product of two projected rows from **distinct** projected centers is at most $`4R_1R_2/N^2`$ for radii specified by $`R_1,R_2`$ in the original error coordinates. This is the [noncoincident bound](../digit-avoidance/README.md#3-projected-centers), with weights bounded by those of the raw rows. It applies also to signed displacements of the windows within the indicated bounds.
2. At any one projected center the total weight from the elected rows is at most one. If a prime $`p\mid D'`$ divides $`q`$ for each such row under consideration, the bound is $`1/p`$. Indeed at a projected center $`a/b'`$ in lowest terms, the lifts giving a center of any of these rows have $`b' j+a\equiv0\bmod p`$, with $`p\nmid b'`$, by the same projected center calculation. The original cap is one on each lift. Thus in a product against any other projected count, the contribution of coincident centers is at most this weight bound times the integral of that other count. The estimate is applied on the real line modulo simultaneous translation, so it holds even with long projected intervals.

## 4. The martingale calculation

Write $`H=\prod_{i=1}^k p_i^{h_i}`$ in any order with distinct primes, and $`H_i=\prod_{j>i}p_j^{h_j}`$. Start with $`\mathcal F_0=\sigma(Ht)`$ and reveal successive primary components, giving $`\mathcal F_i=\sigma(H_i t)`$. Write $`P_i`$ for conditional expectation on $`\mathcal F_i`$ in this section. Thus $`P_{i-1}`$ averages $`P_i`$ over translations by the subgroup of order $`p_i^{h_i}`$.

A prime $`p_i`$ is active on $`v`$ if $`p_i^{h_i}\nmid v`$. Assign $`v`$ to the **last** active prime, writing $`A_i`$ for the group, $`X_i=\sum_{v\in A_i}Z_v`$ and $`b_i=|A_i|/N`$. For the empty group take zero throughout. Define

```math
U_i=P_i X_i,\quad Q_i=P_{i-1}X_i,\quad
M_i=U_i-Q_i,\quad M=\sum_i M_i.
```

The $`M_i`$ are orthogonal martingale differences. The crucial assertion is

```math
\left\|\sum_i Q_i-m\right\|_1=o(1),\qquad \sum_i\mathbb E Q_i^2=o(1).
\tag{5}
```

For an inactive prime $`p=p_i`$ at label $`w`$, put $`r=\nu_p(w)-h_i\ge0`$. Translation by $`1/p^{h_i}`$ preserves the phase and changes the numerator by $`w/p^{h_i}`$. It preserves the gcd marks at all other primes. For any such translation or any multiple of it, taking $`t`$ to $`t'`$, we have $`|Z_w(t)-Z_w(t')|\le B_{i,w}(t)+B_{i,w}(t')`$, where

```math
B_{i,w}(t)=\mathbf1\{\|wt/p^{r+1}\|\le R/(Np^{r+1})\}. \tag{6}
```

Indeed if the phase hits the window and neither numerator is divisible by $`p^{r+1}`$, the two valuations coincide since the numerators agree modulo $`p^r`$. The sum of the expectations of (6) over all inactive incidences is at most $`2R E_N=o(1)`$.

After assigning $`v`$ to $`A_i`$, all primes still unrevealed at stage $`i`$ are inactive on it. An independent uniform resampling of those components can be performed one prime at a time. Each intermediate time is uniform, and gains and losses have equal expectations. By the triangle inequality and conditional averaging,

```math
\sum_i\sum_{v\in A_i}\mathbb E|Z_v-P_i Z_v|=o(1). \tag{7}
```

At distinct actual centers, pairs inside a group cost $`O_R(b_i^2)`$ in total by §3 at the identity projection. As $`\sum_i b_i^2\le\delta`$, this gives

```math
\sum_i\mathbb E X_i(X_i-1)=o(1),\qquad \sum_i\mathbb E U_i^2=m+o(1).
```

For the second assertion use contraction for the upper bound and $`(P_iZ_v)^2\ge Z_v-2|Z_v-P_i Z_v|`$ on each diagonal for the lower bound. At the previous projection the group shares the active prime $`p_i`$. Thus

```math
\mathbb E Q_i^2\ll_R b_i^2+b_i/p_i.
```

This proves the second assertion of (5) by (3), and gives $`\mathbb E M^2=m+o(1)`$.

We next show $`\mathbb E[MX]\ge m-o(1)`$. The contribution from matching groups is $`\sum_i\mathbb E[M_i X_i]=\mathbb E M^2`$. In $`\mathbb E[M_i(X-X_i)]`$ first take all other labels where $`p_i`$ is active, with count $`Y_i`$. Dropping the nonnegative term and using §3 again gives

```math
\mathbb E[M_iY_i]\ge-\mathbb E[Q_i P_{i-1}Y_i]
  \ge-C_R b_i(\delta+1/p_i).
```

For the inactive labels (6) gives

```math
\mathbb E[M_i Z_w]=\mathbb E[U_i(P_i Z_w-P_{i-1}Z_w)]
  \ge-\mathbb E[U_i P_i B_{i,w}]-\mathbb E[Q_iP_{i-1}B_{i,w}].
```

Each of the two costs is at most

```math
\frac{4R^2 b_i}{Np^{r+1}}+\frac{2R}{Np^{r+1}},
```

using the two bounds of §3 at the corresponding projection, and regarding (6) as a raw hit on the integer speed $`w/p^{r+1}`$. Thus the cost summed over all inactive incidences is $`o(1)`$, as is the sum for active labels. This proves the lower bound.

Combining with (4) gives $`\|X-m-M\|_2=o(1)`$. By (7), $`\|X-\sum_i U_i\|_1=o(1)`$. Subtraction proves the first assertion of (5).

## 5. The conditional law

Put $`D_i=P_i\mathbf1_{\{X_i\ge1\}}`$ and $`a_i=P_{i-1}D_i`$. We have $`0\le D_i\le1`$, $`\sum_i\mathbb E|D_i-X_i|=o(1)`$ by (7) and the negligible factorial pairs inside groups, and

```math
\sum_i a_i=m+o_{L^1}(1),\qquad \sum_i\mathbb E a_i^2=o(1)
```

by (5) and $`a_i\le Q_i`$.

Fix $`0<z<1`$ and put $`\lambda=1-z`$. The product $`\prod_i(1-\lambda D_i)`$ differs from $`z^X`$ by $`o(1)`$ in mean absolute value, by telescoping against the group indicators and discarding the event of a multiple hit in one group. Stop just before the first step at which either $`a_i>1/2`$ or $`\sum_{j\le i}a_j>m+1`$. These are predictable conditions and the probability of stopping early tends to zero. On the used steps,

```math
\prod_i\frac{1-\lambda D_i}{1-\lambda a_i}
```

is a martingale product of conditional mean one given $`\mathcal F_0`$, bounded by $`\exp(2(m+1))`$. Its denominator product tends in mean absolute difference to $`\exp(-\lambda m)`$ by the two estimates on the $`a_i`$. Therefore

```math
\|\mathbb E[z^X\mid\mathcal F_0]-\exp((z-1)m)\|_1\to0.
```

This proves (2). Indeed on any subsequence take a further one with $`m`$ convergent and almost sure convergence of conditional generating functions on rational $`z\in(0,1)`$, realizing the random laws on a common probability space. Every pointwise subsequential limit of conditional masses then has the indicated Poisson generating function, by the geometric tail bound for $`z<1`$. Its coefficients give the full limiting probability mass one, so convergence holds in total variation. Bounded convergence finishes the proof.

## 6. Related conclusions and checks

The [fixed-period extension](levels.md) retains residues of the numerator of the reduced center fraction. The [pair analysis](close.md) includes a fixed-residue marked pair estimate under the condition that a vanishing proportion of pairs have height at most $`JN`$, separately for every fixed $`J`$. It also shows how to apply the mixed theorem when one observed list has no denominator restriction. In [the application to almost covers](pairs.md), if a polynomial-height list has no grid of length $`N^{1+o(1)}`$ capturing a positive proportion, fewer than $`0.295N^2`$ ordered pairs can have reduced height $`N^{1+o(1)}`$ for large $`N`$. This leaves open the occurrence of such a grid in general.

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_groups.py
python3 -IB check_classes.py
```

The [orbit checks](check_groups.py) use 383,040 time cells and 14,328 prime steps, including masks without monotonicity. They test the martingale decompositions, the active and inactive contributions and the projection bounds. The [scale and mark checks](check_classes.py) include 172,704 transfers of reduced numerator residues, 162 distributions of shift differences, 72 subgroup inequalities and the rational bounds in the application. These finite tests concern the calculations used in the proofs.
