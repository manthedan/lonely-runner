# Uniform counts for arbitrary abelian marks

[Main results and proof index](README.md)

We use the existing [translated count](../cyclic-colors/README.md), [supported theorem](../cyclic-selection/README.md), and [uniform finite count](../uniform-count/README.md). Below we specify the changes for every abelian target. No bound on the number of generators of the target is required.

**Theorems.** Let $`M`$ be any abelian group and $`1\le m\le|M|`$ an integer.

1. In the translated lattice theorem in rank $`r\le3`$, allow any onto homomorphism $`\chi:\Gamma\to M`$ as the coloring. Under the same subspace caps every translate of the open box image has at least $`m`$ colors if the total weight exceeds $`r+m-1`$.
2. In the supported lattice theorem in rank $`r\le3`$, allow arbitrary marks in $`M`$. With no caps, total weight above $`r+m-1`$ gives mark zero or at least $`m`$ distinct marks on supported selections.
3. For every $`\epsilon>0`$ and every sufficiently large $`n`$ in terms of $`\epsilon`$ alone, consider an exact sequence of abelian groups

```math
0\to M\to G\overset{\pi}\to C_n^3\to0.
```

A list in $`G`$ of length above $`(m+2+\epsilon)n`$ has a nonempty zero sum or its nonempty subset sums meet $`M`$ in at least $`m`$ elements.

In particular arbitrary abelian marks can be assigned to a list in $`C_n^3`$, taking $`G`$ to be the direct product. The cyclic examples give sharpness for the class of all groups of order at least $`m`$. This counts distinct marks. When $`M`$ is noncyclic, replacing the threshold on $`m`$ by its Davenport constant would not force zero by this argument.

## 1. Translated boxes

