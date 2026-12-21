# From progressions to lattice observations

[Main results and proof index](README.md)

## 1. Presentations

A positive-density part of a list means a subset of size at least $`cN`$ for some fixed $`c>0`$. Suppose it lies in a generalized progression of bounded rank and volume $`O(N)`$. After passage to a subsequence its speeds admit the following presentation.

```math
d\ge1,\quad B\subset\mathbb R^d\text{ a lattice of covolume }1/N
\text{ with a basis tending to zero},\quad
(b,k)\mapsto a(b)+h\cdot k\quad(b\in B,\ k\in\mathbb Z^r).
```

The functional $`a`$ extends linearly to real horizontal space, the values on the domain are integral, and the shortest nonzero relation in $`(b,k)`$ tends to infinity. All indices of the speeds used are bounded. The data depend on $`N`$, with $`d,r`$ fixed.

Take subsequences with fixed rank, each side length either fixed or tending to infinity. The product of the growing lengths is comparable to $`N`$ by the volume bound and the number of speeds. Absorb the fixed sides and the offset into a bounded number of layer coordinates. Scale the $`d`$ growing coordinate grids by the reciprocals of the side lengths and then by a bounded common factor bounded away from zero to get covolume $`1/N`$. A basis tends to zero, and all representative indices stay bounded. Necessarily $`d\ge1`$.

If a nonzero bounded relation $`(b,k)`$ persists along a subsequence, take $`k`$ fixed. When $`k\ne0`$, use an integral change of the layer basis to make $`k=l e_r`$ with $`l\ge1`$ fixed. The relation permits us to absorb the last layer into $`B'=B+\mathbb Z(b/l)`$, since $`a(b/l)=-h_r`$ is integral. Its index over $`B`$ is at most $`l`$, it still has a basis tending to zero, and all indices remain bounded. A bounded rescaling restores the covolume.

If $`k=0`$, take a primitive horizontal relation $`b`$ of bounded length and project $`B`$ orthogonally to $`b^\perp`$. The projected lattice has covolume $`1/(N|b|)`$ and the functional descends. The case $`d=1`$ would make $`a=0`$, giving only boundedly many distinct speeds from the fixed layers, impossible. For $`d\ge2`$ the projection has a basis tending to zero. Hence the number of lattice points in the fixed index ball is $`O(N|b|)`$ by translating a shrinking fundamental domain. Since there are only boundedly many layers and order $`N`$ distinct speeds, $`|b|`$ is bounded below. A bounded rescaling of the projection again restores the covolume. Here we identify each varying orthogonal complement isometrically with a fixed Euclidean space.

In both steps the basis assertion uses the elementary fact that a lattice spanned over the reals by lattice points of norm at most $`\delta`$ has a basis of norm $`O_d(\delta)`$. Take a shortest nonzero vector, project along it, apply induction in the lower dimension, then lift the projected basis adjusting each component along the chosen vector by at most half the shortest length. The original short spanning vectors persist in the enlarged lattice and their projections span after a quotient.

Each step lowers $`d+r`$, so on a subsequence the required absence of relations holds. Bounded indices then have distinct values, even if we use both signs of each speed.

For $`d=1`$ under [hypothesis (G)](README.md) we drop the zero layer $`k=0`$ of each fixed part at cost $`o(N)`$ terms. This also works for indices of fixed denominator $`b_0`$ in later presentations. Indeed the speed is $`g j/b_0`$ with $`g=|a(1/N)|`$, $`j`$ integral of size $`O_{b_0}(N)`$. The reduced denominator divides both $`b_0`$ and $`g`$, so only a bounded union of grids occurs.

Call two bases $`(B_i,a_i),(B_j,a_j)`$ comparable if their horizontal dimensions agree and there are isomorphisms $`T_N`$ with bounded norms and inverse norms such that

