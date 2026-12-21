# From common divisibility of pairs to a positive fraction on one grid

[Main results and proof index](README.md)

The argument uses only distributions on triples of positive integers. The input from covering is an estimate for particular rectangles, given in §6. The proof allows different speed lists in the three roles.

## 1. Hypotheses

Fix $`C\ge1`$, $`K\ge1`$ and $`b\ge1`$. Each list $`V_i\subset [1,N^C]`$ has at most $`KN`$ distinct positive integers. Suppose a probability law on $`(X_1,X_2,X_3)\in V_1\times V_2\times V_3`$ satisfies

```math
\Pr(X_i=x,X_j=y)\le K/N^2\quad(i\ne j),\qquad
  \frac{\max_i X_i}{\gcd(X_1,X_2,X_3)}\le N^{b+o(1)}.
\tag{1}
```

The latter bound holds throughout its support. Use a positive integer $`M_N`$ such that

```math
(\log\log N)\log M_N=o(\log N).
```

For every positive integer $`G\le N^{2C}`$ write $`G^-=G/\gcd(G,M_N)`$. Suppose for every permutation $`i,j,k`$ of $`1,2,3`$ we have

```math
\sup_{G\le N^{2C}}
\Pr(G^-\nmid X_i,\ G\mid X_j,\ G\mid X_k)=o(1).
\tag{2}
```

Here and below both the laws and the lists may vary with $`N`$.

**Theorem.** For every fixed $`\epsilon>0`$, and in each role separately, there is a positive integer $`g`$ such that

```math
|V_i\cap g[1,N^{2b-1+\epsilon}]|\gg N.
\tag{3}
```

The constant may depend on all the fixed parameters. In fact the event in (3) has probability bounded away from zero under the marginal law.

The proof separates frequent prime powers from those that cannot contribute appreciably to the expected log gcd. In a suitable cell the three tests of divisibility by a given integer nearly factor in pairs. Condition (2) forces a common divisibility frequency on significant shared powers. This frequency is either at most $`1/2`$ up to a small error, or close to one. We impose the latter powers simultaneously. The factor two in (3) comes from doubling the remaining common logarithmic weight. Since each marginal needs order $`N`$ different labels, at least one unit in exponent has to come from outside the frequent powers.

## 2. A partition enforcing most of the highly frequent powers

Write $`w_q=\log p/\log N`$ for every prime power $`q=p^a`$ with $`a\ge1`$, so that

```math
\sum_{q\mid x} w_q=\log_N x.
```

Fix a sufficiently small constant $`0<h<1/100`$ and start with any partition into at most $`m`$ cells. All conditional probabilities below concern a current cell with positive probability. A violation is an integer $`G\le N^{2C}`$ and a permutation $`i,j,k`$ with

```math
\begin{aligned}
  U&=1_{\{G\nmid X_i\}},\qquad h\le u=\Pr(U=1)\le 2h,\\
  \Pr(G\nmid X_j),\Pr(G\nmid X_k)&\le 2h,\qquad
    \Pr(U=1,\ G\mid X_j,\ G\mid X_k)\le h^2.
\end{aligned}
```

On finding a violation, split this cell by $`U`$. A bounded number of rounds, splitting every violating cell once per round, leaves violating cells of total probability at most $`1/8`$. The final number of cells is bounded by $`L(m,h,K)`$ uniformly in $`N`$.

To prove this use natural logarithms, with potential in each cell the sum of the three pairwise mutual informations under its conditional law. The initial potential averaged over cells is at most $`3\log(K^3)+3\log m`$. Indeed (1) gives unconditional pair entropy at least $`2\log N-\log K`$, and each individual entropy is at most $`\log(KN)`$. Conditioning on a cell index increases a mutual information by at most the entropy of the index. In a split the drop from the old cell to the weighted average of its children is

```math
2I(U;X_j)+2I(U;X_k)-I(U;(X_j,X_k)).
```

This follows from the entropy identities and $`U`$ being determined by $`X_i`$. For example, the pair $`j,k`$ contributes $`I(U;X_j)+I(U;X_k)-I(U;(X_j,X_k))`$.

Put $`v_l=\Pr(G\nmid X_l\mid U=1)`$ for $`l=j,k`$. Then $`v_j+v_k\ge1-h`$. Conditioning on a binary bit and using nonnegativity of relative entropy,

```math
I(U;X_l)\ge I(U;1_{\{G\nmid X_l\}})
  \ge u\left(v_l\log(1/(2h))-\log 2\right).
```

