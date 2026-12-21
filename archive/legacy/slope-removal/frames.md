# Linear frames

[Statements](README.md) · [Conditional intensities](observations.md) · [Exchanges](exchange.md)

## 1. The lists and the horizontal case

Membership in (1) of [the statement](README.md#1-observing-a-lattice) is measurable by enumeration of the rational rows. It is unchanged by all reanchoring and dilation operations, with $`h`$ fixed along each transported row.

For completeness, maximize the point rate of the union over countable families of observations. Join extensions approaching the supremum by conditional independence given $`X`$. For each affine transformation the joined law is invariant by uniqueness of conditional distributions. Thus the union attains the supremum. Joining two copies over $`X`$ gives equal lists almost surely, since otherwise the union would have strictly larger rate by stationarity. Conditional independence now gives measurability of the list on $`X`$ itself. The same joining with any other family gives containment almost surely. This is the [maximality argument for assignments](../chart-rigidity/assignments.md#3-maximality).

Let $`\Lambda=\mathbb Z^2 g_\infty`$ be the ordinary lattice, the real parts of linear rows with integral finite coordinates. Under a positive rational dilation $`d`$ it changes to a lattice commensurable with $`\Lambda\operatorname{diag}(d,1)`$. Indeed the integral row condition changes at only finitely many primes and by finite indices there. The same argument for a finite translation gives commensurability with $`\Lambda`$. Real translation by $`t`$ multiplies on the right by

```math
u_t=\begin{pmatrix}1&0\\ t&1\end{pmatrix}.
```

Suppose $`\Lambda`$ contains a nonzero horizontal vector. This event is affine-invariant. Let $`v`$ be the shortest positive horizontal vector and $`d_0`$ its length. Under dilation by $`p^j`$ with $`p`$ prime and $`j>0`$, the new shortest length is at least $`d_0`$. In fact the possible preimages on this line are in $`p^{-j}\mathbb Z v`$ since multiplying by $`p^j`$ clears the finite denominators. Equality requires that the finite second coordinate of the row for $`v`$ vanish modulo $`p^j`$ at $`p`$. The distribution of the length is unchanged, so equality holds almost surely. Taking all $`p,j`$ shows this second coordinate is zero. Thus finite translations preserve $`d_0`$ too, since the shear fixes the finite entries of the entire rational line. It follows that $`d_0`$ is affine-invariant.

Such an observation almost surely locates no point. Bound $`h`$ by $`[-m,m]\times m^{-1}K`$, with positive integer $`m`$, and mark each located point with one such witness in a fixed Borel order. There are only finitely many choices at a fixed position since the corresponding rows lie in a compact set. The marks travel unchanged. For positions in $`\mathbb R\times K`$ the finite coordinates of all these rows lie in $`M^{-1}K^2`$ for some fixed integer $`M`$. The real rows therefore lie in one translate of $`M^{-1}\Lambda`$. There are only finitely many possible second coordinates in this bounded range since $`\Lambda`$ has a horizontal vector.

Two such points with the same real second coordinate $`h_\infty`$ have real displacement in

```math
\frac{d_0}{M U(h)_\infty}\mathbb Z.
```

This has probability zero by the [conditional product pair formula](../pair-criteria/observations.md#1-mark-rates-and-invariant-data), including these extra marks and conditioning on the affine-invariant data. Thus the entire cell has only finitely many such points almost surely. By real stationarity it has none, for example by considering a leftmost point if nonempty. Exhaust by $`m`$ and translate the cell. This proves the claim.

## 2. When two lattices can be linked

Consider a finite tuple with no horizontal vector in any factor. Call two ordinary lattices **linked** if they are commensurable up to a positive scalar. The partition by this equivalence is affine-invariant by §1.

A temporary more general relation is linkage of $`\Lambda_j`$ with $`\Lambda_i u_t`$ for some real $`t`$. This means, for matrices of the displayed ordinary bases,

```math
g_{j,\infty}=r B g_{i,\infty}u_t,\qquad
B\in GL_2^+(\mathbb Q),\quad r=(\det B)^{-1/2}. \tag{2}
```

There is at most one such $`t`$. Two choices would make $`g_{i,\infty}u_sg_{i,\infty}^{-1}`$ projectively rational for $`s\ne0`$. Its unique left eigenline would be rational, since it is a scalar times a rational matrix with repeated eigenvalue. That would give a horizontal vector in $`\Lambda_i`$. The parameter is measurable on its domain by enumerating $`B`$. Dilation by $`d`$ carries $`t`$ to $`dt`$, because $`u_t\operatorname{diag}(d,1)=\operatorname{diag}(d,1)u_{dt}`$ and the other changes are commensurabilities. Invariance of the law implies $`t=0`$ almost surely on its domain.

For linked $`i,j`$ we can use a finite bound $`C_{ij}`$ such that for every real $`A\in SL_2(\mathbb R)`$,

```math
\lambda_1(\Lambda_j A)
  \le C_{ij}\lambda_1(\Lambda_i A), \tag{3}
```

where $`\lambda_1`$ is shortest nonzero length. Take the first positive number $`c`$ in an enumeration of positive square roots of rationals with $`c\Lambda_i\subseteq\Lambda_j`$. Existence follows by clearing denominators in (2). This bound is invariant under common real shear.

## 3. Independent frames

Retain one representative per class, chosen by index. In a piece with fixed horizontal cases and fixed link partition the following assertion holds even after conditioning on **any positive event invariant under real translations**. For the retained tuple the ordinary lattices are independent Haar unimodular lattices. In measurable choices of ordinary bases the finite frames are independent Haar in $`SL_2(K)`$, independent also of the ordinary lattices.

Here are details of the homogeneous dynamics input. Reduce each finite frame modulo a fixed positive integer $`M`$. The joint real and reduced frame of a single lattice, up to integer basis change, has space $`\Gamma(M)\backslash SL_2(\mathbb R)`$, with $`\Gamma(M)`$ the principal congruence subgroup. Indeed integer reduction is onto as in [Four Cosets §1](../four-cosets/model.md#1-the-lattice). Real translation acts by $`u_t`$ in every factor. Decompose the projected probability into ergodic components for this one-parameter flow. By [Ratner measure classification, Witte Morris, Corollary 1.3.7](https://arxiv.org/pdf/math/0310402#page=31), almost every component is homogeneous, carried by a closed finite-volume orbit of a subgroup containing the flow. One can take the connected group, since its orbits in the homogeneous quotient are open there and invariant under the flow.

Each individual projected ergodic measure is Haar. Indeed apply the same classification in one factor. A proper connected Lie subgroup containing $`u_t`$ has Lie algebra either the shear line or the lower triangular algebra, by taking brackets with the shear generator. The latter group is nonunimodular so admits no lattice. A finite-volume shear orbit is periodic, requiring a horizontal vector by conjugating a nonidentity return into $`\Gamma(M)`$. These cases were excluded on a set of full measure before decomposition.

Thus the Lie algebra of the joint group projects onto every $`\mathfrak{sl}_2(\mathbb R)`$, as a lower-dimensional projection would have Haar measure zero by smooth charts. It is the full product unless two coordinates are related by a Lie algebra automorphism. Indeed induct on the number of factors. If the projection on all but the last is full, its kernel in the last algebra is an ideal, hence zero or full. In the zero case the last algebra is a quotient of the preceding product. The images of its factors are commuting ideals and exactly one is full.

In a related pair the automorphism fixes the shear generator $`F`$. It is conjugation by some $`u_t`$. For example for the standard triple $`E,H,F`$, the image of $`H`$ is $`H+cF`$ by the bracket with $`F`$. Conjugation by a shear realizes this change, after which fixing $`H,F`$ forces $`E`$ fixed too. The connected group therefore projects on this pair to a graph, say $`(g,u_{-t}g u_t)`$.

At a point represented by $`(g_i,g_j)`$ of such a finite-volume orbit, the two lattices of group elements

```math
g_i^{-1}\Gamma(M)g_i,\qquad u_t g_j^{-1}\Gamma(M)g_j u_{-t}
```

have intersection of finite covolume. Indeed the homogeneous probability pushes to invariant probability on the quotient by their intersection via the graph projection. The intersection then has finite index in each. It follows that $`g_j u_{-t}g_i^{-1}`$ is projectively rational. To see this, a finite-index subgroup of $`\Gamma(M)`$ contains a nonidentity unipotent fixing each prescribed rational line, by taking a power of a conjugate of an integral shear. Conjugation thus takes rational eigenlines to rational eigenlines. Three distinct such lines determine a rational projective transformation.

This is precisely (2) and occurs at every point of the orbit. By §2 it is impossible almost surely for different representatives. We have proved full product Haar at every level $`M`$. Passing up the levels gives the assertion, since over an ordinary basis the finite level has uniform counting probability by the congruence quotient. In particular we may impose cutoffs on the constants in (3) when evaluating probabilities of tests on the retained frames.
