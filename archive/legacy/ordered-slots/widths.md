# Determinants with unequal coordinate widths

[Main results and proof index](README.md)

## 1. The normal inequality

Use the [derivative determinant setup](../jet-height/second.md#1-the-statement), with slopes $`B_{ij}/C_{ij}`$, previous projective modulus $`P`$, combined height exponent $`x_*=\mu+[P]`$ and coefficient exponent $`\alpha`$. Fix positive integers $`a_i`$ on the $`k`$ positions, write $`S=\sum_i a_i`$ and take an integer $`0<m<S`$. Use a large even integer $`D`$ for the determinant scale. Put

```math
\begin{aligned}
  \mathcal E&=\{e:0\le e_i\le a_iD,\ \sum e_i=mD,\ e_i\in\mathbb Z\},\\
  n_j&=[z^j]\prod_i(1+\cdots+z^{a_iD}),\quad n=n_{mD},\quad m_*=\min(m,S-m),\\
  w&=m_*Dn-\sum_{j<m_*D} n_j,
\end{aligned}
```

where each factor in the product starts with $`1+z`$. For the good columns of [the normal procedure](../branches/normals.md#2-good-columns-and-short-vectors) with this slice, and short-vector cutoff $`\delta`$, we have

```math
x_*w\le SDn\alpha+(x_*-2\alpha-\delta)J,\qquad
J=\sum_{j\ge1}\dim V_j. \tag{1}
```

Here $`V_j`$ consists of polynomials on $`\mathcal E`$ vanishing to order at least $`j`$ on the good columns. The removal alternative still gives a nonzero integral vector of sup norm at most $`N^\delta`$ in the transformed gradient span.

We detail the changes in the proof. Binomial vectors in $`e`$ of degrees at most $`j<m_*D`$ have rank at most $`n_j`$, by [raising the degree](../height-cap/determinant.md#2-orders-in-an-integer-determinant) to $`j`$ using the fixed total $`mD`$. Thus each nonzero determinant term in the binomial expansion has total order at least $`w`$. The perturbation in [the derivative proof](../jet-height/second.md#2-an-integer-perturbation) now uses

```math
\prod_i \widetilde B_i^{e_i}\widetilde C_i^{a_iD-e_i}.
```

For the expansion at $`X`$ multiply by the row factors $`\prod_i Y_i^{e_i}`$ and column factors $`Z^{(S-m)D}`$. For the one at $`P`$ the common projective scaling uses the power $`mD`$. This gives the same divisibilities and total real cost with $`SD`$ factors in every entry. In particular if $`[X]<\mu`$ then cancelling all row and column factors costs the combined exponent $`SDn\mu`$ and each difference factor still saves $`\mu-[X]`$. Before projecting the directions the order cost remains $`x_*-2\alpha`$. The greedy choice has total order $`J`$, since substitution in all the slopes remains invertible at the column with nonzero prefactor. Only $`j\le mD`$ contribute. The [projection of the integer directions](../branches/normals.md#2-good-columns-and-short-vectors) uses the same diagonal and gradients, saving $`\delta J`$ on the good columns. The removal procedure and its bounded lists are unchanged, proving (1).

For

```math
H_b=\sum_{A\subseteq\{0,\ldots,k-1\}}(-1)^{|A|}
(m_*-\sum_{i\in A}a_i)_+^b
```

we have

```math
n/D^{k-1}\to H_{k-1}/(k-1)!,\qquad
w/(Dn)\to W=m_*-\frac{H_k}{kH_{k-1}}. \tag{2}
```

Indeed $`n=n_{m_*D}`$ by symmetry of the box, and inclusion-exclusion for the upper bounds gives these formulas for the equality and the strict inequality at $`m_*D`$ respectively. The section has positive volume since $`0<m<S`$.

## 2. The local assertion

Take the [local test for simultaneous lifts](../simultaneous-roots/lift.md#2-the-shortened-local-test) at $`d=4,5,6`$ with $`p=d+2`$. The three possible outcomes there remain valid with the improved thresholds below. We allow the exponent $`a`$ for packing and the radial exclusions to be smaller than $`\alpha`$, as in [the restricted comparison](../sparse-height/comparison.md#3-determinants-on-the-restricted-graph). Use $`a=\alpha`$ for $`d=6`$.

```math
\begin{array}{c|cccc}
  d&p&k&f_p&\lambda_p\\ \hline
  4&6&7 &2.973012&0.15\\
  5&7&8 &2.820075&0.11\\
  6&8&10&2.71739 &0
\end{array}
```

Suppose

```math
f_p\alpha+\lambda_p(\alpha-a)<x_*<2\alpha+a.
```

Here $`k`$ denotes the number of slots for (1), and $`\ell=k-d`$. As there the largest lists use $`d+4`$ labels, with the earlier projective class on their own labels only.

Indeed $`f_p>\rho_p`$ in the [preliminary test](../three-omissions/branches.md#1-a-preliminary-rank-calculation), and one can take $`x_*-2\alpha<\delta_0<a`$. Use the preliminary alternatives there. In the remaining case we have an active irreducible equation on every $`d+1`$ positions of each $`d+3`$, and seek an active equation on at most $`d`$ positions using at most $`d+4`$ labels. Suppose no such success occurs on a sufficiently long block, including all the local tests in this proof. Then the irreducible equations are independent up to scaling of their completing pairs, by the resultant tests on successive pairs differing by one label.

On all increasing $`k`$-tuples apply (1) with $`\delta`$ just below $`a/\ell`$, for every shape of [the volume calculation](volume.md#1-sections), including the specified symmetries. Use one sufficiently large even $`D`$. As in the [packing step](../simultaneous-roots/lift.md#2-the-shortened-local-test), on each such tuple the joint transformed gradient rank is exactly $`\ell`$. The $`d+1`$ equations on a fixed $`d`$ and every extra give the lower bound, and any larger rank gives a combination supported on at most $`d`$, hence success. This works also with all active good or removal systems included. The gradients on every $`d+2`$ positions span dimension two, since each additional position needed to reach $`k`$ increases the rank. Consequently they give one common kernel on the block projecting bijectively on every $`d`$ positions, by [the common matrix construction](../tangent-rank/local.md#5-from-local-dependencies-to-a-common-matrix). It contains the signed product labels and every short vector from a removal annihilates it. Thin by goodness separately for each of the finitely many shapes. Any homogeneous removal case contradicts [packing](../branches/packing.md) since $`\ell\delta<a`$. All shapes are therefore good throughout a long subblock.

Apply [reordering](order.md) with all the corresponding good derivative systems as the further equations. The required local tests fit within $`d+4`$ labels since $`d+3\le k\le d+4`$, and are included before choosing the new prime. For each shape the resulting common leading sets give

```math
\begin{aligned}
  \frac{J}{Dn}&\le\frac1n\sum_{e\in\mathcal E} c_s(e/D),\\
  c_s(x)&=\min_{i_0<\cdots<i_{\ell-1}}
    \sum_{j=0}^{\ell-1}|x_{i_j}-a_{i_j}s_{i_j-j}|
\end{aligned} \tag{3}
```

for a **single monotone word** $`s`$ common to all the shapes. This counts for each exponent the possible positive orders. The right side tends to the uniform mean $`M`$ on the section of the box of widths $`a_i`$ at sum $`m`$, by Riemann summation in the first $`k-1`$ coordinates. There are only finitely many choices of word and shape.

By [the section bounds](volume.md#1-sections) there is a shape for the word with $`W>M`$ and

```math
\frac{S\alpha-(2\alpha+a/\ell)M}{W-M}
  \le f_p\alpha+\lambda_p(\alpha-a).
```

The coefficient of $`J`$ in (1) is positive. Thus with $`\delta`$ close enough to $`a/\ell`$ and $`D`$ fixed sufficiently large, (3) contradicts (1). This proves the assertion.