Indeed use just the relative entropy term at $`U=1`$, bounding a binary entropy by $`\log 2`$. The last information in the drop is at most $`H(U)\le u\log(e/h)`$. Thus the drop is at least $`u`$ for $`h`$ sufficiently small. Every round with violating mass greater than $`1/8`$ lowers the average potential by at least $`h/8`$. The nonnegative potential proves the partition claim.

We can discard a further mass at most $`1/8`$ to ensure a uniform positive lower bound on the probabilities of the remaining nonviolating cells. We now work on any one of these. A prime power is called highly frequent in this cell when its divisibility probability on **each** coordinate is at least $`1-h/2`$. Let $`Q`$ be the least common multiple of all such powers, taking $`Q=1`$ if there are none. Its powers together have weight at most $`C/(1-h/2)`$ by the first display, so $`Q\le N^{2C}`$. There is a divisor $`g`$ of $`Q`$ with

```math
\log_N(Q/g)=o(1),\qquad
\Pr(g\nmid X_i)< h\quad(i=1,2,3). \tag{4}
```

We give the argument including the possible softening by $`M_N`$.

Choose integers $`J\to\infty`$ sufficiently slowly that $`\log\log N=o(J)`$ and $`J\log M_N=o(\log N)`$. Let $`Q_s=Q/\gcd(Q,M_N^s)`$ for $`0\le s\le J`$. We will compare successive levels in an ordering of the primes as in [simultaneous divisibility](../fixed-height/simultaneous.md). A failure is a prime at which the valuation of a label falls short of the required valuation. For each fixed label, and a uniform random ordering of the primes of $`Q`$, the first failure changes in expectation $`O(1+\log\log N)`$ times as $`s`$ increases, counting no failure as a separate value. Indeed each prime fails up to a specified lifetime, possibly infinite. Every change consumes a strict record lifetime among the primes in that order. The expected number of strict records is at most the harmonic sum up to the number of primes, which is $`O(\log N)`$. Average also over the labels under the cell law and all three roles. Some ordering and some $`s<J`$ therefore make the first failure unchanged at $`s,s+1`$ except on a conditional probability $`o(1)`$ for each role.

If a prefix of that ordering gives failure probability at least $`h`$ at level $`s`$ in some role, stop at the first such prefix. Take $`G`$ to be its part of $`Q_s`$. Each failure probability is at most $`3h/2`$ since the last prime alone costs at most $`h/2`$. The level $`s+1`$ divisor on this prefix is $`G^-`$. Failure at $`G`$ implies failure at $`G^-`$ except on the negligible first-failure event. By (2), which holds also within the bounded-mass cell by nonnegativity, the probability of failure only in the chosen role is $`o(1)`$. Thus for large $`N`$ the prefix is a violation, contrary to construction. This proves (4) with $`g=Q_s`$.

## 3. Making the divisibility tests accurate in pairs

Fix $`0<\tau<1`$. For any finite set $`\mathcal P`$ of prime powers, a starting partition in §2 can be chosen with a bounded number of cells so that the resulting refinement $`\mathcal R`$ has

```math
\sum_{R\in\mathcal R}\Pr(R)\sum_{q\in\mathcal P} w_q
  \left|\Pr_R(q\mid X_i,\ q\mid X_j)
  -\Pr_R(q\mid X_i)\Pr_R(q\mid X_j)\right|\le\tau
  \quad(i\ne j), \tag{5}
```

where $`\Pr_R`$ denotes conditional probability in $`R`$. All bounds on numbers of cells may depend on $`C,K,h,\tau`$. The estimate holds for **any** refinement with the number of cells allowed in §2. We show this because conditioning on a bit of the third label can introduce additional correlation in a pair.

Give each list $`V_i`$ the uniform probability measure $`\nu_i`$ and consider the map

```math
A_i(x)=(\sqrt{w_q}\,1_{\{q\mid x\}})_{q\in\mathcal P}
```

into Euclidean space. Its norm is at most $`\sqrt C`$. All one- and two-label laws are bounded by $`K^3`$ times the respective uniform or product measures. A partition $`\mathcal Q_i`$ of the list gives the approximation $`A_i^{\mathcal Q}`$ by averaging on each part in $`\nu_i`$. Use energy $`\sum_i\int\|A_i^{\mathcal Q}\|^2d\nu_i\le3C`$.

