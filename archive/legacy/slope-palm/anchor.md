# Conditioning at a prime speed

[Main results and proof index](README.md)

Use the notation and hypotheses of [the main result](README.md). The sparse labels are distinct primes $`v`$ with $`M/C\le v\le C M`$, $`R_0=M/N\to\infty`$, the horizontal row is $`b=aB`$, and

```math
\|a\|\le CM,\qquad R_0^{4+\epsilon}\|B\|\ll1.
```

We exclude a nonzero linear witness for this factor, using [the construction and notation of the sparse tail criterion](../cusp-pairs/witness.md#2-construction-and-absolute-continuity). The narrowing prime is denoted by $`q`$ here.

## 1. The centered lattice

Take two distinct labels $`v,w`$. Write $`m,n_w`$ for their hit numerators and

```math
s=qN(vt-m),\qquad s'=qN(wt-n_w),\qquad
d_0=m w-v n_w.
```

In a bounded range of $`s,s'`$ the centers are different precisely when $`d_0\ne0`$, and $`|d_0|\ll M/(qN)`$. Fix any sufficiently large constant $`C_1`$ and set $`D_0=C_1 M/(qN)`$ so that the region

```math
|s|\le1,\qquad 1\le|d_0|\le D_0 \tag{1}
```

contains all distinct pairs with $`|s|,|s'|\le1`$. This region lies in $`|s|,|s'|\le K`$ for a fixed $`K`$ since $`s'=(w/v)s+qN d_0/v`$.

At different centers both hits win in the prime list itself. Indeed a center shared by different prime speeds must be integral, and an integral center cannot occur in a different-center pair in these windows for large $`N`$, by the spacing $`1/w`$ and comparability. The election in a containing list can only reduce the positive counts.

At $`t_0=m/v`$ consider the lattice

```math
L_0=\{(B j,qN((b j)t_0+n)): j\in\mathbb Z^d,n\in\mathbb Z\}.
```

Its positions $`(x,z_0)`$ are obtained from the positions $`(x,z)`$ at time $`t`$ in the narrowed witness convention by

```math
z_0=z-(a x/v)s. \tag{2}
```

These linear maps and their inverses are uniformly bounded on the error ranges in use.

For all but $`o(N)`$ anchor labels $`v`$, the shortest length of $`\Lambda_v`$ in [the ratio estimate](ratio.md) tends uniformly to infinity. For a fixed failure bound this would require $`0\ne j`$, $`|Bj|`$ bounded, and $`b j=i v`$ for bounded integral $`i`$. Zero is excluded for $`i`$ by the no-bounded-relation hypothesis, and every other fixed $`i`$ gives only $`o(N)`$ labels by the progression argument in [the fixed-height case](ratio.md#3-fixed-heights). Use a slowly growing bound and omit the exceptional anchors. Their total distinct-pair mass multiplied by $`q^2`$ is $`o(1)`$ at every fixed $`q`$ by [the elementary pair bound](../short-relations/moments.md#1-two-nearby-times). We use only the remaining anchors below.

## 2. A signed sum

Fix nonnegative smooth compactly supported real functions $`\phi,\psi`$ on $`\mathbb R^d`$ and $`\mathbb R`$, respectively, with nonnegative Fourier transforms. They can be taken at least one on any given fixed compact boxes by convolving suitably enlarged nonnegative smooth bumps with their reflections and multiplying by constants. Let both be supported on the respective balls of radius $`A_0`$. Use $`F_v`$ from (2) of [the ratio estimate](ratio.md), with translation distance $`L>2A_0`$ and the indicated unit direction, and define

```math
S_v=\sum_{(x,z_0)\in L_0\setminus\{0\}}
F_v(x)\psi(z_0).
```

At every lattice, Poisson summation gives

```math
S_v\ge-\phi(0)\psi(0), \tag{3}
```

since the Fourier transform of the product is nonnegative, by the factor $`1-\cos(2\pi L e_v\cdot\xi)`$. This lower bound is independent of $`L`$.

For every fixed $`q,L`$ we claim

```math
q^2\mathbb E\sum_{v,w}^{(1)} S_v=o(1) \tag{4}
```

as $`N\to\infty`$, where the sum takes the ordered pairs satisfying (1). For each $`d_0`$ in (1), $`m`$ is uniquely determined modulo $`v`$ since $`w`$ is a unit there. The interval for $`s`$ has time length $`2/(qNv)`$, and the lattice at $`m/v`$ is constant on this interval. The vertical coordinate has the form $`qN n'/v`$ with

```math
n'=m b j+v n,\qquad b j=n'w/d_0\bmod v.
```

Here $`0<|d_0|<v`$. For $`n'=0`$ the only term in the support is the origin, excluded by definition, since $`\Lambda_v`$ has growing shortest length. Thus

```math
S_v=\sum_{1\le|n'|\le A_0v/(qN)}
\psi(qN n'/v) f_v(n'w/d_0).
```

Apply (5) of [the ratio estimate](ratio.md#4-repetitions-of-a-ratio), enlarging its common bound on $`|n'|,|d_0|`$ by a fixed factor and using zero weights where necessary. The sum over $`w\ne v`$ and $`d_0`$ is $`o(ND_0)`$ uniformly at each good anchor. Multiplication by $`2q/(Nv)`$ and summation over at most $`N`$ anchors proves (4).

## 3. Concentration on a single line

Use the bracket averages and subsequence limits of [the witness construction](../cusp-pairs/witness.md#1-choice-of-blocks) for any candidate linear witness, taking $`N\to\infty`$ first at each fixed prime block. Along the same choices take the witness measure for **all** distinct pairs in the prime list with its own election, including $`|s|,|s'|\le K`$. This needs no pair pruning since at every fixed prime $`q`$ the labels are eventually units there. The sparse deletion is also unnecessary since all different-label pair heights are $`\gg M`$. Use further subsequences if needed. The original nonnegative weighted measures are dominated by these full measures.

We recall precisely the facts used. The weighted pair measure sums the pair scores with weight $`q^2`$, then averages over the prime block. On bounded $`s,s'`$ the total mass is bounded independently of the witness window. For every fixed bounded window of $`(x,z)`$ the mass where two different primitive lines lie in the window goes to zero. On its complement read the line there, with the two signs equally weighted. This gives the same limiting measure as the nearest-line designation on such windows. In particular the limiting measure on all finite witness positions at these bounded errors is finite. These are the [bounded-window and cap estimates](../cusp-pairs/witness.md#2-construction-and-absolute-continuity). The same assertions for bounded windows at $`t_0`$ follow by (2), since all relevant points at $`t`$ then lie in a fixed enlarged window.

We need one additional detail. For fixed $`A`$, the weighted mass of pairs in (1) with a primitive line having $`|x|\le A`$ and $`|z_0|\le\delta`$ tends to zero in upper limit as $`\delta\downarrow0`$. Indeed cap the full sparse count in the window $`[-K,K]`$ at $`B_0`$, at a cost tending to zero with $`B_0`$ by [the narrow count tail](../cusp-pairs/lift.md#2-a-narrow-count-tail). Under this cap each hit of the first label has at most $`B_0`$ partners. Partition the bounded values $`a/v`$ into finitely many sets and $`s`$ into intervals, fine enough that $`(a x/v)s`$ varies by at most $`\delta`$ per cell for $`|x|\le A`$. For each cell use the event that a structural point has $`|x|\le A`$ and $`|z-(a x/v)s|\le2\delta`$ with the coefficients fixed at a representative. Its probability after the $`N`$ limit is $`O_A(\delta/q)`$ by Siegel in the original lattice, excluding the zero point. The [conditional sparse first moment](../progressions/external.md) for the first-label sublist and the interval of this cell allows multiplication by its mean. This uses only one fixed $`q`$ at a time and the null boundaries of the windows. These means sum to at most $`2K/q`$. Restoring $`q^2`$ gives $`O_{A,K}(B_0\delta)`$, proving the claim.

## 4. Removing the translated term

On the region (1), call a pair exceptional if a negative translated summand can be present. More precisely, require some point of $`L_0`$ with $`|z_0|\le A_0`$ and $`|x\pm L e_v|\le A_0`$ for one of the signs. The limiting upper weighted mass of these pairs goes to zero as $`L\to\infty`$.

To see this, take the primitive part $`(x_*,z_{0,*})`$ of such a point. For each fixed $`A`$ and $`L`$ the part with $`|x_*|\ge A`$ costs at most the full limiting witness mass on $`|x|\ge A`$ in the bounded error range, using a fixed enlarged compact window depending on $`L`$ and (2). One may enlarge the error range by one and use closed windows throughout for the upper bound. The multiple-line error tends to zero for every fixed $`L`$ by §3. The resulting bound is independent of $`L`$ and goes to zero as $`A\to\infty`$ by finiteness of the limiting measure.

If instead $`|x_*|<A`$, the multiple is at least $`(L-A_0)/A`$. Thus $`|z_{0,*}|\le A_0 A/(L-A_0)`$, and §3 gives a vanishing bound at fixed $`A`$ as $`L\to\infty`$. This proves the exceptional-mass assertion.

Choose $`\phi,\psi`$ at least one on the projections of any desired bounded witness window after (2). When no exceptional point occurs, $`S_v`$ is nonnegative and at least one if a witness occurs there. On the exception use (3). Equation (4) therefore bounds the weighted mass of pairs with a witness in that window and both errors at most one by a fixed constant times the exceptional mass. Send $`L`$ to infinity after the bracket limit. This excludes every nonzero linear witness in the common unit window, also under the original election.
