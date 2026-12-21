# Pair factors for projective charts

[Main results and proof index](README.md)

Let $`X_0,Y_0,Z_0`$ be lists of at most $`N`$ labels each. On $`N^{3-o(1)}`$ edges of their product suppose primitive integral tuples $`A=(A_1,\ldots,A_b)`$ of fixed length and polynomial height are projectively represented by a rational tensor of bounded multilinear rank and polynomial height. That means the tuple of tensor entries at any edge is a nonzero scalar multiple of $`A`$. All polynomial height and dimension bounds are fixed.

**Claim.** On a subfamily of the same exponent there is a bounded-rank polynomial-height tensor $`G`$ and nonzero integral pair factors of polynomial height with

```math
G_i(x,y,z)=m_{xy}m_{yz}m_{zx} A_i(x,y,z). \tag{1}
```

Here $`G`$ may be taken to be a fixed list of multihomogeneous polynomials in fixed-dimensional integral vectors of polynomial magnitude, one per mode, with integral coefficients of polynomial magnitude.

The geometric step uses the theorem of the cube. The arithmetic step uses the [common-divisor estimate](../dense-endpoint/contents.md#1-a-common-divisor-theorem) after a finite projection. The lists need not fill the ambient projective spaces.

## 1. Choosing the geometric setting

Pass to a sequence and a nonprincipal ultrafilter. Use the field $`E`$ of all polynomial-height elements in the ultraproduct of rationals. The polynomial bounds on heights are allowed to vary between elements. This is a field, since any fixed number of operations preserve polynomial height. In particular every finite algebraic construction over $`E`$ involving finitely many coefficients in $`E`$ gives polynomial-height coefficients on the sequence. Estimates here can be read along the ultrafilter and then along a diagonal subsequence.

Represent the given tensor by polynomials on fixed-dimensional rational row vectors on each mode, using bases of the three slice spaces and solving by minors. All coordinates and coefficients have polynomial height. Add the constant coordinate one and pass to projective points. If necessary include distinct integer indices between $`1`$ and $`N`$ in these initial affine rows, so their closures have positive dimension. For each list take the Zariski closure over $`E`$ of all points obtained by choosing one label along the sequence. Only labels incident to the chosen edges are used. The closure is defined by finitely many equations, each of which holds simultaneously on the full list along the ultrafilter, since a single violating label at each bad index would otherwise give a point violating that equation.

Minimize the sum of the three closure dimensions among all restrictions retaining $`N^{3-o(1)}`$ edges. We may assume the closures geometrically integral. Indeed, by taking irreducible components over $`E`$ one component retains full exponent in the edge count. The new closure inside that component has the same dimension by minimality and so is the whole component. The dense $`E`$-points imply geometric irreducibility in characteristic zero. For instance, a $`E`$-rational smooth point belongs to only one geometric component, and the Galois group acts transitively on the components. Prune to minimum degree $`N^{2-o(1)}`$ as in [the lattice argument](extension.md#1-making-the-full-tensors-integral). Any proper closed subset defined over $`E`$ on one mode now captures at most $`N^{1-\delta}`$ labels for some $`\delta>0`$, by minimality. More generally a proper closed subset of a product of the modes captures a power-saving fraction of that product. For a nonzero polynomial on that product, write it as a sum of products with the functions on the first mode linearly independent. If it vanishes on a full-exponent subfamily, it vanishes on full-exponent first-mode fibers over full-exponent remaining tuples. This forces all coefficient functions to vanish on those tuples by the single-mode assertion, using the fact that any full-exponent subset has the same Zariski closure. Induction proves the result.

Replace the three closures by smooth projective birational models $`X,Y,Z`$, using [Włodarczyk's resolution theorem, §1](https://www.math.purdue.edu/~wlodarcz/singularities/Resolution.pdf#page=3) over a field of characteristic zero. We can discard labels outside a fixed isomorphism open, with a power saving. The new labels have polynomial-height coordinates by the rational formulas on this open, and keep the same nonconcentration property. Fix projective embeddings of the new models and represent the finite labels by primitive integral coordinates. Every equality of rational functions needed below holds at all labels avoiding fixed proper closed sets. This follows by clearing denominators and using the finite defining equations, or by choosing a violating tuple of labels along the ultrafilter.

In particular if $`d=\dim X`$ and $`\pi:X\to\mathbb P^d`$ is a fixed finite dominant linear projection, the projected points (using integral coordinates after clearing the projection coefficients) satisfy the polynomial nonconcentration assumption of the common-divisor estimate. For each fixed degree, failure would give a subsequence in the ultrafilter sense of full-exponent sets where a nonzero form vanishes, possibly with unbounded coefficients. Equivalently take the maximum number covered at each $`N`$. A form attaining the maximum can be chosen with polynomial height by linear algebra on monomial evaluations. This gives a form over $`E`$, whose pullback is nonzero by dominance, contradicting the choice of $`X`$. Discard labels where the first projected coordinate vanishes.

## 2. Removing divisorial content

Write $`V=X\times Y\times Z`$. The projective chart gives a rational map from $`V`$ to $`\mathbb P^{b-1}`$. Represent it by sections $`s_i`$ of a line bundle $`\mathcal L`$ with common zero locus of codimension at least two. Indeed use the rational chart coordinates $`f_i`$ and take the divisor with coefficient $`-\min_i\operatorname{ord}_D(f_i)`$ at each prime divisor $`D`$. It is Cartier since $`V`$ is smooth. In the corresponding line bundle the $`f_i`$ give global sections with no common divisor. This applies also if some chart coordinates are identically zero, using the nonzero ones in taking the minimum.

By [Mumford's theorem of the cube, §6](https://imag.umontpellier.fr/~romagny/GT_Hilb/Mumford_Abelian_varieties_extrait.pdf#page=10), we have

```math
\mathcal L\simeq
\operatorname{pr}_{XY}^*\mathcal L_{XY}\otimes
\operatorname{pr}_{YZ}^*\mathcal L_{YZ}\otimes
\operatorname{pr}_{ZX}^*\mathcal L_{ZX}.
```

To see the decomposition, choose $`E`$-points as origins. Tensor $`\mathcal L`$ with the inverses of the three pullbacks from the coordinate faces through the origins and then the three pullbacks of the restrictions to the coordinate axes. The result restricts trivially to every coordinate face, so is trivial by the theorem. If applying it over the algebraic closure, geometric triviality descends because global sections commute with field extension and a nonzero section of the trivial bundle on the geometric product has no zeros. The axis factors can be allocated to the adjoining pairs.

For the pair $`X,Y`$ choose a generating list of global sections $`T_{XY,a}`$ of

```math
\mathcal L_{XY}^{-1}\otimes\mathcal O_{X\times Y}(k,k),
```

and do likewise on the other two pairs, with common $`k`$ sufficiently large by global generation for ample twists. The products

```math
s_i T_{XY,a} T_{YZ,b'} T_{ZX,c}
```

are sections of $`\mathcal O_V(2k,2k,2k)`$ with common zero locus of codimension at least two. They can be represented by multihomogeneous polynomials $`W_{i,a,b',c}`$ over $`E`$ of those degrees after choosing $`k`$ sufficiently large. Indeed apply the surjectivity of restriction in high degree under the Segre embedding, by Serre vanishing for its ideal sheaf. Use common scaling on the sequence to make their coefficients integral of polynomial height.

Away from a fixed proper closed subset of the product, evaluation of these polynomials is projectively the outer product of the original projective chart and the three pair vectors of section evaluations. This follows in any choice of rational trivializations. Thus it holds on all but a power-saving number of edges. For each pair choose primitive integral representatives $`p_{xy},p_{yz},p_{zx}`$ of the corresponding projective evaluations. They have polynomial height by the rational formulas. At each retained edge let $`g_{xyz}`$ be the positive gcd of all $`W`$ entries. Primitivity in the four factors gives

```math
W(x,y,z)=\pm g_{xyz}\, A(x,y,z)\otimes p_{xy}\otimes p_{yz}\otimes p_{zx}. \tag{2}
```

## 3. A projection of the common zero locus

Work over the function field $`E(Y\times Z)`$ and view all the polynomials $`W`$ at the generic pair as homogeneous forms on $`X`$. Their common zero locus there has dimension at most $`d-2`$, where $`d=\dim X`$. Indeed each component of the full common locus dominating $`Y\times Z`$ loses $`\dim Y+\dim Z`$ in taking the generic fiber. Components not dominating disappear.

Choose the finite linear projection $`\pi`$ of Section 1 over $`E`$, possible by projective Noether normalization over an infinite field. The projected common locus is closed of dimension at most $`d-2`$. Thus there are two positive-degree coprime homogeneous forms $`P,Q`$ over $`E(Y\times Z)`$ in the $`d+1`$ projected variables vanishing there. For the empty locus use two coordinate forms. Otherwise take any nonzero vanishing form and then choose a second one avoiding all the irreducible factors of the first. This is possible since the locus contains no hypersurface, by taking a common sufficiently high degree and avoiding finitely many proper linear subspaces. Coprimality persists over the algebraic closure.

After taking fixed positive powers of $`P,Q`$, their pullbacks belong to the ideal generated by the $`W`$ and the homogeneous equations of $`X`$ in the ambient coordinate ring over the function field. This follows by the Nullstellensatz on the affine cone, including the origin since the degrees are positive. Membership over the algebraic closure descends by solving the linear coefficient equations over the function field. Use these powers in place of $`P,Q`$.

Specialize the two ideal identities at the pairs $`y,z`$. Outside a power-saving exceptional set the identities are defined and $`P,Q`$ specialize to a coprime pair. For example choose a direction with nonzero top coefficients and use a nonzero coefficient of their resultant in this direction as a witness. It can be chosen over the infinite field $`E`$. All rational expressions have fixed degrees and polynomial-height coefficients. Clearing denominators in the projection, the specialized forms and the ideal identities, we get coprime integral forms $`P_{yz},Q_{yz}`$ of polynomial height and bounded degrees in the integral projected row coordinates $`t_x`$, with

```math
g_{xyz}\mid P_{yz}(t_x),\qquad g_{xyz}\mid Q_{yz}(t_x). \tag{3}
```

For clarity one can first scale the fixed projection integrally, then absorb its scalar powers into the two identities, and finally multiply each specialized form and its entire ideal expression by the same positive integer to clear the remaining denominators. The polynomial identities used for (3) hold simultaneously at the finite labels along the ultrafilter, by Section 1. Remove edges where either value is zero. The cost has a power saving by single-mode polynomial nonconcentration, uniform in the pair.

## 4. Arithmetic factorization

Apply the proof of [the common-divisor theorem, §1](../dense-endpoint/contents.md#1-a-common-divisor-theorem) to $`g_{xyz}`$, with row $`x`$, column $`(y,z)`$ and the two forms in (3). It gives

```math
g_{xyz}=f_x h_{yz}
```

on a full-exponent family of edges, with positive integer factors of polynomial magnitude.

Two minor extensions of that proof are used. It only needs that the edge integer divides both polynomial values, since the auxiliary-form argument uses precisely these divisibilities after removing the maximizing factors. For $`N^2`$ columns, keep the row count $`N`$ and replace the column count by $`N^2`$ in the density steps. More explicitly, maximize the limiting dyadic exponent of $`f_x h_{yz}`$ dividing $`g_{xyz}`$ on a family of size $`N^{3-o(1)}`$. Then for fixed $`\eta>0`$, after a power-saving deletion any fixed divisor above $`N^\eta`$ of the residual can occur on at most $`N^{2-\delta}`$ edges in a row and $`N^{1-\delta}`$ in a column. Otherwise a new vertex factor increases the maximum. For a fixed $`J`$ of the auxiliary-form proof the count of a row and $`J`$ selected columns is now $`N^{2J+1-o(1)}`$. Requiring pairwise residual gcds at most $`N^\eta`$ costs $`O_J(N^{2J+1-\delta+o(1)})`$ by the row estimate and the divisor bound. Thus one can still select $`J`$ columns with $`N^{1-o(1)}`$ common rows, and the column exceptional estimates and simultaneous auxiliary form apply unchanged. A residual of subpower size can be fixed on a dense family and incorporated in one factor. These arguments work along the ultrafilter, or after diagonal selection for the fixed-degree nonconcentration estimates.

In (2) fix a common sign and one coordinate on each of the three pair vectors with nonzero product by pigeonholing, retaining $`N^{3-o(1)}`$ edges. The corresponding three-index slice of $`W`$ (keeping the coefficient index $`i`$ free) now has the form (1), absorbing $`f_x`$, $`h_{yz}`$ and the sign into the appropriate pair factors. This proves the claim.

In particular every alternating cube ratio of nonzero evaluations of this chart agrees **exactly** with the same ratio on the primitive coefficients, whenever all eight edges are retained. The assertion also holds for any scalar evaluation of the coefficient vector with weights allowed to vary among edges, provided the same weights are used on both sides.