Given a starting list partition and any $`\theta>0`$, there is a refinement $`\mathcal Q'_i`$ with a bounded increase in the number of parts such that $`r_i=A_i-A_i^{\mathcal Q'}`$ satisfies

```math
\int|\langle r_i(x),z\rangle|^2\,d\nu_i(x)
  \le\theta\|z\|^2\quad\text{for every }z.
```

If this fails choose a violating unit vector and refine by intervals of length at most $`\sqrt{\theta/2}`$ for its inner product with $`A_i`$. This scalar lies in $`[-\sqrt C,\sqrt C]`$. By orthogonality of averaging, the improvement in squared approximation error is greater than $`\theta/2`$ on this one projection alone. Thus a bounded number of refinements suffices.

Start with the trivial three list partitions. At a step with $`m`$ cells in their product, perform this refinement on each list with $`\theta`$ sufficiently small in terms of $`L(m,h,K),C,K,\tau`$. If the total energy increases by more than $`\sigma`$ for a fixed small $`\sigma=\sigma(C,K,\tau)>0`$, repeat from the refined lists. After boundedly many steps we have a coarse product partition with $`m`$ cells and its fine refinement with

```math
\sum_i\int\|a_i\|^2d\nu_i\le\sigma,
  \qquad a_i=A_i^{\mathcal Q'}-A_i^{\mathcal Q}.
```

The coarse product is used as the starting partition in §2.

To verify (5) on the final cells, let $`D_R`$ be a diagonal matrix of signs chosen in each cell. The left side of (5) is the maximum over these choices of

```math
\sum_R\Pr(R)\big(
\mathbb E_R\langle A_i,D_R A_j\rangle-
  \langle\mathbb E_R A_i,D_R\mathbb E_R A_j\rangle\big).
```

The coarse averages are constant within each $`R`$ and may be subtracted. In the remaining expression write $`A_i-A_i^{\mathcal Q}=r_i+a_i`$. Terms involving some $`a_i`$ or $`a_j`$ contribute $`O_{C,K}(\sqrt{\sigma})`$ by Cauchy and the one-label bound. For fixed $`R`$ the absolute value of the unconditioned first term with indicator $`1_R`$ and the two residuals is at most

```math
K^3\iint|\langle r_i(x),D_R r_j(y)\rangle|\,d\nu_i(x)d\nu_j(y)
  \le 2K^3\sqrt{C\theta}.
```

For the product of means, $`\|\mathbb E[1_R r_i]\|\le K^3\sqrt\theta`$ by testing every unit vector, and $`\|\mathbb E_R r_j\|\le2\sqrt C`$. Summing these estimates costs at most the specified bound $`L(m,h,K)`$ times their sum. Choosing $`\sigma`$, then the function $`\theta=\theta(m)`$, proves (5). In particular this argument requires no uniform lower bound on the size of each individual list before it starts.

## 4. Comparing logarithmic weights

Fix a small $`\kappa>0`$. Use $`\mathcal P`$ consisting of all prime powers dividing at least $`\kappa N`$ labels on the three lists together, counting appearances on different lists separately. It contains all lower powers of every prime in it. Its total weight is at most $`3KC/\kappa`$, so the common multiple $`P`$ formed by taking the largest such power at each prime is polynomially bounded. A highly frequent power in a given cell need not belong to $`\mathcal P`$. We will use the whole $`g`$ in (4) but count residual frequent powers using only $`\mathcal P`$.

For each pair,

```math
\mathbb E\sum_{q\notin\mathcal P,\ q\mid X_i,\ q\mid X_j}w_q
  \le K^2 C\kappa. \tag{6}
```

Indeed for fixed $`x\in V_i`$ each indicated power divides fewer than $`\kappa N`$ possible $`y\in V_j`$. Use (1), sum the weights at $`x`$ and sum over $`x`$. Also, except on a set of probability $`o(1)`$,

```math
X_i/\gcd(X_i,P)\ \ge N^{1-\epsilon'}
  \qquad(i=1,2,3) \tag{7}
```

for any fixed $`\epsilon'>0`$. There are only $`N^{o(1)}`$ divisors of $`P`$, so the violating labels number $`N^{1-\epsilon'+o(1)}`$. The one-label mass bound gives (7). It remains true with any fixed finite number of additional polynomially bounded factors in $`P`$.

