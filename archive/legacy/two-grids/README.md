# Large pairs with two lists on grids

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We give an upper bound for scores on triples where one position is unrestricted and each of the other two lies on a union of grids of near-linear length. In particular the test with two copies of a sparse list on such grids permits any raw third list.

## 1. The estimate

Take three lists of at most $`N`$ distinct positive integers each, with labels at most $`N^C`$ for fixed $`C`$. Take uniform time $`t\bmod1`$ and a hit test

```math
N(v t-n)\in I_v
```

at label $`v`$ with an integer numerator $`n`$, using a common real lift of time. The center is $`n/v`$. Use arbitrary intervals $`I_v\subset[-R,R]`$ for fixed $`R`$, and a mark $`p_v((v,n))\in[0,1]`$ nonincreasing in the divisibility order. Both the intervals and marks can depend on the position as well as the label. Write

```math
m_v=\frac{|I_v|}{N}\mathbb E_{n\bmod v}p_v((v,n)),\qquad
m(A)=\sum_{v\in A}m_v.
```

Use nonnegative measurable periodic scores on ordered triples of hits, bounded by the product of the marks, vanishing unless the centers are distinct. At every time and every fixed pair of labels in two positions require the sum over the remaining position to be bounded by a fixed constant. Assume the total score is uniformly integrable.

Write $`H(v,w)=\max(v,w)/(v,w)`$. Fix $`\delta>0`$. Call a triple large if each of its three pair heights exceeds $`N^{1+\delta}`$.

**Theorem.** Take $`N^{o(1)}`$ pairwise disjoint products $`X\times Y\times Z`$ of sublists such that, after a possible permutation depending on the product,

```math
Y\subset b_0[1,N^{1+o(1)}],\qquad
Z\subset c_0[1,N^{1+o(1)}] \tag{1}
```

with positive integer steps allowed to vary by product. All progressions use integer indices. Then the expected total score on the **large triples** in these products is at most

```math
\sum_{X\times Y\times Z}m(X)m(Y)m(Z)+o(1). \tag{2}
```

All estimates are uniform for sequences with the stated hypotheses. One may split any lists of size $`O(N)`$ into boundedly many lists, keeping $`N`$, marks and scores unchanged.

