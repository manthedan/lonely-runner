# A local condition for diffuse speed lists

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

The [conditional pair estimate for diffuse speed lists](../diffuse-speeds/README.md) uses a bound on the number of speeds needed to witness minimum prime valuations. We show that the bound only needs to hold **within each dyadic speed band**. This permits unrelated progressions at different scales. The number of progressions can grow arbitrarily, and certain families allow unbounded rank. We also give a weaker growth requirement on the number of witnesses.

## 1. Conclusions

Take sets $`V=V_N`$ of at most $`N`$ distinct positive integers. For $`S\subseteq V`$ put

```math
p_N(S)=\Pr_t(\|st\|>1/N\ \text{for all }s\in S),
```

where $`t`$ is uniform modulo one and the norm is distance to the nearest integer. Suppose

```math
p_N(V)\to0,\qquad
  \sup_{g\in\mathbb N}|V\cap g[CN]|=o_C(N)\quad(C>0\text{ fixed}). \tag{1}
```

Here $`[M]=\{1,\ldots,\lfloor M\rfloor\}`$. At each rational center of $`V`$ retain the interval of the smallest speed giving that center. For $`W\subseteq V`$ let $`M_V(W)`$ be the sum of the retained lengths for the labels in $`W`$.

**Theorem 1.** Under (1), in either setup below,

```math
\liminf M_V(V\setminus S)\ge3/2,\qquad
  \limsup |S|/N\le1/4. \tag{2}
```

In both setups it suffices that for each $`\epsilon>0`$ the stated description hold after discarding at most $`\epsilon N`$ labels from $`S`$. The constants may depend on $`\epsilon`$. The descriptions and discarded labels may vary with $`N`$.