Use §§2–3 and keep the nonviolating cells with probability bounded below as in §2. They have total probability at least $`3/4`$. In each retained cell $`R`$ let $`g_R`$ be given by (4). We claim that for every fixed $`\epsilon'>0`$, on choosing $`\tau`$ small enough in terms of $`\epsilon',C,K,h,\kappa`$, eventually

```math
\sum_R\Pr(R)\sum_{\substack{q\in\mathcal P\\q\nmid g_R}}
w_q\left(2\Pr_R(q\mid X_i,\ q\mid X_j)-\Pr_R(q\mid X_i)\right)
  \le\epsilon'. \tag{8}
```

The sum here and below ranges over retained cells only.

First discard the powers dividing $`Q`$ of §2 but not $`g_R`$. They have total weight $`o(1)`$ per cell. For the others use the three bits $`1_{\{q\mid X_l\}}`$ in the cell. Some bit has mean below $`1-h/2`$. The total probability of exactly two successes has weighted sum $`o(1)`$ over all tested $`q`$ and retained cells. In fact for powers $`q\le N^C`$ use (2) with $`G=q`$, of aggregate cost $`o(1)`$ since the total weight in $`\mathcal P`$ is bounded. The remaining error for each role is the event $`q^-\mid X_l`$ and $`q\nmid X_l`$, whose sum of weights at any fixed label is at most $`\log_N M_N=o(1)`$. All tested powers satisfy $`q\le N^C`$.

For any law of three bits with exact pairwise independence and zero probability of exactly two successes, their means $`a_1,a_2,a_3`$ satisfy

```math
a_1a_2=a_1a_3=a_2a_3=\Pr(\text{all three succeed}).
```

If positive they all equal $`a`$, say. The probability of no successes is $`(1-a)(1-2a)`$, so $`a\le1/2`$ or $`a=1`$. Thus if some mean is at most $`1-h/2`$, twice any joint success probability is at most either of the corresponding means, including when all joint probabilities vanish. By compactness of the simplex, this last conclusion holds with arbitrary positive additive error when the three pair discrepancies and the probability of exactly two successes are sufficiently small. Bound the exceptional weight by (5) and the preceding $`o(1)`$ estimate divided by that tolerance. This gives (8) since $`\mathcal P`$ has bounded total weight.

## 5. The grid

For any retained cell $`R`$ set

```math
L_i=\log_N(X_i/\gcd(X_i,g_R)),\qquad
F_i=\sum_{\substack{q\mid X_i,\ q\in\mathcal P\\q\nmid g_R}}w_q,\qquad
C_{ij}=\sum_{\substack{q\mid X_i,\ q\mid X_j\\q\nmid g_R}}w_q.
```

These variables include only powers above the corresponding valuations of $`g_R`$. Pointwise $`L_i-C_{ij}\le\log_N(X_i/\gcd(X_i,X_j))\le b+o(1)`$ by (1). Moreover $`L_i-F_i=\log_N(X_i/\gcd(X_i,\operatorname{lcm}(P,g_R)))\ge1-\epsilon'`$ outside a set of probability $`o(1)`$ by (7). This uses only a bounded number of cells. Write $`a=\sum_R\Pr(R)\ge3/4`$.

Use (6) and (8) to obtain

```math
\begin{aligned}
  2\sum_R\Pr(R)\mathbb E_R C_{ij}
  &\le \sum_R\Pr(R)\mathbb E_R F_i + 2K^2 C\kappa+\epsilon',\\
  \sum_R\Pr(R)\mathbb E_R L_i
  &\le a(2b-1+\epsilon') +2K^2 C\kappa+\epsilon'+o(1).
\end{aligned}
```

Indeed the second line follows by bounding $`2L_i`$ by $`2b+2C_{ij}+o(1)`$ and moving one copy of $`L_i`$ to the left after the first line.

If (3) fails in marginal probability on a subsequence, then on each retained cell the probability of $`g_R\mid X_i`$ and $`L_i\le2b-1+\epsilon`$ tends to zero. Thus the last left side has lower bound

```math
a(1-h)(2b-1+\epsilon)-o(1)
```

by (4). Choose $`h`$ first sufficiently small in terms of $`b,\epsilon`$, next $`\kappa,\epsilon'`$ sufficiently small, then $`\tau`$ as required in (8), giving a contradiction. The marginal mass at each speed is at most $`K^2/N`$ by (1). This proves (3).

## 6. From score estimates to a law on triples

Here is a convenient application of the hypotheses. Suppose nonnegative measures $`\mu_N`$ on the triple product have total mass $`O(1)`$ and pair projections bounded pointwise by $`K/N^2`$. Take nonnegative reference measures $`\pi_N`$ of bounded total mass. Call a rectangle private if it is contained in

