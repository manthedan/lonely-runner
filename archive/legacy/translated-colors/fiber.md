# Averaging the offset with all linear colors fixed

[Main results and proof index](README.md)

Use the single translated presentation of [the frame calculation](frames.md), so $`Q\to\infty`$ and $`Q=o(N)`$. We need cancellation of an isolated residual on a **linear** column, even in products involving affine columns. The special feature here is that the selected values on linear columns can be arbitrary. We prove a conditional averaging statement keeping those values.

## 1. The coefficient fiber

Use the [coefficient group construction](../nil-marks/coefficients.md) for one fixed finite system of nilmanifold marks. After the [reduction](../nil-marks/reduction.md) use the physical coefficient $`u_N`$ in (2) of the coefficient chapter. Its scalar polynomials are independent in the sense of that reduction. Put $`E=\mathbb R^2`$, $`F=E\oplus\mathbb R`$, and write $`U`$ for the group on $`F`$, with periods $`\Lambda(m)`$ at a sufficiently divisible fixed level. Let $`U_0`$ be the coefficient group on $`E`$, embedded by ignoring the last variable, and write $`I`$ for the kernel of restriction $`U\to U_0`$.

For $`a\in E`$ put

```math
(S_a z)(X,k)=z(X-a k,k),\qquad
G=E\ltimes U,\qquad (a,z)(b,w)=(a+b,z S_a w).
```

The subgroup $`\Gamma=(m\mathbb Z^2)\ltimes\Lambda(m)`$ is a lattice. The group $`G`$ is connected, simply connected and nilpotent. Indeed brackets with a translation differentiate in a linear variable and add one power of $`k`$. A nonzero iterated bracket has only boundedly many coefficient entries by the nilpotence of the target Lie algebra, and only boundedly many translations by the polynomial degree bound. The rational monomial bases give rational structure constants. Compactness of $`G/\Gamma`$ follows by first reducing the translation and then reducing coefficients in the translated frame. These fixed rational nilmanifolds and their rational subgroups use adapted Mal'cev bases for the one-variable [quantitative Leibman theorem](../nil/inputs.md#1-one-integer-variable).

Projection to $`U_0`$ by restriction is a homomorphism with kernel $`L=E\ltimes I`$. The preimage of the identity coset in the projected quotient is $`L/\Gamma_L`$, where $`\Gamma_L=L\cap\Gamma`$, because restriction maps the lattice onto the projected periods. Over a local representative $`z_b`$ in the base, use the section $`(0,z_b)`$. The whole quotient there is parametrized by

```math
(0,z_b)\,n\Gamma,\qquad n\in L/\Gamma_L.
```

The conditional Haar measure on this fiber is Haar in $`n`$. An elementary Lie algebra fact to be used twice is

```math
\operatorname{Lie}(I)=[E,\operatorname{Lie}(U)]
  \quad\text{as a linear span},\qquad
G_{\mathrm{ab}}=E\oplus (U_0)_{\mathrm{ab}}. \tag{1}
```

In each homogeneous degree the coefficient Lie algebra contains the full monomial space tensored with its multiplicity space. Every monomial involving $`k`$ can be obtained by differentiating one with one fewer $`k`$, in a fixed linear direction, and multiplying by $`k`$. This proves the first equality. The second follows by taking the quotient by $`I`$ and then abelianizing.

Choose a compact ordinary linear frame chart at level $`m`$ with representative

```math
K=\begin{pmatrix}x/N&y/N\\ U'&V'\end{pmatrix},
  \qquad w=K^{-1}\binom01=\frac1N\binom{-y}{x}.
```

The original affine frame can be written above $`K`$ with physical offset $`p=(0,N\phi)^T`$ by using the block diagonal linear recharting alone. In this chart the original observation corresponds to the point of $`G/\Gamma`$ given by

```math
(K^{-1}p,z),\qquad
z(X,k)=u_N(KX,k)
  =\exp\left(\sum_i P_{i,N}(xX_1+yX_2)Y_i\right)
\ \in U_0. \tag{2}
```

