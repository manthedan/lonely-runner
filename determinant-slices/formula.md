# The real and finite determinant law

[Main results and proof index](README.md)

## 1. Square matrices

Let $`D=2`$ or $`3`$. Take a Haar unimodular lattice in dimension $`D`$, with ordinary data at all principal levels. For an ordered tuple of $`D`$ independent vectors, write $`Y`$ for the matrix of real positions and $`C`$ for the matrix of their original integral coordinates at the finite primes. Both determinants equal the same nonzero integer $`k`$, by the determinant-one normalization.

Write $`C_0`$ for the first $`D-1`$ columns and $`\gamma(C_0)`$ for the positive generator of the ideal of their maximal minors in $`\widehat{\mathbb Z}`$. It exists almost surely for independent integral Haar entries. In fact at a prime $`p`$ the probability of deficient rank modulo $`p`$ is at most

```math
\sum_{j=0}^{D-2} p^{j-D} = O(p^{-2})
```

by adding columns successively. Every local matrix has full rank over $`\mathbb Q_p`$ almost surely, for instance by successive conditioning on its columns.

For nonnegative tests the intensity on the determinant slice $`k\ne0`$ is the product of

```math
\frac{d\sigma(Y)}{|\nabla\det(Y)|_2}\quad (\det Y=k) \tag{3}
```

and the finite measure obtained by the following steps.

1. Sample $`C_0`$ with independent integral Haar entries and give it weight $`\gamma(C_0)1_{\{\gamma(C_0)\mid k\}}`$.
2. Sample the last column from integral Haar probability conditioned on determinant $`k`$, meaning Haar probability on the affine solution coset.

Here $`\sigma`$ is Euclidean hypersurface area. We prove the assertion directly and show that the finite measure can equally well be described with the last **row** sampled in the second step.

By the [real and finite position law](../three-marks/moments.md#1-real-positions) for fewer than $`D`$ independent columns, the first $`D-1`$ positions $`Y_0`$ have Lebesgue intensity and are independent of the Haar entries of $`C_0`$. The index of the corresponding tuple in its saturated sublattice is precisely $`\gamma=\gamma(C_0)`$ by the integral minor formula, since a finite orientation is invertible at every prime. Take a basis $`e_1,\ldots,e_{D-1}`$ of that saturated lattice and let $`\Delta`$ be its covolume in its span. Fixing the index matrix of the first columns in that basis leaves the $`e_i`$ determined by $`Y_0`$. Complete to a basis by a vector $`w`$ with

```math
\det(Y_0,w)=\gamma.
```

Thus the possible last vectors at determinant $`k`$ are exactly

```math
y=(k/\gamma)w+\sum_i n_i e_i,\qquad n_i\in\mathbb Z,
```

provided $`\gamma\mid k`$.

By [the linear fiber law](../pair-incidence/fiber.md#3-the-linear-fiber), the shear of the completion vector is uniform modulo the saturated lattice. More explicitly, at fixed level $`m`$ one may use a uniform shear modulo $`m`$ times that lattice while fixing the orientation modulo $`m`$ of the completed basis. To see this, start with any measurable choice of the uniform shear in a fundamental domain. Given the real frame the level orientation is uniform in the indicated determinant class. Replacing $`w`$ by $`w+\sum_i t_i e_i`$ for independent uniform $`t_i\bmod m`$ adds the same combination to its finite coordinates and preserves this uniform law. This randomization supplies the full shear domain modulo $`m`$ without changing the counted set.

The nonzero integer $`k/\gamma`$ preserves uniform probability on this shear torus. For each specified residue of $`(n_i)`$ modulo $`m`$, summing the translates therefore gives constant real area intensity $`1/(m^{D-1}\Delta)`$ on the plane of $`y`$. All $`m^{D-1}`$ residues together give intensity $`1/\Delta`$. Their uniform finite law is exactly the last-column coset law in step 2 modulo $`m`$. Indeed in the completed basis the last coordinate is fixed to $`k/\gamma`$ and the other coordinates run uniformly. This describes reductions of exact finite-prime solutions even when $`m`$ shares factors with $`\gamma`$.

The real coarea factor for this plane is

```math
|\nabla_y\det(Y_0,y)|_2=\gamma\Delta.
```

Thus the area intensity $`1/\Delta`$ is $`\gamma`$ times the coarea density. Integrating over $`Y_0`$ proves (3) and the two sampling steps. The calculation may use any finer finite levels for the first columns by taking a common multiple. It is independent of all choices of saturated basis.

## 2. Row or column sampling

For a positive integer $`M`$ take uniform integral Haar probability on all entries of a square matrix $`C`$ and multiply it by

```math
M1_{\{\det C=k\bmod M\}}. \tag{4}
```

As $`M`$ increases through factorials this converges on every finite residue test to the two-step measure in §1. In fact condition on the first $`D-1`$ columns. The total weight of the last-column solutions is

```math
\gcd(M,\gamma)1_{\{\gcd(M,\gamma)\mid k\}},
```

bounded by $`|k|`$. It converges pointwise almost surely to the weight in step 1. When $`\gamma\mid k`$, the conditional probabilities on all fixed residue classes converge to the step 2 probabilities. In a local integral basis making the determinant form a multiple of the final coordinate, the congruence fixes this coordinate to arbitrarily high precision at each specified prime, leaving all other coordinates uniform.

The claim follows by bounded convergence. Since (4) is invariant under transposition, the row and column descriptions agree. Coarea in (3) can also use any designated row. This proves [formula (2)](README.md#2-the-formula) for $`d=2`$, with the last row as the vertical variables.

## 3. A rank-one layer matrix

For $`d=1`$, take three positions with layer columns $`\lambda_i h`$ as in the statement. Choose $`T\in\mathrm{SL}_3(\mathbb Z)`$ with $`\lambda T=(0,0,1)`$ and use it on the right on the tuple. The first two new columns have zero layer and the third has layer $`h`$. Independence of the original three extended columns is precisely independence of the first two new linear columns.

By the [offset averaging calculation](../three-marks/moments.md#2-original-coordinates-at-finite-primes), the third column gives independent real Lebesgue intensity and independent uniform finite coordinates. For the first two apply §§1–2 with $`D=2`$. The determinant of their real positions is

```math
\det\begin{pmatrix} X\\ z\\ \lambda\end{pmatrix}
  =(\lambda\times X)\cdot z.
```

The same identity holds for the determinant of their finite coordinates. The change by $`T`$ preserves both real volume and the finite uniform measure on each complete row. Thus real coarea disintegration on the transformed coordinates is exactly the section in (2) after undoing $`T`$. On finite coordinates the substitution in (4) gives the same result with $`a(J)=\lambda\times J`$. The generator $`g(J)`$ is the one in §1 for the transformed horizontal row of length two, since the possible determinant values are unchanged. This proves the remaining case.
