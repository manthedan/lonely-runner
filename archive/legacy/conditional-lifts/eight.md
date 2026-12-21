# Eight positions and five free values

[Main results and proof index](README.md)

We use [the argument on conjugate branches](../dense-endpoint/conjugates.md) with five free values, equations on six and a determinant on eight. Here we verify the new numerical threshold and the changes in the argument.

Let $`D`$ be sufficiently large and even, and let $`n`$ count eight-slot exponent vectors in $`\{0,\ldots,D\}^8`$ with sum $`4D`$. On a sufficiently long fixed ordered block of complex values suppose that

* every five are algebraically independent over $`\mathbb Q`$ and on each six there is an irreducible polynomial equation over $`\mathbb Q`$ in all six values, of bounded degree and common ordered list of individual degrees,
* on each eight and each $`1\le q\le4D`$ we have a list of rational polynomials on the indicated exponent support vanishing to order at least $`q`$ there, with distinct leading exponents in the list and leading exponent set $`E_q`$ the same on all eights.

Use the lexicographically smallest exponent in reverse variable order as leading. If for some fixed $`\eta>0`$

```math
J=\sum_q|E_q|>(0.631+\eta) D n,
```

then the six-slot equations are multiaffine.

## 1. Two branches suffice

The [field degree comparison](../dense-endpoint/conjugates.md#1-hypotheses-on-a-long-block) shows all individual degrees agree. Use four fixed positions and three further ones in a common gap to compare consecutive individual degrees by the same multiplicativity argument. Suppose the common degree is at least two.

Choose five free positions with many further positions in each of their six gaps. Make the [sign choices](../dense-endpoint/conjugates.md#2-sign-choices), using three retained positions per gap. The rapidly growing weights distinguish monomials up to the larger of $`D`$ and the six-equation degree bound. For clarity, each embedding of the value field extending the prescribed small free values gives a bit at each extra position, according as the normalized coordinate tends to zero or infinity. Pass to subsequences fixing these finite patterns. At a variable gap one can keep many positions with a bit different from that of a reference embedding under one further embedding. This follows by averaging since every root occurs equally often and the degree is bounded. At a forced gap keep positions with the same bit in every embedding. Thin simultaneously to make each gap have a common bit in each of the selected embeddings, using at most seven embeddings. Thus each selected embedding gives a six-bit word and every variable gap exhibits both bits.

For a placement $`I=(i_0<i_1<i_2)`$ of three extra positions among slots numbered from zero, write

```math
d_j=|x_{i_j}-s_{i_j-j}|,\qquad c_s(I,x)=d_0+d_1+d_2.
```

At $`x=e/D`$ for $`e\in E_q`$ the [two clipping inequalities](../dense-endpoint/conjugates.md#3-two-estimates-for-leading-exponents) give

```math
q/D\le c_s(I,x),\qquad
q/D\le c_s(I,x)-d_h/2\quad\text{if only forced gaps occur}. \tag{1}
```

Indeed in each placement insert the first required number of retained positions from each occupied gap. The leading monomial after scaling and inverting the extras of bit one vanishes to order $`q`$ at a point where all three extras are zero and the free coordinates are one. If all extras are forced, two embeddings differ on at least one of the three since their degrees are at least two. The coordinate $`h`$ of maximum separation after these substitutions can be fixed for each placement along a subsequence, independently of $`q,e`$. The same univariate division by the two colliding linear factors gives the second estimate.

If at least two gaps vary, there are two words differing in at least two places. Otherwise all changes from a reference word would occur at the same single gap. For such a pair use only the first bound in (1) on all placements for both words. If just one gap varies, retain both words and use the second bound too wherever applicable. If none vary use it on every placement for the unique word. Thus it suffices to handle a single word or a pair of words. The chosen index $`h`$ is needed only for placements on which all retained words agree.

## 2. Exact arithmetic

Let $`F(x)`$ be the minimum of the applicable bounds in (1). By [central summation](../dense-endpoint/conjugates.md#4-the-central-slice),

```math
J/(Dn)\le\mathbb E F(X)+o_{D\to\infty}(1)
```

for $`X`$ uniform on the eight-dimensional cube section at sum four. There are only finitely many choices of the bounds. The function $`F`$ is concave, so evaluate an upper bound at the conditional means given the order of the coordinates. By [the plain order calculation](../three-omissions/clipping.md#2-orders-and-the-midpoint-split) these means in increasing order are

```math
\frac{(98552,205331,320747,443940,570780,693973,809389,916168)}
{1014720}.
```

The [exact replay](check_eight.py) averages over all $`8!`$ permutations of these entries. Encode words by $`s=\sum_{g=0}^5 2^gs_g`$. Reversing or complementing all words preserves the bound, transporting the index $`h`$ along with the placement. Thus we can take a least representative $`s`$ and, in a pair, $`s<t`$ with $`s`$ at most the least representative of $`t`$ as well.

Compute each ordinary minimum by the [gap recurrence](../three-omissions/clipping.md#4-evaluation), taking the smallest bit mask $`\sum_{i\in I}2^i`$ on ties. Charge the lesser ordinary minimum in a pair. For a single word, or a pair differing at one gap, mark the ordinary minimizing mask for $`s`$ whenever its cost is the one charged, including ties, and the mask uses only forced gaps. For every fixed mask group these marked permutations and subtract half the smallest of the three distance sums over the group. This is valid for any common choice of $`h`$ on that mask.

| Test | Cases | Largest mean bound |
| --- | ---: | --- |
| Single word | 20 | $`477671267/757657600`$ |
| One differing gap | 54 | $`422684659/681891840`$ |
| Two or more differing gaps | 558 | $`20821/33824`$ |

Each bound is below $`0.631`$. This contradicts the stated inequality for sufficiently large $`D`$.
