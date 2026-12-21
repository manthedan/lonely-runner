# Dominant valuation profiles of a possible counterexample

[Main results and proof index](README.md)

Consider the marked pair identity of [the frame theorem](../tilt-frame/proof.md), **without** any assumption on the primes of common divisibility. We take $`d\ge2`$ if the primary layer is zero. The sparse list $`W`$ and other hypotheses are as in [affine clock cells](affine.md). We give a necessary property of a counterexample. All powers of individual primes below can diverge with $`N`$.

## 1. A compact witness

A counterexample can be taken with a finite ordinary system. The passage to increasing sigma fields uses conditional expectation. Choose one minimizing the number of nonprimary factors plus the number of free offsets, as in [the ordinary shift reduction](../pair-incidence/lifts.md#1-when-some-other-variable-is-needed-for-a-unit). At the primary layer $`k\ne0`$ take $`k`$ to be a positive multiple of the first layer direction, by a fixed integral change of basis. This first offset is required. At $`k=0`$ no offset is required.

Use an incidence test

```math
G_N(t)=U_N(t)b(Z_N(t))
```

as in [the next-digit estimate](next.md). Here $`U_N`$ sums bounded weights on the primary columns of this layer in a bounded window. The weights are products of a horizontal mark and ordinary functions of the column and primary linear and required offset data at fixed level, supported in compact primary charts with a uniform bound on the number of columns. The factor $`b`$ is a bounded continuous ordinary test on the whole system at a fixed level. All observations include the prescribed polynomial data. Take real functions and a common level $`M`$.

These tests suffice. At incidence first use the chosen columns on compact local charts, approximating primitivity by imposing congruences at fixed levels, and then ordinary measurable tests by the indicated products. Indeed the column can be located in the primary linear and required offset chart. On exhausting charts all errors are controlled by the unmarked conditional pair formula and finite incidence in bounded windows. Conversely the conditional identity at primitive columns on any smaller system implies the same vanishing against these tests on *all* nonzero columns. Split into fixed contents and use the primitive formula with the mark read at that multiple. For zero layer the content tail tends to zero by the lattice mean value formula since the lattice dimension is at least two. For nonzero layer the content divides the content of the layer.

Keep two sparse interval families $`I^1_v,I^2_v\subset[-K,K]`$. Use raw label mass $`1/N`$ on each speed, recording countably many bits of the label. We specify the required bits in §2. We may always add further countably many tests before extracting the joint subsequence. Let $`\mu`$ be the limiting finite measure on the bit space by cylinder convergence, and $`\mathcal H=L^2(\mu)\oplus L^2(\mu)`$ with inner product linear in the first argument. For vectors $`f=(f_1,f_2)`$ of finite cylinder tests put

```math
B_f=\sum_{\alpha=1}^2
(X_{f_\alpha,I^\alpha}-\mathbb E X_{f_\alpha,I^\alpha}).
```

Here each count uses the original winner mask as in [shifts](shifts.md). Extract to ensure all limits on a countable generating algebra and define

```math
\langle Lf,g\rangle=
  \lim_N\big(\mathbb E[G_N B_f\overline{B_g}]
  -\mathbb E G_N\ \mathbb E[B_f\overline{B_g}]\big).
\tag{1}
```

By [the marked first moment](affine.md#4-the-marked-first-moment) the linear terms and shared-center terms cancel. Thus (1) computes the discrepancy for distinct-center pairs. For a rectangle of label sets in either choice of channels its absolute value is at most $`8K^2\sup_N\|G_N\|_\infty`$ times the product of the two raw label masses, by dropping the winner masks and the elementary distinct-center bound. Therefore it has a bounded integral kernel on the two copies of the label space. To see this refine a finite combination of rectangles into disjoint cells and use the bound on their indicator functions. The resulting functional is bounded on $`L^1`$ of the product. Hence $`L`$ is compact and self-adjoint. We may arrange $`L\ne0`$ by the choice of counterexample, since the discrepancy survives for some pair of original interval families in the two channels with constant weights.

## 2. The thresholds

Use

```math
a=a_{p,N},\quad e=e_{p,N},\quad
\kappa=\min(a,e+1)
```

as in [next](next.md). Thus $`a`$ uses the primary horizontal row and required layer constant, $`e`$ all speed coefficients. For each prime away from $`M`$ and fixed layer contents, partition the ordered values $`0,\ldots,\kappa`$ of $`\min(\nu_p(v),\kappa)`$ into $`O(p)`$ consecutive blocks, each nonsingleton block of raw mass at most $`1/p`$. This is possible by taking all values of mass $`>1/p`$ as singletons and greedily filling consecutive runs between these as far as possible subject to that mass bound. On each such run any two adjacent completed blocks together have mass greater than $`1/p`$. Also separate $`\kappa`$ as a singleton. The partition can depend on $`N`$.

Record all block memberships as bits for both channels. Extract so for each fixed prime the number and order of blocks stabilize, as do their singleton flags and whether $`e<a`$. Include the necessary fixed-level stabilizations in [next](next.md). For each boundary $`k`$ of successive blocks use $`Q`$ for projection onto $`\nu_p(v)\ge k`$, a union of final blocks on both channels. Estimate (1) of [next](next.md) yields

```math
\|[L,Q]\|\ll p^{-1/2}. \tag{2}
```

In fact the expectation of $`B_f\overline{B_g}`$ has zero limit for disjoint supported labels by [the pair calculation](shifts.md#1-distinct-pulled-centers), since the same-center diagonal also vanishes. Thus (2) follows for the mixed matrix entries on cylinder tests, with constants uniform in the boundary and prime, and then by density.

If $`e<a`$ write $`Q_p`$ for the last block $`\nu_p(v)\ge e+1`$. Then along such primes,

```math
\langle LQ_p f,Q_p g\rangle\to0 \tag{3}
```

for any fixed $`f,g`$. Indeed first take cylinder vectors. Insert the shifts $`t\mapsto t+hM/p^{e+1}`$ in both terms of (1), $`0\le h<p`$. The sparse counts can be left at $`t`$ up to $`O_{f,g}(p^{-1/2})`$ by [shifts (2)–(3)](shifts.md). The marked variable $`U_N`$ is preserved by the shifts, since all its required coefficients are divisible by $`p^{e+1}`$. For the first offset this uses that the fixed layer content is prime to $`p`$.

After any subsequence of such primes pass further to apply [the shift lemma](../marked-pairs/shifts.md#2-statement) to $`b`$. The shifted functions use the rows of speed coefficients divided by $`p^e`$ modulo $`p`$. They are ordinary at a finer fixed level before the limit in $`N`$. Their average tends in the ordinary $`L^2`$ norm to the projection of $`b`$ to a fixed smaller system. At least one observation is removed since some divided coefficient is a unit. This projection keeps the primary linear and required offset data. The projected test is bounded, and on the ordinary space the coefficient data restrict to the remaining variables as in the cited lemma. Since the centered products of bounded cylinder counts are uniformly integrable by the sparse square bound, truncation permits this replacement in (1). The projected discrepancy vanishes at each fixed prime by the minimal choice of system, using the same sublists and interval families and approximating the projected test on the smaller observation. This proves (3) on cylinder vectors, hence by boundedness on all vectors.

## 3. Concentration within each eigenspace

Let $`J`$ be any nonzero eigenvalue of $`L`$, and $`P`$ the orthogonal projection on its eigenspace. The bounded kernel of $`L`$ sends $`L^2`$ into $`L^\infty`$, so all vectors of this finite-dimensional eigenspace are bounded. Every $`Q`$ from (2) satisfies

```math
\|[P,Q]\|_{\mathrm{HS}}^2\ll_J 1/p. \tag{4}
```

Indeed on an orthonormal basis vector $`f`$ in this eigenspace, $`(L-J)Qf=[L,Q]f`$ and $`L-J`$ is bounded below on the orthogonal complement by the fixed spectral gap. Sum the squared bounds and use adjointness to include both off-diagonal blocks of $`Q`$.

Use $`\lambda`$ for the measure on the disjoint union of the two copies of the bit space. Write $`P(x,y)`$ for the projection kernel in the bounded orthonormal basis and put $`w(x)=P(x,x)=\int|P(x,y)|^2d\lambda(y)`$.

On measure $`w\,d\lambda`$ the operator

```math
A g(x)=w(x)^{-1}\int|P(x,y)|^2 g(y)\,d\lambda(y)
```

is a self-adjoint Markov contraction, ignoring $`w=0`$. It has finite rank. Indeed its kernel relative to this measure is a finite sum of products of bounded terms $`f_i\bar f_j/w`$ from the basis. Its invariant functions are constant on the members of a fixed finite partition into positive-mass components. To check this, the Dirichlet form

```math
\langle (1-A)g,g\rangle
  =\tfrac12\iint |P(x,y)|^2 |g(x)-g(y)|^2\,d\lambda(x)d\lambda(y)
```

shows that indicators of every level set of an invariant real function are invariant. The invariant sets form a sigma field up to null sets, and it has only finitely many atoms generating it by finite dimensionality. Each component projection by multiplication commutes with $`P`$ by the displayed form. In particular the eigenspace decomposes by these components.

For any threshold projection $`Q=1_T`$, apply the Dirichlet form to $`1_T`$. By (4) this costs $`O_J(1/p)`$. The fixed spectral gap below one for $`A`$ implies on each component $`C`$, with its normalized weight $`w\,d\lambda`$,

```math
q_C(T)(1-q_C(T))\ll_J1/p, \tag{5}
```

where $`q_C`$ denotes that probability. Constants here may depend on the fixed finite set of components.

For all sufficiently large $`p`$ each component therefore has a unique block of mass $`1-O_J(1/p)`$. Indeed the nonincreasing probabilities of the successive final segments start at one and end at zero, and each lies within $`O_J(1/p)`$ of an endpoint by (5). A nonsingleton block has probability at most $`O_J(1/p)`$ because $`w`$ is bounded. Thus the dominant block is a singleton.

When $`e<a`$, this singleton cannot be $`\kappa=e+1`$ for infinitely many such primes. Otherwise choose a unit eigenvector supported on that component, possible since the component has positive $`w`$-mass and commutes with $`P`$ in the sense above. Along those primes $`\|(1-Q_p)f\|_2\to0`$ since $`|f|^2\le w`$, contradicting (3) with $`g=f`$ and $`\langle Lf,f\rangle=J\ne0`$.

We have proved the following statement for each component and all sufficiently large fixed primes. There is a possibly $`N`$-dependent $`c_p=c_{p,N}`$ with $`0\le c_p\le e`$ such that, except for $`O_J(1/p)`$ in component probability,

```math
\begin{cases}
  \nu_p(v)=c_p,&c_p<a,\\
  \nu_p(v)\ge c_p,&c_p=a.
\end{cases} \tag{6}
```

All these comparisons denote fixed limiting bits with their finite interpretations. The same order of exceptional mass holds in the squared norm of each unit eigenvector supported on the component. In (6) $`c_p=a`$ requires $`e=a`$. For any finite set of these primes the product of the $`p^{c_p}`$ divides **all** observed speed coefficients. Dividing them simultaneously preserves the full ordinary data under the corresponding rescaling of time.

The bound is marginal in $`p`$. It gives a simultaneous cost $`O_J(\sum_{p\in D}1/p)`$ for a fixed finite set $`D`$, which is small on any bounded number of sufficiently large primes. It does not by itself give a simultaneous small error over sets of diverging reciprocal sum.
