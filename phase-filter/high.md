# Discrepancies on labels divisible by a large prime

[Main results and proof index](README.md)

We give a separate reduction that makes the second prime condition in (4) of [the theorem](README.md#1-theorem) unnecessary. It applies to **two arbitrary sparse lists** in the same polynomial setting, with no assumption on groups.

## 1. Statement and notation

Use two sparse lists with least-speed elections, possibly on sparse containing lists. Retain prescribed sublists with unchanged masks. We may use countably many such choices simultaneously in a joint limiting law. Use fixed bounded error intervals $`I_1,I_2,J`$, respectively, in the two sparse positions and on the marker layer, with arbitrary horizontal selections. Use $`\Delta`$ for the discrepancy of the distinct-center pair against the selected raw count, namely the difference of the two sides of (3). Let

```math
{\mathcal{E}}=\{p:(s,h)\ne0\bmod p,\ p\nmid m\}.
```

**Proposition.** If $`\sum_{q\in{\mathcal{E}}}1/q=\infty`$, the discrepancy after restricting one of the two sparse positions to labels divisible by $`p`$ tends to zero as $`p\to\infty`$ through $`\mathcal E`$. One can take arbitrary further sparse sublist restrictions depending on $`p`$, using a fixed horizontal marker selection. The bounded sparse error intervals may also vary with the labels, by fixed meshes.

All primes are fixed before taking the initial count limits. In proving the assertion include the indicated restrictions and extra tests in countable joint extractions. Bounds for differing counts on each mesh are given by [the conditional pair mean](../slope-colors/README.md#1-statement) against the ordinary full marker count. Thus we can use fixed error intervals on the respective selections. We write $`O(1)`$ constants allowing dependence on fixed enclosing windows and the dimension.

For each containing sparse list let $`D_q`$ be the limiting average mask loss at a prime $`q`$, using mass $`1/N`$ per label and uniform numerators, so the loss at $`w`$ is $`R_w(n)-R_w(qn)`$ for the original mask $`R_w`$. Include limits for both lists. We use

```math
\sum_q D_q^2/q<\infty
```

by [Bessel's inequality on prime divisibility](../pair-sparse/dilations.md#1-removing-a-set-of-primes-of-finite-reciprocal-sum).

## 2. Reduction to one high and one low count

Take $`p\in\mathcal E`$. Marker columns with $`p\mid v`$ cost $`O(1/p)`$ by conditional pair means against their full unmarked count, since the proportion in the box is at most $`1/p`$ in the limit. Keep $`p\nmid v`$ on the remaining marker count $`T`$. If both sparse labels are divisible by $`p`$, use [the two-high comparison](../marked-profiles/shifts.md#2-two-high-labels-and-a-unit-after-normalization) with denominator $`p`$ to get $`o(1)`$ discrepancy. That comparison applies with separate elections. Each retained hit loses at most a fraction $`1/p`$ under the shifts of denominator $`p`$ using its own mask. The shifted centers remain distinct and the [broad bound](../marked-profiles/broad.md#1-statement) uses only the conditional pair mean and bounded norm of the pair.

Thus let $`F`$ be the sparse count on the remaining low labels $`p\nmid w`$, and let $`G`$ be the high count on labels $`p\mid w`$ in the other list. Denote by $`G'`$ the corresponding count after restricting its containing election list to the multiples of $`p`$ and dividing them all by $`p`$. Use the original selected labels divided by $`p`$, with unchanged intervals. Write $`m'`$ for its limiting mean and $`G^+=G'(p\theta)`$, so the latter counts the same high labels at original speeds but ignores any competitors outside the multiples of $`p`$.

In the limiting law the desired discrepancy is

```math
\mathbb E[(G^+-m')F T]+O(1/p). \tag{19}
```

Indeed $`G^+\ge G`$ and any extra hit at a high speed has numerator divisible by $`p`$. Its single mean cost is $`O(1/p)`$. The same bound applies to the distinct-center product difference against $`T`$ by the conditional pair means and domination by the full marker count. Any coincidence with a low hit also costs $`O(1/p)`$ since its high numerator is divisible by $`p`$, with at most one partner. Finally $`\mathbb E[F T]`$ is the product of the means by [the single conditional mean with a line](../free-colors/README.md#1-substitution-lemma).

For the election defining $`G'`$ its average mask loss at $`q\ne p`$ is bounded by

```math
D_q+O(1/p), \tag{20}
```

where $`D_q`$ is for the original containing list. Indeed within the multiples of $`p`$ the election before dividing has period $`w/p`$ at each high label $`w`$. Compared with the original election the enlarged mask differs only at $`p\mid n`$. This also applies when testing at $`qn`$, proving (20).

## 3. Summing independent numerator tests

Choose a set $`\mathcal Q\subset\mathcal E`$ of primes $`q\le\sqrt p`$ with

```math
1\le\sum_{q\in\mathcal Q}1/q\le2,\qquad
\min\mathcal Q\to\infty,\qquad
\max_{q\in\mathcal Q} D_q=o(1)
\tag{21}
```

for both lists. Such choices exist by divergence and the square bound in §1, taking the two cutoffs to their limits sufficiently slowly.

In each term of $`F T`$ at a low hit $`(w,n)`$ and marker column $`(v,l)`$ insert the additional tests

```math
q\nmid v,\qquad n\equiv w l/v\bmod q. \tag{22}
```

Write the resulting sum as $`M_q`$. We claim

```math
\sum_{q\in\mathcal Q}\mathbb E[(G^+-m') M_q]
  =\Big(\sum_{q\in\mathcal Q}1/q\Big)
\mathbb E[(G^+-m')F T]+o(1). \tag{23}
```

Here is the limiting measure argument. In (23) we may first replace $`G^+`$ by $`G`$ and in products with $`G`$ use only distinct sparse centers. The errors are $`O((1+|\mathcal Q|)/p)=o(1)`$ by §2. The low and high sublists with their original masks are then restrictions on the labels alone, which we include in the label data for all $`p`$. The extra marker condition $`p\nmid v`$ is ordinary data of the column.

For the product with $`G`$ use the incidence of the two sparse hits at distinct centers and a raw column as in [the product incidence argument](../multiplier-exchange/incidence.md#2-incidence-and-the-mark). In this use both sparse measures are arbitrary sparse winner measures. The argument for their product uses only [the conditional pair formula with fixed numerator tests](../slope-colors/affine.md#1-statement). For the single $`F`$ the same conclusion uses the conditional first moment. Thus before the marker selections we have product intensity of the sparse positions and $`dx\,du\,dz\,dl`$ for the column. Conditional on the sparse label records the raw numerator coordinates before the masks can be taken Haar. More explicitly, the restricted label-numerator measure is dominated by the raw one by that inequality on every finite cylinder. Hence it has a bounded density relative to the raw product. Including any fixed finite collection of marker bits gives the same domination for each bit selection.

For this fixed bit the resulting density is one bounded function of all label records, sparse numerators, errors and marker data, with respect to the raw product. Approximate it in $`L^2`$ on the bounded windows by functions using only low levels of the low sparse numerator. No restriction on the other coordinates is needed. In the raw product, conditional on all coordinates except this numerator, the sum

```math
\sum_{q\in\mathcal Q,\ q\nmid v}
(1_{\{n\equiv w l/v\bmod q\}}-1/q)
```

has second moment at most two and mean zero even after the chosen low levels are fixed, for all sufficiently large $`p`$. Cauchy–Schwarz and approximation therefore give $`o(1)`$ against the density, uniformly with the varying sublist restrictions. The excluded $`q\mid v`$ cost $`O(\sum_{q\in\mathcal Q}q^{-2})`$ in the main term. This proves (23).
