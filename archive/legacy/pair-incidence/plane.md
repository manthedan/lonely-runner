# Removing polynomial data transverse to the chosen span

[Main results and proof index](README.md)

We prove the [joint weight theorem](README.md#3-an-arbitrary-joint-weight) with the coefficient observations included, still for any bounded deterministic pair weight on the two horizontal indices. In each primary factor the relevant span is a plane if it contains both columns, a line if it contains one.

## 1. Polynomial restriction

The [coefficient groups](../nil-marks/coefficients.md#1-the-coefficient-group-and-its-lattice) in physical extended space $`E=\mathbb R^{D+r}`$ have logarithm spaces

```math
\bigoplus_{a=1}^A\mathcal P_a(E)\otimes V_a
```

with homogeneous polynomials of degree $`a`$ and rational multiplicity spaces $`V_a`$. Use one common degree bound $`A`$. In an integral frame the periods at level $`m`$ have logarithm coefficients in $`mL\mathbb Z`$ for suitable fixed $`L`$. Conditional on the ordinary observations the unweighted reference law has the product of the invariant probabilities on these quotients by the [coefficient lemma](../nil-marks/coefficients.md#3-the-limiting-measure). This holds also in pair incidence by the [uniform integrability of the counts](positions.md#1-uniform-integrability), since in a chart we are simply summing over the choices of columns.

In a primary factor let $`Y`$ have as columns the $`b`$ ordered real **extended** positions. Use its saturated basis $`Y_0=Y R_0^{-1}`$ for the full extended type $`R_0`$ of [Fiber §2](fiber.md#2-saturated-type), partitioning by this type as needed. Restrict the polynomial $`u`$ to $`u(Y_0 t)`$, $`t\in\mathbb R^b`$. The projected group has the indicated homogeneous spaces in $`b`$ variables. The image period lattice has exactly the same $`mL`$ rule. Indeed, in an integral basis of the extended lattice beginning with the saturated basis, one extends a polynomial by zero on the additional monomials. This integral basis change for polynomials need not preserve layers. The group law is pointwise, so restriction is a homomorphism.

Use the [rational shift reduction](lifts.md#1-when-some-other-variable-is-needed-for-a-unit) for the full observation. The chosen spans are retained in that reduction. Thus in what follows we can apply [the prime comparison (6)](lifts.md#3-a-simultaneous-lift), with primes also avoiding the determinants of the extended types.

## 2. Transverse frequencies

Adapt the [one-column proof](../nil-incidence/proof.md#1-restriction-to-a-line). In the product of coefficient groups use the subgroups $`K_a`$ whose logarithms have all components of degree below $`a`$ zero and all components in primary factors vanishing on their respective spans. These are ideals in logarithm coordinates. Brackets add degrees, so $`K_a/K_{a+1}`$ is central modulo $`K_{a+1}`$. Its periods there are $`mL`$ times the integral degree-$`a`$ coefficients with this vanishing condition. In an integral basis beginning with the indicated saturated basis one omits precisely the pure span monomials. A period with this condition extends by zeros to a full period.

Starting at $`a=A`$ and descending, it is enough to show vanishing of the weighted integral of every nontrivial mode of this central torus on the quotient by $`K_{a+1}`$. Indeed the zero mode descends to the quotient by $`K_a`$, and $`K_1`$ is precisely the kernel of restriction to the specified spans. Use continuous tests $`F`$ on compact ordinary frame charts with fixed column indices and fixed character indices, sufficient by Fourier approximation and exhaustion.

For each prime let $`J`$ act by $`\operatorname{diag}(I_d,p,I_r)`$ on extended physical space and write $`\mathcal L`$ for the extended source lattice in a factor. Its image $`J\mathcal L`$ is contained with index $`p`$ in the target lattice. For a contributing target the source saturated bases go to the target saturated bases, since extra saturation would force $`p`$ to divide a prescribed extended type determinant. The [centered block estimate](lifts.md#4-centered-terms-on-prime-blocks) applies. We bound the remaining prime mean in absolute integral in the unweighted reference law.

Condition on the ordinary lifts. Right multiplication of the source coefficient lift by a period belonging to $`K_a`$ permutes the uniform higher lifts by normality of the deeper coefficient periods in the old ones, as in [the one-column averaging calculation](../nil-incidence/proof.md#2-averaging-the-lifts). The period is transported by substitution of $`J^{-1}`$ into $`K_a`$ for the target, giving a central translation modulo $`K_{a+1}`$. Take a multiplicity component on which the torus character is nontrivial. In physical coordinates write its value on a logarithm polynomial $`P`$ as $`\exp(2\pi i Q(P)/(mL))`$. The linear functional $`Q`$ is nonzero and has norm $`O_F(1)`$ on the indicated subspace by compactness of the target chart. The permutations imply that the average vanishes unless

```math
\frac{m'}{m}Q(P)\in\mathbb Z \tag{8}
```

for every homogeneous degree-$`a`$ polynomial with integral coefficients in a basis of $`J\mathcal L`$, vanishing on the target span if the factor is primary. Indeed we condition on the old observations at the auxiliary level $`m'`$ in the prime lift, so the corresponding source periods scaled by $`m'L`$ supply these translations. The factor $`m'/m`$ is fixed throughout the prime estimate.

In a nonprimary factor (8) requires a nonzero bounded-length vector of $`J\mathcal L`$, by the [short-vector test](../nil-marks/prime.md#3-a-central-fourier-mode). In a primary factor it requires a bounded-length vector **independent of the span**. To see this, project orthogonally off the span and let $`\sigma`$ be the projected shortest length. The projection is a lattice because the span has a saturated basis. This basis has bounded norm and bounded inverse on its image in the compact target chart. Lift a basis of bounded orthogonality defect from the projection, reducing each parallel component by this saturated basis. The dual vectors of the lifts are perpendicular to the span with norms $`O(1/\sigma)`$. The remaining dual vectors have norms $`O_F(1+1/\sigma)`$ by compensating for the bounded parallel components. Every dual monomial in an integral basis of the polynomials in (8) contains a transverse dual vector. For large $`\sigma`$, boundedness and integrality would force $`Q`$ to vanish on all these monomials, an impossibility. Hence $`\sigma=O_F(1)`$, and lifting a shortest projected vector gives the required column. In a nonprimary factor the same argument uses the zero span.

## 3. The third column

In source coordinates both chosen columns and this extra column have bounded horizontal positions and layers with vertical sizes $`O_F(1/p)`$. We claim their event has unweighted reference pair incidence $`O_F(p^{-3})`$. The pair alone costs $`O_F(p^{-2})`$. In a nonprimary factor the additional $`O_F(1/p)`$ follows from independence and ordinary first intensities. In a primary factor work with [the layer splitting](fiber.md#1-separating-the-layers).

If the extra column has a nonzero free layer coefficient, integrating the corresponding free offset gives the extra intensity $`O_F(1/p)`$ by uniform translation. Otherwise multiply by the fixed product of the nonzero Smith entries and subtract fixed integral multiples of the required affine columns to cancel its layer. For each fixed extra layer this maps possible columns injectively to linear columns independent of the $`l`$ prescribed linear ones. It preserves the position bounds up to constants, and there are only boundedly many layers.

If $`n=D-l=1`$, such a column would give $`D`$ independent linear vectors of determinant $`O_F(1/p)`$, impossible for large $`p`$. If $`n\ge2`$, the conditional first intensity of these independent linear columns is ordinary Lebesgue measure. For $`l=0`$ this is Siegel's formula. Otherwise condition on the prescribed positions and linear type, with real saturated linear basis of $`l`$-volume $`\Delta_0>0`$. By [the linear fiber law](fiber.md#3-the-linear-fiber) the projected lattice of dimension $`n`$ has Haar law with covolume $`1/\Delta_0`$. Given a nonzero vector in it, the $`l`$ lift coefficients modulo one are jointly uniform by the free shear rows. Summing the integral lifts gives Lebesgue intensity $`1/\Delta_0`$ on the span. Siegel's formula gives the compensating quotient intensity $`\Delta_0`$. The required affine columns cause no further bias by [Fiber §4](fiber.md#4-determining-the-required-offsets). This proves the extra cost $`O_F(1/p)`$ in all cases. We can drop any other type or residue restrictions for this upper bound.

Thus the prime mean costs $`O_F(p^{-3})`$ in absolute integral. The estimate is in the reference law **after** the fixed-prime passage by uniform integrability of the pairs. It needs no finite triple estimate. Even with multiplier $`p`$ in (6) this cost is summable. The descent in §2 proves that the density uses only the ordinary data, pair and polynomial restrictions to the indicated spans. Take increasing levels, using the shift reduction of §1 where needed.

## 4. Identifying the joint density

At full levels the same span information is obtained by observing $`u(Yt)`$ in the usual $`b`$-variable coefficient group at all levels. Indeed $`Y=Y_0R_0`$ with $`R_0`$ integral and invertible over the rationals. Substitution of $`R_0`$ preserves integral periods, and the inverse substitution costs only a fixed increase of level by a factor divisible by $`|\det R_0|^A`$. Use this separately on each of the countably many types.

At finite $`N`$, the original physical polynomial ignores the vertical and layer variables. In particular $`u(Yt)`$ is exactly the polynomial obtained by inserting the original horizontal indices into the combination $`\sum_i t_i j_i`$. At an integral tuple the period observations respect this substitution. Hence every fixed-level test of these span data is a deterministic horizontal pair weight.

Multiply any such test into the original joint weight and apply [ordinary fiber vanishing](ordinary.md#4-exhaustion-of-the-levels) to the resulting bounded deterministic weight. Do the same also with initial weight one. This shows that **jointly** with the span restrictions the remaining ordinary observation keeps its unchanged conditional law given the positions and original finite coordinates. Thus a dependence involving both the span data and a residual ordinary variable cannot occur. Increasing levels and applying [the empirical calculation (3)](positions.md#2-the-two-numerators) identifies the entire density with the weighted horizontal empirical density including precisely the asserted span observations. This proves the joint weight theorem.

In different primary factors and for separate weights, that empirical law already factors in the two horizontal indices with their respective line observations. In a single primary factor we must still remove the mixed coefficients on the plane, which we do [next](polarization.md).
