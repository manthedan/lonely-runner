# From a patch to one fixed step

[Main results and proof index](README.md)

## 1. Making many patches

In the [coefficient problem](README.md#2-the-coefficient-problem), suppose $`\mu\ge 2.70`$ and $`0\le\eta=1-\alpha\le0.00694`$. Suppose the third list lies in a union of at most $`N^{1-kt+o(1)}`$ patches of [the specified form](interpolate.md#1-a-patch), with $`k=8,\ t=0.007`$ and a single list of steps. Let $`s_*>0`$ be their gcd. Assume $`(v,s_*),(w,s_*)\le N^{o(1)}`$ on all edges. We show that the coefficient problem is impossible.

By the bound at $`r=1`$ in [the divisor hypotheses](repeat.md), there are $`N^{2-o(1)}`$ pairs $`v,w`$ with total weight at least $`N^{-o(1)}`$ per pair. At each such pair first keep $`(c,w)\le N^{o(1)}`$, retaining this weight by [the prescribed divisor estimate](repeat.md#1-entropy-of-the-slopes). This leaves at least $`N^{\alpha-o(1)}`$ different $`c`$ by that same bound. Keep one label per such $`c`$, and assign each label to a single patch and one argument there. The labels are distinct by the one-relation convention.

Consequently we can keep patches with at least $`N^{kt-\eta-o(1)}`$ assigned arguments apiece and still have at least $`N^{\alpha-o(1)}`$ labels. Indeed take a cutoff smaller by a slowly growing subpower factor than the total number of labels divided by the upper bound on the number of patches. Apply [interpolation](interpolate.md) and [the coefficient bounds](contents.md#4-bounds-with-a-specified-scale) on each retained patch. We still have $`N^{\alpha-o(1)}`$ labels at each pair, with all estimates uniform.

By [the counting argument](collapse.md#4-counting-possible-labels) at most $`N^{0.897+o(1)}`$ of these labels per pair are in patches with a nonzero $`\ell_{ij}`$ for $`i,j>0`$. Discard those patches and all exceptional pairs in the second part of that argument. Since $`\alpha\ge0.99306`$, at each of the remaining $`N^{2-o(1)}`$ pairs there is a patch with [the univariate representation](collapse.md#5-the-remaining-dependence), valid on at least $`N^{\rho-o(1)}`$ arguments with $`\rho=kt-\eta`$.

## 2. Clearing coefficients

Fix one such patch for each pair. The polynomials $`P,R,Q`$ here are univariate in $`y=(s/s_*)x`$, and $`P,Q`$ are coprime since a common factor would pull back to a common factor before collapse. Thus $`d_x`$ in [the representation](interpolate.md#1-a-patch) divides a nonzero polynomial-size integer by the univariate Bézout identity. Fix its signed value $`d`$ at subpower cost. Set $`F=P/d`$, $`G=R/d`$, $`H=Q/d`$ and let $`M_0`$ be the least common positive denominator of their coefficients. Then

```math
vF+wG=(z_0+s_*y)H
```

as an identity, with $`F,G,H`$ taking the integer values $`a,b,c`$ on the retained arguments.

Write $`n=\prod_{p^e\Vert M_0}p^{\lceil e/2\rceil}`$. As in [the one-variable argument](step.md#3-extending-the-interpolation), keep one residue class of $`y`$ modulo $`n`$ while retaining $`N^{\rho-o(1)}`$ arguments. We need

```math
n\le N^{\eta+o(1)}. \tag{1}
```

Indeed for each coordinate $`i`$, fixing all the other coordinates restricts $`x_i`$ to one residue class modulo $`n_i=n/(n,s_i/s_*)`$. Thus

```math
N^{-\eta-o(1)}\ll n_i^{-1}+N^{-t}
```

by the size of the retained set. As $`t>\eta`$, each $`n_i\le N^{\eta+o(1)}<T`$ for all sufficiently large $`N`$. A uniform box argument now takes each coordinate to the cyclic group modulo $`n`$ under $`x_i\mapsto(s_i/s_*)x_i`$. Its law is at most twice the uniform probability on the corresponding subgroup. By primitivity the sum of those subgroups is the whole group. Convolution bounds every resulting residue probability by $`2^k/n`$, proving (1).

Distinct labels give distinct $`y`$. Choose three of these values with pairwise separations at least $`nN^{\rho-o(1)}`$ by taking the first, middle and last. By interpolation, using subscripts for coefficients in $`y`$, the integers

```math
U=n^2 F_2,\qquad V=n^2 G_2,\qquad L=n^2 H_1
```

satisfy

```math
Uv+Vw=L s_*,\qquad
|U|,|V|\le N^{A+o(1)},\quad |L|\le N^{C+o(1)},\qquad
A=\alpha-2\rho,\quad C=\alpha-\rho+\eta.
```

Indeed $`M_0\mid n^2`$, each quadratic leading coefficient costs two differences, and the linear one costs one difference and (1). These bounds require no upper estimate for $`|y|`$. We have $`L\ne0`$ by nonconstancy. Both $`U,V`$ are nonzero as $`v/(v,s_*),w/(w,s_*)=N^{\mu+o(1)}`$ each exceed $`|L|`$ for large $`N`$. But $`0<A<C<1`$ and

```math
2A+2C-\mu=4+4\eta-6kt-\mu
  \le 0.99176<1.
```

The [fixed-step graph bound](step.md#1-a-fixed-integer-right-hand-side) gives the contradiction.

## 3. Finding the directions

Take $`2\le d\le135`$ and the structural list $`|b_*j|`$ for $`j\in\mathbb Z^d`$, $`\|Bj\|\le R`$, in the [lattice window setting](step.md#4-lattice-windows). We verify the patch cover. Take independent vectors $`Be_i`$ of the successive minimum lengths $`\lambda_i`$ of $`B\mathbb Z^d`$, with $`e_i`$ integral. By Minkowski's second theorem

```math
\prod_i\lambda_i\asymp_d 1/N.
```

They span a sublattice of bounded index, since their determinant is bounded by the product of their lengths. All $`\lambda_i=o(1)`$ since $`\|B\|\to0`$. The matrix of unit directions has absolute determinant bounded below, so in each coset all points of the ball are covered by one translated progression in these directions with lengths $`O_{R,d}(1/\lambda_i)`$. Indeed take one such point as origin and bound the coefficients of the differences using the inverse of the unit direction matrix.

Pass to limiting exponents $`\sigma_i=\lim\log_N(1/\lambda_i)`$, which sum to one. Choose nonnegative integers $`m_i\le\lfloor\sigma_i/t\rfloor`$ summing to eight, possible since

```math
\sum_i \lfloor\sigma_i/t\rfloor
  >1/t-d \ge 7.857.
```

Partition each progression into subboxes of lengths $`T^{m_i}`$, padding at the ends. The number of boxes is at most $`N^{\sum_i(\sigma_i-m_i t)+o(1)}=N^{1-kt+o(1)}`$, including when an exponent is exact. Split those coordinates into digits to base $`T`$. Represent positive labels using the sign of the horizontal point, since the ball includes both signs. The eight steps are the numbers

```math
(b_*e_i)T^a,\qquad 0\le a<m_i.
```

They are nonzero by absence of bounded horizontal relations, and polynomially bounded by the bound on the divided velocity and $`\|Be_i\|=\lambda_i`$. The translations in (1) of [the interpolation argument](interpolate.md#1-a-patch) are polynomially bounded for the same reason. This proves the cover. The gcd condition at $`s_*`$ can be imposed by deleting $`o(N)`$ sparse labels as in [the one-direction proof](step.md#4-lattice-windows).

The same argument in any dimension applies if $`\sum_i\lfloor\sigma_i/t\rfloor\ge8`$. In particular one axis of exponent at least $`0.056`$ suffices.
