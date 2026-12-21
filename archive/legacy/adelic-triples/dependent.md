# Dependent triples in a progression lattice

[Main results and proof index](README.md)

For each fixed choice of two columns in a dependent triple there is at most one completion at a specified relation. Using all three choices of the pair bounds the joint density by the geometric mean of the three pair densities. This is enough to apply the [adelic estimate](README.md) even with arbitrary index selections.

## 1. Statement

Use one presentation from [Pair incidence](../pair-incidence/README.md#1-presentations-and-observations). Thus $`d`$ is the horizontal dimension and the extended columns are

```math
(Bj,N(vt+n),l),\qquad
v=aBj+h^T l,\qquad
(j,n,l)\in\mathbb Z^d\times\mathbb Z\times\mathbb Z^r,
```

with $`\det B=1/N`$, shrinking basis columns, integral speed row and no nonzero relation on any fixed bounded window of $`(Bj,l)`$ for all sufficiently large $`N`$. Use uniform time modulo $`N!`$ and retain all principal levels in the ordinary observation. Take $`d\ge4`$.

In each of three positions select arbitrary horizontal indices at finitely many layers and with $`Bj`$ in fixed bounded boxes, excluding the zero label. The decisions may vary with $`N`$ and use the original horizontal index and layer. Write $`m_i`$ for the limiting number selected in position $`i`$ divided by $`N`$, taking subsequences. Use any hits from these selections in the common error window $`[-K,K]`$, $`K>0`$ fixed. In particular one can impose further restrictions, including arbitrary bounded error intervals in that window or winning at the given center.

In a joint limiting law let $`D`$ count ordered triples of these hits in which the extended columns span a plane and every pair is independent.

**Theorem.** With $`C_d`$ as in [the main estimate](README.md),

```math
\mathbb E D\le 16K^2 C_d\,(m_1m_2m_3)^{2/3}. \tag{9}
```

For $`4\le d<8`$ use $`C_d`$ from (3) there at $`k=3`$, $`B=200\,000`$. The factor $`16`$ can be replaced by $`12`$ if all selected speeds are positive.

**Winners.** In particular take one list of distinct positive speeds assigned to the presentation, with one representation each, and use three copies of it. Take $`K=1`$ and elect at most one winner at each rational center from a common election. With $`m`$ the limiting list size divided by $`N`$, the dependent part of the third factorial moment of the winning count is at most

```math
16 C_d m^2. \tag{10}
```

Indeed proportional columns give the same rational center, so any two distinct winning columns in a triple must be independent. This exclusion passes to the limiting law because the local integral column indices are discrete. The same proof gives $`12 C_d m^2`$ with positive representations.

The expectations are in the limiting law, or equivalently with a compact frame cutoff taken before passing to the limit and then exhausted. No convergence of uncapped finite third moments is asserted. There is no hypothesis on pair heights or on almost coverage.

## 2. Coordinates of a selected pair

Write

```math
X_i=((Bj_i,u_i),l_i)\in G=\mathbb A^d\times\mathbb Q^r,
  \qquad Z_i=(z_i,w_i)\in\mathbb A.
```

Here $`z_i`$ is the real scaled error and $`u_i,w_i`$ are the original horizontal and vertical coordinates at all finite primes. The layer coordinates have counting measure. At integral columns the finite coordinates lie in $`\widehat{\mathbb Z}^{\,d}`$ and $`\widehat{\mathbb Z}`$.

Take a further extraction for each selection in §1. Its horizontal empirical measure, with mass $`1/N`$ at each $`((Bj,j),l)`$ and the second $`j`$ viewed in $`\widehat{\mathbb Z}^{\,d}`$, has a limit with density $`\rho_i`$ on $`G`$. In fact the unselected full grid on the bounding boxes and layers converges to ordinary product measure there. This follows by Riemann sums on every fixed residue class, since its mesh also shrinks. Thus $`0\le\rho_i\le1`$, extended by zero off those sets, and $`\int_G\rho_i=m_i`$.

For two positions $`i,j`$, count every independent ordered pair in their full selections, using the whole interval $`[-K,K]`$ before any further restrictions. The intensity in the joint limiting law is

```math
\rho_i(X_i)\rho_j(X_j)
\,1_V(Z_i)1_V(Z_j)
\,dX_i\,dX_j\,dZ_i\,dZ_j,
  \qquad V=[-K,K]\times\widehat{\mathbb Z}. \tag{11}
```

Indeed the [pair position and residue calculation](../pair-incidence/positions.md#2-the-two-numerators) applies with the product of the two selection indicators. Their joint empirical measure there is the product of the two empirical measures. This is an intensity with respect to full Haar measures, with the displayed supports accounting for the original integrality.

## 3. A fixed relation

Each triple counted by $`D`$ has a unique primitive integral relation up to a common sign, with all coefficients nonzero. Indeed in local frame coordinates its three extended columns have integral indices of rank two, with independent pairs. The same relation holds on the real columns, layers and all finite coordinates, since the frame maps there are linear. Denote it by

```math
\sum_{i=1}^3 a_i X_i=0,\qquad
\sum_{i=1}^3 a_i Z_i=0.
```

For a fixed primitive signed tuple $`(a_i)`$ put Haar measure on this relation space by taking any two $`(X_i,Z_i)`$ as free coordinates and solving for the other one. This measure is the same for all three choices. The change of free coordinates multiplies a coordinate by a nonzero rational and adds a rational multiple of the retained coordinate. It preserves additive Haar on the full adeles by the product formula, and it is bijective on the rational layers with counting measure. In using this change we work on the ambient adelic spaces, keeping integrality in the supports in (11).

In each lattice a pair determines at most one completion at this relation. Hence the intensity of the triples at the given relation, projected on any two positions, is dominated by (11). Equivalently its density in the common measure on the relation space is bounded by each of the three densities on the right of (11). This reasoning takes place after passage to the limiting law, where the same counting inequality holds pointwise. If necessary, retain all selection bits by further joint extraction in the countably many integral frame charts. There are finitely many column choices in bounded windows on each compact chart. The full intensity then follows by exhaustion.

Taking the geometric mean gives a bound on the density by

```math
\prod_{i=1}^3 \rho_i(X_i)^{2/3}1_V(Z_i).
```

This step needs no independence for three selections. The resulting vertical integral is at most

```math
\frac{4K^2}{H},\qquad H=\max_i|a_i|.
```

Indeed solve for a position whose coefficient has absolute value $`H`$. The two free real coordinates cost at most $`4K^2`$. For a simultaneous integral lift of their finite coordinates to the third one, their linear combination with the other two coefficients must vanish modulo $`H`$. The gcd of the three coefficients is one, so the linear map onto $`\mathbb Z/H`$ is surjective. This condition has probability $`1/H`$ on the two free copies of $`\widehat{\mathbb Z}`$.

For each absolute primitive tuple there are four sign choices up to common negation. Sum the bound over each choice by (1) of the main text on $`G`$, taking $`f_i=\rho_i^{2/3}`$. Since $`\|f_i\|_{3/2}=m_i^{2/3}`$ this proves (9). For positive selected speeds the all-positive relation cannot occur. It would hold on the speeds themselves before passing to the limit, by linearity in $`Bj,l`$ and the fixed index relation in each chart. This gives the stated improvement.

## 4. Denominators and exhaustion

One may allow fixed common denominators $`b`$ in the original horizontal and layer indices with integer speeds. Multiply these indices and all speeds by $`b`$, and use time $`t/b`$. The error and original numerator are unchanged. Real horizontal coordinates and layers are multiplied by $`b`$, preserving all rank tests, and the enlarged boxes are still bounded. On each fixed collection of principal levels the new time interval of length $`N!/b`$ is eventually a multiple of all required periods. Thus the pair computation in the enlarged integral model applies unchanged. For the upper bound it always suffices to keep the full selected raw pairs after this change. The normalized selection sizes are unchanged.

The assertion therefore extends to any increasing exhaustion by finite collections of disjoint parts in one class admitting these presentations at each finite stage, with common dimension $`d`$ and consistent rank tests on triples. The common denominator, number of layers and bounding boxes may depend on the finite stage. Use monotone convergence of the counts in a common limiting law, summing the normalized numbers of labels first for the right side. For winners the same bound applies when the election uses the whole class or a larger list. Only the exclusion of proportional pairs and domination by raw selections were used.
