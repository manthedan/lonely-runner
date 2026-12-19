# Three bands

[Theorems](README.md) · [Mixed moments](mixed.md)

## 1. The raw estimate

For a finite list $`A`$ write $`E(A)`$ for the number of ordered quadruples $`a+b=c+d`$ in $`A^4`$. Call a list sparse when $`E(A)=o(N^3)`$.

Fix $`C,K,K_1`$. Use three lists $`A_i\subset\mathcal B_C(M)`$, each of $`O(N)`$ distinct speeds, permitting overlap. Require **at least one** list to be sparse. At label $`v`$ in position $`i`$ use a centered test

```math
|N(vt-n)|\le r_{i,v},\qquad 0\le r_{i,v}\le K.
```

Use measurable periodic scores in $`[0,1]`$ supported on hit triples at different centers $`n/v`$ in a common real lift. Through any two fixed labels in their respective positions the sum of scores at each time is at most $`K_1`$. No election is required. The total score $`S`$ satisfies

```math
\mathbb E S\le\prod_{i=1}^3
  \left(\frac2N\sum_{v\in A_i}r_{i,v}\right)+o(1).
\tag{2}
```

Here are the changes needed in the proof of [the narrow interval estimate](../narrow-spread/README.md#1-theorems). Split each list into a fixed number of disjoint sublists of size at most $`N`$, each in a single band. It suffices to prove (2) on each product by additivity. Permute the positions so the first list is sparse. Clearing fixed denominators by rescaling $`M`$, we may write

```math
v_i\in M[u_i-C'/N,u_i+C'/N],\qquad
u_i\ge1\text{ fixed integers},\qquad u=(u_1,u_2,u_3).
\tag{3}
```

All constants below can depend on $`u,C',K,K_1`$.

* In [the geometry argument](../narrow-spread/geometry.md#2-removing-collinearity) use $`\lambda=a\cdot u`$ for the primitive normal $`a`$ at a hit. Its zero case costs $`o(1)`$ by [the affine triple estimate, Theorem 2](../affine-triples/README.md#2-three-simultaneous-returns). That theorem allows one sparse list. Its size condition on fixed $`u`$ holds for every sufficiently large normal height. For bounded heights the contribution of finitely many normals is $`o(1)`$ by the following direct count. For any fixed nonzero coefficients $`a_i`$ the number of triples $`a\cdot v=0`$ is $`o(N^2)`$. By Cauchy–Schwarz it is at most $`|A_3|^{1/2}(E(A_1)E(A_2))^{1/4}`$, since the pair-sum energy of the two dilated lists is at most the geometric mean of their energies. Use the distinct-center pair bound $`4K^2/N^2`$ per triple. A normal at three different centers has no zero entry.
* For the shortest nonzero relation $`b\cdot v=0`$ of sup norm $`h`$, $`|b\cdot u|\le 3C'h/N`$. On a hit with $`3Kh/N<1`$ we have $`b\cdot n=0`$, hence $`b=\pm a`$. Thus every triple supporting remaining score has $`h\gg N`$. All three [Fourier and slicing bounds](../narrow-spread/geometry.md#3-majorization-and-slicing) apply unchanged.
* In [projection](../narrow-spread/projection.md#2-concentration) each position by itself lies in a single interval of relative length $`O(1/N)`$, so the concentration and capped product comparison apply with any exceptional position. The [maximization over sublists and common division](../narrow-spread/comparison.md#1-sublists-with-almost-maximal-excess) uses just these comparisons and the uniform $`O(N^{-3})`$ bound per remaining triple. Put $`D=M/(N^2G_1)`$ after the common division by $`G_1`$ there. Now $`D\to\infty`$ follows from the first position alone, since it retains positive density and lies in an interval of length $`O(ND)`$. The raw large-height comparison in [the deduction of polynomial size](../narrow-spread/comparison.md#2-finding-the-common-scale) again requires only one sparse list. The resulting bound on the first label $`x`$ controls the divided scale $`N^2D\ll x`$ and thus all positions.
* Each divided list lies in an interval of length $`O(ND)`$ and all labels are comparable to $`N^2 D`$. These are the size bounds in [the common divisor and displacement estimates](../narrow-spread/divisors.md) and the pair mesh in [the central comparison](../narrow-spread/comparison.md#3-the-central-contribution). For $`g`$ the gcd of the entries of $`v\times n`$ after division, replace the determinant bound there by

```math
g\le |u\cdot(v\times n)|
  =|u\cdot((v-N^2D u)\times(n-vt))|\ll D,
```

using $`\lambda\ne0`$. This is exactly the upper bound needed in the thin divisor window. The remaining central argument and final contradiction give (2).

## 2. Repeated centers

For any single band with $`O(N)`$ labels, at a fixed enclosing radius $`K`$ the expected number of distinct label pairs at the same center is $`o(1)`$. Indeed each pair $`v\ne w`$ costs at most $`2K/(NH(v,w))`$ with $`H(v,w)=\max(v,w)/\gcd(v,w)`$, and [the common neighbor estimate](../narrow-spread/projection.md#1-common-neighbors) applies. Its proof for $`O(N)`$ labels only changes constants in the sum of degrees. In particular raw counts on one band have bounded second moments by adding the diagonal mean and the [different-center pair bound](../narrow-spread/geometry.md#1-a-pair-at-different-centers).

For two bands as in (3), with centers $`u_i M,u_j M`$, the same negligible bound applies to all pairs except

```math
v/u_i=w/u_j. \tag{4}
```

In fact the integers $`u_jv,u_iw`$ lie in the same narrow interval, with $`H(u_jv,u_iw)\le\max(u_i,u_j)H(v,w)`$. The union of their lists has multiplicities at most two. Remove the equalities in (4) and apply the preceding argument. These conclusions also hold for bands specified by positive rational $`u_i,u_j`$ by rescaling.

## 3. Winning masks

For a finite union of bands, combine equal band centers. Distinct bands are disjoint for large $`N`$. At a center choose the least speed giving it within a specified sublist. For bounded error tests, outside an event of probability $`o(1)`$ only competitors from (4) matter. Indeed a smaller competitor at a tested center is also in the enclosing window, since its error is reduced by the speed ratio.

For a label $`v`$ in band $`i`$ a smaller competitor from band $`j`$ in (4) is $`w=(u_j/u_i)v`$. If that competitor belongs to the election list, it occurs at center $`n/v`$ precisely when $`b\mid n`$, where $`b`$ is the denominator of $`u_j/u_i`$ in lowest terms. In this case $`b\mid v`$. Thus, grouping labels by the available competitors, the winning mask is a finite linear combination of tests

```math
b\mid n,\qquad b\mid v, \tag{5}
```

by inclusion-exclusion with least common multiples. Only fixed bounded $`b`$ occur. This substitution works simultaneously for finitely many elections at any fixed enclosing radius. The negligible event statement concerns probabilities. We will use it in limiting laws before taking moments.
