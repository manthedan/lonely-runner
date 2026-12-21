# One marked progression count with all the grid marks observed

[Main results and proof index](README.md)

## 1. Relative first moments

Use [the mixed system](companions.md#1-the-system-and-conclusion). Let $`Z`$ denote all the ordinary observations, including all offsets and fixed principal levels. Let $`\mathcal B`$ denote the designated linear grids with their arbitrary horizontal marks. One may additionally retain observations of $`Gt\bmod1`$ as in that result, or omit $`G`$ entirely. The weight can in particular indicate an arbitrary event on multiples of $`G`$.

In any factor and any fixed layer use an arbitrary bounded horizontal selection on a fixed bounded horizontal window, with fixed bounded denominators allowed, as in [the progression first moment](../progressions/incidence.md#1-conditional-counts). Use a fixed bounded vertical window. Let $`X_N`$ be the corresponding raw selected count, omitting the origin and retaining both signs when selected. Write $`X`$ for its value in a joint limiting law. Pass to limits of the horizontal profiles as well.

**Theorem.** Outside the zero layer of a designated linear grid,

```math
\mathbb E[X\mid Z,\mathcal B,\Omega]=\mathbb E[X\mid Z], \tag{1}
```

where $`\Omega`$ denotes the optional retained observations of $`Gt\bmod1`$. The right side is given by [the ordinary formula](../progressions/incidence.md#1-conditional-counts). This includes a count in a nonzero layer of the **same factor** as a designated grid.

A zero-layer count in a one-dimensional factor can itself be read as a marked grid count. Thus on such a layer (1) holds when no marks from this grid are conditioned on, by [the mixed system](companions.md). Here one may add a grid mark for the selected count, imposing any rational-column integrality conditions in the linear observations. The mixed system makes that count conditionally independent of the extra offsets of its own factor given the linear observations, by truncating the count first. The ordinary formula for this grid with its offsets omitted is the $`d=1`$, $`k=0`$ case of [the relative first moment](../relative-lattices/marks.md#3-prime-averaging-with-an-additional-weight) with weight one. When its own selection marks are observed, one uses the actual count instead. All statements allow any countable family of grid tests or ordinary observations by passage through finite cylinders.

If the weight is absent the assertion for just the ordinary observations is the original first moment, and with the weight alone it is [the relative first moment](../relative-lattices/marks.md#1-statement). We prove the extra assertion about the grid marks by a prime comparison, without imposing any density or uniformity condition on the horizontal selections.

## 2. A centered product

We may use a product $`B_N(t)`$ of finitely many bounded chart tests of the designated linear grids with their horizontal marks, one per grid, with a fixed common period. All tests may have absolute value at most one. Write $`Z_{\mathrm{lin}}`$ for just the linear lattices of the designated grids at all principal levels. On our limiting law let $`B`$ be the limiting product and approximate

```math
b=\mathbb E[B\mid Z_{\mathrm{lin}}]
```

in $`L^2`$ within $`\epsilon`$ by a bounded continuous test $`b_\epsilon`$ of finitely many of these levels, of absolute value at most one. Put

```math
D_N(t)=B_N(t)-b_\epsilon(Z_{{\mathrm{lin}},N}(t)).
```

Enlarge the principal level for the proof so it includes the levels of $`b_\epsilon`$.

We record two facts about the family $`D_N(pt)`$.

1. At any fixed finite set of primes the whole family is measurable in the marked linear observations after adjoining the necessary horizontal marks. Indeed $`(j,n)`$ in the lattice at $`pt`$ pulls back to $`(pj,n)`$ at $`t`$, with the physical horizontal coordinate multiplied by $`p`$. The congruence $`p\mid pj`$ and old residues are available at a fixed enlarged level, and marks of $`j`$ are read as marks of $`pj`$ there. Equivalently the target uses the sublattice with first index divisible by $`p`$, scaled physically by $`\operatorname{diag}(1/p,1)`$. Chart readings use boundedly many choices on compacta, with null boundaries by invariance of time. Thus [the mixed system](companions.md) applies jointly at all these primes, including the offset and core assertions. We may take one subsequence to record all fixed primes and levels.
2. Form $`Y_N`$ from the designated grids with their ordinary offsets, or with just some of these offsets after fixed integral changes of layer bases. Use no other factors in $`Y_N`$. Use bounded continuous functions $`U,V`$ on this system at fixed levels, with norms at most one. Then

```math
\limsup_{Q\to\infty}
\max_{\substack{p,q\in[Q,2Q)\ \mathrm{prime}\\p\ne q}}
  \limsup_{N\to\infty}
  \left|\mathbb E_t\,D_N(pt)U(Y_N(pt))
\overline{D_N(qt)V(Y_N(qt))}\right|\le\epsilon^2. \tag{2}
```

Indeed, along any putative failure choose distinct primes tending to infinity and then $`N`$ sufficiently large for each pair to retain the failure. We may require the step ratios between different underlying grids, even after scaling by $`p`$ or $`q`$, to have height at least $`Q`$, since for each fixed $`p,q`$ these ratios originally escape every bound. The two new steps in a single grid have ratio $`p/q`$, also of height at least $`Q`$. All new speed rows and offsets are multiplied by the same prime within each copy, so the no-relation assumption persists. Thus [the mixed system](companions.md) gives independence of the two scaled families on the diagonal sequence. Each separately has the original law by time invariance. The absolute limiting mean in either slot is at most $`\epsilon`$, since conditionally on $`Z_{\mathrm{lin}}`$ the ordinary offsets are independent of $`B`$. This proves (2).

For (1) it suffices to show

```math
\lim_{\epsilon\downarrow0}\limsup_N
|\mathbb E_t\,\Omega_N(Gt)D_N(t) F(Z_N(t))X_N(t)|=0 \tag{3}
```

for every fixed continuous compactly supported $`F`$ of finitely many ordinary levels and every test $`|\Omega_N|\le1`$ of period one, including the constant one. Indeed the contribution with $`b_\epsilon`$ instead of $`B_N`$ is known by the relative first moment. In the limiting law $`B`$ has conditional mean $`b`$ also given all $`Z,\Omega`$ by the mixed system. The bounded $`L^2`$ approximation of $`b`$ suffices under integrable count weights by truncation. All unmarked counts dominating $`X_N`$ are uniformly integrable by [the full-window argument](../progressions/incidence.md#1-conditional-counts). Approximation on compact charts and then exhaustion justify the asserted class of tests.

## 3. Comparing primes

As in [the incidence argument](../progressions/incidence.md#5-identification-of-the-density), it suffices in (3) to use a primitive integral incidence in one fixed layer $`k`$, with a bounded mark of the original horizontal integer and any fixed original congruences on the column. We can take the position weight continuous and supported on a fixed bounded box. Indeed each rational multiplier on a primitive point induces a fixed congruence and a mark of that kind. On compact charts only finitely many multipliers occur. Uniform integrability allows compact exhaustion and approximation at the null window boundaries. Use $`u=(x,z)`$ for the real position apart from the layer, and write $`F`$ also for the test including the position weight and original congruences.

Take a common principal level $`m`$. For $`k\ne0`$, by an integral layer basis change write $`k=l e_1`$ with $`l>0`$. Use primes $`p\equiv1\bmod lm`$ there and $`p\equiv1\bmod m`$ for $`k=0`$. Write $`H_P`$ for the divergent sum of their reciprocals up to $`P`$. Apply [the prime comparison](../progressions/incidence.md#4-prime-averaging-at-a-marked-incidence). The integral in (3) differs by $`O(H_P^{-1/2})`$ in upper limit from $`1/H_P`$ times the sum of the integrals with

```math
\Omega_N(pGt)D_N(pt)F_p(t,u)
```

at each source incidence, keeping the same horizontal mark. Here $`F_p`$ evaluates $`F`$ at the transformed observation at $`pt`$ and the point $`J_pu=(x,pz)`$, giving zero if it ceases to be primitive. Indeed the two extra bounded weights are common to all the preimages at a given target time, so they are harmless in the absolute comparison.

Consider a dyadic block $`Q\le p<2Q`$ with $`L`$ primes used, possibly a partial block. The source point lies in a fixed horizontal box and $`|z|\le K/Q`$ for fixed $`K`$. Let $`\sigma_N`$ be time times the **unmarked** counting measure on primitive incidences in this box, without congruences. Its upper limiting mass is $`O(1/Q)`$ by full-window intensities. By Cauchy–Schwarz, dropping the horizontal mark, the absolute block sum is at most

```math
\|\sigma_N\|^{1/2}
  \left(\int\left|
  \sum_p \Omega_N(pGt)D_N(pt)F_p(t,u)
\right|^2\,d\sigma_N\right)^{1/2}. \tag{4}
```

We evaluate the second moment in the fixed-block limit. All transformations read the unmarked observations at sufficiently divisible fixed levels by [the prime-step description](../progressions/incidence.md#3-mixing-a-prime-step-on-the-incidence-fiber). The limiting measure is the ordinary incidence sum with the designated grid marks adjoined as in §2. This follows by compact charts, uniform integrability and the mixed system. In particular the vector $`(\Omega_N(pGt))_p`$ is independent of all grid and ordinary data in this limit, passing to a subsequence for its distribution. Thus after expansion its pair moments are harmless scalars of modulus at most one. No independence between different entries of this vector is required.

The diagonal entries each cost $`O(1/Q)`$. We show below that for each fixed $`\delta>0`$ each off-diagonal entry costs, uniformly in the block,

```math
\frac1Q\big(O(\delta)+O_{\delta}(\epsilon^2)
  +o_{\delta,\epsilon}(1)\big), \tag{5}
```

where $`Q\to\infty`$ after $`N`$. The finite approximation at accuracy $`\delta`$ will only be for the original test $`F`$. In particular its complexity will be independent of the choice of $`b_\epsilon`$ and of any enlargement of the observation levels made for $`b_\epsilon`$.

## 4. Off-diagonal terms

First suppose the counted factor is separate from all designated grids. Use (2) with $`Y`$ consisting of all designated grids and their ordinary offsets. Approximate $`F`$ uniformly within $`\delta`$ by finite sums of products of continuous tests on $`Y`$ and continuous tests on the other observations, the point and its fixed congruences, using compact support and bounded factors. In $`F_p`$ the primitivity indicator belongs to the second part. In the limiting law all designated observations including their marks are independent of the other factors. The source incidence is in the other factors only. Thus (2) bounds each of the finitely many grid pair averages by $`\epsilon^2+o_{\delta,\epsilon}(1)`$. The remaining integral costs $`O(1/Q)`$, giving (5).

Now let the counted factor have one horizontal dimension and carry the marks of a designated grid. Here $`k=l e_1\ne0`$. Denote the level needed for $`F`$ and its original congruences by $`m_0`$, with $`m_0\mid m`$. Work at fixed levels in the limiting law. In this factor the ordinary data consist of a linear lattice $`L`$ with all its principal levels and uniform offsets, independent of the linear marks conditional on the linear observations. Write $`K_0`$ for any representative of the linear frame at level $`lm_0`$ and $`Y_1`$ for the first offset modulo $`m_0 L`$. For each possible original linear column residue $`\eta\bmod lm_0`$ with $`\gcd(\eta_1,\eta_2,l)=1`$, the primitive incidences of this class in the chosen layer run over

```math
u\in K_0\eta +l Y_1+ lm_0 L. \tag{6}
```

Indeed the residue and $`l`$ characterize primitivity on that class. A change of representative for $`K_0`$ changes the first term only by $`lm_0 L`$. The conditional incidence measure in (6), integrated over $`Y_1`$, is

```math
\frac{du}{(lm_0)^2},\qquad
Y_1=\frac{u-K_0\eta}{l}\pmod {m_0 L}. \tag{7}
```

This is uniform translation over a fundamental parallelogram. No change is made to the joint law of the linear observations, their marks or the remaining offsets.

At the transformed time $`pt`$, the first target offset needed by $`F_p`$ is similarly

```math
\frac{J_p u-K_p\eta}{l}\pmod {m_0 L_p}, \tag{8}
```

with $`K_p`$ the linear frame there at level $`lm_0`$. This follows either from (6) at the target or directly at finite $`N`$. The original horizontal integer is unchanged and the vertical integer is multiplied by $`p`$, so $`p\equiv1\bmod lm_0`$ preserves the residue and primitivity. The remaining offsets are transformed normally and do not use the first one. Hence for each product at $`p,q`$, (7) integrates out the first offset and (8) gives the required values at both times.

In particular, use $`Y`$ consisting of the designated linear lattices and their offsets **except** the first offset of this counted factor. For fixed $`\eta`$ the test with the first offset reconstructed by (8) is a single continuous function of $`Y(pt)`$, the other observations at $`pt`$ and the position $`J_p u`$. Its definition as a function of these target data is independent of $`p`$. This follows from continuity in charts and independence of representatives in (8). Its support is contained in the compact projection of the support of $`F`$, allowing the fixed finite covers. Approximate that function within $`\delta`$ by finite sums of products separating $`Y`$ from the remaining data, now including the target position in the latter. The sums needed for all $`\eta`$ are finite independently of $`\epsilon`$.

For each pair $`p,q`$ the simultaneous transforms of $`Y`$ and the grid marks in this integral have exactly the law used in (2). Indeed for fixed primes they are read on the original system with the first offset omitted, by the same finite-level maps as before. Formula (7) leaves this law unchanged. They are independent of the other factors, and the source position has Lebesgue measure as specified there. Thus (2) bounds the grid averages, while integrating the remaining factors over $`|z|\le K/Q`$ and summing the residues with their weights costs $`O(1/Q)`$. This proves (5) also for a nonzero layer in a marked grid.

## 5. Summation

From (4) and (5) the upper limit of the absolute block sum is bounded by

```math
O(\sqrt L/Q)
  +\frac LQ\left(O(\sqrt\delta)+O_\delta(\epsilon)
  +o_{\delta,\epsilon}(1)\right).
```

The first term is summable over dyadic blocks. The sum of $`L/Q`$ up to the prime cutoff is at most $`2H_P`$, including the final partial block. In particular division by $`H_P`$ incurs no constant depending on the congruence progression for the primes. First let $`P`$ tend to infinity at fixed $`\delta,\epsilon`$, removing the prime comparison error as well. Then send $`\epsilon`$ to zero and finally $`\delta`$ to zero. This proves (3) and the theorem.