```math
a_j T_N=a_i,\qquad
l T_N B_i\subset B_j,\qquad l T_N^{-1} B_j\subset B_i
\tag{1}
```

for a fixed positive integer $`l`$. After passage to a subsequence each pair is comparable or admits no such further subsequence. Comparability is an equivalence relation. To merge a finite number of comparable parts, transport all their horizontal lattices to the same space by (1), then take their sum. This contains the representative lattice and lies inside a fixed bounded-denominator enlargement of it. Its covolume is comparable to $`1/N`$, and a bounded scalar change restores the exact normalization. It still has shrinking bases and no bounded horizontal relation, by clearing denominators. Use all the offsets together, absorbing any bounded relation involving them as above. This last operation enlarges the horizontal lattice by bounded index only, followed by a bounded rescaling, so preserves the equivalence class. Thus different classes have noncomparable bases.

### Observations

Write $`E=\mathbb R^D`$ with $`D=d+1`$ and last coordinate vector $`e`$. We use a column convention. The linear lattice $`L(t)`$ has points $`(b,N(a(b)t+m))`$ for $`b\in B`$, $`m\in\mathbb Z`$. For each offset $`h_j`$ retain $`Y_j=Nth_je\bmod L(t)`$. These are the first $`D`$ entries of the last $`r`$ columns of an extended basis, read modulo the linear lattice. We retain the congruence data of the extended basis as well.

Write $`B`$ also for an oriented basis matrix of the shrinking horizontal lattice, so $`\det B=1/N`$. For uniform time $`t`$ use the matrix

```math
M_N(t)=
  \begin{pmatrix}
B&0&0\\
Nt a B&N&Nt h^T\\
0&0&I_r
\end{pmatrix},
  \qquad
G=\mathrm{SL}_D(\mathbb R)\ltimes\mathbb R^{D\times r},\quad
\Gamma=\mathrm{SL}_D(\mathbb Z)\ltimes\mathbb Z^{D\times r}.
```

The integral homomorphism $`(j,k)\mapsto a B j+h^T k`$ has no bounded nonzero relation in the scaled coordinates $`(B j,k)`$. We retain all principal congruence covers $`G/\Gamma(m)`$, using a uniform time on an interval of integer length $`T_N`$ divisible by each fixed $`m`$ eventually, for instance $`T_N=N!`$. This changes no probabilities for lists of integer speeds. At level $`m`$ the orbit has period dividing $`m`$.

The limiting data consist of an ordinary basis $`M`$ of a Haar lattice in $`G/\Gamma`$, and, given a choice of that basis, an independent uniform orientation

```math
\gamma\in\widehat\Gamma
  =\mathrm{SL}_D(\widehat{\mathbb Z})\ltimes\widehat{\mathbb Z}^{D\times r}.
```

Thus integral coordinates $`q`$ in the chosen basis have original coordinates $`\gamma q`$ at finite primes. Changing basis by $`\delta\in\Gamma`$ replaces $`(M,\gamma)`$ by $`(M\delta,\gamma\delta)`$. Indeed at finite $`N`$ one has $`M=M_N(t)\gamma`$ with $`\gamma\in\Gamma`$.

Here $`\Gamma(m)`$ is the kernel of reduction on the full extended integral matrix modulo $`m`$. Over a linear principal frame of level $`m`$, offsets have periods $`mL`$. The finite congruence fibers are transitive by elementary matrices and the Chinese remainder theorem. We prove the convergence to the stated law below.

Use the finite adeles $`\mathbb A_f=\bigcup_{q\ge1}q^{-1}\widehat{\mathbb Z}`$, with Haar measure giving $`\widehat{\mathbb Z}`$ measure one. On any fixed denominator range this means only consistent residue data modulo all integers with the corresponding normalized counting measures. Embed rationals diagonally.

## 2. Joint Haar law

**Lemma.** For finitely many pairwise noncomparable bases with any fixed numbers of offsets as in §1, the observations converge jointly to independent Haar laws at every fixed set of principal levels. We take noncomparability on all further subsequences. The assertion for countable systems follows by finite projections and tightness.