* **Unrelated grids.** Partition the indicated labels into parts $`S_i\subseteq g_i[L_i]`$ with arbitrary positive integer steps $`g_i`$, where $`\sum_i L_i\le C N`$. For each $`B>0`$ the band $`[B,2B]`$ meets at most $`k`$ of the parts. Both $`C`$ and $`k`$ are fixed. There is also a [version with chains inside parts](#4-grids-and-chains).
* **Translated progressions and polynomial images.** Require $`S`$ to be diffuse, meaning

```math
\sup_{B>0}|S\cap[B,2B]|=o(N). \tag{3}
```

  Partition the indicated labels into parts $`S_i`$, at most $`k`$ of which meet any one $`[B,2B]`$. Each part is contained in

```math
\left\{ f_i(n_1,\ldots,n_{r_i}): 1\le n_h\le L_{ih},\ n_h\in\mathbb Z\right\},
  \qquad \sum_i\prod_{h=1}^{r_i}L_{ih}\le C N. \tag{4}
```

  Use integer polynomials of total degree at most $`D`$, with $`C,k,D`$ fixed and all lengths positive integers. Either the ranks $`r_i`$ are bounded, or the minimum of all nontrivial side lengths tends to infinity, ignoring lengths one. The latter option allows arbitrary ranks. One can also allow additional sides whose product in each part is uniformly bounded.

The number of parts in either case is unrestricted. Only the selected labels $`S_i`$ of a part count towards the number meeting a band. Representations can repeat. In (4) the degree-one case gives translated generalized arithmetic progressions.

Here is a consequence without the diffuseness hypothesis for polynomial images.

**Corollary 2.** Assume (1) and that the polynomial description in Theorem 1 applies to the whole list up to every tolerance, without (3). For every $`\delta>0`$ a fixed number of dyadic speed bands together contain labels of total retained mass at least $`3/2-\delta`$ for all sufficiently large $`N`$. Thus they contain at least $`(3/4-\delta/2)N`$ speeds. Also a fixed number of the pieces in (4), for a sufficiently accurate approximation, together contain labels of total retained mass at least $`3/2-\delta`$.

For one-dimensional translated arithmetic progressions this last alternative conflicts with [the translated progression theorem](../affine-reduction/README.md#1-translated-progressions). In higher ranks we obtain a concentration statement. The corollary leaves open whether a sparse-grid almost cover exists.

## 2. The local condition

For a prime $`p`$, write $`\nu_p`$ for its valuation. For $`P=2^j`$ choose any fixed set $`\mathcal P_j`$ of primes in $`[P,2P)`$, and write $`n_j=|\mathcal P_j|`$. For a speed set $`T`$ use the largest size of an array of distinct labels $`s_i\in T`$ and distinct primes $`p_i\in\mathcal P_j`$ satisfying

```math
\nu_{p_i}(s_i)<\nu_{p_i}(s_l)\qquad(l\ne i).
```

Write this maximum as $`r(T,\mathcal P_j)`$, using zero for an empty array.

**Proposition 3.** In [Theorems B and C on diffuse speeds](../diffuse-speeds/README.md#3-the-general-condition), replace their condition (5) by the following one. For a choice of the sets $`\mathcal P_j`$ with $`\sum_j\sum_{p\in\mathcal P_j}1/p=\infty`$, there are numbers $`r_j\ge1`$ with

```math
\frac{r_j\log P}{n_j}\longrightarrow0,\qquad
  \lim_{j\to\infty}\limsup_{N\to\infty}
  \frac1N\min_{T\subseteq S}
  \left\{|S\setminus T|:
  \sup_{B>0}r(T\cap[B,2B],\mathcal P_j)\le r_j\right\}=0. \tag{5}
```

Take both limits in $`j`$ only over nonempty prime blocks. All other hypotheses and conclusions, including the conditional pair estimate, remain the same.

By dropping all blocks with $`n_j<P/j^2`$ the divergence condition is preserved. Thus a local bound $`r_j\le P^{1-\eta}`$ for any fixed $`\eta>0`$ suffices whenever the deletion requirement holds, after this harmless restriction.

## 3. Proof of Proposition 3

The prior proof uses its global gcd bound only in [Many dilations](../diffuse-speeds/clocks.md) and in the resulting error estimate [for the prime sums](../diffuse-speeds/lifts.md#4-summing-the-differences-over-a-block). We specify the changes.

For one block write $`\delta_{j,N}`$ for the deletion fraction in (5) and choose $`T`$ attaining it. Put $`R_j\to\infty`$ sufficiently slowly that with

```math
r'_j=(2+\lceil\log_2 R_j\rceil)r_j,\qquad
b_j=r'_j\log(P)/n_j
```

we have $`b_j\to0`$. Use $`R_j\ge2`$. For $`p\in\mathcal P_j`$ and any $`S_p\subseteq S`$, the Poisson set of the clock $`p`$ consists of the marks

```math
(c,u)\in(\mathbb Q/\mathbb Z)\times\mathbb R
  \quad\text{with }psc=0\bmod 1,\quad |u|\le1/(Nps)
  \quad\text{for some }s\in S_p.
```

Its measure for counting times Lebesgue is $`m(S_p)=M_{S_p}(S_p)`$. Here and below the same $`N`$ is used at all clocks. As before, for fixed $`j`$ the distribution of the void indicators $`F_{S_p}(pt)`$ differs by $`o_j(1)`$ in total variation from the joint Poisson void indicators of these sets. This follows by applying [the diffuse void law](../diffuse-speeds/void.md#2-the-void-probability) to every subunion and using inclusion-exclusion.

Keep only witnesses $`s\in S_p\cap T`$ with

```math
\frac1{R_j N p s}\le |u|\le\frac1{Nps}.
```

Discard also every mark with $`sc=0\bmod 1,\ |u|\le1/(PNs)`$ for some $`s\in S`$. The total cost in measure per clock is at most

```math
\lambda_{j,N}=2\delta_{j,N}+2/R_j+2/P.
```

At a mark used by several surviving clocks, all witnesses lie between $`1/(2P R_j N|u|)`$ and $`1/(P N|u|)`$. This range can be covered by at most $`2+\lceil\log_2 R_j\rceil`$ bands of ratio two. If $`d`$ is the order of $`c`$, each witness $`s_i`$ for a clock $`p_i`$ satisfies $`d\mid p_i s_i`$ and $`d\nmid s_i`$. Hence

```math
\nu_{p_i}(s_i)=\nu_{p_i}(d)-1<\nu_{p_i}(d)\le\nu_{p_i}(s_l)
  \quad(l\ne i).
```

The array restricts to such an array in each band. By (5) every resulting Poisson atom is used by at most $`r'_j`$ clocks.

Use [the generalized Hölder estimate](../diffuse-speeds/clocks.md#3-concentration) with $`r=r'_j`$ and $`n_j`$ in place of the bound $`P`$ for the number of primes. For each consecutive interval $`J`$ of these primes,

```math
\sum_{p\in J}\big(F_{S_p}(pt)-e^{-m(S_p)}\big)
  \le x_j+|J|\lambda_{j,N},\qquad x_j=n_j b_j^{1/4},
```

simultaneously outside a set of measure at most

```math
(P+1)^2\exp\left(-\frac{x_j^2}{2 r'_j n_j}\right)+o_j(1)
  =(P+1)^2 P^{-1/(2\sqrt{b_j})}+o_j(1).
```

The estimate is one-sided because the deletions only increase the Poisson void indicators.

In the block error (26) of [Lifting the pairs](../diffuse-speeds/lifts.md#4-summing-the-differences-over-a-block) the new upper bound, for each fixed class and fixed source count cap $`M`$, becomes

```math
O_K\left(
  (b_j^{1/4}+\lambda_{j,N})\sum_{p\in\mathcal P_j}\frac1p
  + M^2P^2(P+1)^2 P^{-1/(2\sqrt{b_j})}\right)+o_j(1).
```

Indeed the additive error $`x_j`$ costs $`O_K(x_j/P)`$ there, and $`n_j/P\le2\sum_{p\in\mathcal P_j}1/p`$. The last term inside the bound is summable in $`j`$. The coefficient of the prime sum tends to zero in the order $`N\to\infty`$ then $`j\to\infty`$. This is exactly what is needed in [the final summation](../diffuse-speeds/lifts.md#5-order-of-limits), proving the proposition.

## 4. Grids and chains

We use all dyadic prime blocks with $`n_j\ge P/j^2`$, retaining all their primes. Their reciprocal sum diverges by the observation following (5). Take $`r_j=P^{1/2}`$.

For the first case of Theorem 1 we allow each $`S_i`$ to be a chain of replacements $`s=g_s b_s`$ with multipliers totally ordered by divisibility **within the part**, $`1\le b_s\le L_i`$, and each index $`b_s`$ used at most $`D_i`$ times. Require $`\sum_i D_i L_i\le CN`$. This includes the stated grid case by taking the multiplier constant and $`D_i=1`$.

For a given band and one part meeting it, let $`g`$ be the least multiplier occurring there in this part. The labels in the intersection are all in $`g[2L_i]`$. Thus by (1) the band contains $`o(N)`$ labels from each of at most $`k`$ parts, uniformly. Take the initial approximation tolerance to zero to get (3).

In each part remove labels for which $`b_s`$ has more than $`P^{1/3}`$ distinct prime factors in the block. There are at most $`D_iL_i P^{-1/3}`$ such labels by the elementary sum of divisibility counts over primes, using $`\sum_{P\le p<2P}1/p\le1`$. The remaining array size in one part is at most $`1+P^{1/3}`$. Indeed choose a witness with the least multiplier in the array. Every prime assigned to a different witness must divide the index of this least one. Restricting the array to the at most $`k`$ parts in each band gives the local bound $`k(1+P^{1/3})\le r_j`$ for all sufficiently large $`j`$ at fixed tolerance. The total deletion fraction is at most $`\epsilon+CP^{-1/3}`$. Send $`j\to\infty`$ and then $`\epsilon\downarrow0`$ to obtain (5). Proposition 3 gives (2).

## 5. Polynomial images

First suppose that every nontrivial side length tends to infinity uniformly over the parts. Substitute fixed coordinates in the polynomials, so all retained variables have long sides. For any nonzero polynomial divide out the largest common power of $`p`$ from all its coefficients. The resulting polynomial is nonzero over the field with $`p`$ elements. Outside its zero set the original polynomial has constant valuation. Identically zero polynomials give no positive labels and can be omitted.

For a polynomial of total degree at most $`D`$ over this field, if each independent parameter has maximum atom at most $`\alpha`$, the probability of a zero is at most $`D\alpha`$. To see this, use induction on the number of variables. If the degree in the last variable is $`d`$, the leading coefficient has total degree at most $`D-d`$. Outside its zero set at most $`d`$ choices of the last variable can give zero. This proves the bound, starting with a nonzero constant. For a uniform integer parameter on a side of length $`L`$, the maximum atom modulo $`p`$ is at most $`1/p+1/L`$.

Choose one representing tuple per selected label. For each prime remove the labels whose tuples are in the indicated zero set. The deletion fraction over the whole block is at most

```math
CD\left(\sum_{P\le p<2P}\frac1p+\frac{n_j}{L_{\min}}\right)
```

where $`L_{\min}`$ is the shortest remaining length, taken as infinity if there are no variables. The first sum tends to zero, for example by bounding the product of primes in the block by $`\binom{2P}P\le4^P`$ for $`P>2`$. The second term tends to zero for each fixed $`j`$. On the remaining part all labels have the same vector of valuations for the block. Thus at most one witness in a nontrivial array can come from each part. Every band gives the bound $`k\le r_j`$ eventually. The same argument allows additional bounded sides of product at most $`A`$ by splitting them into at most $`A`$ choices in each part. The summed volumes are unchanged and the number of parts in a band increases by at most a factor $`A`$.

Here is the reduction for bounded rank, where there can be many pieces of intermediate lengths. Begin on an arbitrary subsequence. For every tolerance $`1/m`$ choose the indicated partition. For the bounded-rank partitions and every integer $`b\ge1`$ pass to simultaneous limits of

```math
\frac1N\sum_i \left(\prod_h L_{ih}\right)\#\{h:L_{ih}=b\}.
```

The sum of these limiting values over $`b`$ is bounded by the rank bound times $`C`$ at that tolerance. Consequently for any further tolerance $`\gamma>0`$ one can choose $`A`$ so that the upper limiting fraction of summed volumes of pieces with a side in $`[A,U]`$ is at most $`\gamma`$ for **every fixed** $`U`$. Delete all pieces having such a side, taking $`U=U_N\to\infty`$ sufficiently slowly that the cost is at most $`(\gamma+o(1))N`$. Each remaining side has length below $`A`$ or above $`U_N`$. The product of the smaller sizes is uniformly bounded. Apply the previous argument, then send $`\gamma`$ and the initial tolerance to zero. This proves (5) on the extracted subsequence. Since the starting subsequence was arbitrary, Proposition 3 proves (2) on the full sequence.

## 6. Concentrating the retained mass

To prove Corollary 2 suppose on a subsequence that even a growing number $`k_N\to\infty`$ of bands $`[2^l,2^{l+1})`$ cannot capture the stated mass. This follows by diagonal choice if the conclusion fails. Remove the $`k_N`$ such bands with largest label counts, or all nonempty bands if fewer. The remainder $`S`$ is diffuse, since each remaining band has at most $`N/(k_N+1)`$ labels and any interval $`[B,2B]`$ meets at most two of these dyadic bands. The polynomial hypotheses on the parts pass to $`S`$ by restriction. Apply Theorem 1 to get mass at least $`3/2-o(1)`$ on the removed bands, a contradiction.

For the assertion about pieces use the band conclusion with $`\delta/2`$ and a polynomial approximation tolerance below $`\delta/4`$. The missed labels cost at most $`\delta/2`$ in mass. The fixed number of bands meets only a fixed number of the pieces, as required.

## 7. Exact checks

Run the finite tests using Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_bands.py
```

The script checks the trimmed clock marks, the band count and the polynomial zero bound. These computations do not certify the limiting arguments.