First assume $`M`$ finite. In rank one the image is cyclic. For the other ranks use induction in $`m`$, simultaneously at all orders and group structures. For $`m=1,2,3`$ the proof of the [first three counts](../cyclic-colors/labels.md#3-the-first-three-colors) works. Indeed when $`m\ge2`$, saturation and affine spanning imply that the color differences generate $`M`$. At most two colors would therefore make $`M`$ cyclic.

We record the relevant planar facts.
* In rank two, the [proof under the caps](../cyclic-colors/planar.md#1-theorem-1-in-ranks-one-and-two) works with $`M`$ in place of the cyclic group. In the shift step with a nonzero element $`b`$ of order $`s`$, a failure with $`m-1`$ residual colors would mean only $`(m-1)/s`$ colors after projection to $`M/\langle b\rangle`$. This contradicts induction at $`\min(m-1,|M|/s)`$. The slab bound concerns arbitrary subgroups. Freezing the off-kernel columns and applying ordinary covering in the kernel lattice hits any prescribed coset.
* The [larger line cap criterion](../cyclic-colors/planar.md#2-a-larger-line-cap) for $`m\ge4`$ applies. For a primitive line step $`u`$, the quotient $`M/\langle\chi(u)\rangle`$ is always cyclic since the character there factors through a primitive normal to $`u`$. Thus consecutive levels and the one-segment induction work without change. The two-heavy-line step uses only generation and the impossibility that a generating difference set on two or three colors is a single proper subgroup coset. With three trimmed lines, at most three subset sums of the three nonzero shifts still force them all to agree up to sign and to generate a cyclic group of order two or three. The parallelogram proof then works for the full group by lifting every coset of that subgroup.
* At $`m=3`$ in the [same criterion](../cyclic-selection/lattice.md#2-the-planar-criterion-at-three-colors), the order-two special case requires two heavy lines with the **same** shift of order two. The sublattice containing their steps then has index $`|M|/2`$, giving the determinant bound as before. When there is no such pair, every two nonzero shifts have at least three subset sums, including two distinct order-two shifts. This is exactly the other case in that proof. Again every quotient along a single line is cyclic.

Now consider a noncyclic $`M`$ and rank three. Suppose $`m=4`$ and there are at most three colors. Their differences generate $`M`$, so there are exactly three. If $`M`$ has a quotient $`C_2^2`$, all four colors in that quotient occur. Indeed halve the box after subtracting a representative of any parity in $`\Gamma/2\Gamma`$. The total still exceeds three and the subspace caps persist, so ordinary strict covering gives all parities. Otherwise the noncyclic finite abelian group has a quotient $`C_p^2`$ for some odd prime $`p`$, by the invariant factor theorem. Choose an onto linear functional on this quotient annihilating the image of a difference of two colors. Its composition sees at most two colors, contrary to the first three counts since $`p\ge3`$.

For $`m\ge5`$ the [segment lemma](../cyclic-colors/segments.md#2-seven-witnesses-in-rank-three) supplies a nonzero step of cost at most one. Use the same primitive reduction and absorption along its line as in Section 5 there. A nonzero shift suffices by the induction just explained. With zero shift the projected planar list has total above $`m+1`$, line masses at most two and the same onto coloring. Every site lifts. Failure would give a heavy line of zero step color by the planar criterion. But a planar onto map vanishing on a primitive step has cyclic image. This completes the translated assertion.

The supported consequence in ranks one and two now follows as in [Corollary 2](../cyclic-colors/README.md#2-integer-representations-with-prescribed-marks). On the full list pass to the quotient by marks of integral relations, and apply the translated assertion to the image. A full-support site of quotient color zero allows the integer representation to be corrected to mark zero, and otherwise $`m`$ quotient colors suffice. A heavy line without caps supplies a primitive selection of cost at most one on that line. Subtracting its counts and using induction is valid in every abelian group, since a finite set $`T`$ of marks avoiding zero and containing $`b`$ cannot be invariant under addition by $`b`$.

## 2. Supported selections in rank three

For $`m=1`$ use the cyclic result with trivial marks. For $`m=2,3`$, a hypothetical failure has at most two nonzero marks in its attainable set $`\mathcal A`$ and avoids zero. Some homomorphism from $`M`$ to a cyclic group is nonzero on every attained mark. Indeed in the dual group the annihilator of any nonzero element is a proper subgroup, and two proper subgroups never cover a group. A character outside their union has cyclic image $`C_d`$. Apply the cyclic theorem at $`\min(m,d)`$. If $`d<m`$, all $`d`$ marks include zero. Otherwise $`m`$ marks cannot be attained.

For $`m\ge4`$ argue by induction on $`m`$ at all finite abelian targets. We detail how the [minimal-failure argument](../cyclic-selection/lattice.md) works. Write $`q=|M|`$. Failure implies $`|\mathcal A|=m-1`$, and the cost lower bound, plane and line bounds, hull minimization and averaging argument in Section 3 use only the addition of marks and the first two ranks. In particular after shortening the weights slightly every line has mass below one and every plane mass below three.

The subgroup $`J`$ of marks of integral relations must again be trivial. Indeed if $`h=|J|\ge2`$, set $`k=\lceil(m-1)/h\rceil`$ and let $`d`$ be the order of the quotient image. Scaling all weights by $`2/3`$ restores the subspace caps and leaves total above $`2+k`$. By Section 1 there are at least $`\min(k,d)`$ quotient colors on interior sites. All $`d`$ would include zero, and $`k`$ full $`J`$-cosets require at least $`m-1`$ marks. Equality makes $`\mathcal A`$ a union of full $`J`$-cosets avoiding $`J`$, contrary to induction on $`M/J`$ at $`\min(m-1,q/h)`$. The same quotient argument excludes any nonzero period. Thus the colors come from a homomorphism $`\chi:\Gamma\to M`$, and we restrict $`M`$ to its image, of size at least $`m`$. A cyclic image is already impossible by the original supported theorem.

Sections 4–5 of the same proof now apply. In the survival step, if a global site of cost at most one has nonzero color and adding it to all residual supported sites gives interior sites, its color is a nonzero period of $`\mathcal A`$. The two projections from a primitive step of zero color use precisely the planar criterion of Section 1. All other boundary tests there concern only geometry, order, and whether a mark is zero. Consequently no global site has cost at most one, and a facet containing a supported site contains no other global site.

By [compression to seven columns](../cyclic-selection/parities.md#8-compression-to-seven-columns) it follows that $`m=4`$. Every nonzero site in the compressed half-open image is supported in the original list. The first paragraph of Section 9 there gives all eight lattice parities on open sites, and their differences generate $`\Gamma`$ by saturation. In particular the differences of marks in $`\mathcal A`$ generate $`M`$.

Here a dual-group argument finishes the proof. Every character of $`M`$ must vanish on some member of $`\mathcal A`$, since otherwise the cyclic supported theorem at the smaller of four and the character's image order gives a contradiction as before. Thus the dual is covered by the three proper annihilators of $`\mathcal A`$. Each must have index two. To see this for any one of the three, the other two do not cover the group, so some element belongs only to this one. The analogous choices for the other two can be added. Their sum belongs to neither of those two subgroups and hence belongs to the first. An element of the intersection of those two subgroups cannot lie outside the first, since adding an element belonging only to the first would then escape the cover. Fixing one of these choices shows that all elements belonging only to the other subgroup lie in one common coset modulo the first. The two common cosets so obtained are actually equal, since negating a choice is allowed. The complement of the first subgroup is exactly that coset. This proves index two.

The index of each annihilator equals the order of its element, so all three attained marks have order two. Their differences generate $`M`$, forcing $`2M=0`$. Thus $`\chi`$ factors through lattice parity. All parities occur on open sites, so zero occurs, a contradiction. This finishes the supported proof.

## 3. Finite lists with finite abelian kernel

We now use the proof of the [uniform count](../uniform-count/README.md), with notation adjusted to keep $`M`$ for the mark group and to write $`Y`$ for its matrix of normalized columns. All inductions are simultaneous over every finite abelian group $`M`$ of size at least $`m`$. The estimates for $`D_l(U)`$ in [Sections 1–2](../uniform-count/groups.md) concern only $`U\le C_n^3`$. The aperiodicity and no-short-zero arguments use only the quotient by the period subgroup and the induction at a smaller $`m`$. The projection data, exchanges, and test lattice work unchanged, with

```math
\bar K=\pi K,\quad J=K\cap M,\quad h=|J|,\quad
\Gamma=n^{-1}\ker\bar P,\qquad
\chi:\Gamma\to M/J,\quad \chi(x)=P(nx).
```

Here $`K`$ is the actual group of exchange differences for a test, $`P`$ maps integer columns to the classes in $`G/K`$, and $`\bar P`$ is the corresponding projection into $`C_n^3/\bar K`$. In particular every vector zero on the current positions has normalized column sum in $`\Gamma`$, with its mark in the corresponding coset. It suffices to give the changes to the bounded-kernel argument, the full-rank case and the planar deduction.

**Bounding the extra kernel.** Use the same vector pools as in [Section 3](../uniform-count/projection.md#3-bounding-the-extra-kernel). For $`m=1`$ even one covering pool would contradict the existence of a site of the contracted box by producing a vector zero. Assume $`m\ge2`$. There are $`3mR+R+4`$ disjoint pools whose optional vector sums each cover $`\bar K`$, and the same budget. A component is an exchange or a subpool of any of these pools.

Start with $`S=\{0\}\subseteq M`$. As long as possible choose a configuration of at most three disjoint components, disjoint from all preceding choices, whose total difference $`d`$ lies in $`M`$ and satisfies

```math
S+d\ne S.
```

Replace $`S`$ by $`S\cup(S+d)`$. The cardinality strictly increases. It cannot reach $`m`$. Indeed at its first occurrence we have used at most $`m-1`$ configurations. As in the cited proof, one additional untouched pool lets us correct the vector sum while reserving all these configurations and leaving a nonempty filler. Switching independently gives a translate of the entire $`S`$ in the attained marks, too many.

At termination put $`T=\{d\in M:S+d=S\}`$. This is a subgroup of order at most $`|S|\le m-1`$. Delete the endpoints of the chosen configurations. **Every remaining configuration of at most three disjoint components with total difference in $`M`$ now has that difference in $`T`$.** At least $`R+3`$ untouched pools remain. Pairs in different pools evaluating opposite vectors, and triples evaluating $`v,w,-v-w`$, force the optional lifts in $`G/T`$ to agree and form a homomorphism on $`\bar K`$. Comparing each remaining exchange with one disjoint pool gives the same formula for its lift. Thus after recomputing $`K`$, its intersection with $`M`$ is contained in $`T`$.

Keep $`b=(m-1)!`$. The size bound $`|K|\le b C_0 n^{3-k}`$ and $`bnK=0`$ follow exactly as before. Only this order and exponent control is used in [Sections 4–5](../uniform-count/projection.md#4-building-pools-or-adjoining-a-coordinate). In particular the slow character with values in $`C_{bn}`$ still descends after reducing modulo $`n`$, because $`b`$ kills $`K\cap M`$. A proper descent stays in the same subgroup, and a new coordinate starts again with vector pools. This gives the same contracted coset test with constants independent of the structure and size of $`M`$.

**Full rank.** Use [Section 6](../uniform-count/limits.md#6-full-rank-including-unbounded-marks) after refining classes by their actual vectors. In each class separately, choose disjoint pairs greedily, starting at $`S=\{0\}`$ and again requiring strict growth of $`S\cup(S+d)`$, where $`d\in M`$ is the difference of the two entries. If $`|S|`$ reaches $`m`$, keep the class intact, record the bounded family of pairs, and assign just a formal representative among its entries. For $`m=1`$ this happens at the start with no pairs. Otherwise stop when no pair giving growth is available. Discard the chosen endpoints, only $`O_m(1)`$ terms. All remaining pair differences in this class lie in the stabilizer of $`S`$, of size below $`m`$. Thus it splits into fewer than $`m`$ actual classes of identical lifts. There are only boundedly many classes in total. Pass to a subsequence with fixed projected columns and class kinds, retaining all positive limiting masses.

Use the supported theorem of Section 2 with the marks $`n g_i\in M`$ of these representatives, actual or formal. As in the full-rank proof, pass to fixed supported columns and a fixed lattice site, take fixed admissible real counts $`t`$, and round in

```math
nz+bD\ker_{\mathbb Z}(y_i)_{i\in\operatorname{supp}(t)}
```

where $`D=|\ker F|`$ is bounded and $`z`$ is the chosen integral representation of forbidden mark. The rounded counts are within bounded distance of $`nt`$ irrespective of $`z`$, and every selection with them is a vector zero. If a formal class were used, linear slack permits choosing exactly one arm of each recorded pair in that class. Switching freely gives at least $`m`$ marks, impossible. This also finishes $`m=1`$. Thus only actual classes are used. Every bounded basis vector of $`D\ker_{\mathbb Z}(y_i)`$ on the support gives a sum killed by $`b`$, since otherwise its first $`m`$ multiples would give $`m`$ distinct shifts within the linear slack. Hence the rounded counts realize the forbidden mark as before.

**The planar limit.** In [Sections 7–8](../uniform-count/limits.md#7-line-estimates-with-a-moving-lattice) write $`d=|\operatorname{im}\chi|`$. For any primitive direction $`u\in\Gamma`$ put $`s=\operatorname{ord}\chi(u)`$ and let $`H_u`$ be the preimage of $`\langle\chi(u)\rangle`$ in $`M`$. Although the image is now allowed to be noncyclic, both

```math
H_u/J,\qquad (\operatorname{im}\chi)/(H_u/J)
```

are cyclic. This is immediate for the first. For the second use the factorization from the planar lattice through the primitive normal to $`u`$. Their orders are $`s`$ and $`d/s`$. Consequently consecutive sites on a level and consecutive normal levels give the same two progressions as before. The line estimates, shortest-vector normalization and passage to a finite planar list all persist. The argument for obtaining a site in the contracted box earlier in the proof uses the same subspace estimates and the translated assertion at the trivial character.

In the [remaining boundary proof](../cyclic-selection/levels.md#5-a-boundary-direction) the lifts of $`\chi(u)`$ generate $`H_u`$, since their differences give $`J`$. Therefore the conclusion that $`A\setminus H_u`$ is a union of $`H_u`$-cosets still holds for a boundary step of reach above one. Here $`A`$ is the set of actual vector-zero marks. The first level of zero color modulo $`H_u`$ is still $`d/s`$. The pointed and half-plane arguments use only these cyclic progressions and the translated and supported planar counts, now available by Section 1. In the last packet step $`h=1`$ as before. No further mark-group input is needed. This proves the result for fixed $`m`$ uniformly over all finite abelian kernels. The [short-zero induction](../uniform-count/limits.md#9-uniformity-also-in-the-number-of-marks) gives the same uniformity in $`m`$ as well.

## 4. Infinite abelian groups

For translated boxes the target of an onto map is finitely generated. For supported lists restrict to the subgroup generated by the given marks and $`m`$ further distinct elements of the target. In either case a finitely generated abelian group admits a finite quotient of size at least $`m`$, separating any prescribed finite set of nonzero elements from zero. This follows by keeping its finite torsion part and reducing its free coordinates modulo a sufficiently large integer. In a translated failure no new colors can appear in a quotient. In a supported failure use the finite set of at most $`m-1`$ attained marks when taking this quotient, so no zero is introduced.

For a finite-list failure in an arbitrary extension restrict $`G`$ to the subgroup generated by the list, lifts of the three standard generators of $`C_n^3`$, and $`m`$ distinct elements of $`M`$. Its intersection with $`M`$ is again finitely generated and still has size at least $`m`$. Quotient by a subgroup of this intersection so its image is finite of size at least $`m`$, preserving all attained nonzero marks as nonzero. The quotient vector group is unchanged. We obtain a forbidden finite-group example at exactly the same $`n`$, which proves the last claim.