```math
\{G^-\nmid X_i,\ G\mid X_j,\ G\mid X_k\}
```

for some choice in (2). Assume the following bounds, uniform in rectangles.

* On every private rectangle $`A`$, $`\mu_N(A)\le\pi_N(A)+o(1)`$.
* Split $`\mu_N`$ into low and high terms by the threshold in (1). For every rectangle $`A`$ one has $`\mu_{N,\mathrm{high}}(A)\le\pi_N(A)+o(1)`$.

Then if (3) fails along a subsequence for some fixed $`\epsilon>0`$ in any one role, we must have

```math
\mu_N(V_1\times V_2\times V_3)
  \le \pi_N(V_1\times V_2\times V_3)+o(1)
```

on that subsequence.

Indeed suppose the excess stays at least $`\delta>0`$. Fix $`\sigma>0`$. While a set in (2) contains at least $`\sigma`$ of the remaining low mass, remove the whole set within the remaining region. There are $`O(1/\sigma)`$ steps. Each removed portion is a disjoint union of boundedly many private rectangles, by partitioning each list by the finitely many coordinate tests used so far. On these portions apply the first bound. On the final complement, also a bounded union of rectangles, apply the second to the high mass. Therefore the remaining low mass is at least $`\delta-o_\sigma(1)`$. Taking $`\sigma`$ to zero sufficiently slowly and normalizing these remaining low measures gives (1) with an enlarged fixed $`K`$ and (2) by the stopping criterion. This contradicts the theorem. This last argument charges the product baseline only once.

## 7. Sharpness for the abstract hypotheses

The exponent in (3) cannot be lowered using (1) and (2) alone. Here is an example for each fixed $`b>1`$. Take

```math
m\sim4(b-1)\log N/\log\log N
```

distinct primes in $`[A\log N,2A\log N]`$, with $`A`$ a sufficiently large fixed constant. Choose a further set of $`n=\lfloor N/2^m\rfloor`$ primes in $`[N,2N]`$. Both choices are possible by the prime number theorem.

At each of the first $`m`$ primes independently, assign the three divisibility bits uniformly from

```math
111,\quad100,\quad010,\quad001.
```

Condition on all four counts lying within $`m^{2/3}`$ of $`m/4`$, an event of probability $`1-o(1)`$. For each role multiply its indicated primes by an independent uniform prime from the second set. Each list has $`n2^m\le N`$ possible labels. The supported lists contain a proportion $`1-o(1)`$ of these candidates by the conditioning probability. Before conditioning, any two bit vectors are independent and uniform, so every pair atom after conditioning is at most $`(1+o(1))/N^2`$. All supported labels have size $`N^{2b-1+o(1)}`$, and the common primes in the first set alone give a triple gcd of at least $`N^{b-1+o(1)}`$. This gives (1). Any prime from the first set present in two roles is present in all three. Equal primes from the second set occur in two specified roles with probability $`1/n`$. Thus (2) holds even for $`M_N=1`$.

If a divisor captures probability bounded away from zero in one marginal, it uses no prime from the second set for large $`N`$, and only a bounded number of primes from the first set by the uniform bit law before conditioning. Hence it is $`N^{o(1)}`$. The same is true for a divisor of a positive fraction of the full list by counting subsets. A grid of any fixed smaller exponent therefore misses the conclusion of (3) for these lists. This construction concerns the abstract probability law alone.

## 8. Finite checks

Run [the exact checks](check_entropy.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_entropy.py
```

The script checks the entropy split by exponentiating after multiplication by the sample size, so the identities are rational. It checks 3,002 small binary tables and 37 additional rare violations, and tests the divisibility inequality of §4 among all 53,129 tables of total size from 1 through 20 with no outcome of exactly two successes. There are 678 pairwise independent tables in this sample. It also checks 25,920 transitions of the divisibility prefixes in the record argument, including a prime not removed by the softener.

For [crossing pairs](crossing.md) it checks 3,360 prime-power frequencies on small affine boxes and 347,648 height comparisons. For [the mixed upper estimate](mixed.md#2-the-early-upper-bound-with-weaker-pair-heights) it checks 4,356 choices of subgrids, testing the distinct-center bound by integer lengths and verifying that projected centers stay distinct on overlaps. These are finite diagnostics. The proofs do not rely on their range.