Here $`U',V'`$ are real vertical entries and $`Y_i`$ are fixed Lie algebra directions from the reduction. Indeed left multiplication by the inverse linear frame brings the offset and physical coefficient to these coordinates and right periods act by exactly $`\Gamma`$. The reduced linear observation is the linear frame with the coefficient coset of $`z`$. A translation of the original offset by a vertical amount $`b`$ in physical units changes the displayed point by **left multiplication** by $`(b w,1)`$, because $`S_{b w}z=z`$ in (2). In fiber coordinates it acts by left translation by

```math
l=(0,z_b)^{-1}(bw,1)(0,z_b)\in L, \tag{3}
```

where $`z_b`$ is a local representative of the reduced coefficient coset.

## 2. The averaging claim

In the unweighted law, for a bounded continuous compactly supported coefficient test $`F_1`$ above this linear chart, let $`P F_1`$ denote its Haar integral over $`n`$ at the reduced linear observation. If $`B_N`$ is a bounded product of arbitrary colors on fixed linear columns in the linear chart with a continuous compact frame cutoff, then

```math
\mathbb E B_N\,(F_1-PF_1)=o(1). \tag{4}
```

We may subdivide the reduced coefficient space into finitely many charts with continuous partitions of unity. The projection is continuous in each chart by compactness of the fibers. The unweighted linear and affine coefficient observations have their ordinary Haar limits by [the coefficient lemma](../nil-marks/coefficients.md#3-the-limiting-measure), since the unique primitive relation has scaled length tending to infinity. All compact linear chart closures may be taken inside larger charts.

We use the following consequence of the single-variable quantitative Leibman theorem. Suppose the averaging translates $`n,l n,\ldots,l^{T-1}n`$ on a fixed compact nilmanifold $`L/\Gamma_L`$ have a possibly varying step $`l`$, and the law of $`\chi(l)`$ for each nonzero horizontal character has a limiting distribution without an atom at zero. Then the expectation of the absolute discrepancy from Haar of an average against a fixed continuous test tends to zero, in the order of limits $`N\to\infty`$ and then $`T\to\infty`$. This is uniform in the initial point, even if it depends on the step. Indeed approximate by a Lipschitz test. For any fixed error tolerance only finitely many nonzero characters of bounded modulus can witness failure by [GT Theorem 2.9](../nil/inputs.md#1-one-integer-variable). Failure requires $`\|\chi(l)\|\ll1/T`$ for one of these, since the orbit is linear. The same conclusion holds for a uniformly bounded equicontinuous family of tests by compact approximation, and with bounded cutoffs on the base. For cutoffs, it suffices that the upper limiting mass near zero of each character tends to zero on the relevant base charts.

We distinguish two cases after extraction.

### Bounded $`A`$

Here $`|B|/N\to\infty`$. In the phase parameter $`t`$ with phases $`(At,Bt)`$ use the shifts $`t+s/(NB)`$ for $`0\le s<T`$ with $`T`$ fixed. The change of the linear frame for the $`s`$-th shift is left multiplication by a vertical shear with entry $`s AN/B=o(1)`$. The linear colors in the moving chart are unchanged. The affine offset increases by $`(0,s)^T`$ and the linear shear fixes the original physical offset. The shear also fixes the physical coefficient. Thus the effect on $`F_1`$ is, up to a uniformly vanishing error at fixed $`T`$, the translation of (3) with $`b=1`$ repeated $`s`$ times. The reduced observation changes only by the small shear. The compact cutoffs justify these comparisons by uniform continuity also at support boundaries.

At the limiting linear Haar law $`K`$ is locally Haar and the base coefficient is independently Haar in the chart. Hence for every nonzero horizontal character $`\chi`$ of $`L`$ the value $`\chi(l)`$ in (3) has no atom at zero modulo one. Indeed the real lift of the character on the logarithm of $`l`$ is polynomial in $`w,\log z_b`$ and linear in $`w`$. It is not the zero polynomial. The linear span of the conjugates of $`E`$ by $`U_0`$ maps onto $`\operatorname{Lie}(L)_{\mathrm{ab}}`$. To see this, it includes $`E`$ and $`[E,\operatorname{Lie}(U_0)]`$ by differentiation. These brackets span all coefficient monomials of omitted degree one. All terms of omitted degree at least two belong to $`[E,\operatorname{Lie}(I)]`$ and vanish in the abelianization. This proves the assertion. The vector $`K^{-1}(0,1)^T`$ has an absolutely continuous law on each ordinary chart since the map is a submersion. Thus the zero set of the polynomial modulo one has measure zero. Time invariance, the finite shifts and the preceding orbit estimate imply (4).

### Diverging $`A`$

Here $`A=o(N)`$. Choose integers $`j_N`$ and $`\lambda_N=j_N/A`$ so that the scalar list for degree one in (2) remains independent on adjoining the coefficient $`\lambda_N`$. More explicitly write $`P_{i,N}(t)=\alpha_{i,N}t`$ for the linear coordinates. Require

```math
N\left\|h\lambda_N+\sum_i h_i\alpha_{i,N}\right\|\to\infty
  \quad(h\in\mathbb Z\setminus\{0\},\ h_i\in\mathbb Z).
\tag{5}
```

For each fixed tuple and each fixed bound on the left, the proportion of $`j_N`$ modulo $`A`$ violating that bound is $`O_h(1/A+1/N)`$ with a constant also depending on the bound. A diagonal choice gives (5).

Translate the phase $`\phi`$ by $`s m\lambda_N`$ for $`0\le s<T`$. Conditional on $`\theta`$, this permutes the $`A`$ allowed values, leaving all linear observations and colors unchanged. The shift on the fiber is (3) repeated $`s`$ times with

```math
bw=m\lambda_N(-y,x)^T.
```

We show that the law of $`l\Gamma_L`$ tends to Haar on the fiber over every compact linear chart with a reduced coefficient cutoff, in the unweighted measure. We require this statement with no linear colors in the cutoff, since we will use the absolute discrepancy estimate and boundedness of the colors.

Consider the auxiliary polynomial sequence indexed by the two integers $`x,y`$,

```math
g_N(x,y)=\left(m\lambda_N(-y,x)^T,\ z\right)\in G \tag{6}
```

with $`z`$ as in (2). This sequence equidistributes in $`G/\Gamma`$ on every fixed positive-volume rectangular subbox in $`(x/N,y/N)`$ with each fixed pair of residues modulo any fixed modulus.

Here are details of the polynomial assertion. In a fixed rational Mal'cev basis the coordinates are polynomial of bounded degree. The group has a rational filtration with all coordinate weights at least this bound, for instance by repeating lower central terms a fixed number of times. In the abelianization (1), the horizontal characters evaluate by rational linear combinations of the two translation coordinates and the coefficient polynomials in the abelianization of $`U_0`$. In each degree the latter are the scalar list evaluated at $`xX_1+yX_2`$, followed by a fixed rational matrix of full row rank in the direction spaces, as in [the abelianized coefficient calculation](../nil-marks/coefficients.md#projection-modulo-the-commutator-subgroup). Thus for a fixed nonzero horizontal character the highest nontrivial homogeneous component of its real phase in $`x,y`$, of degree $`b_1`$ say, has at least one coefficient $`p_N`$ such that

```math
N^{b_1}\|D p_N\|\longrightarrow\infty
  \quad\text{for every fixed }D\ge1. \tag{7}
```

Indeed each monomial of that degree has a nonzero binomial coefficient, and the independent scalar inputs preclude a bounded rational combination at scale $`N^{-b_1}`$. At degree one (5) also handles the translation part. Clear all fixed rational denominators here. If the character is supported on the translation part alone, use (5) directly.

For clarity, only one-variable equidistribution is needed to pass from (7) to (6). If a fixed Lipschitz test has discrepancy bounded below, first parameterize the fixed residue rectangle by two integer intervals. For any fixed integer slope $`a`$ partition that rectangle into lines in direction $`(1,a)`$. There are $`O_a(N)`$ lines. The proportion on lines shorter than $`c_a N`$ is arbitrarily small for sufficiently small fixed $`c_a>0`$. One line of length comparable to $`N`$ must have discrepancy bounded below by a fixed fraction of the original one. The character bound of GT Theorem 2.9 depends on this fraction, the test and the fixed filtration, independently of $`a`$. There are therefore only finitely many possible nonzero characters. Repeat with a fixed set of more slopes than the number of these characters times the degree bound, taking a further subsequence to freeze the character choices. One character occurs at more than its highest degree $`b_1`$ in slopes. The top coefficient of the univariate phase at each such slope is a fixed modulus power times the homogeneous component at $`(1,a)`$, independent of the line intercept. The inverse bounds put a fixed integer multiple of each of these coefficients within $`O(N^{-b_1})`$ of an integer. Invert the fixed rational Vandermonde matrix and clear denominators to contradict (7). This proves equidistribution.

The linear frame unfolding of [the frame formula](frames.md#1-a-frame-formula) assigns mass $`O(1/N^2)`$ to each pair $`x,y`$ in a compact chart and a continuous weight in $`(x/N,y/N)`$ after integrating the vertical row. It restricts to fixed residues and coprimality. The latter may be imposed through a fixed cutoff with arbitrarily small error by ordinary pair counting. Hence (6) has Haar limit also with the ordinary linear chart weights. Now $`S_{bw}z=z`$, so

```math
g_N(x,y)\Gamma=(bw,1)(0,z)\Gamma
  =(0,z_b)\,l\Gamma
```

with $`l`$ from (3). Local disintegration gives the asserted Haar law of the step, including reduced coefficient cutoffs. In particular every nonzero horizontal character on the fiber has vanishing limiting mass near zero as the neighborhood shrinks. The orbit estimate of §2 now gives (4) by averaging over the exact translations of $`\phi`$ and then letting $`T\to\infty`$.

## 3. Cancellation on a linear line

Take any fixed compact chart test with a distinguished residual on an integral linear index $`Tu/b_0`$ with $`u_3=0`$, and no proportional color in the same factor. We allow rational changes of frame as in [the original proof](../ray-colors/frames.md#4-forms-on-the-index-matrices). In the common chart combine any other affine terms proportional to one another. Decompose each of these combined affine functions anew on the index box. All terms containing an affine residual vanish by [affine cancellation](frames.md#3-an-isolated-residual-on-an-affine-column), since those affine columns are now isolated. The other affine terms can be replaced by fixed-complexity nilmanifold tests with arbitrarily small error in unweighted expectation by [the single-form estimates](frames.md#2-counts-and-single-forms). These steps can be made after passing to further subsequences as needed.

Subdivide the compact chart so that its projection to the linear data lies in a fixed linear chart using a fixed integral recharting. Then the linear colors are bounded functions of the indicated linear columns, multiplied if necessary by a continuous reduced cutoff equal to one on the relevant support. The other part of the product, including the original cutoff, is a continuous coefficient test as in (4), up to uniformly vanishing error by the nilmanifold reduction. Raise the fixed level when necessary. All original tests and distributions project consistently. By (4) we may replace this test by its continuous projection to the linear coefficient observation.

By [evaluation on a grid](../ray-colors/colors.md#4-reading-coefficient-tests-as-column-colors), on compact charts this projection is uniformly approximable by finite sums of products of continuous frame weights and nilmanifold tests on linear indices. Indeed the grid values there are polynomial functions of the index in fixed rational nilmanifolds. Continuous output functions can be approximated by Lipschitz ones. Any new test proportional to the distinguished form can be absorbed into its residual. Orthogonality to all fixed-complexity nilmanifold tests is preserved because that class is closed under bounded finite products and fixed rational dilations on fixed residue classes. Thus the cyclic inverse argument still applies to this product. The linear phase is uniform, so [the independent-phase calculation](../ray-colors/colors.md#3-cancellation-on-a-line) in one dimension gives cancellation on the isolated linear line. Let the fixed approximation errors go to zero. The subsequences can be taken inside any subsequence of alleged failure, proving cancellation in general.
