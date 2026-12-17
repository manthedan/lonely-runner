# Superlattices of prime index and a bound from one prescribed point

[Results and proof index](README.md)

A prime step averages over index-$`p`$ superlattices. The first result treats a linear lattice even when its normalization to covolume one leaves every compact set. The second bounds large positive deviations of the average on a product of observations. It uses the means obtained by prescribing just one primitive point.

## 1. Linear lattices

Fix dimension $`D\ge2`$ and a principal level $`m`$. Take primes $`p\to\infty`$ with $`p\equiv1\bmod m`$. Let $`\Lambda_p`$ be an oriented lattice of covolume $`p`$ with a level basis. Suppose its shortest nonzero length satisfies

```math
\lambda_1(\Lambda_p)\longrightarrow\infty.
```

**Lemma.** A uniformly random index-$`p`$ superlattice $`L'`$ of $`\Lambda_p`$, with the induced level, converges in law to Haar on the unimodular principal level-$`m`$ space. This holds along every sequence as above. The inclusion induces an isomorphism modulo $`m`$ and transports the prescribed basis, as in [Bases §3](../progressions/bases.md).

### Compactness and invariance

Take a basis $`b_1,\ldots,b_D`$ of bounded orthogonality defect ordered by lengths $`a_i`$, beginning with a shortest vector. Thus

```math
\prod_i a_i\asymp_D p,\qquad |b_i^*|\ll_D 1/a_i
```

for the dual basis. To construct it take a shortest primitive vector and induct on the orthogonal projection of the lattice along that vector. Lift with parallel component of length at most $`a_1/2`$. Every nonzero projected length is at least $`\sqrt3\,a_1/2`$ by shortestness, so lifting increases the product of lengths by a bounded factor after including $`a_1`$. Sorting preserves the bound. The normalized columns have uniformly bounded inverse frame by the determinant bound, giving the dual estimate. We have $`a_D/p\to0`$.

On any subsequence we may pass further so that either $`a_D/a_1`$ stays bounded or some gap satisfies $`a_r/a_{r+1}\to0`$. In the first case $`p^{-1/D}\Lambda_p`$ stays in a compact set, and compact uniformity from [External §1](../progressions/external.md) gives the result. Indeed the usual superlattice average without the diagonal drift on this normalized input gives precisely the law of $`L'`$. Convergence for compactly supported continuous tests to a probability implies weak convergence.

In the gap case, expected nonzero primal and dual point counts in continuous compact tests converge to their Lebesgue integrals. For the primal points the mesh of $`p^{-1}\Lambda_p`$ tends to zero and the point density is $`p^{D-1}`$. Each point of $`p^{-1}\Lambda_p\setminus\Lambda_p`$ has inclusion probability $`(p-1)/(p^D-1)`$, since a uniform line is chosen modulo $`p`$. Nonzero old points leave each fixed compact window. Dually $`\Lambda_p^*`$ has mesh tending to zero and point density $`p`$. Each point of $`\Lambda_p^*\setminus p\Lambda_p^*`$ has inclusion probability $`(p^{D-1}-1)/(p^D-1)`$ since it must annihilate the chosen line. Every nonzero dual vector pairs nontrivially with some $`b_i`$, so $`\lambda_1(p\Lambda_p^*)\ge p/a_D\to\infty`$. Both conclusions follow by Riemann sums.

Testing small balls gives tightness by Mahler compactness, including on the finite cover. For any fixed proper subspace, test arbitrarily thin open neighborhoods of compact portions away from zero. The open-set inequality for weak convergence, followed by exhaustion, excludes nonzero points of that subspace almost surely in either lattice of a limit. No convergence of second moments is needed.

Pass to a limit of the frames $`b_i/a_i`$. Let $`E`$ be the span of the first $`r`$ limiting columns. Every limit law is invariant under the group

```math
U=\{I+X:\operatorname{im}X\subset E,\ X|_E=0\}.
```

