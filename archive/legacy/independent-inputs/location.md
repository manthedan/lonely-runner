# Recovering the located list

[Results](README.md) · [Operator theorem](fourth.md)

## 1. Two independent inputs

Let $`M`$ be a nonnegative random measure dominated by a random measure of finite intensity, and let $`a_*`$ be a bounded invariant nonnegative random variable such that

```math
\mathbb E|M(h)-a_*\textstyle\int h\,dg|^2
  \le C\|h\|_2^2 \tag{16}
```

for bounded compactly supported tests. Take two independent observations $`B_1,B_2`$ in the joint affine law. Assume for some fixed $`c_0`$

```math
\mathbb E[M\mid B_j]\le c_0\,dg,\qquad j=1,2.
```

Then

```math
\mathbb E[M\mid B_1,B_2]=\mathbb E[a_*\mid B_1,B_2]\,dg. \tag{17}
```

In fact the map $`Th=\mathbb E[M(h)-a_*\int h\mid B_1,B_2]`$ extends boundedly to $`L^2(G)`$ by (16). It intertwines the actions. Here the output is the Hilbert tensor product of the two observation spaces by independence, with the actions on functions induced by the actions on the observations. These are unitary with strongly continuous translations, as usual for measurable actions on standard probability spaces. For $`h\in L^1\cap L^2`$ the displayed expression remains valid by approximation using the finite intensity bound.

For unit vectors $`u(B_1),v(B_2)`$, Cauchy–Schwarz with weight $`M(|h|)`$ gives

```math
\left|\mathbb E\big[M(h)\overline{u(B_1)v(B_2)}\big]\right|
  \le\prod_{j=1}^2
\mathbb E[M(|h|)|u_j(B_j)|^2]^{1/2}\le c_0\|h\|_1,
```

where $`u_1=u,u_2=v`$. Centering costs at most $`\|a_*\|_\infty\|h\|_1`$ more. At $`h=f_t\otimes1_K`$ the $`L^1`$ norm is $`t^{-1/2}\|f\|_1`$. Theorem 2 now gives (17). In particular this proves the variant for measures with a variance bound, using the constant $`a_*=c`$. Induct on the number of inputs by grouping, then use conditional convergence for a countable family.

## 2. The atoms

We record the intensity facts for the process of [Theorem 1](README.md#1-location-theorem).

* For any equivariant sublist and a fixed extra mark test, its count measure $`M`$ has a bounded invariant rate $`a_*\le c`$ recovered by broad normalized counts. It satisfies (16). Indeed use [the component rate and variance calculation](../finite-blocks/components.md#1-rates-and-ordering) for this selection. The argument uses the domination of factorial pairs, the invariant function lemma on displacements and the product pair law for the full process. It also gives the product factorial pair formulas for the selected process given its rate measure and any other invariant data. In detail, weighting by a bounded nonnegative invariant variable preserves the density bound. The density is constant on the positive and negative real halves of displacement space, separately for each ordered pair of mark tests. Taking two disjoint ordered long windows and using mean square convergence of the two normalized counts identifies each constant as the weighted expectation of the product of the rates. Disintegrate on a countable determining family.
* For any equivariant observation $`B`$ the diffuse part in position of $`\mathbb E[X\mid B]`$ equals $`b\,dg`$ for a bounded invariant $`0\le b\le c`$. This is the [white covariance calculation](../prime-weyl/visible.md#2-a-conditional-count-measure), applied to $`X`$. Briefly the conditional count covariance is a bounded translation-invariant form on $`L^2(G)`$. Its multiplier is constant on the two half-spaces by dilation invariance and equal there by reality. Thus off the diagonal the second measure of the conditional intensity is $`c^2\,dg\,dh`$. Its diffuse part has second measure bounded by this product everywhere, with invariant symmetric density depending only on displacement. That density is constant. Taking second moments of tests of integral zero gives the multiple of Haar, and averaging over long windows bounds the multiple by $`c`$.

For two inputs let $`Z`$ be the actual points outside the union of the two separately located lists. The conditional first intensity of $`Z`$ given either observation is bounded by the corresponding diffuse part in the second item, since $`Z`$ misses all its atoms. Apply (17) with $`M=Z`$ restricted to any fixed mark test and the rate from the first item. Thus $`Z`$ cannot meet any countable list determined by both inputs together. Conversely the full list of points located by the two inputs jointly includes each individually located list by monotonicity. This last fact follows by testing on the countable candidate set, or by conditioning the counts outside the new candidate set on the larger observation.

This proves the location claim for finitely many inputs by induction. For countably many take the remaining list outside the countable union. Given the first $`n`$ observations its conditional first intensity is at most $`c\,dg`$ by the finite result and the second item. This bound persists by conditional convergence, proving the claim.

## 3. Revealing the located points

Write $`B=(B_i)_i`$. Enlarge the observation by the invariant field $`\mathcal I`$ of the joint law. This does not create new located points. Indeed adjoining a finite partition from $`\mathcal I`$ leaves the conditional intensity of $`Z`$ diffuse, by absolute continuity with respect to the intensity given $`B`$ at each partition cell of positive conditional probability. The second item in §2 for the enlarged observation gives the same bound $`c\,dg`$. Use an increasing sequence of such partitions generating $`\mathcal I`$ modulo null sets, available by separability. Thus the bound persists, and the diffuse first moment formula gives

```math
\mathbb E[Z\mid B,\mathcal I]
  =dg\,\alpha_Z(dx)
```

on positions and marks. Indeed each mark test separately gives a multiple of Haar by the same diffuse argument, and broad averaging identifies it as the actual rate, known from $`\mathcal I`$.

For each $`n`$ take as sites the atoms of the position intensity given $`B`$ of mass at least $`1/n`$. This simple list has the first second-moment bound in [the carrier theorem](../mark-queries/README.md#2-a-carrier-theorem), since its counts are bounded by $`n`$ times the corresponding conditional counts of $`X`$. Use Jensen and the full product pair law. The other second-moment bound is (16) for $`Z`$ with any fixed mark test. At each site record occupancy and the extra mark, if present, in a finite partition. The carrier theorem with background $`(B,\mathcal I)`$ gives the same conditional intensity after these observations. Exhaust the sites and refine the partitions along a generating sequence. This reveals the full marked list $`Y`$ and proves (1).
