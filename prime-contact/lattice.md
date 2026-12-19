# Integer projections with lattice data retained

[Overview](README.md)

We give a change of scale for pairs of points in the presence of the lattice of a recurring class. It includes estimates in which the pair has been chosen by a rule depending on the whole ordinary sample.

## 1. The data in a real component

Use the [marked class law](../prime-lattices/classes.md#1-marking-a-tuple), with any fixed finite tuple of positive-weight classes, conditioning on all color intensity measures. Thus all speed measures are fixed, including the measure for the remaining color, and for any colors the ordered factorial pair law is the product of their intensity measures. All the laws of projection to residues hold. For each chosen color use the [direction construction](../prime-directions/data.md#1-component-data), on the indicated invariant restrictions of positive probability. These include the small loss parameters of the construction and the [choice of places](../prime-directions/pairs.md#3-rational-obstructions).

Use row lattices with the physical coordinate first. For each chosen color of direction dimension $`r`$, let $`\Gamma\subset\mathbb R^r`$ be the ordinary real lattice in the construction, of covolume one. Write $`\lambda(v)\in K=\widehat{\mathbb Z}`$ for the physical finite coordinate of $`v\in\Gamma`$, extended rationally into the finite adèles on $`\mathbb Q\Gamma`$. Put $`D(t)=\operatorname{diag}(t,1,\ldots,1)`$. In the [two-sided extension](../prime-directions/data.md#2-real-and-finite-coordinates), use the intrinsic flag of lattices

```math
\Gamma(t)\subset\mathbb Q\Gamma,\qquad
t\in\mathbb Q_{>0}.
```

These are the images of the modules called $`D(t)`$ in the cited construction, under the **original** real matrix of forms. In particular

```math
\begin{gathered}
\Gamma(1)=\Gamma,\qquad \operatorname{covol}\Gamma(t)=1/t,\\
\Gamma(t/d)=\{v\in\Gamma(t): t\lambda(v)\in dK\}
  \qquad (d\in\mathbb N).
\end{gathered} \tag{1}
```

At index $`u`$ the data of the whole flag, including the finite function, are

```math
\Gamma_u(t)=\Gamma(ut)D(u),\qquad
\lambda_u(vD(u))=u\lambda(v).
\tag{2}
```

Write $`T_u`$ for this transformation on the collection $`\mathcal L`$ of flags. The dependence on the initial lattice basis has disappeared. For the real auxiliary coordinates use the uniform orientation and rotation from [the transformation rule](../prime-directions/data.md#3-the-action), transporting those choices by (2).

For a positive integer $`d`$ the ordinary data after projection to **any** residue are the same as those after projection to residue zero. In fact [exact transfer](../prime-lattices/classes.md#2-displacements-of-one-color-in-a-marked-component) gives the same color frequencies in all the projections, including their finite marks, and all the ordinary lattices, bodies and marked subgroups are determined by these frequencies up to the rotations already specified. In particular all the preliminary invariant restrictions have the same values in every projection. We will use only such restrictions. We recall below why the second moments required after restriction are unchanged.

## 2. A joint law on flags and samples

One may attach the flags to ordinary samples as follows. For a finite collection of rational indices including $`1`$, take an integer $`M`$ divisible by all the indices, in the sense that $`M/t`$ is integral. Sample the ordinary process with its component at index $`M`$. At each required index $`t`$ project from that sample to residue zero modulo $`M/t`$. Use (1) and (2) to write the lattices in the coordinates for $`1`$. As the construction commutes with passing to a common multiple, the laws are consistent. Exhaust the rational indices. Translation in ordinary real time acts on samples at index $`t`$ by translation by $`t`$ times the ordinary translation length, preserving all flags.

An important point is that one may replace projection from the top to $`1`$ by projection to **any** prescribed residue modulo $`M`$. For a fixed finite set of flag observations this leaves unchanged the joint law of the ordinary sample and the flags. To check this, for any larger top $`M'`$ use a compatible lift of the residue and project first modulo $`M'/M`$, then modulo $`M`$. The intermediate sample has the original law. Conversely, the joint law does not depend on the chosen residue even at a fixed top. Here is the justification in case finite-translation invariance is absent in the original process.

Average the law first over a uniform common translation of all finite marks in $`K`$. This does not change any difference, any time or speed, any class or component displacement frequencies, or the covering hypothesis. More formally translation by each fixed element intertwines the real ergodic decompositions, and in the mixture every translated component is still ergodic, so its frequencies are still those calculated on that component. Thus it suffices for our conclusions to use this averaged law. It has the same pair and projection formulas. In the latter, conditional on which original residue is kept, the translation after projection is uniform in $`K`$. At the top in the construction, shifting all marks now moves one choice of residue to any other, leaving the flag data unchanged by (1) and the exact transfer of frequencies. One may use the difference of the two representative integers for this shift, so that the projected samples coincide exactly. This proves the assertion for finite observations and hence for the extension. In applications throughout this paper the preliminary component restrictions are invariant under common finite translation.

The law on ordinary samples is preserved on every invariant restriction of positive measure in the sense that stationarity and all projection identities remain valid, and that its first and factorial pair measures at the fixed color rates are unchanged. For a restriction read in ordinary components this follows from [the marked pair argument](../prime-atoms/transfer.md#3-a-product-formula-with-one-class-marked): keep the indicator of the restriction as an extra multiplier. Domination by a fixed multiple of the unrestricted law suffices for the prime averages. In case of an invariant restriction on the flags in the extension, the same argument applies. The restriction has the same value on the transported flags by (2), and each prescribed residue projection preserves the joint law by the preceding construction. The first intensities in real components are still fixed. Indeed we may use the original component at index $`1`$ in the extension. Conditioning on any invariant event of the larger space projects to a real-invariant density on the ordinary law, hence only reweights its component measures. These observations also justify applying component-wise expectation bounds on ordinary samples while restricting the flags.

## 3. Change of scale for ordered pairs

Use ordered pairs of distinct points, per unit of real root time. Thus, for a nonnegative test invariant under translating the sample and the pair together, count the first point in $`[0,1)`$, summing over all second points and taking expectation. Write $`d=(s,a)\in\mathbb R\times K`$ for the second position minus the first, including the finite marks. Take also the speed and color marks $`b,b'`$ of both points. Write $`\mu`$ for the measure of $`(\mathcal L,d,b,b')`$. It is finite on bounded real gaps. With the flags forgotten, it is Lebesgue measure in $`s`$ times Haar probability in $`a`$ times the two marked intensity measures.

For positive integers $`p,q`$ we have an exact transport

```math
\begin{split}
\mu\big|_{a\in pK}\quad &\longrightarrow\quad \mu\big|_{a\in qK},\\
(\mathcal L,d,b,b')&\longmapsto
(T_{q/p}\mathcal L,(q/p)d,b,b').
\end{split} \tag{3}
```

Indeed projection to a common residue modulo $`p`$ gives the image with $`q=1`$. Sum over $`p`$ residues. The projected interval for root time has length $`1/p`$, and the joint sample and flag law after projection is the same on every branch by §2. Conversely the map on the displayed data is invertible, so composition with the inverse of the corresponding projection at $`q`$ gives (3).

There is also a useful version with a chosen neighbor. Suppose a measurable real-translation-equivariant rule chooses at most one second point per root. It may use the entire ordinary configuration. Count some of the resulting pairs with $`a\in pK`$. Suppose that in each transformed ordinary observation at scale $`q/p`$ the presence of the pair forces a property $`B`$ of the transformed root, which may use the whole transformed ordinary sample and flags but does not need to know the second point. Then the original expected count per unit time is at most the expected count of roots with $`B`$ per unit time in the usual joint law. Here and below the transformed observation is realized by the common parent described next, and the implication is required at every branch up to null sets.

For the proof take a common parent at index $`q`$. The original ordinary sample can be any of its $`q`$ projections modulo $`q`$. Sum the chosen occurrences over these choices with parent root time in $`[0,q)`$ and divide by $`q`$. The expected count is exactly the original one, including any finite flags of the extension, by §2. Each parent root is used at most once. Both points lie in a common residue modulo $`p`$ in the parent since their finite difference there belongs to $`pqK`$. Project to that residue. There are $`p`$ such projections, each with root interval of length $`q/p`$. Bound the total by counting roots with $`B`$ there. Including the original divisor $`q`$ yields the asserted bound. The same argument applies to countably many flags by using the common extension from the parent. There is no assumption that the chosen-neighbor rule itself commutes with a projection.

## 4. The random lines

For one chosen color of direction dimension $`r`$, condition on its ordinary real lattice $`\Gamma`$. For each prime $`p`$ put

```math
H_p=\Gamma(1/p),\qquad
U_p=p\Gamma(p)/p\Gamma\quad\text{in }\Gamma/p\Gamma.
```

The first is an index-$`p`$ sublattice and its image modulo $`p`$ is a hyperplane. The second is a line transverse to this hyperplane. The pairs of a hyperplane and a transverse line, conditional on $`\Gamma`$, are independent across primes, each uniform on these pairs. The ordinary real lattice itself is Haar.

Indeed at every finite set of places containing the ones used for the [rigidity argument](../prime-directions/algebra.md#3-generating-the-special-linear-group), the law on the arithmetic lattice quotient is Haar after averaging by the specified compact diagonal unit groups. Enlarging this finite set preserves all hypotheses of that argument. Unit averaging fixes the real lattice and the lattices $`\Gamma(t)`$. In the coordinates of an ordinary lattice basis, Haar on this quotient gives the ordinary Haar lattice and independent Haar matrices in $`SL_r(\mathbb Z_p)`$ at the finite places. To see this, choose a representative using a real fundamental set for $`SL_r(\mathbb Z)`$ and integral finite matrices. These representatives form a fundamental set for the $`S`$-integer quotient, by the ordinary-basis construction, since the rational group elements integral everywhere finite are precisely the integer ones. Restriction of product Haar measure gives the stated law. The hyperplane and line in the chosen basis are the inverse images of the standard auxiliary hyperplane and physical line under the finite matrix on row vectors. The reduction of $`SL_r(\mathbb Z_p)`$ acts transitively on these pairs, by completing bases and adjusting one determinant. This proves the assertion.

For distinct primes $`p,q`$ the ordinary real lattice under $`T_{q/p}`$ is the index-$`q`$ extension of $`H_p D(q/p)`$ given by the line $`U_q`$, using the natural identification $`H_p/qH_p\simeq\Gamma/q\Gamma`$ before applying the real matrix. In other words one adjoins $`vD(q/p)/q`$ for a lift $`v\in H_p`$ of any nonzero member of that line. This follows at once from (1), or by using the two separate local conditions at $`p,q`$. A vector of the extension comes from $`H_p D(q/p)`$ precisely when its transformed physical finite coordinate belongs to $`qK`$. Thus at fixed $`p`$, given the real lattice and $`H_p`$, the extensions for distinct new primes $`q`$ use independent uniform lines. The assertions in this paragraph concern the lattice distribution before weighting by pairs of points.