In fact $`I+mk\,b_i\otimes b_j^*`$ for $`i\le r<j`$ and $`k\in\mathbb Z`$ preserves $`\Lambda_p`$ and acts trivially on its level basis, hence preserves the superlattice distribution with levels. In the normalized frame the step size is $`m a_i/a_j\to0`$. Approximating each real shear by these transformations and passing to the weak limit yields every elementary flow across the indicated blocks. Together they give $`U`$.

### The group of an ergodic component

On the ordinary lattice space take $`U`$-ergodic components. By [Shah, Theorem 1.1](https://arxiv.org/pdf/math/0002183#page=2), each such probability is homogeneous on a closed orbit of a closed subgroup $`H`$ of $`\mathrm{SL}_D(\mathbb R)`$ containing $`U`$. The theorem's generation hypothesis holds since all elements of $`U`$ are Ad-unipotent. The identity component of $`H`$ contains $`U`$ and has open orbits on the homogeneous space. Ergodicity and full support give a single such orbit, so we take $`H`$ connected.

In almost every component choose a lattice $`L`$ on the orbit with

```math
L\cap E=\{0\},\qquad L^*\cap E^\perp=\{0\}.
```

These two exclusions follow from the primal and dual estimates above. Let $`\Delta=H\cap\mathrm{SL}(L)`$.

Every complex $`\Delta`$-invariant subspace $`W`$ is $`H`$-invariant. Indeed the map $`h\Delta\mapsto hW`$ is continuous and $`U`$-equivariant. In the Plücker embedding of the Grassmannian, iterates of the time-one map of an elementary shear act by polynomials in the iterate. Thus each forward orbit has a projective limit. Almost every image point is recurrent under that map and hence fixed by it. Invariance of a subspace under $`I+X`$ implies invariance under $`X`$ and therefore under the entire shear flow. Use finitely many generating flows for $`U`$. The image map is almost surely constant by ergodicity and everywhere constant by continuity and full support.

Every complex $`U`$-invariant subspace lies in $`E_{\mathbb C}`$ or contains $`E_{\mathbb C}`$. Indeed for a vector $`v`$ with nonzero projection to the complement, the vectors $`Xv`$ from the rectangular maps span $`E_{\mathbb C}`$ over $`\mathbb C`$. Consequently no proper nonzero $`\Delta`$-invariant subspace is rational in a basis of $`L`$. In the first case such a subspace gives a nonzero lattice vector in $`E`$. In the second its annihilator gives a nonzero dual vector in $`E^\perp`$.

There is also no proper nonzero **complex** invariant subspace. Choose a minimal nonzero invariant subspace and all its conjugates under field automorphisms of $`\mathbb C`$ over $`\mathbb Q`$ in the lattice basis. They are invariant since $`\Delta`$ is integral there. Their span is rational, as its unique reduced echelon matrix is fixed by every such automorphism. Here the fixed field is $`\mathbb Q`$, since a nonrational algebraic element can be moved by a conjugation and a transcendental one by changing a transcendence basis, extending to the algebraic closure. The span is therefore full. Successively choose conjugates outside the current sum. Minimality makes their intersection with that sum zero. Two nonzero complementary invariant summands are impossible. One would have to contain $`E_{\mathbb C}`$ and the other would necessarily meet it by the rectangular alternative. Hence the minimal subspace itself must be full.

Connectedness now implies that the Lie algebra $`\mathfrak h`$ acts irreducibly over $`\mathbb C`$. The trace form on it is nondegenerate by the argument of [Bases §2](../progressions/bases.md). Indeed the radical over $`\mathbb C`$ is a solvable ideal by Cartan's criterion. Lie's theorem gives a joint eigenvector, and the connected group fixes the finite set of occurring eigencharacters pointwise. The corresponding common eigenspace is therefore invariant, hence full. The ideal must be scalar and traceless, so zero.

Split the space as $`E\oplus E'`$. The algebra contains the entire upper-right block. Its projection onto the lower-left block is surjective, since otherwise some nonzero pure upper-right block would be orthogonal to the algebra under the trace pairing. Bracketing a pure upper-right $`X`$ with an element having lower-left block $`Y`$, and subtracting the known upper-right part, gives the diagonal pair $`(XY,-YX)`$. Matrix units give all off-diagonal entries in each block and all differences of diagonal units across the blocks. These span the full trace-zero block diagonal space, also when either block has dimension one. Subtracting the diagonal and upper-right parts now gives every pure lower-left block. This proves $`H=\mathrm{SL}_D(\mathbb R)`$.

The limit on the ordinary space is thus Haar. Any lift to the fixed finite cover is absolutely continuous relative to Haar there, since Haar gives positive uniform weights to every finite fiber. The lift obtained here remains $`U`$-invariant. The square root of its density is therefore an invariant $`L^2`$ vector for a nonzero elementary flow in $`U`$. The elementary invariance argument in [Bases §3](../progressions/bases.md) makes it invariant under the full group and hence constant. This finishes the lemma.

## 2. A single prescribed incidence

Use finitely many factors of the observation system in [Mixed](mixed.md) at a common principal level $`m`$. The linear dimensions are $`D=d+1\ge2`$, with offsets allowed only for $`d\ge2`$. Let $`\mu`$ be product Haar probability. For a real bounded continuous test $`F`$ put

```math
\mathcal B(F)=\max\left\{\int F\,d\mu,\quad
  \sup_{i,k,\eta,y}\int F\,d\mu_{i,k,\eta,y}\right\}. \tag{1}
```

The second term uses one factor $`i`$, an integral layer $`k`$ including zero, and one primitive extended point in that factor with old admissible residue $`\eta`$ and real position $`y=(x,z)`$. Exclude $`y=0`$ when $`k=0`$. Use the normalized invariant fiber probability of [Incidence §2](../progressions/incidence.md) in that factor and independent Haar in the others. In dimension $`D=2`$ only the homogeneous linear incidence occurs, with the shear fiber described below. Admissible means represented by a primitive column on the given layer. These probabilities arise by summing over all such points and disintegrating at the position and old residue. Fiber means are continuous in position in local frames by translation and dominated convergence. Thus an essential supremum in position gives the same value.

Take an increasing sequence of primes of divergent reciprocal sum along which $`p\equiv1\bmod m'`$ eventually for every fixed positive integer $`m'`$. For instance use successive disjoint increasing finite blocks in $`1\bmod j!`$, each with reciprocal mass at least one by [Dirichlet's theorem](https://math.mit.edu/classes/18.785/2021fa/LectureNotes18.pdf#page=7). For level $`m`$ use only the tail with $`p\equiv1\bmod m`$. This also meets every fixed additional layer condition eventually.

In each factor set $`J=\operatorname{diag}(I_d,p)`$ and use the prime correspondence of [Bases §3](../progressions/bases.md). It takes $`\Lambda_p=JL`$ to a uniform index-$`p`$ superlattice $`L'`$ with the induced level and sends $`Y`$ to $`JY\bmod mL'`$. Denote the conditional average of the transformed test over the independent lines by $`T_pF`$.

**Theorem.** For every bounded continuous real $`F`$ and every $`\epsilon>0`$,

```math
\lim_{p\to\infty}\sqrt p\,
\big\|(T_pF-\mathcal B(F)-\epsilon)_+\big\|_{L^2(\mu)}=0. \tag{2}
```

### Where a bounded point is present

For fixed $`R>0`$ let $`E_R`$ be the event that in some factor a nonzero extended integral point $`(y,k)`$ has $`|k|\le R`$ and $`|Jy|\le R`$. The event depends on $`p`$. Dividing by the full content gives a primitive point within the same bounds. We claim

```math
\int_{E_R}(T_pF-\mathcal B(F))_+^2\,d\mu=o_R(1/p). \tag{3}
```

Bound the integral by summing over such primitive incidences. Only finitely many layers and old residues occur. Unfold each incidence. Conditional on the point and the old observations the extra line remains uniform, since the unmarked point is already observable. For fixed target position $`Jy`$ and residue the average tends in source-fiber $`L^2`$ to the target fiber mean of $`F`$. This follows from [Incidence §3](../progressions/incidence.md) and ordinary mixing on the other factors by [Bases §3](../progressions/bases.md). For a nonzero layer of content $`l`$ the required congruence $`p\equiv1\bmod lm`$ holds eventually. In a homogeneous incidence the exceptional line causing loss of primitivity changes the mean by $`O_F(p^{1-D})`$ pointwise. The target restriction of a bounded continuous test is in $`L^2`$ on each fiber, so the mixing assertion applies there.

For $`D=2`$ the orbit and residue description of a homogeneous incidence follows directly by completing a primitive vector to a determinant-one basis. The stabilizer acts by the shear $`\xi\bmod m\mathbb Z`$. In the source and target frames taking the last basis vector to the designated point, absorb the right stabilizer translation as in Incidence §3. The horizontal quotient has dimension one, and the $`p`$ nonexceptional lifts act by

```math
\xi\longmapsto(\xi+ma)/p\bmod m,\qquad 0\le a<p.
```

Indeed the projected superlattice basis is $`1/p`$ and the lifts differ by the $`p`$ allowed vertical shifts. This samples the shear circle on a uniform mesh. The same mixing follows by continuous approximation and contraction.

The target fiber mean is at most (1). In every case we have $`dy=p^{-1}d(Jy)`$ in the incidence integral. Bounded convergence over the fixed target windows with their constant intensity factors proves (3).

### Where the old lattices have no bounded point

First work with finite sums of products of constants and continuous compact linear base chart tests having finite offset Fourier expansions. On $`E_R^c`$ the prime averages of the purely linear terms converge uniformly to their ordinary means in the iterated limit $`p\to\infty`$ followed by $`R\to\infty`$. Otherwise one could choose a counterexample sequence with $`R\to\infty`$ and $`p\to\infty`$, contradicting §1 in the offending factor. Independence handles products.

For a term with a nonzero offset mode its ordinary mean is zero. Treat the other factors as bounded. In the chosen factor $`D\ge3`$. We relax the compactness condition in [External §§2–4](../progressions/external.md). Use the basis of §1 for $`\Lambda_p=JL`$. On $`E_R^c`$ its shortest length $`a_1`$ exceeds $`R`$. Every physical target frequency $`\nu'`$ after clearing the fixed level has bounded length and belongs to $`(L')^*\subseteq\Lambda_p^*`$. Its coordinates in the dual basis are $`O(a_i)`$. We have

```math
a_D\ll_D p/R^{D-1},\qquad a_D a_{D-1}\ll_D p/R^{D-2}.
```

For sufficiently large $`R`$ no nonzero such frequency belongs to $`p\Lambda_p^*`$. Every two-by-two minor of a pair of coordinate vectors is strictly smaller than $`p`$ in absolute value. Thus two independent target frequencies remain independent modulo $`p`$ in this source dual. Equivalently their pullbacks by $`J^T`$ are independent modulo $`p`$ in $`L^*`$.

For a tuple of rank at least two the chance of annihilating both independent frequencies on a random line is $`O(p^{-2})`$. Cauchy–Schwarz on each averaged coefficient and Parseval give an $`O(p^{-1})`$ bound in $`L^2`$, exactly as in External §2. For this estimate impose **only** $`a_1>R`$ on the linear input, integrating over the entire source offset torus.

For rank one write the tuple as multiples of a primitive covector with a fixed nonzero multiplier vector $`k`$. With the notation of External (4)–(5) the transformed mode on $`\{a_1>R\}`$ is

```math
a_p\sum_{\nu\in L^*_{\mathrm{prim}}}
g(J^{-T}\nu,\eta(\nu))\,\mathrm e(\langle\nu,Yk\rangle/m)
```

up to $`o(p^{-1/2})`$ in Haar $`L^2`$. Here $`a_p=(p^{D-1}-1)/(p^D-1)`$, $`\mathrm e(s)=\exp(2\pi i s)`$, and $`g`$ is the target coefficient averaged at fixed primitive dual position and residue. The only use of compactness of the normalized input before the unfolding in External (5) is to exclude frequencies divisible by $`p`$ in the source dual, as just checked. After writing the squared error at each primitive covector the restriction can be dropped. The same full dual incidence integral therefore bounds the error.

Smooth the coefficient and truncate Möbius inversion as in External §4. The total additional cost can be made at most $`\delta/\sqrt p`$ in Haar $`L^2`$ for any fixed $`\delta>0`$. Each remaining term is, up to bounded scalar factors, a Poisson sum of the form in External (6),

```math
b^{-D}\sum_{z\in L}
\widehat\psi\!\left(\frac J b\left(z-\frac b m(Lr+Yk)\right)\right),
```

with fixed $`b\ge1`$, an integral column $`r`$ indexing a vector $`Lr`$ in the level basis, and a Schwartz function $`\widehat\psi`$. The lattice $`JL/b`$ has shortest length $`>R/b`$. Moreover, each translated argument escapes every fixed ball uniformly on $`E_R^c`$ as $`R\to\infty`$. If one had length at most $`R_0`$, multiplication by $`mb`$ would give a $`J`$-image of length at most $`mbR_0`$ from the extended point

```math
m z-b Lr-bYk,\qquad\text{on layer }-bk\ne0.
```

For $`R`$ larger than both $`mbR_0`$ and $`|bk|`$ this contradicts $`E_R^c`$. Schwartz decay and packing bound the rest of the sum uniformly. Thus these finitely many Poisson sums become uniformly small.

For every fixed chart approximation one may choose the smoothing and truncations so all the $`L^2`$ errors together cost at most $`\delta/\sqrt p+o(p^{-1/2})`$, including multiplication by the bounded factors. The remainder of $`T_pF-\int F\,d\mu`$ on $`E_R^c`$ is uniformly as small as desired for large $`R`$ followed by large $`p`$. This comparison to the ordinary mean is useful for extending the test class.

### Bounded continuous tests on the noncompact space

Fix $`F`$ as in the theorem. Take a continuous compactly supported cutoff $`0\le\chi\le1`$ on the product of linear bases with $`\int\chi\,d\mu>1-\delta`$. By §1 and independence, $`T_p(1-\chi)<2\delta`$ uniformly on $`E_R^c`$ for sufficiently large $`R`$ and then large $`p`$. Therefore on that region

```math
|T_p(F-\chi F)|\le2\delta\|F\|_\infty,\qquad
  \left|\int(F-\chi F)\,d\mu\right|\le\delta\|F\|_\infty.
```

The offset fibers over the compact support are compact. Approximate $`\chi F`$ uniformly within $`\delta`$ by the chart tests above. Compare their transforms to their ordinary means, with arbitrarily small uniform error and total $`L^2`$ residual at most $`\delta/\sqrt p+o(p^{-1/2})`$. Since $`\int F\,d\mu\le\mathcal B(F)`$, choose $`\delta`$ small relative to the fixed slack $`\epsilon`$ and absorb all uniform errors in that slack. First choose the approximations, then $`R`$, then take $`p\to\infty`$. Equation (3) applies to $`F`$ itself at this fixed $`R`$. The upper limit in (2) is at most $`\delta`$, which can be arbitrarily small. This proves the theorem without requiring uniform tightness over the prescribed-point probabilities. $`\square`$
