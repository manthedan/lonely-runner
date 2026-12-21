# Real shears on the ordinary observations

[Main results and proof index](README.md)

Use the [observation system](../pair-incidence/README.md#1-presentations-and-observations) at a fixed level with the [polynomial coefficient spaces](../nil-marks/coefficients.md#1-the-coefficient-group-and-its-lattice). Write $`E=\mathbb R^{D}`$ with last vector $`e`$, $`F=E\oplus\mathbb R^r`$. Real time shifts act on a factor by left multiplication by

```math
\exp(t e\alpha)=I+t e\alpha,\qquad
\alpha=(\alpha_E,\alpha_h),\qquad \alpha_E(e)=0,
```

with coefficient component the identity. The rows are fixed real vectors that may differ across factors. Use the same $`t`$ in every factor. The measure is product Haar probability.

**Invariant functions.** On a factor with $`\alpha_E\ne0`$ discard that factor altogether. On every other factor form

```math
S=\{k\in\mathbb Q^r:\alpha_h k=0\}.
```

Keep the ordinary linear frame, the offsets on $`S`$ and the coefficient restricted to $`E\oplus S_{\mathbb R}`$, using a basis of the primitive lattice in $`S`$. Then the functions invariant under the joint action are precisely the functions of these retained data. This includes the case of observations at all principal levels, by taking conditional expectations at increasing finite levels.

The retained observations are fixed, since the real shear is the identity on their coordinates. For the converse we give the details, especially when a layer row is irrational. Work in the strongly continuous unitary representation on $`L^2`$ by left translations. If a unit vector is fixed by $`g_n`$ and $`g_n h_n g_n^{-1}\to h`$ with $`h_n\to1`$, then it is fixed by $`h`$, since the norm of the difference after applying the conjugate equals the corresponding norm for $`h_n`$.

## 1. A nonzero linear row

Fix a factor with $`\alpha_E\ne0`$. Conjugate by a real offset translation so that $`\alpha_h=0`$ there. One can do this by solving $`\alpha_E Y=\pm\alpha_h`$ with the appropriate sign in the change of basis.
 A real linear choice of coordinates reduces the flow in that factor to $`u_t=I+t E_{12}`$. Here $`E_{ij}`$ are matrix units. Apply the conjugation criterion with $`g_n`$ the whole joint flow at time $`n`$ and $`h_n`$ a determinant-one diagonal matrix in this one factor with first two entries $`e^{s/n},e^{-s/n}`$. The conjugates tend to $`u_{-2s}`$ in the one factor alone.

For $`\lambda>0`$ we have

```math
u_t(I+(\lambda-1)E_{21}/t)u_{-t/\lambda}
\ \longrightarrow\
\operatorname{diag}(\lambda,\lambda^{-1},1,\ldots,1).
```

The same norm argument therefore gives invariance under this diagonal group. Conjugation by it gives invariance under the elementary shears between any two coordinates of different weights, hence under the full linear special group by elementary commutators. It also gives invariance under every offset translation in the first coordinate, and therefore every offset translation by the linear action.

Apply the conjugation criterion with diagonal groups to the one-parameter subgroups of the coefficient group $`U`$. Every monomial of positive degree in $`E`$ which has a nonzero diagonal weight is thereby fixed as an action. More explicitly, the invariant vector is fixed by exponentials of that monomial in every coefficient direction in the corresponding space $`V_b`$. The linear group generates all powers of linear forms on $`E`$ from a pure power of the first variable, allowing fixed extra monomials in the layers. Such powers span the homogeneous polynomials of the given degree. The orbit of a monomial with one first variable and the remaining degree in the layers under offset translation also supplies every pure layer monomial by subtraction in the Lie algebra. Thus all of $`U`$ fixes the vector. We have used here that the stabilizer of a vector is a closed subgroup, with Lie algebra closed under linear combinations. This proves invariance under the whole factor and permits its deletion by transitivity of the action.

## 2. Shifts of the offsets

Now take one remaining factor, so $`\alpha_E=0`$. With the notation of [the coefficient calculation](../nil-marks/coefficients.md#1-the-coefficient-group-and-its-lattice), write

```math
\mathfrak u_j=\bigoplus_b\mathcal P_b(F)\otimes V_{b,j},\qquad
\mathfrak i_j=\ker(\text{restriction to }E\oplus S_{\mathbb R}
\text{ on }\mathfrak u_j).
```

Each $`\mathfrak i_j`$ is an ideal invariant under the full frame group. Starting at the deepest nontrivial lower central layer and working down, suppose invariance under $`\exp\mathfrak i_{j+1}`$ has been proved. We work in this invariant subspace, using the quotient by that normal subgroup. There $`\mathfrak i_j`$ modulo $`\mathfrak i_{j+1}`$ is central in the coefficient algebra.

Let $`\mathcal N`$ denote the infinitesimal shear action on the coefficient algebra,

```math
\mathcal N z=-(\alpha_h k)\partial_e z.
```

For $`z\in\mathfrak u_j`$, all $`\mathcal N^m z`$, $`m\ge1`$, lie in $`\mathfrak i_j`$, so their images in the quotient commute with $`z`$ and each other. The invariant vector is fixed by the exponentials of all these images. Indeed, taking the joint flow at time $`n`$, conjugate the single-factor $`\exp(cz/n^m)`$ with $`c`$ real. Its logarithm in this factor is

```math
c\sum_{l\ge0} n^{l-m} \mathcal N^l z/l!.
```

The sum is finite by nilpotence of $`\mathcal N`$. Start at the highest nonzero $`m\ge1`$ and then decrease $`m`$. Because the higher terms commute with every other term and already fix the vector, we can remove them before taking limits. The norm argument at the start gives invariance under the required exponentials.

In the quotient, this gives the whole torus action of $`\mathfrak i_j/\mathfrak i_{j+1}`$ by taking closures on coefficient fibers. To see this, use the frame coordinates for that torus. Frame substitution preserves the space

```math
(\alpha_h k)\,\mathcal P_{b-1}(F)\otimes V_{b,j}
```

because it fixes the layer coordinate. This space is the degree $`b`$ image of $`\mathcal N`$ before quotienting.
 The periods in these coordinates are rational, so a character annihilating this image also annihilates the same spaces with $`\alpha_h`$ replaced by every rational row killing $`S`$. In fact for each rational monomial and multiplicity direction the vanishing gives a rational linear equation on the row, hence one holding throughout this rational span. The polynomials so obtained span the kernel of restriction, as can be seen by taking $`S`$ to the initial coordinate space by an integral layer basis change. There is consequently no nontrivial character on this torus annihilating all the images. This argument on the fibers is justified by first using countably many translations dense in the image, then their closures. This finishes the induction.

The remaining coefficient variable is exactly the restricted one. Restriction is surjective on period groups by extension using no omitted variables, and the kernel acts transitively on the fibers. Its observation in the restricted frame does not use the omitted ordinary offsets. These facts also follow from [the finite-level reduction](../pair-incidence/lifts.md#1-when-some-other-variable-is-needed-for-a-unit).

## 3. The remaining ordinary offsets

Take a layer basis keeping $`S`$ first in each remaining factor. Conditional on the retained data, the omitted offsets have independent uniform torus laws in the linear frames. This follows from Haar measure, since the projection of the coefficient Haar law to its restriction is independent of these offsets. In a linear frame $`K`$ the change in the omitted offset matrix is translation by

```math
t K^{-1}e\,\alpha_{\mathrm{om}},
```

where $`\alpha_{\mathrm{om}}`$ is the remaining row. A nonzero integral frequency matrix $`J`$ at the fixed level in these variables therefore contributes a frequency proportional to

```math
(K^{-1}e)^T J \alpha_{\mathrm{om}}^T.
```

The vector $`J\alpha_{\mathrm{om}}^T`$ is nonzero by the definition of $`S`$. The displayed real frequency has a nonatomic distribution on the linear charts, by the local Haar density of $`K^{-1}e`$ and the dimension condition $`D\ge2`$.
 Thus, by independence over the factors, almost surely no nontrivial joint character has total frequency zero. Invariance under the real shifts leaves only the constant Fourier mode on this product of tori, as claimed.