### Two exclusions

Work in one factor, taking $`a/|a|\to\lambda`$, and put $`U(b,z)=\lambda(b)e`$. Use $`L^*`$ for the dual of a lattice $`L`$.

For each bounded horizontal region eventually the only $`b`$ in it with $`a(b)=0`$ is zero. Thus the expected nonzero lattice point counts against compactly supported continuous functions $`f`$ tend to Lebesgue volume, by the Riemann sums

```math
\frac1N\sum_{b\in B,\ a(b)\ne0}\int_{\mathbb R}f(b,z)\,dz.
```

The basis bound makes the mesh tend to zero. Mahler's compactness criterion gives tightness by testing at the origin. In any limit $`\nu`$, almost surely

```math
L\cap\ker U=\{0\},\qquad L^*\cap e^\perp=\{0\}. \tag{2}
```

The first follows by testing small neighborhoods of compact pieces of the hyperplane away from zero and using the open-set inequality. For the second, the dual consists of $`(y-lt a,l/N)`$ for $`y\in B^*`$, $`l\in\mathbb Z`$, identifying covectors with vectors. The shortest nonzero length of $`B^*`$ tends to infinity by the basis bound. For each nonzero $`l`$ and smooth compactly supported $`f_0`$ on $`\mathbb R^d`$, Poisson summation gives

```math
\int_0^1\sum_{y\in B^*} f_0(y-lt a)\,dt
  =\frac1N\sum_{b\in B,\ a(b)=0}\widehat f_0(b)=O_{f_0}(1/N).
```

The separated kernel and rapid decay give the last estimate. Sum over $`0<|l|\le\eta N`$ and let $`\eta`$ decrease to zero.

*Proof.* Tightness follows from compactness of the fibers over compact subsets of the base. Take a subsequence with $`a/|a|\to\lambda`$ and with $`h\cdot k/|a|`$ converging in the extended reals for every fixed $`k`$. For any $`k`$ with finite limit $`\tau_k`$, almost surely a limiting extended lattice has no point $`(b,z,k)`$ with

```math
\lambda(b)+\tau_k=0 \tag{3}
```

apart from the origin. Indeed in each bounded region the expected counts for layer $`k`$, omitting zero, converge to Lebesgue volume in $`E`$ by the same Riemann sums as above. This uses precisely the absence of bounded nonzero relations.

Thus the joint laws are tight. Fix a support point of any limit satisfying (2) and the exclusions (3) in each factor. By weak convergence and local group coordinates, there are simultaneous $`g_N\to I`$ in the product carrying the point to the periodic orbits, including the levels. In each factor denote the extended reference lattice by $`\mathcal L_0`$, the linear one by $`L_0`$, and the linear part of $`g_N`$ by $`K_N`$. The simultaneous unipotent generator has entries

```math
(b,z,k)\longmapsto N(0,a(b)+h\cdot k,0).
```

