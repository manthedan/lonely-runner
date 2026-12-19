# Localizing the orders

[Main results and proof index](README.md)

Use the [selected list](scale.md#4-one-comparable-group), retaining the notation $`V`$ and the original election. Thus $`H\le Y d_v\le H^D`$, $`H\to\infty`$, $`H\le X=N^{o(1)}`$ and some absolute self discrepancy is bounded below. Write

```math
L=\log H,\qquad l=\log L.
```

All the prime estimates below use this scale. In particular $`\sigma(a_v)\ll l`$ by [the initial deletion](scale.md#1-discrepancy-and-prime-sums).

## 1. Small distances between denominators

We spell out the changes to [denominator selection](../slope-standard/cluster.md). Its deletion criterion (2) uses only the prime lift and the positivity and inversion for an observed linear factor. Thus any sublist $`U`$ satisfying (9) of [the scale comparison](scale.md#3-widely-separated-ranges) with $`U`$ in both slots can be deleted at cost $`o(1)`$ in discrepancy. There omit the diagonal. This use of the criterion does not require any bound on distances between the denominators.

First use [the bound on the number of primes](../slope-standard/cluster.md#1-bounding-the-number-of-primes), **before** restricting the distances. Here are the details. Call primes $`p>L^5`$ rare when the fraction, normalized by $`N`$, of labels with $`p\mid d_v`$ is at most $`L^{-2}`$. Take $`s`$ equal to the full part of $`\gamma`$ on the rare primes, including such primes occurring in no $`d_v`$. The sum over all primes of the denominator fractions is $`O_D(L)`$ by (1) of the scale comparison. Thus only $`o(N^2)`$ pairs share a rare prime in $`r_v,r_w`$, and only $`O_D(L^3)`$ nonrare primes exceed $`L^5`$. We get

```math
\sigma(c_v)\le\sigma(a_v)+\sigma(\gamma/s)\ll_D l,
  \qquad \sum_{p\mid r_v}1/p\ll_D L^{-4}.
```

Here and below a set of at most $`L^{O(1)}`$ primes costs $`O(l)`$ in $`\sigma`$, by using the elementary prime estimate up to a sufficiently large fixed power of $`L`$ and monotonicity beyond it.

On any sequence of groups with $`r_v\ge L^{K_N}`$ uniformly, $`K_N\to\infty`$, the [flatness estimate (5)](scale.md#2-flat-projections-with-varying-orders) applies. Since the least prime of $`s`$ tends to infinity if present, [the conditional product bound on rectangles](../slope-standard/projection.md#3-use-on-rectangles) gives the deletion criterion on the group. As in the bound on the number of primes, we may retain $`r_v\le L^{K_0}`$ for some fixed $`K_0`$, keeping absolute self discrepancy bounded below on a subsequence. Otherwise let the exponent diverge sufficiently slowly and apply the deletion criterion to the complement. Consequently

```math
\#\{p:p\mid d_v\text{ for some retained }v\}
  \le L^{O(1)}. \tag{1}
```

We next retain

```math
d_v/(d_v,d_w)\le H^{o(1)} \tag{2}
```

uniformly in ordered pairs. Apply [the separated-pair proof](../slope-orders/orders.md#2-a-large-prime-part) with $`\log H`$ replacing $`\log N`$ in all prime weights and scale thresholds, so the separation tested is $`d_v/(d_v,d_w)\ge H^\eta`$ for fixed $`\eta>0`$. Here $`d_v\le H^D`$ and counts are still normalized using $`N`$. In the large-prime test include in $`s`$ the full parts of $`\gamma`$ at primes outside the support in (1), so these do not change any pin or divisibility at the labels. The remaining tests at $`p>H^\theta`$ use the original independent probabilities $`1-\exp(-\log p/\log H)`$ per power. In particular if at least $`\eta/2`$ of the separation weight comes from these primes, the probability of $`s\mid w`$ and $`r_v\ge H^\theta`$ is at least $`e^{-D}(1-e^{-\eta/2})`$. On these first labels $`\sigma(c_v)\ll l`$ by (1), so (5)–(6) of the scale comparison apply at fixed $`\theta>0`$. The smaller-prime calculation in [§3 there](../slope-orders/orders.md#3-adding-the-smaller-primes) uses just

```math
\sum\frac{\log p}{L}\,\delta_{p,a}\le D,\qquad
\sum_{p\le H^\theta,a\ge1}
  \frac{\log p}{L\,p^{1+\lfloor\nu a\rfloor}}
  \ll_\nu\theta+1/L
```

for the same normalized denominator fractions $`\delta_{p,a}`$ and rounding parameter $`\nu`$. The cost of its rounding is at most $`\nu D/(1-\nu)`$. This gives exactly the narrow-window estimate there with separation $`H^\eta`$.

The prime argument on rectangles and [annulus selection](../slope-orders/README.md#3-selecting-a-group-with-small-distances) now apply to the pseudometric $`\log H(d_v/d_w)/L`$, where in the numerator $`H(\cdot)`$ denotes reduced rational height. They preserve a discrepancy bounded away from zero and give (2). Explicitly pairs beyond a fixed distance vanish on every rectangle after the prime lift, and if at most $`\tau N^2`$ close pairs remain the limiting bound on absolute discrepancy is $`4\tau`$. These are the two inputs of the annulus selection.

## 2. Removing the rest of the orders

Use [the distance from cuts at prime powers](../slope-standard/cluster.md#2-a-distance-from-cuts-at-prime-powers) with the present $`L,l`$. It gives diameter $`o(1)`$ for

```math
\Delta(v,w)=\sum_{p\le L^2}\frac{\log p}{(p-1)l}\,
  \frac1N\sum_z
  \left|\mathbf1_{\{\nu_p(d_v)\ge\nu_p(d_z)\}}
  -\mathbf1_{\{\nu_p(d_w)\ge\nu_p(d_z)\}}\right|,
```

where $`z`$ runs over the list before this further selection. Indeed the cuts cost $`O_{R,d}(q^{-3}+p^{-1/4})+o_q(1)`$ before multiplication by $`q^2`$ by the single-power inequalities, and the weights sum to $`O(1)`$ with weighted $`p^{-1/4}`$ sum $`O(1/l)`$. This is another annulus selection. Restricting the $`z`$ sum to a smaller list can only reduce the diameter.

We arrange a corresponding numerator condition. For a slowly increasing $`m_N`$ with $`\log m_N=o(l)`$ we can retain a discrepancy bounded below and have

```math
\sup_{p^a\ge m_N}\frac1N\#\{v:p^a\mid a_v\}=o(1). \tag{3}
```

In fact [the varying prime-power deletion](../slope-orders/divisors.md#1-a-varying-prime-power) applies since $`a_v\le C N H^D\le N^2`$ eventually. For fixed $`k`$ remove groups of size at least $`N/k`$ on one such prime power until none remain. There are at most $`k`$ steps. Choose the lower bound $`m(k)`$ large enough that the total upper-limit discrepancy cost is at most $`1/k`$, then let $`k`$ increase sufficiently slowly.

We may now impose

```math
\sigma(a_v)=o(l) \tag{4}
```

uniformly. The contribution to the average up to $`m_N`$ is $`O(\log m_N)`$ and from there to $`L^2`$ it is $`o(l)`$ by (3). The contribution above $`L^2`$ is $`O_D(1)`$ per label after $`o(N)`$ deletions by [the tail moment (3)](scale.md#1-discrepancy-and-prime-sums), using the at most $`H^D`$ denominators and $`C N H^D`$ numerator range and a cutoff $`2D+2`$ in that tail sum. Markov with a slowly decreasing fraction of $`l`$ gives (4).

For clarity we detail the use of [the common part](../slope-standard/cluster.md#3-a-common-part) and [removal of residual orders](../slope-standard/residual.md). For $`\epsilon\downarrow0`$ sufficiently slowly let $`D_0\mid\gamma`$ contain the highest power of each prime dividing at least $`\epsilon N`$ of the $`d_v`$. By (2), (4) and the $`\Delta`$ bound,

```math
\frac{D_0}{(D_0,d_v)}\le H^{o(1)},\qquad
\sigma\left(a_v\frac{D_0}{(D_0,d_v)}\right)=o(l).
\tag{5}
```

Indeed summing $`\log(d_w/(d_w,d_v))`$ over $`w`$ bounds $`\epsilon N`$ times the logarithm of the first quotient from above. In the second estimate a missing power through a prime $`p\le L^2`$ contributes at least $`\epsilon^2/2`$ times its $`\Delta`$ weight to the sum of $`\Delta(v,w)/N`$ over $`w`$. Above $`L^2`$ the new contribution is $`O(\log D_0/L^2)=O_D(1/L)`$ by the first bound.

Each prime divides fewer than $`\epsilon N`$ of the residual orders $`d_v/(D_0,d_v)`$. The first three sections of the residual-order removal now apply with $`L=\log H`$. We indicate the scale checks for that argument.

* Its small primes are $`p\le P=L^{T^{-1/2}}`$ with $`T\to\infty`$ slowly, $`T\epsilon=o(1)`$ and $`T\le\sqrt l`$. Powers of a small prime in the residual order of size at least $`L^{1/4}`$ permit (6)–(7) of the scale comparison with an order divisible by the first such power. Partners outside the multiples cost $`O(\epsilon/q^2)`$ summed over first labels by the rare residual property. The total error from (7) is $`O(P L^{-1/16})=o(1)`$.
* On the remaining labels take the large-prime part of each residual order. A full selection on primes $`p>P`$ of $`\gamma/D_0`$ has $`\sigma(c_v)=o(l)`$ by (5) since primes through $`P`$ cost $`O(\log P)=o(l)`$. Thus large-prime parts at least $`L^{1/4}`$ have flat projection. For the random selections of [the sampled projections](../slope-standard/residual.md#2-sampled-projections), always retaining the primes outside (1), we have $`\sigma(c_v)=O(l)`$ by (1). At least $`T/2`$ selected primes give $`r_v\ge P^{T/2}`$ and flatness again.
* The [comparison of unequal groups](../slope-standard/residual.md#3-comparing-unequal-groups) uses only these two projections, the order counts, $`\epsilon`$ and the conditional product and rectangle bounds. In particular $`T^4/P=o(1)`$ gives the required reciprocal prime control. It proves the deletion criterion for the large-prime parts at least $`L^{1/4}`$. All cardinality and hit estimates there retain their original parameter $`N`$.

After those deletions $`D_1=\operatorname{lcm}_v d_v`$ divides $`D_0`$ times $`\operatorname{lcm}(1,\dots,\lfloor L^{1/4}\rfloor)`$, of additional logarithmic cost $`o(L)`$. Hence

```math
G=\gamma/D_1,\qquad
D_1/d_v\le H^{o(1)},\qquad
v/G=a_v D_1/d_v,\qquad
(v/G,\gamma/G)=D_1/d_v. \tag{6}
```

We still have absolute discrepancy bounded below. In particular the new scale $`X'=X/G=Y D_1`$ lies between $`H`$ and $`H^{D+o(1)}`$.

## 3. Common factors of pairs

The numerator $`a_v`$ need not be polynomial in $`H`$. We show that only $`o(N^2)`$ pairs have a large common factor on powers through $`H^{3D}`$, in the sense made precise below. Write

```math
\delta(p^a)=N^{-1}\#\{v:p^a\mid a_v\},\qquad
F(n)=\sum_{\substack{p^a\mid n\\p^a\le H^{3D}}}\log p.
```

For a uniform integer in any initial interval and $`u=1/(6DL)`$,

```math
\mathbb E e^{uF(n)}\ll_D1.
```

Indeed at a prime expand the exponential over the successive powers as one plus the increments $`(p^u-1)p^{u(a-1)}`$ times divisibility indicators up to the cutoff. Multiplying and integrating gives an upper bound by the product over $`p\le H^{3D}`$ of $`1+(p^u-1)/(p-p^u)`$. Its logarithm is $`O(u\sum_{p\le H^{3D}}\log p/p)=O(1)`$ since $`p^u\le\sqrt e`$. The total over the labels, divided by $`N`$, is therefore $`O_C(H^{2D})`$ by the same numerator and denominator ranges as in §2. Jensen, padding with $`1`$ in the exponential mean up to $`N`$ entries, gives

```math
\sum_{p^a\le H^{3D}}\delta(p^a)\log p
  =\frac1N\sum_v F(a_v)\ll_D L^2. \tag{7}
```

At most $`O_D(L^4)`$ primes have a power in this sum with $`\delta(p^a)>L^{-2}`$. Call the set of those primes $`\mathcal P`$. Write $`n_{\mathcal P}`$ for the part of $`n`$ supported on them, with all exponents. On the same uniform integer model

```math
\mathbb E(n_{\mathcal P})^{1/10}
  \le\prod_{p\in\mathcal P}(1-p^{-9/10})^{-1}
  \le\exp(O_D(L^{.4})),
```

by summing over divisors and using the same number of smallest integers greater than one. Applying the label ranges and Jensen again gives

```math
\sum_{p\in\mathcal P,\,a\ge1}\delta(p^a)\log p
  =\frac1N\sum_v\log (a_v)_{\mathcal P}\ll_D L.
```

Thus

```math
\sum_{p^a\le H^{3D}}\delta(p^a)^2\log p=o(L). \tag{8}
```

Indeed outside $`\mathcal P`$ this is $`O_D(1)`$ by (7). On $`\mathcal P`$ use (3) on the powers at least $`m_N`$, and $`O(m_N\log m_N)=o(L)`$ for all smaller powers.

Equation (8) is the average over ordered pairs, normalized by $`N^2`$, of $`F((a_v,a_w))`$. By Markov this quantity on each pair is $`o(L)`$ uniformly outside $`o(N^2)`$ pairs. If $`(v/G,w/G)\le(X')^2`$, every common numerator prime power is at most $`H^{3D}`$. Therefore, off those exceptions,

```math
(v/G,w/G)\le (D_1/d_v)(D_1/d_w)(a_v,a_w)\le H^{o(1)}.
```

This and (6) prove (2) of [the remaining scale](README.md#2-the-remaining-scale) with $`X'`$ in place of $`X`$.

## 4. The new list

Apply [enlargement of the winning sets](../slope-standard/README.md#3-enlarging-the-winning-sets) to the selected list with its retained election. That argument uses domination of the primitive densities for the two elections, so failure for the common interval on this linear factor persists for election within the selected list. Divide this list and $`b`$ by $`G`$ as there, changing time to $`Gt\bmod1`$. This preserves the failure, the energy bound and the absence of bounded horizontal relations. The norm bound for the new functional is $`M/G`$ and the ratio $`\gamma/X`$ is unchanged. Renaming $`X',M/G,b/G,\gamma/G`$ and the divided list as $`X,M,b,\gamma,V`$ gives exactly the setting of Theorem 2.
