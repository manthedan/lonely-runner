# Cancellation on the plane

[Main results and proof index](README.md)

## 1. A residual on one line

Use a [reduced horizontal basis](../level-pairs/collapse.md#1-statement), writing $`1/L_i`$ for its column lengths. Thus $`L_i\to\infty`$, $`\prod_i L_i\asymp N`$ and $`\|Bj\|\asymp\max_i|j_i|/L_i`$. Such a change only reindexes the functions. It also changes the description of the original horizontal residues by an invertible matrix at each finite level, which we can fix on a subsequence. The coefficient observations can be constructed in the new coordinates. Polynomial tests in the previous indices remain polynomial tests of the same degree.

Use a box $`B_C=\{j: |j_i|\le C L_i\}`$ with fixed $`C`$. Let $`r_N`$ be bounded, supported on this box, with

```math
\frac1N\sum_{j\in B_C}r_N(j)\psi_N(j)\longrightarrow0 \tag{1}
```

for every sequence of nilmanifold tests of bounded complexity in the [box approximation](../ray-colors/colors.md#2-approximation-on-the-box). Include subbox restrictions in (1), as allowed there.

Choose a fixed rational plane in a local frame. Choose integral columns $`b,c`$ forming a basis of the saturated lattice on this plane, namely the intersection with the frame's integer lattice. Use the ordered pair of columns with horizontal indices $`j,j'`$. Let $`v_i\in\mathbb Z^2`$ be finitely many pairwise nonproportional nonzero vectors, and put

```math
j(v_i)=v_{i1}j+v_{i2}j'.
```

At these indices take bounded functions $`f_{i,N}`$, with $`f_{1,N}=r_N`$.

**Cancellation claim.** On compact frame charts the limiting integral of

```math
\prod_i f_{i,N}(j(v_i)) \tag{2}
```

vanishes against every bounded continuous test of the ordinary data and any fixed finite coefficient system in the [pair theorem](../pair-incidence/README.md). In particular the conditional mean of (2) in any joint limit retaining these values is zero given the observations. This also covers any chosen finite list of nilmanifold marks, by reducing them jointly and reading them from the observations.

## 2. What the pair calculation gives

The product (2) is **one deterministic weight on the horizontal pair**, independent of the original vertical integers. Here it matters that the pair argument allows joint weights before its last factorization step. By [ordinary averaging](../pair-incidence/ordinary.md) and [restriction to the plane](../pair-incidence/plane.md), its limiting density with respect to the full observed pair incidence depends only on the following data.

* The real positions and original finite coordinates of $`b,c`$.
* The coefficient restricted to the plane at all fixed levels. In variables $`t_1,t_2`$ for the basis $`b,c`$ this is the class of

```math
C_{2,N}(j,j')(t_1,t_2)
  =\exp\left(\sum_\nu P_{\nu,N}(t_1j+t_2j')Y_\nu\right). \tag{3}
```

Use signed weights by linearity. These density statements are first for the pair incidence, so vanishing of the density there implies vanishing also on any local chart with the prescribed pair of columns. Indeed specifying the integral columns of a chart is a restriction measurable in the full observed incidence. Saturation can be imposed after taking the limit, since the original finite coordinates determine it as in [the type calculation](../pair-incidence/fiber.md#2-saturated-type).

To show vanishing on the indicated data it suffices to test real boxes, fixed residues and continuous functions of (3) at fixed levels. One can first work with unrestricted independent pairs in bounded position windows. The [numerator calculation](../pair-incidence/positions.md#2-the-two-numerators) applies with (2) multiplied by any such function of (3). It gives the product of vertical lengths and vertical residue masses times the horizontal sum, up to $`o(1)`$. The latter sum is

```math
\frac1{N^2}\sum_{j,j'} F(C_{2,N}(j,j'))
\prod_i f_{i,N}(j(v_i)), \tag{4}
```

with real horizontal windows and fixed congruences on the two indices. We may use rectangular index boxes in $`j_i/L_i,j'_i/L_i`$, since the matrices $`B\operatorname{diag}(L_i)`$ have invertible limits after extraction. Approximating the resulting real cutoffs by boxes loses arbitrarily little in (4) by boundedness and the shrinking mesh. We can enlarge fixed boxes containing the two indices and all required combinations whenever needed.

## 3. Interpolation away from one direction

Use the notation $`U_s,\Lambda_s(m)`$ of [polynomial sampling](../pair-incidence/polarization.md#1-sampling-several-independent-horizontal-indices). The logarithms of elements of $`U_s`$ lie in

```math
\bigoplus_{a=1}^A\mathcal P_a(\mathbb R^s)\otimes V_a
```

with $`\mathcal P_a`$ homogeneous of degree $`a`$. The periods have logarithmic coordinates in $`mL\mathbb Z`$ in fixed rational monomial bases, with the same $`L`$ in dimensions one and two after increasing the divisibility if needed. Take $`A+1`$ distinct integral slopes, avoiding every line of the $`v_i`$, and use directions $`w=(1,q)`$ at those slopes. Restriction to $`\tau w`$ gives a homomorphism from $`U_2`$ to $`U_1`$. Its value on (3) is a function of $`j(w)`$ alone.

For a fixed requested level $`m`$ take a sufficiently divisible $`m'`$ so that simultaneous equality of these restrictions at level $`m'`$ implies equality of plane classes at level $`m`$. In detail, take two group elements $`z,z'`$. The logarithm of $`z^{-1}z'`$ restricts on every chosen line to a polynomial with coefficients in $`m'L\mathbb Z`$ if their line classes agree. For each $`a`$, invert the Vandermonde matrix on the first $`a+1`$ chosen slopes. Taking $`m'/m`$ divisible by all of the inverse denominators shows the original coordinates of this logarithm lie in $`mL\mathbb Z`$. This proves the implication without subtracting logarithms of two representatives.

Restriction at level $`m'`$ is continuous on the compact plane quotient at that level. The projection to the level-$`m`$ plane quotient is constant on each fiber of this restriction map, so it factors continuously through the compact image. Consequently $`F`$ in (4) is uniformly approximable by finite sums of products of continuous functions of the individual restrictions, by Stone–Weierstrass on the image. Thus the new factors are bounded functions of indices $`j(w)`$, with all the $`w`$ nonproportional to $`v_1`$.

## 4. Finishing the estimate

Each resulting sum is the [line cancellation calculation](../ray-colors/colors.md#3-cancellation-on-a-line) on two independent columns. We recall why that calculation needs no condition on the speed relations once (4) has been obtained.

Include the two column box constraints and the fixed residues as functions on the coordinate directions, first splitting into separate residue classes. If a coordinate direction is proportional to $`v_1`$, put its restrictions on the distinguished value instead, including the required integrality after dividing by the nonzero multiplier. This keeps (1) by subbox and congruence restriction. Encode each index by a linear mixed-radix map into $`\mathbb F_p`$ for a prime $`p\asymp N`$, injective on a box containing the column ranges, the fixed integer combinations and the support of the residual. The fixed constants in the radices and in $`p`$ can be chosen after all forms are fixed. As in the cited calculation, the encoded residual has Gowers norms $`U^l=o(1)`$ for every fixed $`l\ge2`$, by (1) and the cyclic inverse theorem used there.

After extending the functions by zero the encoded sum agrees up to bounded normalization with an average on two field variables. The column constraints recover the two indices, including the case when a constraint was put on the distinguished value. Every other form admits a translation direction over $`\mathbb F_p`$ giving zero on that form and one on $`v_1`$ for all large $`p`$. Cauchy–Schwarz once per other factor, padding with constants to use at least two steps, bounds the average by a constant times one of the vanishing norms. This proves (4) tends to zero, and proves the claim.
