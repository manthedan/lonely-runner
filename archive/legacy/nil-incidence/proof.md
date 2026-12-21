# Removing all coefficient data transverse to an incidence

[Main results and proof index](README.md)

## 1. Restriction to a line

We prove the [incidence theorem](README.md#2-the-incidence-theorem). Use the [coefficient groups and lattices](../nil-marks/coefficients.md#1-the-coefficient-group-and-its-lattice). Each factor has extended physical space $`E=\mathbb R^{d+1+r}`$ and coefficient group $`U`$ with logarithm space

```math
\mathfrak u=\bigoplus_{a=1}^{A}\mathcal P_a(E)\otimes V_a.
```

Here $`\mathcal P_a`$ means real homogeneous polynomials of degree $`a`$, the $`V_a`$ are rational multiplicity spaces in a nilpotent Lie algebra, and brackets are pointwise. In particular degrees add under brackets. At level $`m`$ and ordinary frame $`M`$ the period group for right multiplication is $`\pi(M)\Lambda(m)`$, where $`\pi(M)`$ substitutes $`M^{-1}`$. In frame coordinates $`\Lambda(m)`$ has all logarithm coefficients in $`mL\mathbb Z`$ in the adapted rational bases and monomials. The fixed integer $`L`$ clears the denominators of the group law as in the cited construction. Use a common bound $`A`$ on degrees in the finite product.

By [the coefficient lemma](../nil-marks/coefficients.md#3-the-limiting-measure), conditional on the ordinary observation at this level, the coefficients have the product of the invariant probability measures on these quotients. The same is true on marking a primitive column in the unweighted incidence measure. Indeed in a chart this column is just another choice of a fixed integral vector. Locally one can sum over the finitely many choices in each compact range. On exhaustion this is justified by the [uniform integrability of the ordinary counts](../progressions/incidence.md#1-conditional-counts). Multiplication by the arbitrary weight $`H_N`$ therefore gives in the limit an incidence measure with density between zero and one relative to this reference measure.

Let $`y=Mb`$ be the distinguished primitive point. Restriction of the coefficient in its factor to $`\tau y`$ is a homomorphism, by pointwise multiplication. Its logarithm space consists of the sums $`\sum_{a=1}^A \tau^a v_a`$ with $`v_a\in V_a`$. Indeed a linear functional taking value one on $`y`$ gives preimages by taking powers. The image of the period group has precisely all $`v_a`$ integral multiples of $`mL`$ in the indicated bases, because such a functional may be taken integral in frame coordinates by primitivity. This image is a lattice, as is also seen by reducing the degrees successively. All statements here concern restriction as a polynomial map, including each homogeneous component.

For $`1\le a\le A+1`$ define a subgroup $`K_a`$ of the product of coefficient groups by the following requirements on logarithms.

* All components of degree below $`a`$ vanish.
* In the distinguished factor each homogeneous component vanishes at $`y`$.

These are ideals in logarithm coordinates. We have $`K_{A+1}=1`$ and $`[U_{\mathrm{tot}},K_a]\subset K_{a+1}`$ for the full product $`U_{\mathrm{tot}}`$. Also $`K_1`$ is the kernel of the restriction map on the product, ignoring the other factors. All are rational in the frame. In the quotient by $`K_{a+1}`$ the central subgroup $`K_a/K_{a+1}`$ acts on the coefficient fibers with compact torus orbits. Its periods are $`mL`$ times the integral homogeneous degree-$`a`$ coefficients, subject just to the condition of vanishing at $`y`$ in the distinguished factor. Indeed the lower degrees must be zero and a period in degree $`a`$ satisfying this condition extends by zeros. Changing to an integral basis with first vector $`b`$ exhibits the condition by omitting one monomial per multiplicity coordinate.

It suffices to prove that for each $`a`$ the weighted integral vanishes on every nontrivial torus mode at that stage, on the quotient by $`K_{a+1}`$. We use continuous tests supported over compact ordinary frame charts with a fixed column and fixed character index in frame coordinates. Such tests determine the assertion by finite Fourier approximation on the torus and chart exhaustion. The zero mode descends to the quotient by $`K_a`$. Starting at $`a=A`$ and descending gives the claimed dependence only on the line observation, since equality modulo the image periods means equality up to the kernel and a period. We now prove the required vanishing.

## 2. Averaging the lifts

Fix such a test $`F`$ of supremum norm at most one. Evaluate it on the full coefficient group by pullback. For primes $`p\equiv1\bmod m`$ use the [prime operation with polynomial coefficients](../nil-marks/prime.md#2-changing-time-by-a-prime). In each factor it gives a target frame

```math
M'=J M C,\qquad J=\operatorname{diag}(I_d,p,I_r),
```

where $`C`$ describes an index-$`p`$ enlargement in the linear lattice. Write $`\mathcal L=M\mathbb Z^{d+1+r}`$, so $`J\mathcal L\subset\mathcal L'`$ with $`\mathcal L'`$ the target extended lattice. The source point $`y_0`$ is carried to $`y=Jy_0`$. Use value zero if the point ceases to be primitive. The coefficient at the target is $`\pi(J)u`$ in its target quotient, using a lift of the source coefficient to level $`mp^{A}`$, taking $`A\ge1`$. Under the reference law, conditional on all old data at level $`m`$ including the point, the extra choices for the different primes are independent, with uniform lifts as in the cited operation.

Condition on the ordinary lifts also. Right multiplication of the source coefficient lift by a source period belonging to $`K_a`$ for $`y_0`$ permutes its uniform possibilities. This uses normality of the deeper coefficient lattice in the old one, which follows from the integral polynomial group law in scaled coordinates. The period is carried by $`\pi(J)`$ into $`K_a`$ for $`y`$. In the quotient by $`K_{a+1}`$ it acts by a central translation, irrespective of the lift. Vary just one multiplicity coordinate in one factor where the character is nonzero.

In this coordinate let $`Q`$ denote the physical linear functional representing the target character, written so its value on a logarithm component $`P`$ is

```math
\exp(2\pi i Q(P)/(mL)).
```

It is defined on all of $`\mathcal P_a(E)`$ in an ordinary factor other than the distinguished one, and on the subspace $`P(y)=0`$ in the distinguished factor. Its norm there is $`O_F(1)`$ since the target chart is compact, the column is fixed and the frame character index is fixed. By the preceding permutations, the lift average vanishes unless

```math
Q(P)\in\mathbb Z
  \quad\text{for every degree-}a\text{ polynomial integral in a basis of }
J\mathcal L \tag{1}
```

with the vanishing requirement $`P(y)=0`$ imposed in the distinguished factor. Here and below integral means having integer coefficients, and the polynomials are homogeneous. Indeed the source periods with just these coefficients at degree $`a`$, scaled by $`mL`$, supply all such translations by change of variables. Condition (1) does not depend on the chosen integral basis.

## 3. A second short vector

In a different factor, (1) requires a nonzero vector of bounded length in $`J\mathcal L`$, by the [short-vector test](../nil-marks/prime.md#3-a-central-fourier-mode). Indeed in a basis of bounded orthogonality defect the norms of the dual vectors are at most a constant divided by the shortest vector length. If that length tends to infinity, every monomial in the dual vectors tends to zero in norm, so (1) would force the functional to vanish.

In the distinguished factor we already have $`y\in J\mathcal L`$. We claim (1) requires a bounded vector there **independent of $`y`$**. The norm of $`y`$ is bounded above and away from zero on the target chart and $`y`$ is primitive in $`J\mathcal L`$. Project orthogonally off $`y`$ and denote the shortest length of the projected lattice by $`s`$. This is a lattice since $`y`$ is primitive. Lift a basis of bounded orthogonality defect from the projection, taking the components parallel to $`y`$ bounded by $`|y|/2`$. These lifts together with $`y`$ form a basis. The dual vectors of the lifts are orthogonal to $`y`$ and have norms $`O(1/s)`$. The first dual vector has norm $`O_F(1+1/s)`$, by subtracting the needed linear combination of those dual vectors from $`y/|y|^2`$.

If $`s`$ tends to infinity, every degree-$`a`$ dual monomial except the pure power of the first dual vector tends to zero in norm. The remaining monomials after omitting that power form an integral basis of the polynomials in (1) vanishing at $`y`$. Thus they must all be annihilated, contrary to the nonzero character. Hence $`s=O_F(1)`$, and lifting a shortest projected vector with the indicated parallel bound proves the claim.

Return to the source. The marked point must have bounded horizontal position and layer and error coordinate of size at most $`C_F/p`$. In a different factor we need a nonzero column with the same bounds, or in this factor we need a second column with these bounds independent of the first. The unweighted reference incidence of this event is

```math
O_F(p^{-2}). \tag{2}
```

For a different factor use independence and the ordinary first intensities. In the same factor use the [independent pair intensity](../level-pairs/two.md#3-independent-structural-pairs), dropping primitivity for an upper bound. The possible layers are bounded in number. If both are zero then $`d\ge2`$, exactly the dimension needed in that intensity calculation. In particular, no estimate of the second moment of a raw lattice count on the original finite lists is needed.

## 4. The weighted incidence integral

Write $`I_N(F)`$ for the incidence integral of $`H_N F`$, and $`I_{p,N}(F)`$ for the same sum on the source using the prime transform in §2 with its actual lifts and the same horizontal weight. For $`H(P)=\sum_{p\le P}1/p`$ over the indicated primes, [prime averaging at a marked incidence](../progressions/incidence.md#4-prime-averaging-at-a-marked-incidence) gives

```math
\left| I_N(F)-\frac1{H(P)}\sum_{p\le P} I_{p,N}(F)\right|
  \ll_F H(P)^{-1/2}. \tag{3}
```

Indeed its change of variables uses only the original horizontal weight and a bounded target test with bounded support in the real point. All the added observations are the actual target observations at $`pt`$, with period dividing $`N!`$ for large $`N`$. In particular the physical polynomials before any choice of frame depend only on the horizontal variables. For each original index the discrepancy in the vertical integer is estimated in absolute value before applying the target test. The proof applies with these data unchanged.

For fixed $`p`$ subtract from the transformed test its mean over all the extra lifts above the old data. The absolute integral of the mean against the weight has upper limit $`O_F(p^{-2})`$ by §§2–3. More precisely, after taking absolute values drop the horizontal weight. The resulting ordinary and coefficient test, including the finite lift average, passes to the unweighted incidence limit. At fixed $`p`$ the operations use finitely many higher levels and are continuous on local frame charts. The summands are bounded and need only a bounded point window. As in §1, its full count is uniformly integrable. One now applies (2) in the reference law. This order avoids any need for uniform integrability of products at different columns.

For a block $`Q_0\le p<2Q_0`$ including any partial block, sum the centered tests at each source point before taking the absolute value and dropping $`H_N`$. The same passage to the reference law works at fixed $`Q_0`$. Given the old observations and this point, the centered variables are independent and bounded by two, so the expectation of the absolute value of their sum is $`O(\sqrt{Q_0})`$ by the second moment. Only points with bounded horizontal position, fixed layer and $`|z|\le C_F/Q_0`$ contribute. Their incidence is $`O_F(1/Q_0)`$. The whole block therefore costs $`O_F(Q_0^{-1/2})`$ in upper limit.

Both error sums are finite over dyadic blocks. Let $`N`$ tend to infinity at each fixed cutoff and then let $`P`$ tend to infinity in (3), using divergence of $`H(P)`$ as in the cited prime argument. This proves vanishing of the weighted integral on each nontrivial mode. The descent of §1 now proves the theorem at every finite level. Taking levels increasing by divisibility gives the full assertion by conditional expectation convergence, first on bounded incidence windows and then by exhaustion.

## 5. A second line

Conditional on the ordinary data, restrictions of the unweighted coefficient to two different rational lines have independent invariant laws. In fact take the two physical primitive vectors $`y,w`$. In each positive degree $`a`$ use the $`a`$-th powers of linear functionals taking the respective value pairs $`(1,0)`$ and $`(0,1)`$ there. This proves surjectivity in logarithm coordinates onto the product of the two one-variable groups. The resulting homomorphism sends periods into pairs of periods. Thus the pushforward of the invariant probability is invariant under the full product action, giving product probability at every level. This argument does not require surjectivity on the period lattices themselves. Other factors have independent coefficients by the coefficient lemma. Combining this independence with the density assertion already proved gives the stated consequence for a second line, also at all levels by exhaustion.

More generally, take any rational subspace in the frame coordinates whose physical image $`D`$ does not contain $`y`$. Restrict the polynomial map simultaneously to the line of $`y`$ and to $`D`$. In each degree extend the given polynomial on $`D`$ to the full space and correct its value at $`y`$ by a multiple of $`\ell^a`$ where $`\ell`$ vanishes on $`D`$ and $`\ell(y)=1`$. This gives the same surjectivity. The periods on $`D`$ are a lattice by completing a basis of its saturated integral frame sublattice to an integral basis of the full frame lattice. The restriction modulo these periods reads all line observations in $`D`$, using primitive representatives there. The same independence proof applies.
