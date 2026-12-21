# The incidence and its operator

[Main results and proof index](README.md)

## 1. A conditional covariance

First use an exact partition as in the statement. Follow [the integral and rational incidences](../relative-allocation/application.md#1-an-incidence-with-rational-vertical-coordinates), discarding all auxiliary observations after using their conditional moment formulas. On the weighted incidence of a column with indices $`j`$ and rational numerator $`n`$, take

```math
(x,u,z,l),\qquad z=N(v_N(j)t-n).
```

Here $`x`$ is the normalized real horizontal position, $`u`$ the profinite index, and $`l\in\mathbb A_f`$ the finite coordinate of $`n`$. Use the product measure $`dx\,du\,dz\,dl`$ with $`\widehat{\mathbb Z}`$ of volume one, omitting the zero column in the homogeneous layer. Include an arbitrary horizontal mark $`0\le r_N(j)\le1`$, giving $`r`$ in the limiting law. All assertions use fixed denominator and compact chart exhaustions as in that incidence. Take limits of coefficients in the profinite integers and write $`v=su+h`$ for the resulting value of the speed. Let $`\bar r`$ be the mean of $`r`$ conditional on these four coordinates.

Use the [affine conditional Gram formula](../relative-allocation/application.md#2-the-affine-conditional-gram-formula) **before** the change of the finite coordinate by units at the end of that section. Indeed the only group assumption used to that point is negligible loss between groups. The input [affine covariance theorem](../slope-colors/affine.md#1-statement) permits our polynomial size and additive energy assumptions. With measure $`1/N`$ per group take a limiting finite measure $`\mu`$ on parameters $`\lambda`$ consisting of the multiplier set $`A`$, the profinite value $`\beta`$ of $`b_c`$, and all interval endpoints. Use compact parameter spaces, and the same extraction for countably many interval and group restrictions. We use

```math
\mathcal L=L^2(d\mu(\lambda)\,dy\,da\,dz\,dl),\qquad
(y,a)\in\mathbb R\times\mathbb A_f.
```

The vector corresponding to the centered sparse count is

```math
F_I(\lambda,y,a)=
  \sum_{j\in A}1_{\{jy\in I_j\}}\,R_{\lambda,j}(a),\qquad
R_{\lambda,j}(a)=1_{\{ja\in\widehat{\mathbb Z}\}}
\prod_{\substack{i\in A\\i<j}}
(1-1_{\{ia\in\widehat{\mathbb Z}\}}).
```

For positive rational $`q`$ and rational shift $`b`$, the corresponding count at $`qt+b`$ uses $`F_I(\lambda,qy,qa+\beta b)`$. Their Gram matrix given $`x,u,z,l`$ is the Gram matrix in $`\lambda,y,a`$ of these vectors. All sublists retain the common election.

For almost every $`x,u`$, form a bounded operator $`C`$ on $`\mathcal L`$ using the [conditional operator construction](../relative-allocation/application.md#3-the-covariance-operator). In that construction replace $`r`$ by $`r-\bar r`$ and use only $`x,u,z,l`$ as base variables. Explicitly, at $`z,l`$ take the form

```math
\mathbb E[(r-\bar r)B_f\overline{B_g}\mid x,u,z,l],
```

where $`B_f`$ represents the centered count for a sparse vector $`f`$. Conditional Cauchy–Schwarz bounds the norm by one. Extend by zero on the orthogonal complement of the closed span of the sparse vectors, then act by this field of operators. Use the inner product linear in the first argument. The construction on a countable dense family suffices for measurability.

The operator commutes with multiplications by bounded functions of $`z,l`$, and with the simultaneous pullbacks

```math
(\lambda,y,a,z,l)\longmapsto
(\lambda,qy,qa+\beta b,qz,ql+vb). \tag{3}
```

Indeed the joint incidence is invariant under the corresponding time change, which preserves the horizontal mark. The conditional mean $`\bar r`$ transforms by the same invariance. This gives commutation first for rational $`q,b`$ and then for $`b\in\mathbb A_f`$ by strong continuity of translations in the displayed $`L^2`$ space.

## 2. A physical bound

Use one multiplier $`j`$ on a parameter part where it is present, with the retention factor $`R_{\lambda,j}`$. Allow the corresponding arbitrary group restrictions and bounded simple tests on $`y`$. Conditional on $`x,u,z,l`$ the single centered sparse count is orthogonal to $`r`$, by [the conditional single formula with one marked line](../free-colors/README.md#1-substitution-lemma). In fact apply it first on integral columns with their line colors. For a denominator $`D`$ use time $`Dt`$ and rational sparse dilation $`1/D`$, or restrict here to integral $`l`$, which suffices for the bound below. The single formula at the original time on integral columns is all that will be used.

For two such counts, the diagonal at a common center is also a single test, so has zero contribution against $`r-\bar r`$. On distinct centers, ignoring $`r-\bar r`$ in an absolute bound, the conditional intensity is the product by [the conditional pair formula](../free-colors/README.md#1-substitution-lemma). The single intensity per unit of $`\mu`$ and unit of $`y`$ is bounded by the largest multiplier, since the volume of $`j^{-1}\widehat{\mathbb Z}`$ is $`j`$. It follows that for tests

```math
f=R_{\lambda,j}(a) f_0(\lambda,y,z,l),\qquad
g=R_{\lambda,j'}(a)g_0(\lambda,y,z,l)
```

supported on integral $`l`$, with their respective group restrictions included, we have

```math
|\langle C f,g\rangle|
\ \ll\ \int
\|f_0(\cdot,\cdot,z,l)\|_{L^1(d\mu\,dy)}
\|g_0(\cdot,\cdot,z,l)\|_{L^1(d\mu\,dy)}\,dz\,dl. \tag{4}
```

Here and below the implied constants may depend on the fixed multipliers. First use simple functions and nonnegative majorants in the pair formula, then bounded approximation on compact windows. This derivation uses a separate application of the single formula to each intersection of tests.

For clarity on simultaneous restrictions, use a countable generating algebra of group cuts with null boundaries, rational endpoints for errors and a countable generating algebra of base sets. Approximation in $`L^2`$ gives (4) on all bounded measurable tests on bounded windows for almost every fixed $`x,u`$. The same argument supplies, for fixed simple $`y,z,l`$ tests, a bounded measurable kernel on the two group parameter spaces. Indeed the form on a rectangular group cut is bounded by a constant times its product measure. On grid step functions this defines a functional bounded in $`L^1`$ by refining to a common finite partition. Its density is the required kernel.

The simultaneous unitary real dilation

```math
D_c f(\lambda,y,a,z,l)=c f(\lambda,cy,a,cz,l),
  \qquad c>0,
```

multiplies the right hand side of (4) by $`1/c`$ when applied to both entries. This estimate is the reason for introducing the extra dilation terms later.

## 3. Reducing the theorem to the operator

We will show the form is zero for the original sparse vectors with arbitrary bounded compactly supported real tests and the common finite factor $`1_{\widehat{\mathbb Z}}(l)`$, allowing $`1_{m\widehat{\mathbb Z}}(l)`$ instead. It suffices to prove this for one multiplier in each position, separate group parts and tensor products of tests in $`y,z`$. Indeed the original intervals may first be approximated by a fixed mesh. By the diagonal and single formulas of Section 2 this gives

```math
\mathbb E[(r-\bar r)Y_{I,J}\mid x,u,z,l]
```

with zero integral against the required vertical tests, for almost every $`x,u`$. The unmarked conditional pair identity handles $`\bar r`$. Integrate on the incidence, taking $`r`$ to encode the selection and weight. For varying deterministic intervals use inner and outer meshes, since the unselected full-window pair identity bounds the error by a constant times the excess length. This proves (2) for raw tests. Expression (4) permits the same passage for signed bounded horizontal weights by linearity.

For winners use [the line election argument](../relative-allocation/application.md#4-the-mixed-identity). Exclude first finitely many smaller rational multiples on a line. For a candidate with numerator $`n`$, an available competitor at a reduced ratio $`a/b<1`$ requires $`b\mid n`$. Inclusion-exclusion now uses just horizontal tests and fixed divisibilities. Independent columns with a common center disappear in the limit by [the structural election estimate](../pair-sparse/products.md#2-reading-products-on-columns). Products with the full bounding raw windows are integrable by the unmarked conditional pair identities and their finite first moments. Thus dominated convergence gives the assertion for the election.

If labels are first removed for the approximation version, use [the deletion estimate](../relative-allocation/application.md#4-the-mixed-identity). Conditional on the ordinary data, the error for each sparse count is $`O(\sqrt\epsilon)`$ in $`L^2`$, by domination by original removed winners in an enclosing window. The errors for ordered pairs are $`O(\sqrt\epsilon)`$ in $`L^1`$. The ordinary full structural window dominates the additional count and has bounded first moment. This gives the required uniform passage to the limit.