For an immediate application consider [the large-pair test](../grid-blocks/scores.md#1-lists-and-measures) on a sparse list lying on $`N^{o(1)}`$ grids of length $`N^{1+o(1)}`$. This satisfies the test for every rectangle in both the pure and mixed settings, with the entire observed raw selection unrestricted except for size and polynomial height. Indeed assign the two sparse positions separately by their original grids and intersect with the rectangle. A fixed common dilation can be absorbed into the grid indices. The original election gives nonincreasing gcd marks, since multiplying a losing numerator preserves the loss. The cutoff in the test bounds the total score.

## 2. Separable products

We first record a general comparison for products where one position can be handled separately. Let $`D=N^{o(1)}`$ tend to infinity so fast that the number of products, every divisor count through $`N^{3C}`$ and the integer $`D_N`$ from [the prime cutoff](../high-steps/covering.md#3-rectangles-defined-by-divisibility) are $`D^{o(1)}`$.

Consider a family of pairwise disjoint products of three sublists, with no assumption (1) in this section. Give each product an outside role. Suppose it satisfies one of the following.

* The smallest outside speed exceeds the largest inside speed by a factor at least $`D^{1-o(1)}`$.
* A positive integer $`Q`$ divides every label of both inside sublists. For every outside label $`v`$ we have $`Q/(Q,v)\ge D^{1-o(1)}`$.

Then (2) holds for the family. In fact we need the high pair condition only on the pair of inside labels in the score.

### Making the inside statistics periodic

Use the same integer $`D_N`$ above on the full lists and put

```math
d_w=(w,D_N),\qquad
p'_w(n)=p_w((n,d_w)).
```

These modified marks increase or preserve the original ones. Write $`m'_w`$ for the new single mass. By the [small and large prime calculation](../high-steps/covering.md#3-rectangles-defined-by-divisibility) with $`G=w`$,

```math
\sum_w |m'_w-m_w|=o(1) \tag{3}
```

on each list. The calculation is uniform for polynomially bounded $`w`$. Let $`Q_0=Q/(Q,D_N)`$. At every $`w`$ divisible by $`Q`$, $`w/d_w`$ is divisible by $`Q_0`$, so the modified hits are invariant under translation by $`1/Q_0`$. Their centers translate together.

For fixed labels $`v,w`$ with $`H(v,w)>N^{1+\delta}`$, the expected product of their modified hit weights, allowing all centers, is

```math
m'_v m'_w+O_R(N^{-2-\delta+o(1)}). \tag{4}
```

Indeed expand each modified weight in divisibility indicators by Möbius inversion. The number of terms and the coefficients are bounded by $`N^{o(1)}`$ since the divisors are at most $`D_N`$. At $`e\mid d_v`$, the hit restricted to $`e\mid n_v`$ uses speed $`v/e`$ and interval $`I_v/e`$. With $`f\mid d_w`$ the corresponding pair of new speeds has height at least $`H(v,w)/\max(e,f)`$, since the new gcd divides the original one. Divide the two speeds by their common gcd using uniform time and write $`A`$ for the larger of the resulting coprime integers. Conditional on the phase of the speed $`A`$, the other phase is uniform over $`A`$ equally spaced points, hence its interval probability differs from its length by $`O(1/A)`$ on the circle. The first interval has length $`O_R(1/N)`$, giving (4) after the summation.

### Clipping

Let $`K`$ be a large fixed integer. In each full list count the original marked hits at enclosing radius $`R/N`$. By the first moment, the probability any such count exceeds $`K`$ is $`O_R(1/K)`$. Omit these times, at cost tending to zero as $`K\to\infty`$ by uniform integrability of the total score.

For an outside sublist take its original marked count $`Z_0`$ with this adjustment. At each possible center put the incident labels in order of increasing speed. Use the original mark at a label only if the sum of original marks at the preceding incident labels is at most $`K`$, and use zero otherwise. This uses all incidences at that center before testing the intervals. The resulting weights are gcd-dependent, since incidence and every mark depend only on the reduced denominator of the center. Their total at a center is at most $`K+1`$. The adjustment retains every contributing hit on the nonomitted times, as preceding incident labels then all satisfy the enclosing radius at that center.

For the inside sublists $`U,W`$, let $`F`$ count pairs of hits having height above $`N^{1+\delta}`$ with the **modified** weights, clipped at $`K^2`$. Then at the times retained the score sum on this product is at most $`Z_0 F`$. Indeed the corresponding original pair count on these times is already at most $`K^2`$. We can reinstate all times on the upper bound. By (4) and nonnegativity,

```math
\mathbb E F\le m'(U)m'(W)+O_R(N^{-\delta+o(1)}),
  \qquad m'(U)=\sum_{v\in U}m'_v.
```

### Comparison

In both cases of this section,

```math
\mathbb E Z_0 F\le
  (\mathbb E Z_0)(\mathbb E F)+O_{K,R}(D^{-1/10}). \tag{5}
```

In the divisibility case $`F`$ is measurable in $`Q_0t`$ modulo one. The outside denominators $`Q_0/(Q_0,v)`$ are at least $`D^{1-o(1)}`$ since $`D_N=D^{o(1)}`$, and there are at most $`\tau(Q)=D^{o(1)}`$ distinct values. Empty products were omitted so $`Q`$ is at most an inside label. Apply the [projection theorem](../projection-cuts/README.md#1-the-projection-theorem) to $`Z_0/(K+1)`$, with exponent parameter $`1/4`$, and use Cauchy.

In the fast case $`F`$ has $`O(NB)`$ boundary points where $`B`$ bounds the inside speeds. This follows from the interval endpoints alone, as the pair height uses only labels and the modified masks use only numerators. The [fast-speed estimate](../step-separation/products.md#2-treating-one-role-separately) gives (5).
For detail, $`Z_0`$ has bounded second moment by [the variance bound](../projection-cuts/scales.md). Averaging it over translations of size at most $`r=1/(N B\sqrt D)`$ costs $`O_{K,R}(D^{-1/4})`$ against $`F`$ by the boundary estimate and Cauchy. The resulting average is bounded above by the sum of intervals centered at the outside centers with radii $`r(1+O_R(D^{-1/2+o(1)}))`$ and weights equal to their original adjusted marked lengths divided by $`2r`$. Here $`B`$ is the actual largest inside speed. This majorant has mean $`\mathbb E Z_0+O_{K,R}(D^{-1/2+o(1)})`$ and total weight at a center $`O_{K,R}(D^{-1/2+o(1)})`$. The same variance bound with parameter $`1/2`$ gives (5).

The errors just obtained sum to $`o(1)`$ for each fixed $`K`$. Bound $`\mathbb E Z_0`$ by the modified outside single mass. Since products are disjoint, the aggregate cost of replacing all three modified single masses by the original masses is $`o(1)`$ by (3) and boundedness of the full single masses, expanding the differences one position at a time. Let $`K\to\infty`$ to obtain (2) for these products.

## 3. Splitting the two grids

Return to (1), using a fixed permutation so $`b_0\ge c_0`$. Write the labels as

```math
x,\qquad b_0 u,\qquad c_0 v.
```

First discard labels in the second and third sublists for which their inner indices are too small or share too large a divisor with a step. We can impose uniformly

```math
u,v=N^{1+o(1)},\qquad (u,b_0 c_0),(v,b_0 c_0)\le N^{o(1)}. \tag{6}
```

Indeed choose $`S=N^{o(1)}`$ tending to infinity with the original inner index losses, divisor bounds and number of products all $`S^{o(1)}`$. Per sublist there are at most $`N/S`$ indices below $`N/S`$, and at most $`N S^{-1+o(1)}`$ indices with gcd above $`S`$ by counting multiples over the divisors of $`b_0c_0`$. This costs $`o(1)`$ in the scores by the pair cap and the [distinct-center pair estimate](../divisibility-panels/rank.md#1-sampling-divisors), which bounds the enclosing event at any fixed pair by $`O_R(N^{-2})`$.

Partition the first sublist according to the dyadic interval containing $`x`$ and the exact values of

```math
(x,b_0),\qquad (x,c_0),\qquad G=(x,b_0,c_0).
```

There are still $`N^{o(1)}`$ disjoint products. On each put

```math
b=b_0/G,\quad c=c_0/G,\quad z=x/G.
```

In particular $`b\ge c`$. Omit products without a large triple. Then

```math
b\ge N^{\delta/2} \tag{7}
```

eventually, since $`H(b_0 u,c_0 v)\le b N^{1+o(1)}`$ by (6).

Choose $`D`$ as in §2, also dominating all losses in (6) by $`D^{o(1)}`$ factors. Apply §2 on all products where one of the following occurs, choosing the first available test.

* If $`(b,c)\ge D`$, take $`Q=(b_0,c_0)`$ with $`x`$ outside. Then $`Q/(Q,x)=(b,c)`$.
* If $`(z,b)\ge D`$, take $`Q=(x,b_0)`$ with $`c_0v`$ outside. The value of $`Q`$ is fixed on this product and $`Q/(Q,c_0)=(z,b)`$, so $`Q/(Q,c_0 v)\ge D^{1-o(1)}`$ by (6). Use the analogous test with $`b_0u`$ outside if $`(z,c)\ge D`$.
* If the smallest $`x`$ is at least $`D`$ times the maximum of the other two speeds on this product, or the smallest $`b_0u`$ is at least $`D`$ times that maximum for its other two roles, take the indicated outside position in the fast test.

All remaining products satisfy

```math
(b,c)=N^{o(1)},\qquad
(z,bc)=N^{o(1)},\qquad z\le b N^{1+o(1)}. \tag{8}
```

The last inequality uses the dyadic grouping of $`x`$. Moreover if $`c\le b N^{-\eta}`$ for any fixed $`\eta>0`$, then necessarily

```math
z=b N^{1+o(1)} \tag{9}
```

uniformly on those products. Indeed otherwise the second fast test would apply, by (6) and the same dyadic grouping.

## 4. The remaining step ranges

Use the [marked large-divisor corollary](../one-high-step/README.md#3-marked-intervals) for any fixed $`\eta>0`$ on the large triples with $`b\ge N^{1+\eta}`$. The large divisor in that corollary is $`b_0`$ dividing the label $`b_0 u`$, chosen from a set of subpower size, since

```math
\frac{b_0}{(b_0,x,c_0 v)}
  \ge \frac{b}{(b,z)}\ge N^{1+\eta/2}
```

eventually by (8).
Its case 2 uses $`c_0 v`$ on the other grids from (1), so requires no additive sparsity. Take the smaller of $`\delta,\eta/2`$ for the exponent in that corollary. This proves the required upper bound on this family by its own sum of products of means.

By letting $`\eta`$ tend to zero sufficiently slowly we reduce the remaining products to $`b\le N^{1+o(1)}`$. This diagonal choice, also used below, takes a decreasing sequence of fixed exponents with the thresholds on $`N`$ chosen successively so that the summed upper errors tend to zero. Each subsequent choice is made after the previous one has been fixed.

For fixed $`\eta>0`$, use the [unequal-step estimate](../unequal-rectangles/README.md#1-statement) on the products with $`c\le b N^{-\eta}`$. Its common factor is $`G`$, the larger step is $`b`$, and the first labels after division are $`z`$. Take the height parameter $`H_* =\min(b,N)`$. Then $`b=H_*N^{o(1)}`$, $`c\le H_* N^{-\eta/2}`$ eventually, and (1), (7)–(9) give the other hypotheses with a sufficiently small fixed exponent. This step and the following applications may use scores restricted to large triples, which preserve every score hypothesis. Diagonal selection now leaves

```math
c=b N^{o(1)},\qquad b\le N^{1+o(1)}.
```

For fixed $`\eta>0`$ use [the intermediate-step theorem](../interior-lifts/README.md#1-product-upper-bound) on $`b\le N^{1-\eta}`$, with height parameter $`b`$ and the same common factor $`G`$. The hypotheses follow from (1), (7) and (8). A final diagonal choice leaves $`b,c=N^{1+o(1)}`$. On these products use [the linear-step theorem](../rectangle-transfer/README.md#1-product-upper-bound), since (8) now gives $`z\le N^{2+o(1)}`$.

Each argument gives the upper bound using the products of means on its own disjoint products. Summing proves (2).

## 5. Checks

Run `python3 -IB check.py` here for exact finite checks of the divisibility cuts, the period changes, the pair interval comparison and the clipping by accumulated weights at a center. These checks supplement the proof.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
