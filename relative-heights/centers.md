# First moments near a different list's center

[Main results and proof index](README.md)

Use the prepared lists from [the proof of Theorem 1](README.md#2-proof). We show there can be no fixed power saving in their additive energy, assuming [the two one-list bounds](inputs.md#1-one-list). Take $`0<\alpha<1/2`$ and $`\mu>1+\alpha`$ throughout.

As in the preparation, labels in role $`i`$ belong to $`(Y_i/2,Y_i]`$ and the absolute values of their coefficients to $`(M_i/2,M_i]`$. Write

```math
Y=\max_i Y_i,\qquad M=\max_i M_i,\qquad
h_i=Y_i/N,\qquad h=Y/N.
```

Pass to fixed exponents $`[Y_i]=\nu_i\le\mu`$. Each $`\nu_i>1`$ by the absence of a translated progression of length $`\lesssim N`$ with $`\gtrsim N`$ labels. Two $`\nu_i`$ equal $`\mu`$ and every $`[M_i]=\alpha`$. All uses of the one-list estimates take the actual scales $`Y_i,M_i`$.

## 1. Deleting highly populated progressions

Write $`\mu_{i,q}=N^{-1}\#\{v\in V_i:q\mid v\}`$ for the fraction of the normalization $`N`$ contributed by multiples of $`q`$ in the $`i`$th list. Then

```math
q\mu_{i,q}\le h_i,\qquad
\sum_q\mu_{i,q}\lesssim1 \tag{3}
```

by distinctness and the divisor bound. Fix $`0<\delta<\mu-1-\alpha`$. In each role delete the labels divisible by any $`q`$ satisfying both

```math
q\mu_{i,q}>h_i N^{-\delta},\qquad
\mu_{i,q}>N^\epsilon/M \tag{4}
```

where $`\epsilon>0`$ at first is fixed. The number of such $`q`$ in a role is at most $`M N^{-\epsilon+o(1)}`$.

At a fixed pair $`y,z`$ in the complementary positions, with $`[y]=\mu`$, records involving this deletion at $`q`$ require coefficients $`m,n`$ satisfying

```math
|m|,|n|\le M,\qquad q\mid my+nz,\qquad
0<|my+nz|\le M Y_i.
```

There are at most

```math
\lesssim 1+M^2Y_i/(Y q)
```

relevant coefficient pairs by [the lattice count for grid deletion](../power-heights/centers.md#1-pruning-highly-populated-grids). Indeed the lattice determinant is $`q/(q,y,z)\gtrsim q`$, and the symmetric strip in the box has area $`\lesssim M^2Y_i/Y`$. Triangulation works in rank two and the coefficient pair gcd bound gives the first term for a line through zero. Each coefficient pair gives only subpower choices for the remaining coefficient and label by divisors of the nonzero sum, and each record costs $`\lesssim1/M`$ by the opposite divisor bound.

Consequently the total cost at this fixed pair is at most

```math
\lesssim N^{-\epsilon}
  +\frac{M Y_i}Y\sum_{q\text{ in (4)}}\frac1q
  \lesssim N^{-\epsilon}+ \frac{M N}Y N^\delta
```

by (3) and the first part of (4). Both terms save fixed powers. Summing over pairs and positions, and letting $`\epsilon\downarrow0`$ sufficiently slowly, retains weight $`\gtrsim N^2`$. Use $`V_i,\mu_{i,q}`$ for the lists and fractions after deletion. By monotonicity,

```math
q\mu_{i,q}>h_i N^{-\delta}
  \quad\Longrightarrow\quad M\mu_{i,q}\lesssim1.
\tag{5}
```

The cutoff $`\delta`$ in this implication is still fixed. In particular, high values of $`M\mu_{i,q}`$ have been excluded only when $`q\mu_{i,q}`$ is close to the upper bound in (3) on a power scale.

## 2. Expansion and localization

Assume a fixed power saving in the additive energy of some list before deletion. It persists after deletion. Use $`G_i=R_i+Z_i`$ from [Inputs §1](inputs.md#1-one-list), with the cutoff zero. We have $`|G_i|,|Z_i|,|R_i|\ll M`$ and

```math
\int G_1 G_2 G_3\gtrsim M/N.
```

Indeed after expansion each retained record contributes at least $`N^{-3}`$ without its weight, which was at most $`\lesssim 1/M`$. All terms are nonnegative after integration.

By the [overlap bound for two rational centers](../power-heights/centers.md#2-expanding-the-integral), cubic terms containing two different positions' $`Z`$ factors cost at most

```math
\lesssim N^{4\theta} M^3/N^2+ M^2/Y.
```

For distinct centers the bound uses only the two dyadic scales, (3) and the equal fiber sizes of the difference map on the two cyclic groups of numerators. Equal centers have denominator $`\lesssim1`$ by the cross gcd property, and the integral uses the shorter scale in the decay (11) of that chapter. This calculation remains valid at all the present scales, since $`4\theta+2\alpha<1`$ and $`1+\alpha<\mu`$ give the strict savings over $`M/N`$. The term with no $`Z`$ saves a fixed power by Hölder and the cubic estimates.

Thus for some permutation $`i,j,k`$ we have

```math
\int |Z_i R_j R_k|\gtrsim M/N. \tag{6}
```

We may assume $`\nu_j=\mu`$. At contributing times keep the assigned reduced fraction $`a/q`$ of $`Z_i`$. Discard $`|Z_i|<N^{-5}`$ at negligible cost. By [rapid decay at a center](../power-heights/centers.md#2-expanding-the-integral) all retained times satisfy

```math
\|t-a/q\|\le B/(Y_i M_i),\qquad B=N^{o(1)}.
```

Indeed every fixed power of the scaled distance times $`|Z_i|`$ is $`O(M)`$ with a constant depending on the power. Choose dyadic bands

```math
Q\le q<2Q,\qquad P\le\mu_{i,q}<2P
```

retaining (6) on a set $`S`$. Write $`\mathcal D`$ for the assigned denominators there. We have

```math
|\mathcal D|\lesssim 1/P,\qquad QP\le h_i,
  \qquad |Z_i|\ll M P\quad\text{on }S. \tag{7}
```

## 3. First moments

For each $`r=j,k`$ we claim, after a negligible deletion from $`S`$, that

```math
\int_S |R_r|\lesssim
  \frac{Q}{P Y_i M}. \tag{8}
```

The zero option in the minimization gives $`|R_r|\le |G_r|`$. By Poisson summation a label $`v\in V_r`$ contributes $`O(M/N)`$ to $`G_r`$, negligibly little unless

```math
\|vt\|\le B/M_r.
```

Here we may increase the common $`B=N^{o(1)}`$ to ensure a total error $`\le N^{-10}`$ by rapid decay, using successively higher fixed orders. The error is negligible in (8) since the right side is at least $`1/(Y_i M)`$ in the range of Theorem 1. For arbitrary fixed polynomial heights use a sufficiently large fixed power in place of 10.

Remove times where such a hit of $`v`$ has the same center $`a/q`$. This requires $`q\mid v`$, whereas $`q`$ also divides some label in $`V_i`$ since $`Z_i\ne0`$. Thus $`q\lesssim1`$ by the cross gcd property. The time must be within $`\lesssim1/(Y M)`$ of that fraction because at least one of $`\nu_i,\nu_r`$ equals $`\mu`$. The total removed measure over all these fractions is $`\lesssim1/(Y M)`$, giving cost $`\lesssim M^2/Y`$ in (6), again negligible.

For the remaining hits use [the unequal-fraction estimate (C4)](../peak-cubics/centers.md#3-the-center-in-the-first-position) for $`q,v`$. With $`\Delta=B/(Y_i M_i)`$ and $`\Delta'=B/(v M_r)`$ it bounds the sum of the arc intersection lengths over all unequal center pairs by $`\ll q v\Delta\Delta'`$. This follows because the map taking the difference of the two fractions has equal fibers on a cyclic subgroup, with at most a proportion $`2(\Delta+\Delta')`$ of nonzero differences within that distance from zero. The length of each overlap is at most $`2\min(\Delta,\Delta')`$. We can enlarge to all residues for this bound. For fixed $`q,v`$ it gives $`\lesssim Q/(Y_i M^2)`$. Summing over the at most $`N`$ labels and $`\lesssim1/P`$ denominators, and multiplying by $`O(M/N)`$, proves (8).

By Cauchy, (8) and the cubic estimate,

```math
\int_S |R_r|^2\le
  \left(\int_S |R_r|\int_S |R_r|^3\right)^{1/2}
  \lesssim \left(\frac{Q}{P Y_i N}\right)^{1/2}.
```

Apply Cauchy once more to the two residuals. With (6)–(7) we obtain

```math
\frac MN\lesssim\int_S |Z_i R_j R_k|
  \lesssim M P\left(\frac{Q}{P Y_i N}\right)^{1/2}
  =\frac MN\left(\frac{Q P}{h_i}\right)^{1/2}.
```

In particular $`Q P\asymp_* h_i`$. Thus $`q\mu_{i,q}>h_i N^{-\delta}`$ at every assigned denominator for all sufficiently large $`N`$. This activates the pruning conclusion (5), so $`M P\lesssim1`$.

## 4. The assigned fractions

The square integrals of both residuals are $`\lesssim M/N`$ by $`|R_r|\le |G_r|`$, Parseval and the divisor bound on the nonzero frequencies $`m v`$. Cauchy and (6) therefore give $`M P\gtrsim1`$ as well. We have

```math
M P\asymp_*1,\qquad Q\asymp_* h_i M,\qquad
|\mathcal D|\lesssim M,\qquad |S|\lesssim M/N.
```

The last estimate follows by summing the arcs over all their numerators. We can retain $`|G_j|\gtrsim1`$ while preserving (6). Indeed where $`|G_j|\le N^{-\lambda}`$ the integral for every fixed $`\lambda>0`$ is $`\lesssim N^{-\lambda}|S|^{1/2}(M/N)^{1/2}`$ by the square estimate for $`R_k`$. Let $`\lambda`$ decrease sufficiently slowly. The retained set has measure $`\gtrsim M/N`$ by Hölder using both cubic estimates and $`|Z_i|\lesssim1`$.

On this set use the same fractions $`a/q`$ in the scale $`X=Y_j M_j`$ of position $`j`$. Their offsets $`u`$ have absolute values $`\lesssim Y_j/Y_i`$, since $`\nu_j=\mu`$. Keep a dyadic band with $`|u|\asymp_* U`$ or the bounded band $`|u|\le1`$, still on measure $`\gtrsim M/N`$. Then

```math
Q U\lesssim h_j M_j,\qquad
|\mathcal D|\lesssim M\lesssim h_j M_j^2/(Q U).
```

The denominator $`q`$ grows by a fixed power and divides a label in position $`i`$. It divides none in position $`j`$ by the cross gcd bound. All requirements of [the assignment bound](inputs.md#1-one-list) are met, contradicting the absence of a large subset on a translated progression of length $`\lesssim N`$. This proves the required exclusion of energy saving.
