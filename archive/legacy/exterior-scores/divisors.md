# Sorting by three pair gcds

[Theorem](README.md#1-the-estimate) · [Displacements](normals.md)

## 1. Basic restrictions

We may split full lists into a bounded number of parts of size at most $`N`$. Round each interval outwards on a fixed mesh of width $`0<\Delta<1`$ in $`[-R-1,R+1]`$ and partition products by the rounded intervals. This changes the bound in (2) by $`O_R(\Delta)`$, with constants also depending on the fixed list size bounds, since products are disjoint. Keep the original scores. We use only the enlarged intervals below.

For a label triple $`v`$ write

```math
D_i=(v_j,v_k)\quad(\{i,j,k\}=\{1,2,3\}),\qquad G=(v_1,v_2,v_3).
```

Then $`G=(D_i,D_j)`$ for $`i\ne j`$. The cost of removing $`o(N^2)`$ pairs anywhere on the full lists is $`o(1)`$ by the cap and the distinct-center bound $`O_R(N^{-2})`$ for each pair, as detailed in [Displacements §1](normals.md#1-a-pair).

Split the products further into dyadic label bands $`T_i/2<v_i\le T_i`$. We may suppose the two largest $`T_i`$ are comparable up to subpowers. Indeed on products where the largest exceeds the other two by at least $`N^\delta`$ for fixed $`\delta>0`$, use the fast case of [Two Grids §2](../two-grids/README.md#2-separable-products) to obtain (2) for that family. There one can choose the auxiliary parameter called $`D`$ to grow subpolynomially, dominating all the required subpower losses. Let $`\delta`$ decrease to zero sufficiently slowly. Explicitly one can take successive fixed $`\delta`$ with the thresholds on $`N`$ chosen successively so the summed upper errors tend to zero. The remaining products have the required scale comparison.

Only a subpower number of values of the $`D_i`$ need be used. Take $`U=N^{o(1)}`$ tending to infinity with the largest divisor count of a label $`o(U)`$. Omit every pair whose gcd $`d`$ divides fewer than $`N/U`$ members of the union of the three full lists. Indeed, writing $`n_d`$ for that number, $`\sum n_d^2`$ over the omitted $`d`$ is $`o(N^2)`$ by summing $`n_d`$ over all $`d`$. The other $`d`$ number $`\lesssim1`$ by the same sum. Fix each of the remaining triples of exact gcds, separately in each product. Call these choices blocks. There are subpower many blocks and they are pairwise disjoint, although a block need not itself be a product. For its bound we use the sum of the products of the three single masses over **just** the label triples in the block.

Throughout impose the modified marks of [Two Grids §2](../two-grids/README.md#2-separable-products),

```math
d_v=(v,D_N),\quad p'_v(n)=p_v((n,d_v)),\qquad
m'_v=\frac{|I_v|}N\mathbb E_{n\bmod v}p'_v(n).
```

Here we suppress the position index, and $`D_N\lesssim1`$ is the small prime cutoff there. These marks majorize the original marks and $`\sum_v(m'_v-m_v)=o(1)`$ on each list. By disjointness the change in the bound summed over all blocks is $`o(1)`$. Furthermore the expectation of the product of two modified marked hits on any pair with height $`\ge N^{1+\epsilon}/2`$, including all centers, is

```math
m'_v m'_w+O_R(N^{-2-\epsilon+o(1)}). \tag{3}
```

This is the pair calculation (4) there. Throughout, drop blocks without a triple satisfying (1). Thus every triple in a retained block has pair heights at least $`N^{1+\epsilon}/2`$ by the dyadic split.

## 2. A large pair gcd

Fix $`\delta>0`$ and use blocks in which some $`D_i/G\ge N^\delta`$. Relabel temporarily so this is $`D_3/G`$, denoting the labels by $`x,y,z`$ in positions 1, 2, 3. Thus $`D_3=(x,y)`$, $`D_2=(x,z)`$ and $`D_1=(y,z)`$. Take $`K`$ fixed and large. Exclude times when any **full** count with modified marks at enclosing radius $`(R+1)/N`$ exceeds $`K`$. This has probability $`O_R(1/K)`$ by the first moment. Thus the cost for all these blocks together tends to zero as $`K\to\infty`$ by uniform integrability.

For $`x,y`$, use products of modified marked hits on the rounded intervals, restricting to $`(x,y)=D_3`$ and $`H(x,y)\ge N^{1+\epsilon}/2`$. If their sum exceeds $`K^2`$, replace each by zero. Call the resulting weights $`A_{xy}(t)`$. The cutoff leaves the weights unchanged on nonexcluded times. The $`A_{xy}`$ are invariant under translation by $`1/Q`$ for

```math
Q=D_3/(D_3,D_N).
```

Indeed at any multiple $`v`$ of $`D_3`$, the integer $`v/Q`$ is divisible by $`d_v`$.

Take only $`z`$ with $`(z,D_3)=G`$, necessary on the block. Use the modified mark there adjusted to maintain a bound on the total mark at each center. In order of increasing label, give zero weight at that center if the preceding incident labels have sum of modified marks above $`K`$. Use the preceding incidences before testing intervals or making any adjustments. This is gcd-dependent as in [the clipping argument of Two Grids](../two-grids/README.md#2-separable-products).
In detail, at a reduced center of denominator $`b`$ the incident labels are the multiples of $`b`$ and a label $`w`$ uses modified mark $`p_w((w/b,d_w))`$. Thus for a given $`z`$ the decision depends only on its numerator gcd. Any hit at this center has all earlier incidences in the enclosing windows. So this adjustment also makes no change to contributing terms outside the excluded times. Write $`B_z(t)`$ for the resulting hit weight. Its mean is at most $`m'_z`$, and the total adjusted mark at any center is at most $`K+1`$.

For any separate real weights $`\beta_x,\beta_y,\beta_z`$ bounded by common subpower factors, put

```math
A=\sum_{x,y}\beta_x\beta_y A_{xy},\qquad B=\sum_z\beta_z B_z.
```

Then

```math
\left|\mathbb E_t AB-\mathbb E_t A\mathbb E_t B\right|
  \lesssim N^{-\delta/4}. \tag{4}
```

Indeed $`|A|\lesssim K^2`$ and $`A`$ is a function of $`Qt\bmod1`$. For each tested $`z`$, $`Q/(Q,z)\ge N^{\delta-o(1)}`$, with only subpower many values by divisors. Use [Projection Cuts Theorem 1](../projection-cuts/README.md#1-the-projection-theorem) at this modulus, with exponent parameter $`1/4`$. Separate both signs of $`\beta_z`$ and normalize each to give total weight at most one per center by using the factor $`K+1`$ and a common subpower bound on $`|\beta_z|`$. The projected $`L^2`$ error gives (4).

Impose $`(x,z)=D_2,(y,z)=D_1`$ by averaging products of these separate weights. For instance for $`(x,z)=D_2`$ take independent uniform signs $`\xi_d`$, require $`D_2\mid x,z`$, and use the two factors

```math
\sum_{d\mid x/D_2}\mu(d)\xi_d,\qquad
\sum_{e\mid z/D_2}\xi_e. \tag{5}
```

Multiply by the factors for the other condition using independent signs. All bounds hold uniformly by divisors.

After averaging the first term of (4) is a nonnegative majorant for the expected score on the block outside the excluded times. The product of means in (4) averages to

```math
\sum_{(x,y,z)\ {\mathrm{in\ block}}}
\mathbb E_t A_{xy}\,\mathbb E_t B_z
  \le \sum_{(x,y,z)\ {\mathrm{in\ block}}}
m'_x m'_y m'_z +O_R(N^{-\epsilon+o(1)})
```

by (3) and nonnegativity. Thus no product of means is charged outside the exact pair restrictions. The errors sum to $`o(1)`$ at fixed $`K,\delta`$. Let $`K\to\infty`$, and then let $`\delta`$ decrease to zero sufficiently slowly as in §1. This proves the desired bound except for blocks where

```math
D_i/G\lesssim1\qquad(1\le i\le3). \tag{6}
```