Every orbit point is generic for its periodic probability. By [Mozes and Shah, Theorem 1.1(2)–(3)](https://people.math.osu.edu/shah.595/limitmeasures.pdf#page=2), the limit is invariant under the flows conjugated back by $`g_N`$ for **all sufficiently large** $`N`$. The Lie algebra generated by this tail is rational in the fixed reference bases. Indeed the generators square to zero and the time-one matrices preserve the underlying lattices even when they move the levels. The generators themselves are therefore integral in these coordinates.

### Linear projection onto one factor

Project the tail to one linear factor. Up to nonzero scalars these matrices are $`K_N^{-1}(e\otimes(a/|a|,0))K_N`$, tending to $`U`$.

Let $`\mathfrak h`$ be the Lie algebra generated by this tail and $`G`$ the connected subgroup it generates. The algebra is rational in $`L_0`$ coordinates by iterated brackets. There is no nonzero proper rational invariant subspace. Indeed it would be invariant under $`U`$, so it would either be in $`\ker U`$ or contain $`e`$, contradicting (2) in the primal or dual lattice.

Here are details ensuring that the whole special linear group acts. Choose a nonzero rational multiple $`u\otimes\alpha`$ of a generator, with both factors rational. The spans of $`gu`$ and $`\alpha g^{-1}`$ for $`g\in G`$ are full, since they are the smallest invariant subspaces containing these rational vectors and hence are rational. The same spans are obtained on any open subset by analyticity. This proves irreducibility over $`\mathbb C`$ as well. Given a nonzero vector in a complex invariant subspace, $`\alpha g^{-1}`$ is nonzero on it for an open set of $`g`$. Applying the conjugates of $`u\otimes\alpha`$ puts $`gu`$ in that subspace throughout this open set.

The trace form on $`\mathfrak h`$ is nondegenerate. Over $`\mathbb C`$ its radical is a solvable ideal by [Cartan's solvability criterion for matrix algebras](https://math.mit.edu/~dav/cartan.pdf#page=1). Lie's theorem gives a common eigenvector. There are finitely many joint eigencharacters by triangularization, so the connected group fixes each occurring character. Its common eigenspace is invariant and thus full, forcing the ideal to be scalar and hence zero by trace.

The projection $`Q`$ onto $`\mathfrak h`$ orthogonal for the trace form is therefore rational and commutes with conjugation by $`G`$. For some fixed positive integer $`b_0`$, the operator $`b_0Q`$ sends lattice-preserving endomorphisms to lattice-preserving endomorphisms for every lattice in $`G L_0`$. Apply this to $`\Gamma_N=K_N^{-1}L(0)`$, which belongs to that orbit by the flow formula. It has basis $`h_1,\ldots,h_d,v`$ given by the images under $`K_N^{-1}`$ of the shrinking horizontal basis and $`Ne`$. Thus $`|h_i|=o(1)`$, $`|v|=O(N)`$ and the distance of $`v`$ from the horizontal span $`H_N`$ of the $`h_i`$ is comparable to $`N`$. Every nonzero lattice vector has length $`\gg1/N`$, by completing it to independent vectors from this basis and taking a determinant.

Let $`\gamma`$ vanish on $`H_N`$ with $`\gamma(v)=1`$. Each $`Y_i=h_i\otimes\gamma`$ has norm $`o(1/N)`$ and preserves $`\Gamma_N`$. Hence $`b_0Q(Y_i)`$ annihilates the $`h_j`$ by the shortest-vector bound and sends $`v`$ into $`H_N`$ by the distance bound. Thus $`Q`$ preserves the subspace of maps $`y\otimes\gamma`$ for $`y\in H_N`$. It is injective there since for $`y\ne0`$ the trace pairing with $`gu\otimes\alpha g^{-1}`$ is $`\gamma(gu)\alpha(g^{-1}y)`$, nonzero for some $`g`$. Consequently every upper-right column in the splitting $`H_N\oplus\mathbb R v`$ lies in $`\mathfrak h`$.

The lower-left rows of elements of $`\mathfrak h`$ span $`H_N^*`$ by the same pairing test. Commutators with the known columns, after subtracting their upper-right parts, give all diagonal blocks $`(y\beta,-\beta y)`$ and their linear combinations, where $`\beta`$ ranges over those rows. These give every traceless block diagonal matrix. Subtraction leaves each lower-left row on its own. This proves $`\mathfrak h=\mathfrak{sl}(E)`$.

Here and in the next paragraph $`G`$ and $`\mathfrak h`$ denote the subgroup and algebra under consideration in the projection.

### Affine projection onto one factor

Take the full affine projection. Its linear part is now known to be the entire special linear algebra.

The pure translations in $`\mathfrak h`$ form an $`\mathfrak{sl}(E)`$-invariant subspace of $`E^r`$. They are precisely the matrices whose rows belong to a common subspace, by applying arbitrary matrix units, generated as an associative algebra by $`\mathfrak{sl}(E)`$. If this space is proper, choose a nonzero integral $`k`$ annihilating every such row, possible by rationality. Here we use coordinates from a basis of $`\mathcal L_0`$ consisting of a basis of $`L_0`$ followed by lifts of the $`r`$ standard layer vectors. For $`(A,Y)\in\mathfrak h`$ the vector $`Yk`$ is now a linear function $`f(A)`$ satisfying

```math
f([A,B])=Af(B)-Bf(A).
```

It has the form $`f(A)=A c`$. To see this choose a traceless diagonal $`H`$ with nonzero eigenvalues disjoint from their pairwise differences. This avoids finitely many proper hyperplanes. Take $`c=H^{-1}f(H)`$ and subtract $`A c`$ from $`f(A)`$. The remainder vanishes on $`H`$ and intertwines $`\operatorname{ad}H`$ with $`H`$, so vanishes everywhere.

Thus some vector $`(u,k)`$ is killed by all of $`\mathfrak h`$. The system is rational in $`\mathcal L_0`$ coordinates, so we may take a rational solution there and multiply the vector and $`k`$ by a common integer to have $`(u,k)\in\mathcal L_0`$. The original generators kill $`g_N(u,k)`$. As the horizontal coordinate tends to that of $`u`$, this forces a finite limit $`\tau_k`$ and (3), impossible for this nonzero layer. Thus all translations are present.

### Separating the factors

A subalgebra of a product of simple Lie algebras surjecting to each, if proper, projects on some pair to the graph of an isomorphism. For clarity, induct on the number of factors. If the projection forgetting the last is onto, its kernel in the last factor is an ideal, hence either full or zero. In the latter case the final coordinate is a surjective homomorphism from the preceding product, necessarily through just one simple factor. The other case of the induction follows by forgetting the last factor. Such a graph in the linear projection here would be rational in the fixed lattice bases and have $`D_i=D_j=D`$.

In lattice coordinates such an isomorphism is conjugation by a rational matrix $`A`$, possibly composed with negative transpose. For completeness, use a rational diagonal traceless matrix with all its ordered nonzero differences distinct and all eigenvalues distinct. Its image also has diagonalizable adjoint with these eigenvalues. Hence it is diagonalizable (a nonzero nilpotent Jordan part would have nonzero nilpotent adjoint), with rational eigenvalue differences and zero trace, so admits a rational eigenbasis. The images of the $`E_{ij}`$ are now nonzero multiples of matrix units. The $`D-1`$ images of $`E_{1j}`$ share a row or a column, since each difference of two of their weights is again a root, forcing each pair to share one of these. After a possible negative transpose, permutation and rational diagonal conjugation they are the original $`E_{1j}`$. Their opposite units must also be fixed by opposite weights and the brackets $`[[E_{1j},E_{j1}],E_{1j}]=2E_{1j}`$. These generate the algebra. For $`D=2`$ negative transpose itself is inner.

Put $`w_i=Ne_i`$ in each factor. Let $`K_{i,N}`$ be the linear parts of the original near-identity conjugations carrying the reference point to the periodic orbit. In physical coordinates the conjugated linear generators are

```math
(K_{i,N}^{-1} w_i)\otimes ((a_i,0) K_{i,N}).
```

The vector is primitive in the reference lattice. The covector divided by $`g_i=\gcd(a_i(B_i))`$ is primitive in the reference dual. In the transpose case with $`d_i\ge2`$ the fixed rational map from the dual to the other lattice space would therefore make $`|a_i|/g_i\asymp N`$. Here a rational map takes a primitive vector to a bounded rational multiple of a primitive vector, uniformly, by applying denominators to the map and its inverse. But $`|a_i|/(g_i N)\to\infty`$. Indeed a horizontal ball of any fixed radius $`R`$ has $`\asymp_d R^d N`$ lattice points by shrinking mesh, all taking distinct values after division by $`g_i`$ for large $`N`$, in an interval of length $`2R|a_i|/g_i`$. Let $`R\to\infty`$. Thus the transpose case is impossible.

In the inner case $`K_{j,N} A K_{i,N}^{-1}`$ in physical coordinates has bounded norm and inverse norm and takes $`w_i`$ to $`c_N w_j`$ for a nonzero bounded rational of bounded denominator. It therefore descends modulo the vertical line to an invertible horizontal map $`T_N^0`$ with bounded norm and inverse norm. It maps the two orbit lattices to one another up to bounded denominators in both directions, hence so does $`T_N^0`$ on their horizontal projections. The generator identity gives $`a_j T_N^0=c_N a_i`$. Dividing $`T_N^0`$ by $`c_N`$ proves (1), another contradiction.

The entire linear product is consequently present in projection. The pure translation ideal is a sum of standard modules with multiplicities in each factor, by the matrix unit argument above, applying products supported on single factors. If a linear combination of the copies is missing in one factor, projecting the translations onto that combination gives a graph of a cocycle of the full linear product into that standard module. The other simple factors are perfect and act trivially there, so the cocycle vanishes on them. This would contradict the already established full projection onto that individual affine factor. Hence the full connected group acts, proving the joint Haar law at the specified levels.

## 3. Qualitative mixing of one prime step

Fix one factor with a principal level $`m`$. For a prime $`p\equiv1\bmod m`$, let $`w_p`$ be an additional uniform nonzero vector in $`L/pL`$, independent given the old observation. At finite $`N`$ it is the class of $`Ne`$ read at the new level. Put $`J=J_p=\operatorname{diag}(I_d,p)`$. The operation is

```math
L'=J(L+\mathbb Z\widetilde w_p/p),\qquad Y'=JY\bmod mL',
```

with any lift of the vector. Here is the precise convention for the old frame.

Put $`\mathcal J=\operatorname{diag}(J,I_r)`$. Then $`M_N(pt)=\mathcal J M_N(t)\mathcal J^{-1}`$. In a source frame $`M=M_N(t)\gamma`$ use a linear basis $`C`$ for the superlattice of $`\mathbb Z^D`$ obtained by adjoining the specified line divided by $`p`$. Take $`\det C=1/p`$ and $`C\equiv I\bmod m`$ locally at primes of $`m`$, possible by the determinant condition and elementary matrices. Extend it by the identity on the offset coordinates. The new frame is $`\mathcal J M C`$, with original coordinate matrix $`\mathcal J\gamma C`$. For the actual line $`\gamma^{-1}e_D\bmod p`$ this is integral and unimodular. Its reduction modulo $`m`$ is unchanged. Thus this is exactly time multiplication at the old level, also after reducing $`pt`$ by a multiple of $`T_N`$.

Denote the conditional expectation of a test $`F`$ at the transformed observation, given the original data, by $`T_p F`$. It preserves the integral and is an $`L^2`$ contraction. Indeed the transformed base and levels have Haar law by equivariance for $`g\mapsto JgJ^{-1}`$ and transitivity, and the offsets remain independent Haar by the surjective torus map.

**Lemma.** For every fixed $`F\in L^2`$,

```math
\|T_pF-\textstyle\int F\|_2\longrightarrow0\qquad(p\to\infty). \tag{4}
```

**Without offsets.** Here is a short qualitative Hecke argument. Sample two independent extra lines modulo $`p`$ in the same lattice and apply the transformation to each. They agree with probability $`O(1/p)`$, so ignore equality. The joint law of the two outputs is a homogeneous probability on a single diagonal $`\mathrm{SL}_D`$ orbit. In fact the input with ordered distinct lines is homogeneous by transitivity of the integral group at the fixed levels and on ordered distinct lines modulo $`p`$, using CRT. The map intertwines the linear action with its conjugate by $`J`$. Each of the two output lattices has index $`p`$ over their intersection, the original transformed sublattice $`JL`$.

**An elementary invariance fact.** In a continuous unitary representation of $`\mathrm{SL}_j(\mathbb R)`$ for $`j\ge2`$, a vector invariant under a nonzero rank-one unipotent flow is invariant under the whole group. Conjugate to the upper elementary flow in two coordinates. If $`n(t)`$ and $`l(t)`$ are the upper and lower elementary matrices, respectively, then

```math
n((r-1)/\eta)\,l(\eta)\,n((r^{-1}-1)/\eta)
\ \longrightarrow\ \operatorname{diag}(r,r^{-1}) \quad (r>0).
```

The norm of the difference between the action of the product on the vector and the vector itself tends to zero by unitarity and continuity. This gives invariance under the diagonal. Conjugating any elementary matrix between coordinates of different weights by suitable powers of this diagonal contracts it to the identity, giving its invariance too. Commutators give the remaining elementary matrices.

Every weak limit of these joint laws is product Haar. To see this, tightness holds by the marginal laws. Each diagonal elementary unipotent flow is ergodic for each orbit law, by the preceding fact in $`L^2`$, using transitivity. Choose a support point of the limit, and points on the orbits tending to it that are simultaneously generic for a fixed finite generating set of these flows. This is possible using a countable determining class for genericity, weak convergence, the ergodic theorem, and the finite intersection of full-measure sets. Take near-identity maps to those points. By Mozes–Shah the limit is invariant under all the corresponding conjugated flows for every sufficiently late orbit. It is also invariant under the diagonal group by passage to the limit. The diagonal Lie algebra together with any distinct conjugate generates the full product by simplicity. If all late conjugates were the diagonal itself, the two coordinates of each near-identity map would agree up to a central factor, hence agree eventually. The two lattices at the fixed support point would then have index $`p`$ over their intersection for infinitely many different $`p`$, impossible. This proves product convergence. For bounded continuous tests it gives (4) by the second moment, and density and contraction give the general case.

**With offsets.** It suffices to treat tests of zero fiber mean supported over compact base charts, finite sums of torus characters there with bounded coefficients. These and the preceding base tests are dense by local trivialization. The target frequencies are tuples $`\xi'_j/m`$ with $`\xi'_j\in(L')^*`$ of bounded physical length, at least one nonzero. After multiplying all frequencies by the fixed $`m`$, pullback sends them injectively to $`\xi_j=J^T\xi'_j\in L^*`$, and every such tuple annihilates $`w_p`$ modulo $`p`$. For any fixed tuple not all in $`pL^*`$ this annihilation has probability $`O(1/p)`$ over $`w_p`$. Apply Cauchy–Schwarz to each averaged Fourier coefficient and sum squares by Parseval. The contribution of these tuples to the squared norm is $`O(1/p)\|F\|_2^2`$. A remaining tuple requires a nonzero vector in $`L^*`$ of horizontal length $`O(1/p)`$ and vertical coordinate $`O(1)`$, by dividing by $`p`$. This event has Haar probability $`O(p^{-(D-1)})`$ by Siegel on the dual lattice. Its contribution tends to zero by boundedness. This proves (4).

The proof without offsets works for any fixed real matrix of determinant $`p`$ in place of $`J`$, varying with $`p`$. It also gives mixing for the reverse correspondence. In the reverse direction one samples a uniform index-$`p`$ sublattice, with its compatible old level, and applies $`J^{-1}`$. Ordered distinct hyperplanes replace the ordered distinct lines, with exactly the same intersection index and transitivity. For finitely many independent factors the corresponding product operators mix by approximation with sums of products. In particular the unmarked estimates are uniform for a compact family in $`L^2`$, by contraction.
