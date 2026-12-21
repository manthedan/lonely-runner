# Rank loss in a box

[Main results and proof index](README.md)

Continue with the [quotient lattice](quotient.md#3-the-horizontal-quotient), of dimension $`D_0`$. All constants below are uniform in the sparse labels. The letter $`C`$ in fixed powers of $`W_1`$ may increase a bounded number of times.

## 1. The side lengths

In a reduced basis of $`\Lambda`$ with lengths comparable to the increasing successive minima $`\rho_j`$, bound the coordinates of the $`h_0`$ selected vectors by

```math
L_j=C'W_1^C/\rho_j,\qquad L_1\ge\cdots\ge L_{D_0}\ge1,
  \qquad \prod_j L_j\ll NW_1^C. \tag{1}
```

These are box lengths in the quotient, distinct from the original horizontal lengths. The upper bound on their product uses (3) of the quotient calculation. All successive minima are at most one eventually since $`B`$ shrinks and orthogonal projection does not increase lengths.

Put $`b_0=1/(2s)`$. We have

```math
L_2\gg p^{b_0}. \tag{2}
```

Indeed the rank drop implies that the saturated lattice in the span of the $`h_0`$ vectors has covolume $`O(W_1^C/p)`$, by the index argument of [Projection §3](projection.md#3-a-simultaneous-congruence-and-a-short-outside-vector). Thus there is a nonzero vector of length $`O(W_1^C p^{-1/h_0})`$ in that span. The outside vector has length $`O(W_1^C p^{-1/m})`$. They are independent, with $`m\le s`$. This proves (2) by taking the exponent in the [prime cutoff](projection.md#1-the-prime-to-be-excluded) sufficiently large to absorb the powers of $`W_1`$.

In the case $`h_0=2`$ there is an additional observation. If all rows beyond the first two in the coordinate matrix of the selected vectors are zero, then

```math
L_3\gg p^{b_0}. \tag{3}
```

Indeed the outside vector must have a nonzero coordinate beyond the first two. By the cofactor estimate on the inverse basis that coordinate is bounded by $`O(W_1^C p^{-1/m}/\rho_3)`$, proving (3).

## 2. The two counts

In both cases the number of possible projected tuples is at most

```math
O_s\left((\textstyle\prod_j L_j)^{h_0}
p^{-1-b_0/2}\right). \tag{4}
```

For $`h_0=1`$ the vector is divisible by $`p`$ and nonzero, so $`L_1\ge p`$. The first coordinate costs at most a constant times $`L_1/p`$ and the second at most a constant times $`L_2/\min(p,L_2)`$. Use (2) and the trivial estimates for the other coordinates.

For $`h_0=2`$ each row is a pair of integers bounded by its $`L_j`$. There is a line in $`\mathbb F_p^2`$ containing all the reduced rows. The preimage in $`\mathbb Z^2`$ of this line is a lattice of determinant $`p`$. On a dyadic band of first minimum comparable to $`t`$, its second minimum is comparable to $`p/t`$ and

```math
1\ll t\ll\sqrt p.
```

There are $`O(t^2)`$ lines in the band. In fact a shortest nonzero vector in the preimage specifies the line by reduction, since it has length less than $`p`$ for large $`p`$. This argument also counts the case with all reduced rows zero, by an upper bound.

At fixed line the number of choices in row $`j`$ is

```math
\ll (1+L_j/t)(1+L_j t/p)
  \ll \frac{L_j^2}{\min(L_j^2,t L_j,p)}. \tag{5}
```

Since some two rows are independent over the reals, we must have $`L_1\gg p/t`$ and $`L_2\gg t`$. Thus the denominators in (5) for the first and second rows are at least constant multiples of $`p`$ and $`t^2`$ respectively. When $`L_3\gg p^{b_0}`$, the third denominator is also $`\gg p^{b_0}`$. Otherwise, by (3) there must be a nonzero row beyond the second. Then $`L_3\gg t`$, and the third denominator is $`\gg t^2`$, while the second is $`\gg p^{b_0}`$ by (2). In either case the product of the three denominators is $`\gg p^{1+b_0} t^2`$. The remaining rows cost $`O(L_j^2)`$ each. Sum over the $`O(t^2)`$ lines and the $`O(\log p)`$ dyadic bands, proving (4).

## 3. An estimate at uniform time

At any fixed dyadic range $`T_0\le T<2T_0`$ write $`W_0'=T_0\log X`$. Given a candidate subspace $`K_0`$ and projected tuple, use [the number of lifts](quotient.md#3-the-horizontal-quotient). If $`h_0=1`$, the nonzero speed must have a hit of radius $`O((W_0')^C/N)`$. If $`h_0=2`$, two nonzero speeds must have hits of this radius at distinct centers, costing $`O((W_0')^C/N^2)`$ by the [distinct-center inequality](../progressions/coincidence.md). This holds even if a lifting choice does not actually satisfy the further relations, since we use only these necessary events. All speeds are determined by the horizontal indices. Thus by (1), (4) and the bound on the number of subspaces, the probability at uniform time for a specified prime is

```math
\ll (W_0')^C p^{-1-b_0/2}. \tag{6}
```

There is no further sum over the sparse labels or dual vectors.

Choose the exponent in [the prime cutoff (1)](projection.md#1-the-prime-to-be-excluded) so large that summing (6) over $`p>\max(T_0^B,(\log X)^B)`$ gives $`O((T_0\log X)^{-2})`$. It suffices to take $`B b_0/4>C+2`$, using $`\max(T_0,\log X)\ge(T_0\log X)^{1/2}`$. Summing the dyadic $`T_0\ge1`$ gives $`o(1)`$. The finitely many tail choices and the fixed factor $`q^2K^2`$ for the capped mass preserve vanishing at each fixed $`q`$. This excludes the large missing primes.
