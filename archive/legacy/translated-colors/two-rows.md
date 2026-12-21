# One horizontal relation with two growing sides

[Main results and proof index](README.md)

We extend the [averaging argument for horizontal relations](../single-kernel/averages.md). In dimension $`d=2`$ with $`s=1`$, replace its power separation by

```math
Q=|Bz|\to\infty,\qquad Q=o(\min(L_1,L_2)), \tag{1}
```

where $`z`$ is the single primitive horizontal relation. All its other hypotheses and conclusions stay the same. This also works in the [joint version](README.md#2-joint-version). There is no restriction on the relative growth of $`L_1,L_2`$.

## 1. Directions available at a fixed matrix

In the [frame unfolding](../single-kernel/frames.md) the parameter $`W`$ is a single column in $`\mathbb Z^3`$, in a box $`|W_i|\ll Q`$. Every step of that proof through the mass comparison holds. The conditional sieve parameters are $`\gg L_i/\sqrt Q\ge \sqrt{L_i}`$ up to fixed constants. For one prescribed linear form the lattice with this extra fixed column has rank one and typical basis length $`O(Q)=o(L_i)`$. Here we use the [transverse lattice estimate](../single-kernel/geometry.md#1-a-typical-transverse-lattice) with at most one fixed column, as in [the argument for larger products](../single-kernel/averages.md#1-changes-to-the-frame-bounds). In general its proof uses only $`D-b-s\ge1`$ for each individual application, including when this is below the threshold needed for all the choices of $`b`$ simultaneously. In the transfer the normalized relation has length $`O(Q/N)=o(1)`$.

We verify the cancellation on an isolated line after averaging over $`W`$. In the notation of [the affine sum](../single-kernel/colors.md#2-the-affine-sum), at every other form $`v_j`$ one can use shifts of the distinguished index in the progression

```math
D_j(W)=\{d_j(W)(n_1,n_2):|n_i|\le M_i\},\qquad
M_i=\rho L_i/Q, \tag{2}
```

where $`d_j`$ is a fixed nonzero integral linear form on $`\mathbb Z^3`$ and $`\rho>0`$ is sufficiently small and fixed. All progression parameters are counted with multiplicities. Indeed if both columns $`u,v_j`$ use only the linear part, use the row direction $`W\times v_j`$ times $`l b_0 n_i`$ in row $`i`$, where $`l,b_0`$ are the fixed residue modulus and denominator. Then $`d_j(W)=l u\cdot(W\times v_j)`$ is nonzero as a form by nonproportionality. If the offset part of $`u`$ can be moved freely while fixing that of $`v_j`$, take the corresponding fixed offset row times $`l b_0 W_1 n_i`$. In the remaining case [eliminate the proportional offset parts](../single-kernel/geometry.md#2-translations-preserving-a-second-column). There is just one nonzero fixed linear form to move. Take any nonparallel fixed linear column to kill as well, and use the same cross product, clearing fixed rational denominators. The lifted translations have entries $`O(\rho L_i)`$ in row $`i`$.

The affine Cauchy–Schwarz argument uses only the chosen lifts, the common modulus of the frame weight and the one-prescribed-value count. It bounds the relevant powers of the conditional sums by the box quantities of the distinguished residual along (2), up to the same fixed factors and continuity error. By nonnegativity we may now average over **all** $`W`$ in the full integer box. Thus the assertion reduces to the next estimate.

## 2. Product groups and an averaged box norm

Let $`f_N`$ be a one-bounded residual in the two-dimensional index box, extended by zero, with the orthogonality in [the color decomposition](../ray-colors/colors.md#2-approximation-on-the-box). Work on

```math
G=G_1\times G_2,\qquad G_i=\mathbb Z/P_i\mathbb Z,\qquad P_i\asymp L_i
```

with integer moduli sufficiently large constant multiples of the indicated sides. We use its normalized counting measure. Embed $`f_N`$ by its zero extension from the box. All ordinary Gowers norms $`U^k(G)`$ needed below tend to zero. For this assertion we only need a fixed finite list of orders $`k\ge2`$, determined by the original number $`s_0\ge2`$ of other factors. Take sufficiently large fixed multiples in the $`P_i`$ for all these orders.

Indeed every contributing cube has its base and each singleton vertex in the support. These determine unique representatives of the base and increments in the box and its difference box. All other vertices therefore agree with the integer vertex formulas without wrapping, by the choice of $`P_i`$. The same integer cube sum applies to the mixed-radix embedding in a single prime field of size comparable to $`N`$, taking its encoding range large enough for every vertex calculation. The normalizations are comparable since $`P_1P_2\asymp N`$. The prime-field assertion follows by [the cyclic inverse argument](../ray-colors/colors.md#3-cancellation-on-a-line). The convention also allows enlarging a restricted nonnegative base sum of the terminal differentiated product to all of $`G`$ as in [the direct proof](../single-kernel/colors.md#3-reduction-to-ordinary-gowers-norms).

For directions $`D_1,\ldots,D_s`$ use the box norm to power $`2^s`$ with base uniform in $`G`$ and two independent samples from each multiset. We prove

```math
\mathbb E_W \|f_N\|_{\square_{D_1(W),\ldots,D_{s_0}(W)}}=o(1).
\tag{3}
```

We use [Tao and Ziegler, Theorem 1.24](https://arxiv.org/pdf/1603.07815#page=14) in the form of [the existing averaging argument](../single-kernel/averages.md#4-iterating-the-box-norm-estimate). To prove vanishing of an average over families of bounded-rank symmetric coset progressions it suffices, for every fixed $`0<\lambda<1`$, to prove vanishing of the average after taking two independent parameter copies and using all pairwise sums of directions from the two families with ranges multiplied by $`\lambda`$. A whole subgroup in the progression stays unchanged. This implication can be iterated a fixed number of times with separately fixed dilations. We use at most three iterations with a bounded number of intervening Cauchy–Schwarz steps.

Call coordinate $`i`$ long here if $`M_i\ge Q`$, and short otherwise. Pass to a subsequence with the classification fixed. Each $`M_i\to\infty`$.

### Removing the long coordinates

If there is any long coordinate, apply the preceding implication once. Each new direction is a cartesian product of coordinate multisets with steps $`d_j(W),d_k(W')`$ at that coordinate, where $`W,W'`$ are independent and all ranges have the fixed factor $`\lambda`$. Outside an arbitrarily small exceptional probability, both steps have absolute value comparable to $`Q`$ and their gcd is bounded. This follows simultaneously for all pairs since each step has atom bound $`O(1/Q)`$, by the multiple count of [the one-dimensional argument](averages.md). Thus on every long coordinate the direction has point probabilities $`O(1/P_i)`$ by the two-step representation count there.

We can replace these long-coordinate components by the full subgroup of all long coordinates when bounding the box norms, at cost a bounded factor. In detail, write the box quantity with independent increments given by differences of two samples per direction. Expand the long-coordinate difference densities in characters, whose absolute Fourier sums are bounded by Parseval and the point probability bounds. Move each character to a pair of vertices. The resulting multilinear box average uses the full long-coordinate subgroup in each direction. By the box Cauchy–Schwarz inequality this is bounded by the product of the corresponding box norms of the vertex functions. Linear phases preserve these norms since the order is at least two. This proves the replacement, with the same short-coordinate distributions. If all coordinates are long we are done by the ordinary Gowers estimate.

In the remaining short coordinate of any such summed direction, keep only the progression from $`W`$. This can only increase the box norm. For fixed other difference increments the average at this direction has the form

```math
\mathbb E_x |\mathbb E_{h\in D} F(x+h)|^2,
```

where $`F`$ is a product of translates from the other directions. Convolution by another probability measure is a contraction in $`L^2`$. The resulting family depends only on $`W`$, so the positive bound can be averaged over the entire $`W`$ box. The small exceptional probability is disposable by boundedness.

We have now reduced to directions with the entire long-coordinate subgroup as a factor and the short coordinates in (2), with possibly a fixed extra dilation of the ranges. If both coordinates were short this description holds from the start.

## 3. Reversing the short directions

Write the current order as $`s`$ and the number of short coordinates as $`r=1`$ or $`2`$. Write $`G_{\mathrm{long}}`$ for the entire long-coordinate subgroup, possibly trivial. Shift the base to the all-zero vertex. For nonempty $`S\subseteq[s]`$, the vertex at $`S`$ now has short coordinate vector

```math
x+\sum_{j\in S}d_j(W)n_j
```

and long part $`y+\sum_{j\in S}y_j`$, with $`y_j`$ independent uniform on $`G_{\mathrm{long}}`$. Each $`n_j`$ is the vector of short parameter differences. The joint law of the $`n_j`$ is bounded above by a fixed multiple of the uniform law on their full product box, with sides comparable to $`M_i`$. All constants can depend on the fixed dilation.

Fix the short differences. For each nonempty $`S`$ take $`a(S)\in\{1,2,3\}`$ so that the short vector

```math
E_S(n)=\sum_{j\in S} d_j(e_{a(S)}) n_j
```

has at least one nonzero scalar coefficient as a form of the tuple $`n`$. This is possible because the $`d_j`$ are nonzero. For an arbitrary $`j(S)\in S`$, use translations

```math
W\mapsto W-t e_{a(S)},\qquad x\mapsto x+t E_S(n),\qquad
y\mapsto y+z,\qquad y_{j(S)}\mapsto y_{j(S)}-z,
```

where $`z`$ is uniform in $`G_{\mathrm{long}}`$ and $`t\in[-\gamma Q,\gamma Q]\cap\mathbb Z`$ for fixed small $`\gamma>0`$. These preserve the selected vertex. Average over translations, applying Cauchy–Schwarz once per nonempty subset as in [the one-dimensional reversal](averages.md). Returning the $`W`$ box after each translation costs $`O(\gamma)`$ in normalized absolute value. All group variables are uniform and incur no boundary errors. Thus for each fixed $`n`$ a fixed power of the original absolute average over the remaining variables is bounded by $`O(\gamma)`$ plus the box quantity at the directions

```math
E_S(n)\big([-\gamma Q,\gamma Q]\cap\mathbb Z\big)
  +G_{\mathrm{long}},
  \qquad\varnothing\ne S\subseteq[s]. \tag{4}
```

Here the maps on the short coordinates are taken modulo the corresponding $`P_i`$. The new quantity is nonnegative. It therefore suffices to prove vanishing of its average with $`n`$ sampled uniformly over the product box. We decrease $`\gamma`$ only after that estimate.

Apply the Tao–Ziegler implication twice to (4). At every fixed pair of dilations each final direction is the long-coordinate subgroup plus a sum of four integer progressions, with parameter bounds comparable to $`Q`$ and independent short vector steps taken from four independent $`n`$ boxes. At each position the vector has coordinates of lengths $`O(M_i)`$ and atom bounds $`O(1/M_i)`$ per coordinate, independently across the short coordinates by the choice of the form $`E_S`$. Thus the law of the matrix with these four vectors as rows is dominated by a fixed multiple of the full box law, also when the four forms differ.

Apply [the transverse lattice lemma](../single-kernel/geometry.md#1-a-typical-transverse-lattice) to the $`r`$ columns of this matrix in dimension four, with no fixed columns. Order the columns by their lengths. The proof there applies since the final orthogonal lattice has rank $`4-r\ge2`$. Outside arbitrarily small probability this lattice has covolume comparable to $`\prod_{\mathrm{short}} M_i`$ and a basis of lengths

```math
O\left((\prod_{\mathrm{short}} M_i)^{1/(4-r)}\right)=O(Q).
```

The last estimate uses $`M_i\le Q`$ and $`r\le2`$. Counting fundamental cells in the translated lattice shows that each integral value of the sum of the four short vectors with the four parameters has at most

```math
O\left(Q^{4-r}/\prod_{\mathrm{short}} M_i\right)
```

representations. Reduction modulo the short-coordinate moduli involves only boundedly many such values because $`Q M_i\asymp L_i`$ for fixed $`\rho`$. The normalized density is therefore bounded on the product group. This holds simultaneously for all final directions outside arbitrarily small probability. Fourier expansion and Gowers Cauchy–Schwarz again give vanishing. Reversing the two applications of the theorem and the Cauchy–Schwarz steps proves (3). This completes the averaged cancellation, hence the extension under (1).
