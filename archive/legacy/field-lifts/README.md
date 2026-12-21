# A field-counting condition for quadratic modular lifting

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

## 1. The conditional result

Fix $`\xi>0`$. Let $`Y,Z`$ be lists of at most $`N`$ distinct unit residues apiece modulo an arbitrary integer $`M\ge N^{2+\xi}`$. Suppose that on $`N^{2-o(1)}`$ pairs $`(i,j)`$ there are nonzero integers $`B_{ij},C_{ij}`$ prime to $`M`$ with

```math
y_i B_{ij}\equiv z_j C_{ij}\pmod M,\qquad
|B_{ij}|,|C_{ij}|\le N^{1+o(1)}.
```

**Conditional theorem.** Assuming (F) below, there exist a unit $`h`$ modulo $`M`$ and rational numbers $`Y_i,Z_j`$ of polynomial height with numerator and denominator prime to $`M`$ such that on $`N^{2-o(1)}`$ of the original pairs

```math
Y_i\equiv y_i/h,\qquad Z_j\equiv z_j/h\pmod M,\qquad
B_{ij}/C_{ij}=Z_j/Y_i.
```

There is no rank assumption. A [companion argument](powers.md) shows that the relevant division estimate at 2 alone suffices and gives a special case independent of (F). This extends the [bounded-rank lifting theorem](../marker-lifts/README.md#1-statement) under the one arithmetic input below.

A further consequence is a [uniform rational point bound](abelian.md). Under (F), a projective variety of bounded defining degree in fixed ambient dimension that admits a finite morphism to an abelian variety has at most $`O_\epsilon(H^\epsilon)`$ rational points of height at most $`H`$ for every $`\epsilon>0`$. The estimate is uniform in the projective equations and in the target.

**Field count (F).** Fix $`d\ge1`$ and $`\epsilon>0`$. For every positive integer $`b`$, the number of subfields $`F`$ of a fixed algebraic closure of $`\mathbb Q`$ of degree $`d`$ over $`\mathbb Q`$ with every prime divisor of $`\operatorname{disc}(F)`$ dividing $`b`$ is at most

```math
C(d,\epsilon)b^\epsilon.
```

### Precise source of (F)

The claimed input appears in the 2026 Alpöge–Anonymous–Claude release. We use (F) as an explicit hypothesis to separate the dependency on this recent work from the rest of the argument.

The [original statement archive](https://alpo.ge/statements_only.tar.gz) has a [public copy of the relevant statement](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/statements/ClassGroupsAndFields.lean#L98-L142). Here are the definitions and quantifiers that suffice.

* [Lines 30–34](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/statements/ClassGroupsAndFields.lean#L30-L34) use actual intermediate fields of the rationals in their algebraic closure, equipped with a witness of finite dimension. The predicate AtMost asserts finiteness and an upper bound on the cardinality, cast to the reals.
* [Lines 104–106](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/statements/ClassGroupsAndFields.lean#L104-L106) define the variant of UnramifiedOutsideWith used here. For natural numbers $`d,g,b`$ with $`b>0`$, require degree exactly $`d`$. Require every natural prime $`p`$ dividing the discriminant as an integer to divide $`b`$. The bound on this set is $`C(d,g)b^{1/(g+1)}`$ in the reals.
* [Lines 129–138](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/statements/ClassGroupsAndFields.lean#L129-L138) put this assertion first in CountsFiveExponentials, the first conjunct of ClassGroupsAndFields.Statement. Using [the tower definition](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/statements/ClassGroupsAndFields.lean#L14-L16), the constant is

```math
C(d,g)=T_5\big(2^{7(d+4)^4}(g+1)^6\big),\qquad
T_0(x)=x,\qquad T_{j+1}(x)=2^{T_j(x)}.
```

Choose $`g`$ with $`1/(g+1)\le\epsilon`$. We use only this resulting inequality, with no uniformity in $`d`$ or $`\epsilon`$ required.

The statement file declares the target with a placeholder. The [proof wrapper in the readable edition](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/Statements/ClassGroupsAndFieldsProved.lean#L27-L33) supplies the target without additional input hypotheses. [Sutherland's verification report](https://math.mit.edu/~drew/alpoge-anon-claude/index.html) lists this statement as item 9, reports checks of the proofs against the formal statements and lists the standard Lean axioms as the only axiomatic dependencies. The present application is a mathematical deduction from (F), with its interpretation and use open to independent review.

## 2. Rational points on a varying model

The geometric consequence used here is as follows. Work along a nonprincipal ultrafilter with the field $`E`$ of all polynomial-height rational elements of the ultraproduct of $`\mathbb Q`$. Height of a reduced rational is the larger magnitude of its numerator and denominator. A bound $`N^{O(1)}`$ is allowed to depend on the element. Call a set of $`N^{1+o(1)}`$ indices a full list. A list of rational points of uniformly polynomial height gives a set of $`E`$-points by considering all choices of an index along the ultrafilter.

**Lemma under (F).** Let $`X/E`$ be a smooth geometrically integral projective variety. In some projective embedding suppose there is a full list of rational coordinates of polynomial height giving points of $`X`$, such that every full sublist gives a Zariski dense set of $`E`$-points of $`X`$. Then every morphism from $`X`$ to an abelian variety over $`E`$ is constant.

The proof occupies Sections 3–6. The variety over $`E`$ need not descend to a fixed variety over $`\mathbb Q`$. Crucially, (F) is used only for finite extensions of $`\mathbb Q`$ arising in the individual finite systems.

Grant the lemma. In a hypothetical sequence violating the theorem by a fixed power, use the [unconditional projective completion and choice of models](../marker-lifts/projective.md). The smooth projective varieties on both modes satisfy the lemma's assumptions, by the full-exponent restrictions used there.
In particular the Albanese maps based at rational points are constant, so the Albanese varieties are trivial by the universal property. The [split case](../marker-lifts/projective.md#2-the-split-case) gives the claimed rational lifts, a contradiction.

## 3. Few division classes

Assume that $`\phi:X\to A`$ is nonconstant with $`A/E`$ an abelian variety of dimension $`g`$. For any fixed prime $`m`$ we show that on a full sublist the images of the labels lie in a single class modulo multiplication by $`m`$ in the individual rational groups. We explain the specializations in detail.

Take projective equations for $`A`$, its group law, the origin, inverse and the map $`[m]`$ over a finitely generated subring $`R`$ of $`E`$ over $`\mathbb Z`$, enlarging $`R`$ as necessary. We may assume the model is a projective commutative group scheme with $`[m]`$ finite étale of degree $`D=m^{2g}`$. Indeed the [multiplication theorem](https://stacks.math.columbia.edu/tag/0BF9) gives these properties over $`E`$. The ring $`E`$ is the filtered union of the indicated subrings. Start with the projective equations, descend the maps and their identities by [finite presentation](https://stacks.math.columbia.edu/tag/01ZM), and use [descent of the properties of morphisms](https://stacks.math.columbia.edu/tag/081C), in particular Lemmas 32.8.8 and 32.8.10 for the degree and étaleness. No condition on reduction at all primes is needed.

Represent finitely many ring generators by rational sequences of polynomial height. Their polynomial relations hold simultaneously on the finite systems along the ultrafilter, since the ideal of relations over $`\mathbb Z`$ is finitely generated. Thus there are specializations

```math
R\longrightarrow\mathbb Z[1/b_N],
  \qquad 1\le b_N\le N^{O_m(1)}
```

using the product of their positive denominators. The resulting group schemes over these rings and their generic fibers over $`\mathbb Q`$ will be denoted by $`\mathcal A_N`$ and $`A_N`$.

Use a fixed nonempty open of $`X`$ where $`\phi`$ is given by rational formulas. The list outside this open is power-saving, since otherwise it contains a full sublist. On the open, evaluating the formulas gives points $`P_i\in A_N(\mathbb Q)`$ of polynomial height on the remaining list. A failure on a sequence of labels would violate the equations over $`E`$. This reasoning also transfers the maps and equations below. The finite models and point coordinates can always use the same representatives for any fixed finite data.

Every $`P\in A_N(\mathbb Q)`$ extends to a section over $`\mathbb Z[1/b_N]`$ by projectivity, taking primitive projective coordinates. Its fiber under multiplication by $`m`$ is finite étale of degree $`D`$ over that ring. Thus each preimage $`Q`$ in the algebraic closure of $`\mathbb Q`$ is defined over a subfield $`F`$ of degree at most $`D`$ ramified only at primes dividing $`b_N`$. Indeed the generic fiber algebra is a product of number fields with sum of degrees $`D`$. At a prime outside $`b_N`$ the integral algebra has perfect trace pairing by étaleness, so its discriminant and hence the discriminant of each field factor are units there. One can see the latter implication by comparing with the maximal order, whose discriminant divides that of any suborder of full rank.

By (F) only $`N^{o(1)}`$ fields are possible, with $`m`$ fixed. For each $`P`$ choose one preimage $`Q`$ and field $`F`$. At fixed $`F`$ record the tuple

```math
(\sigma Q-Q)_{\sigma:F\hookrightarrow\overline{\mathbb Q}}.
```

All coordinates belong to $`A_N(\overline{\mathbb Q})[m]`$ of size $`D`$, giving at most $`D^D`$ tuples. Equal records imply the difference of the two preimages is fixed by every Galois automorphism, hence rational. Consequently

```math
|A_N(\mathbb Q)/m A_N(\mathbb Q)|=N^{o(1)}. \tag{1}
```

This is the only use of (F).

Apply (1) successively for the increasing sequence of primes $`m`$, retaining a largest class within the preceding list each time. At every fixed stage the list still has full exponent. Take a diagonal full list contained in every fixed stage along the ultrafilter. For instance impose the first $`j`$ stages when their finite conditions hold and the retained size is at least $`N^{1-1/j}`$, taking the largest such $`j\le N`$. This tends to infinity along the ultrafilter. Choose one base label from this diagonal list, giving $`x_0\in X(E)`$, and put $`\psi=\phi-\phi(x_0)`$.

For each fixed $`m`$, on the entire diagonal list there are rational points $`Q_i`$ with

```math
[m]Q_i=P_i-\phi(x_0)_N. \tag{2}
```

Their heights are polynomial in $`N`$, with constants allowed to depend on $`m`$. To verify this, cover the target of $`[m]`$ by finitely many affine opens where the finite algebra is free. On each one fix a basis. Cover its preimage by principal opens where projective coordinates are given by ratios of regular functions of the finite algebra, using a nonzero denominator on each open. These data and the multiplication matrices of the finitely many required functions may be included in the choice of $`R`$ above. The target points in (2) have polynomial height by the fixed group law. All matrix entries specialize to rational numbers of polynomial height, using the fixed affine charts, after further subdividing into principal opens if necessary. Values at a rational preimage satisfy the monic characteristic equations of these multiplication matrices. The rational root bound gives polynomial height for the values, and hence for the projective points.

## 4. Large extension degrees

Consider over $`E`$ the cover

```math
X_m=\{(x,Q):[m]Q=\psi(x)\}\longrightarrow X.
```

It is finite étale. Over an algebraic closure $`\overline E`$ the degrees of its connected components are powers of $`m`$. Indeed over the function field $`\overline E(X)`$ the solutions form a torsor under the constant elementary abelian group $`A(\overline E)[m]`$. The absolute Galois group acts by translations, so each orbit has size a power of $`m`$. As $`X`$ is smooth and integral these orbits give the component degrees.

For all sufficiently large primes $`m`$ none of the degrees is one. Otherwise the corresponding finite degree-one map to the normal variety $`X_{\overline E}`$ is an isomorphism, giving $`\psi=[m]\chi`$ for a morphism $`\chi`$ over $`\overline E`$. Choose a fixed projective integral curve in $`X_{\overline E}`$ on which $`\psi`$ is nonconstant, and a symmetric ample line bundle $`L`$ on $`A`$. Such a curve exists by taking hyperplane sections, or by cutting through a smooth point with nonzero differential in a direction where the differential is nonzero. By [the multiplication formula for a symmetric bundle](https://stacks.math.columbia.edu/tag/0BF9), the positive integer degree of $`\psi^* L`$ on this curve would be divisible by $`m^2`$. This is impossible for large $`m`$.

Set $`d=\dim X\ge1`$ and choose a finite dominant linear projection $`X\to\mathbb P^d`$ over $`E`$. Write $`T=(t_1,\ldots,t_d)`$ for its coordinates on an affine chart, and $`T_i`$ for their rational values on the labels, discarding a power-saving subset. Their heights are at most $`N^C`$ for a fixed $`C`$ independent of $`m`$.

For fixed $`m`$, (2) gives a lift of every label to $`X_m`$ on the sequence. The closure of the resulting $`E`$-points contains at least one whole component of $`X_m`$ over $`E`$, since the projection is finite and the base points are dense. We may work separately on each component that occurs. Indeed a component meeting a lift over an $`E`$-point is geometrically integral. All components are smooth, and distinct geometric components are disjoint, so the geometric component containing a rational point is Galois invariant. Equivalently, partition the finite list by the components over $`E`$ using their defining equations. There are boundedly many pieces, and pieces of less than full exponent cost a power saving. On each full piece the list is dense in its component by finiteness over $`X`$.

For such a component the function field is a finite separable extension of $`E(T)`$ of degree $`e\ge m`$ for large $`m`$. Take a primitive element $`v`$. Its primitive equation after clearing denominators is

```math
P(T,v)=0,\qquad P\in E[t_1,\ldots,t_d,s],\qquad \deg_s P=e.
```

It is absolutely irreducible by geometric integrality. On the finite sequence the specializations can be taken absolutely irreducible as well. Any failure along the ultrafilter gives a factorization of bounded degrees over the ultraproduct of algebraic closures, an extension of $`E`$. Each full piece now gives rational numbers $`v_i`$ of height $`\le N^{C'}`$ satisfying this equation at $`T_i`$, with leading coefficient and resultant with $`\partial_s P`$ nonzero there. The constant $`C'`$ may depend on $`m`$. Indeed $`v`$ is rational in the lifted coordinates, and every proper closed exception on a component has proper closed image in $`X`$ by finiteness. So all these omissions cost a power saving for each fixed $`m`$.

## 5. An obstruction to small covers

There is a fixed $`\delta>0`$ such that the projected list $`T_i`$ cannot be covered, apart from a power-saving exception, by $`N^\delta`$ proper algebraic subsets of affine $`d`$-space of any fixed bounded degree. Here degree for a reducible set counts the sum over its irreducible components. The allowed degree is fixed on a sequence but may be arbitrarily large. This is the list version of [the uniform cover obstruction](../cube-charts/chart.md#2-a-uniform-obstruction-to-small-covers).

First, every hypersurface of fixed degree captures at most $`N^{1-\eta}`$ labels for some $`\eta>0`$ depending on that degree. Otherwise a full sublist would lie on such a hypersurface on each finite system. Even if its coefficients are algebraic, the same monomial evaluations have deficient rank over the rationals. Minors give a polynomial-height witness, hence a nonzero form over $`E`$ vanishing on that projected sublist. This contradicts the dominance of the projection and the density hypothesis. This argument counts labels with all their multiplicities.

Suppose for contradiction that covers exist for arbitrarily small positive exponents. Choose the smallest $`r<d`$ allowing such covers by irreducible sets of dimension at most $`r`$. We can use irreducible components at a bounded cost in their number for each fixed degree bound. Take $`\sigma>0`$ such that covers with exponent $`\sigma`$ in dimensions below $`r`$ are impossible, including the empty case for $`r=0`$. Fix a first cover of exponent below $`\sigma/3`$. Compare this with a second cover of arbitrarily small exponent $`\tau<\sigma/3`$. Their intersections still cover the list apart from a power-saving exception.

The components common to the two covers are at most $`N^\tau`$ in number. They have degree bounded by the first cover's fixed bound and hence are contained in hypersurfaces of uniformly bounded degree, for instance by linear projection. Taking $`\tau`$ small with respect to the resulting $`\eta`$, these common components together cover only a power-saving set. Intersections of distinct components have dimension below $`r`$, with bounded degrees by Bézout. Thus they supply a cover of exponent below $`\sigma`$ in smaller dimension, a contradiction. This proves the obstruction.

## 6. Interpolation and conclusion

Use the [local interpolation argument](../cube-charts/chart.md#3-the-finite-extension-argument). Fix $`0<\gamma`$ with $`d\gamma<\delta/2`$ before choosing $`m`$. For each full piece of Section 4 take enough primes $`p`$ in $`[N^\gamma,2N^\gamma]`$ that at each label at least one of them avoids all denominators in $`P,T_i,v_i`$ and the nonzero leading coefficient and resultant values at $`T_i`$. Boundedly many primes suffice for each fixed $`m`$ by the polynomial height bounds. Assign each label such a prime, then split into residue classes of $`(T_i,v_i)`$ modulo its prime. For each prime there are at most $`ep^d`$ classes.

Fix one such class and use the

```math
n=e(D+1)^d
```

monomials $`T^\nu v^j`$ with $`0\le \nu_\ell\le D`$ and $`0\le j<e`$. On any $`n`$ points of this class the evaluation determinant has $`p`$-adic valuation at least $`c_d n^{1+1/d}`$ for some constant $`c_d>0`$ and all sufficiently large $`n`$. Indeed at a reference point of the class, the derivative in $`s`$ of $`P`$ is a unit. The increments in $`T`$ determine the increment in $`v`$ by a power series with $`p`$-integral coefficients, obtained recursively by equating degrees. It converges on the class and the root with the given residue is unique by taking a difference. Expand each evaluation vector in the $`d`$ increments. A nonzero determinant term requires distinct monomials in the increments. The sum of their degrees is at least $`c_d n^{1+1/d}`$ since at most $`O_d((1+t)^d)`$ monomials have degree at most $`t`$.

Clear denominators at each point by the product of the $`d`$ denominators of the $`T`$ coordinates to power $`D`$ and the denominator of $`v`$ to power $`e`$. These are units at $`p`$. The absolute value is now at most

```math
n!\,N^{n(dCD+e C')}.
```

Choose the prime $`m`$ large enough that $`\gamma c_d m^{1/d}>2dC`$. Then for each piece take $`D`$ sufficiently large, after $`m,e,C'`$ are fixed. The lower bound on the valuation forces the determinant to vanish, since $`n^{1/d}=e^{1/d}(D+1)`$ and $`e\ge m`$.

Thus on this class there is a nonzero rational polynomial $`H(T,v)`$ of bounded degree with $`\deg_s H<e`$ vanishing at all points of the class. This also holds if there are fewer than $`n`$ points. The resultant of $`P`$ and $`H`$ in $`s`$ is nonzero by irreducibility and gives a proper hypersurface on $`T`$. Over all primes and all pieces there are at most $`N^{d\gamma+o(1)}`$ such hypersurfaces, of degrees bounded for the fixed $`m`$. This contradicts Section 5 and proves the lemma.

The argument used no uniform height gap, no estimate on canonical heights of individual points and no rank bound for the rational groups. Its arithmetic requirement can be weakened to (1) for arbitrarily large fixed primes $`m`$ on the particular models under consideration.

## 7. Companion results and check

The [division argument](powers.md) reduces the arithmetic input to bounded degrees once the dimension of an Albanese variety is fixed. It includes an elementary special case. The [height estimate](abelian.md) applies the same geometric lemma to rational points on projective varieties admitting a finite map to an abelian variety.

The [finite calculation](powers.md#3-a-finite-check) tests translation orbits and their projections in small groups. The proofs do not depend on this calculation.
