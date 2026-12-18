# Exact central sections with two or three omissions

[Main results and proof index](README.md)

## 1. Three bounds

Use the uniform law on $`\sum x_i=k/2`$ in $`[0,1]^k`$. For $`\ell`$ omissions and $`k-\ell+1`$ bits $`s_g`$, number positions from zero and set

```math
c_s(x)=\min_{0\le i_0<\cdots<i_{\ell-1}<k}
\sum_{j=0}^{\ell-1}|x_{i_j}-s_{i_j-j}|.
```

The following bounds $`\mathbb E c_s\le M_k`$ hold for all words, encoded by $`\sum_g 2^g s_g`$.

| $`k`$ | $`\ell`$ | $`M_k`$ |
| --- | --- | --- |
| 9 | 2 | $`4062817/12000000`$ |
| 8 | 3 | $`90810695595467/129884160000000`$ |
| 7 | 3 | $`92720237/118681920`$ |

For $`k=9`$ use the plain rank partition of [the earlier clipping calculation](../three-omissions/clipping.md#2-orders-and-the-midpoint-split). For $`k=8,7`$ use the [signed ranks](../three-omissions/clipping.md#3-orders-of-distances-to-the-midpoint). Evaluate at the conditional means, which gives an upper bound by concavity. The [replay](check_slices.py) uses the [packed recurrence](../three-omissions/clipping.md#4-evaluation) with the same rounding allowance $`\ell/(2\cdot10^7)`$ and exploits symmetry under reversal and complementation. For $`k=7`$ this gives less than $`0.772`$ except at word $`3`$ and its images under these symmetries. We compute its integral exactly below.

## 2. A triangulation

In the signed partition the variables $`z_i=|2x_i-1|`$ are taken in increasing order. Number them from one in this section. Let $`\eta_i`$ be the corresponding signs of $`2x_i-1`$. Use spacings $`v_i=z_i-z_{i-1}`$ with $`z_0=0`$ and $`z_{k+1}=1`$. Before conditioning, the spacings are uniform on $`\sum v_i=1`$, with density $`k!`$ in the first $`k`$ coordinates. The sign lists are equiprobable. The conditioning equation is

```math
\sum_i t_i v_i=0,\qquad t_i=\sum_{j=i}^k\eta_j.
```

We need only lists with knots $`t_i`$ of both signs, as shown in the signed-rank calculation. Write $`p_i=t_i`$ for positive knots and $`n_j=-t_j`$ for negative knots.

Put $`a_i=p_i v_i`$ and $`d_j=n_j v_j`$ at these respective knots. Their sums agree. Interleave the increasing cumulative sums of the $`a_i`$ and the $`d_j`$, with just one copy of the common final sum. Each ordering is a monotone path in the rectangular array of pairs $`(i,j)`$, with the two index sets in their original orders. Let $`r_{ij}`$ for visited cells be the successive interval lengths, starting at zero. Thus $`a_i,d_j`$ are row and column sums. This is a change of coordinates of absolute determinant one on eliminating the last $`d_j`$ by equality of totals. Indeed the remaining cumulative sums are obtained by two triangular transformations, followed by sorting on the given cell and then differencing. The boundaries are null sets.

The spacings satisfy

```math
\sum_{\text{path}} (1/p_i+1/n_j)r_{ij}
  +\sum_{t_i=0}v_i=1.
```

After rescaling by these coefficients this is the standard simplex with $`k`$ vertices. Their original spacing vectors are

```math
\frac{n_j e_i+p_i e_j}{p_i+n_j}\quad \text{on the path},\qquad
e_i\quad\text{at each zero knot}.
```

The contribution to the density at zero, conditional on this sign list, is

```math
w=k\,\frac{\prod_{\text{path}}p_i n_j/(p_i+n_j)}
{\prod_{t_i\ne0}|t_i|}.
```

Indeed eliminate the last spacing $`v_{k+1}`$, a zero knot. Scaling to $`a_i,d_j`$ gives the denominator. The last $`d_j`$ can be traded for the difference of totals with unit Jacobian. At zero difference the change to path intervals and their rescaling gives the numerator, and $`k!`$ times the remaining simplex volume is $`k`$. These are ordinary linear changes on the conditioning plane, with the difference of totals as transverse coordinate. The conditional law within each resulting simplex is uniform.

## 3. The affine minimum

Take $`k=7`$ and word $`3`$. Within any simplex above the order of the coordinates $`x_i`$ is fixed since their signs and the order of their distances from the midpoint are fixed. The [monotone-word rule](../three-omissions/clipping.md#4-evaluation) with two initial ones gives four affine costs, one for each number $`j=0,1,2,3`$ of omissions in gaps having bit one. Take the $`j`$ largest coordinates in the first $`2+j-1`$ slots and the $`3-j`$ smallest in slots numbered at least $`2+j`$, again with zero-based numbering. A coordinate chosen in the first group costs $`1-x_i`$ and in the second costs $`x_i`$. Permuting the first two and last three slots separately is immaterial. Thus there are $`\binom72\cdot5\cdot4=420`$ equiprobable cases per simplex.

For a list of affine functions specified by their values at the vertices, subtract the affine function interpolating the vertex minima and add back its integral mean, the average of these minima. Remove any forms dominated throughout the simplex by another retained form. If one form attains the minimum at every vertex the integral is now known. Otherwise take the first two remaining forms in the given order. Their difference has vertex values $`x_i<0<x_j`$. On that edge put

```math
p=\frac{x_j}{x_j-x_i},\qquad V=pV_i+(1-p)V_j,
```

where $`V_i,V_j`$ are the vertices. Replace $`V_i`$ by $`V`$ in one simplex and $`V_j`$ by $`V`$ in the other. These two simplices partition the old one and have volume fractions $`p,1-p`$, respectively. Recurse on their means. This terminates since each cut either reduces the number of undominated forms or decreases the number of vertices with nonzero difference for the same first two forms. Subtracting an affine function does not affect comparisons.

The [exact integral](check_simplex.py) sums over $`100`$ simplices, checking that their weights sum to $`2^{k-1}b_k`$ for the central sum density $`b_k`$. This normalization follows from $`\sum(2x_i-1)=2\sum x_i-k`$ and the original $`2^k`$ equiprobable sign lists. The result is exactly $`M_7`$ from Section 1.
