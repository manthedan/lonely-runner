# Position and residue laws

[Main results and proof index](README.md)

Here we first prove two unweighted intensity formulas using only ordinary Haar measure. The first was used in [the lift estimate](lifts.md#2-the-third-column). We then apply the [conditional independence theorem](README.md#1-conditional-independence) to marked counts.

## 1. Real positions

Take three positions in the presentations of the theorem, with specified factors and fixed layers. Call a triple independent if its extended columns in each factor are linearly independent. In each participating factor let $`b`$ be the number of positions, $`s`$ the rank of their layer matrix and $`l=b-s`$. Suppose

```math
l\le d. \tag{12}
```

By [the dimension-one extension](README.md#3-horizontal-dimension-one) we also allow nonzero layers in horizontal dimension one. The condition always holds for $`d\ge3`$. For $`d=2`$ it only excludes the use of three zero layers in the same factor. All intensity statements refer to the limiting law. Take positions $`y=(x,z)=(Bj,N(vt+n))`$ in bounded windows, suppressing the layer index $`k`$. The expected counting measure of independent triples of positions is **product Lebesgue measure**.

Indeed use the [ordinary Haar law](../progressions/bases.md#2-joint-haar-law) factor by factor. Make unimodular transformations on layers and on the ordered tuple to put the layer matrix in Smith normal form, as in [the pair fiber calculation](../pair-incidence/fiber.md#1-separating-the-layers). The transformation of the tuple has absolute Jacobian one on positions. We have $`l`$ zero layers, followed by $`s`$ columns with nonzero layers $`a_i e_i`$ in distinct basis directions. The latter contribute independent Lebesgue intensities by averaging the corresponding offsets over the linear torus and summing all translates. It remains to count $`l`$ independent columns in the Haar unimodular linear lattice of dimension $`D=d+1>l`$.

Use Siegel's formula for the first nonzero column. Given one or two independent columns, [the next-column calculation](../pair-incidence/plane.md#3-the-third-column) gives Lebesgue intensity for a further independent column.
 In detail, condition on the prescribed positions and saturation type. If the saturated parallel lattice has covolume $`\Delta`$ in its span, the projection to the perpendicular complement has Haar law at covolume $`1/\Delta`$ by [the linear fiber law](../pair-incidence/fiber.md#3-the-linear-fiber). This complement has dimension at least two when another column is required. Its nonzero vectors have intensity $`\Delta`$, while uniform shear and summation along the parallel lattice give intensity $`1/\Delta`$ for their lifts. This proves the formula.

## 2. Original coordinates at finite primes

In the formula of §1, the three original vectors $`(j,n)`$ of finite coordinates carry **independent Haar probabilities** on their respective $`\widehat{\mathbb Z}^{D}`$, also independent of the real positions. It suffices to prove this modulo any positive integer $`m`$.

The Smith changes of §1 are invertible modulo $`m`$ on the tuple and preserve the ordinary Haar law, making the corresponding basis change on the offsets and layers. For each required offset $`W_i`$, use its uniform lift modulo $`mL`$ with $`L=M\mathbb Z^D`$ the linear lattice in a level-$`m`$ frame $`M`$. A column has real position $`M c_i+a_iW_i`$, $`c_i\in\mathbb Z^D`$, and prescribing its original coordinates at level $`m`$ prescribes $`c_i\bmod m`$. Multiplication by $`a_i`$ preserves the uniform torus law, so each fixed residue contributes $`m^{-D}`$ times Lebesgue measure, independently of the linear frame.

For the linear columns let $`C`$ denote the $`D`$ by $`l`$ integral matrix of their coordinates in the level-$`m`$ frame. Given a subgroup $`A\le(\mathbb Z/m)^l`$, require that every row of $`C`$ modulo $`m`$ be in $`A`$. Let $`R`$ be a row basis matrix of the preimage lattice of $`A`$ in $`\mathbb Z^l`$, with determinant of absolute value $`g=[(\mathbb Z/m)^l:A]`$. The condition amounts to $`C=C_0R`$ for an unrestricted integral $`C_0`$ of rank $`l`$.
 Changing variables on real positions thus gives intensity $`g^{-D}`$ times Lebesgue measure. This agrees with independent uniform rows. Subtracting proper subgroups inductively, the same agreement holds for each specified generated row subgroup.

For a given generated subgroup, the real position measure is the same for every residue matrix generating it. Indeed the Haar orientation of the linear lattice gives invariance under left multiplication by $`\mathrm{SL}_D(\mathbb Z/m)`$. This group acts transitively on such generators. To see this, reduce by the Chinese remainder theorem to $`m=p^e`$. A subgroup $`A`$ has at most $`l`$ generators by Smith normal form. From a generating $`D`$-tuple choose $`a\le l`$ rows mapping to a basis of $`A/pA`$. These rows generate $`A`$ by successive reduction modulo powers of $`p`$. By invertible row operations put these rows first and clear the others. Any other such first $`a`$ rows are obtained by an invertible $`a`$ by $`a`$ matrix, since the coefficient matrix expressing them in the first generating set is invertible modulo $`p`$. An unused zero row exists because $`a<D`$, and scaling it can correct the determinant. This proves transitivity, including the trivial subgroup. Independent uniform rows have the same invariance, proving the claimed joint intensity.

## 3. Arbitrary index tests

At each of the three positions take arbitrary selections among all horizontal indices in a fixed bounded window for $`Bj`$ with null boundary, omitting $`j=0`$ at layer zero. At each selected index prescribe a bounded scaled error interval $`I_j`$ and a set $`C_j`$ of allowed $`n`$ modulo a fixed $`m`$. The intervals have a common bound, and all selections, intervals and sets may vary with $`N`$. Use joint limiting laws retaining these tests and the ordinary observation. Under (12) the expected number of independent ordered triples of hits is

```math
\prod_{i=1}^3\lim\frac1N
\sum_{j\text{ selected in position }i}
|I_j|\frac{|C_j|}{m}, \tag{13}
```

taking converging subsequences throughout. This formula needs no assumption about the heights of pairs of speeds.

First use fixed intervals and residues on arbitrary sublists. On each compact ordinary chart only finitely many columns meet the bounding windows. For each independent triple their horizontal decisions are conditionally independent given the full ordinary observation by (1) and the two-column theorem. Each conditional mean is the single horizontal density on physical position $`Bj`$ and original horizontal finite coordinates. This applies also at a nonprimitive column, by including the mark on a multiple of the primitive representative and using [the single-column law](../pair-incidence/polarization.md#3-conditional-independence-and-one-column-laws) at the actual column. The vertical residue decisions and intervals are measurable in the observation. Integrate the product over the joint intensity of §§1–2, first summing in compact charts and then exhausting. The integral of each single horizontal density is the limit of its sublist size divided by $`N`$, giving (13). For variable intervals use a common finite mesh to round each interval inwards and outwards, admitting empty tests. The intervals then use finitely many endpoints and the selection and residue tests still permit arbitrary sublists. The difference of nominal answers tends to zero with the mesh size, which proves the formula. These statements concern the limiting law and do not assert convergence of uncapped finite third moments.

## 4. Elections

Let $`S`$ consist of distinct positive speeds selected in finitely many layers and bounded horizontal windows of the indicated presentations, each speed assigned one representation. At each rational center keep the least speed in $`S`$ having that center. The selections of sublists in the three positions use this same election. Then (13) holds for the independent triples of winning hits, with the three factors the limiting means after election. We can sum over any finite collections of layers for which each triple in use satisfies (12). In particular, given a winning count of mean $`t_0`$ and this dimension condition, the independent part of its third factorial moment is $`t_0^3`$.

Indeed restrict the exclusion tests to smaller speeds at ratios $`a/b<1`$ in lowest terms with $`b`$ bounded by a fixed constant. The test at speed $`v`$ is rejected at that ratio exactly when $`(a/b)v`$ belongs to $`S`$ and $`b\mid n`$. Thus (13) applies at a fixed common multiple of the denominators.
 The indicated individual means agree with the finite ones in the limit by the full single-column intensity and matching Riemann sums for the unmarked counts.

To remove the truncation, work on compact ordinary charts in a centered error window bounding all the tests. Any smaller rejecting speed at the same center also hits that window. Equal centers on independent columns have negligible probability by [the pair calculation](../pair-incidence/positions.md#1-uniform-integrability). For proportional columns the ratios in the finitely many local indices are bounded in height on each compact set. Thus the decisions agree on each compact cutoff in the limit once the ratio bound is large enough, as in [the two-selection argument](../level-pairs/two.md#7-structural-elections). The omitted tails are controlled by the integrable unmarked limiting counts of singles and independent triples. We may also use fixed common denominators in the original horizontal and layer indices, by multiplying all speeds and these indices by that denominator. This preserves the joint error and election laws by time dilation and preserves all the rank tests by an invertible real transformation on the columns.
