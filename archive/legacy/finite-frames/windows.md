# Common primes and empty windows

[Results](README.md) · [Homogeneous components](groups.md)

## 1. Divisibility

We prove [Theorem 2](README.md#2-consequences). Use a typical width from Theorem 1 for each finite tuple of indices and fixed dimensions, with the block pattern specified. Start with one coset from each of the blocks. In bases of the ordinary lattices it suffices to test all nonzero rational vectors and all nonzero rational linear forms. The test is countable and the bases can be chosen as functions of the real lattices. The identification with actual rational vectors uses their full rational spans.

Take one factor of dimension $`d`$. For any such test, at all large primes the coefficients are integral and nonzero on reduction. In the notation of [Frames §2](frames.md#2-adèlic-matrices) use the reduced column $`c=g_p e_1`$ and row $`r=e_1^{\mathsf T}g_p^{-1}`$. For testing vanishing, scaling them by units does not matter. Theorem 1 allows us to take $`c`$ uniform nonzero and $`r`$ uniform given $`r c=1`$. Indeed the stabilizer of $`e_1`$ in the special linear group acts transitively on the rows pairing to one with it, by adding arbitrary first-row entries. Different primes and different representatives of blocks give independent tests.

For a displacement vector $`v`$ the test is $`v c=0`$. For a frequency with coefficient column $`a`$ it is $`r a=0`$. A single such test has probability $`(p^{d-1}-1)/(p^d-1)`$. Nonproportional pairs of the same kind within a factor impose two independent equations at all sufficiently large primes and have joint probability $`O(p^{-2})`$. A mixed pair within a factor also has this upper bound. Indeed conditionally on $`c`$, the second test is impossible if $`a`$ is proportional to $`c`$, and otherwise has probability $`1/p`$. The same upper bound holds across different factors by independence. Summability and Borel–Cantelli now exclude infinite coincidences in all these cases. Each individual test succeeds infinitely often by independence over primes and the divergence of their reciprocal sum.

Within a block the map $`M`$ of (1) is unique up to rational scalar by [Lemma 1](frames.md#1-a-test-at-one-place). It multiplies the physical displacement by the idèle $`b`$. The corresponding transformation $`a\mapsto a M^{-1}`$ on forms multiplies the frequency by $`b^{-1}`$. These changes preserve divisibility at all but finitely many primes, as does nonzero rational rescaling. This proves both directions of the classification after taking countably many tuples. If the ratio of two elements in a single space belongs to $`F`$, all but finitely many prime divisors of its denominator element are shared. Apply the classification in that space to finish Theorem 2.

## 2. Simultaneous short vectors

A useful consequence of Theorem 1 is that for any finite selection, now allowing repeated blocks, all the ordinary lattices can have arbitrarily short vectors simultaneously, on any positive restriction invariant under (3). More precisely fix the dimensions and suppose $`h\Delta_i`$ are bounded above and below by positive constants. Then for almost every $`h`$ in any given compact interval of positive widths and any $`\rho>0`$ there is positive conditional probability that

```math
\text{for every selected index }i,\qquad
0\ne v_i\in D_i,\qquad |v_i|_h<\rho. \tag{14}
```

Fix the block pattern and use one representative index $`j`$ in each block. For each other index $`i`$ in that block, normalize the choice $`M:U_j\to U_i`$ in (1) by making the idèle norm $`\prod_p|b_p|_p`$ equal to one. This fixes the absolute rational scale by the product formula. Fix the sign by requiring the unit part of $`b_3`$ to be one modulo three. These measurable choices are invariant under (3), since the physical spaces and drifts stay unchanged. The equalities in (1) give $`P_i M=M P_j`$.

On increasing invariant restrictions impose for common constants $`C_0`$ and positive integer $`n_0`$

```math
|M v|_h\le C_0 |v|_h,\qquad
n_0 b K\subset K,\qquad n_0 M M_{j,f}\subset M_{i,f}.
```

The last two hold eventually along factorials by compactness and openness. The norm and hidden subgroup tests are invariant because both real spaces and both finite modules transform by the same multiplication. Now $`n_0 M`$ takes $`D_j`$ into $`D_i`$. It suffices to take a short enough normalized vector in every representative. Theorem 1 gives positive probability on each positive restriction by independence and the full support of Haar on unimodular lattices. In each dimension $`d\ge2`$ a positive diagonal determinant-one transformation can give the first basis vector arbitrarily small length. This proves (14) by countable exhaustion and rational thresholds.

We may equally use time windows $`[-h/2,h/2)`$ throughout. Indeed simultaneously translate each component and its window forward by $`h/2`$, retaining the hidden positions. This preserves the law at each $`h`$ and commutes with (3) on the component and width together, so also transports all allowed restrictions. The metric and subgroup are carried along by [the shift rule](../finite-blocks/components.md#2-the-lattice-of-one-coset).

## 3. Conditional probability of seeing a member

Fix a bounded interval $`I`$, a positive invariant event of components and $`0<\epsilon<1`$. Choose $`H_0>0`$ with $`I\subset(-H_0/2,H_0/2)`$. We work at $`H_0<h<2H_0`$ with the centered window. Write $`c_i`$ for the rates and $`c`$ for their common sum bound, the ambient intensity. Since $`\sum_i c_i\le c`$, on a positive invariant subevent we can choose a fixed finite initial list with tail sum less than $`\epsilon/(8H_0)`$. The omitted cosets therefore contribute a probability below $`\epsilon/4`$ of any point in the window with finite coordinate in $`K`$, by [the component intensity](../finite-blocks/components.md#1-rates-and-ordering). If the list is empty this already suffices.

Restrict further with positive probability to fixed dimensions and positive lower rate bounds on the chosen list. Use (5) for the centered window. All these restrictions can be imposed by a countable exhaustion. In each selected coset consider the [hidden position](../finite-blocks/components.md#2-the-lattice-of-one-coset) probability $`\mu_i`$ for the centered window. For fixed $`\eta>0`$ there are increasing invariant cuts on which two independent draws from each $`\mu_i`$ have difference in

```math
B_{i,L}\times N^{-1}M_{i,f}
```

with probability $`>1-\eta`$, where $`B_{i,L}`$ is the real radius $`L`$ ball in the metric of the coset. Indeed increase $`L`$ along integers and $`N`$ along factorials. Invariance follows from the transformation of differences and shape data by the same rational scaling. Fix such a cut of positive probability with $`2H_0 c\eta<\epsilon/4`$. All cuts in this argument after the choice of the interval of widths are invariant conditions on the entire positive width axis, evaluated in that interval.

By averaging the second draw we can center the indicated box in each hidden space to contain probability $`>1-\eta`$. Actual points outside these boxes with ordinary finite coordinates in the window have total expected count less than $`2H_0 c\eta`$, by the formula $`c_i h\,dz\,\mu_i(dy)`$ there.

Now choose $`J`$ large and apply (14) with $`\rho=1/J`$ on this restriction. In each resulting component, any one actual point inside its box with finite coordinate in $`K`$ forces at least $`J`$ distinct candidates of the translated lattice in the enlarged box with real radius $`L+1`$ and the same finite restrictions. Indeed add the lattice points from $`0,v_i,\ldots,(J-1)v_i`$. The two finite parts stay in their sets by the definition of $`D_i`$. By Haar translation the expected number of candidates there is

```math
\frac{\operatorname{vol}_{d_i}(B_{L+1})\,
N^{d_i-1}}{\Delta_i},
```

where the numerator uses ordinary Euclidean volume. To see the normalization use the basis of $`D_i`$. The finite subgroups $`K,M_{i,f}`$ together have unit volume in those coordinates by (2), and the real covolume is $`\Delta_i`$. Dividing real volume by $`\Delta_i`$ makes the full diagonal lattice have covolume one in the product.

The last expectation is bounded uniformly on the cuts. Divide by $`J`$ and sum over the finite list, choosing $`J`$ so large that the result is less than $`\epsilon/4`$. Together with the two omissions this proves $`\Pr_\omega\{Y(I\times K)>0\}<\epsilon`$ on a positive measure set of components, since (14) holds with positive probability at almost every width on the cut. This proves [Theorem 3](README.md#2-consequences).
