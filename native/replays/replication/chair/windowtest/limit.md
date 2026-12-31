# A single variational constant for free locations, conditional on interval transfer

> **Open proposal.** These steps were outside the independent reviews. See the [scope of the evidence](../../blueprint.md).

Separate chair proposal, 31 December 2026. This application has not been independently reviewed. Its extra input is a **written, author-audited transfer lemma** for interval colorings. The formal result on that site has a narrower scope. [O1–7](orbits.md) gives a separate derivation of the needed weaker implication from two classical theorems, sharing the initial steps of the written argument. Both routes need review.

## V1. What the proposed constant would mean

Let $`G(N,m,Q)`$ be the infimum of $`N^2 |S(V)|/m^2`$ over all full lists formed by m **actual** changes anywhere in $`Q[1,N-1]`$. Both the missing positions and the distinct positive integer replacements outside the original progression are free. In the notation of [K2](compact.md), $`s=m-\log^*N`$. Assume $`m=o(N)`$ and $`s\to\infty`$. Conditional on V2 and the indicated internal inputs, there is one absolute number $`\Gamma`$ with

```math
\begin{split}
0<\Gamma&<4(\log2-1/2)/\pi^2,\\
G(N,m,Q)&\longrightarrow\Gamma\qquad(\log^*N=o(m)),\\
  \liminf\,\frac{m^2}{s^2}G(N,m,Q)&\ge\Gamma\qquad\text{in the whole stated range}.
\end{split} \tag{10}
```

The last constant is best possible even along examples with $`\log^*N/s\to\infty`$. The strict upper comparison uses [the placement result](../placement/blueprint.md), the convergence proof does not. No numerical value for $`\Gamma`$, convergence rate or limit for every prescribed sequence in the last regime follows.

## V2. Precise external premise

Use the [interval transfer lemma](https://itsdavis.com/solved-conjectures/results/costello-elvin-interval-limit/transfer/) and the [statement in §2](https://itsdavis.com/solved-conjectures/results/costello-elvin-interval-limit/proof/) of the written proof by OpenAI Codex in [Cinna Davis's collection](https://itsdavis.com/). For the periodic table version we use the following restriction. For convergence only, [O1](orbits.md) suffices. Color $`[1,M]`$ with finitely many colors. For finitely many fixed tests, count integer points $`z\in\mathbb Z^a`$, $`a=1,2`$, with $`z/M`$ in a fixed bounded convex polytope and z in given residue classes modulo a fixed integer. Prescribe the colors of a finite list of nonzero integral linear forms in z, pairwise nonproportional, whose rescaled values lie in $`(0,1]`$ there. Divide by $`M^a`$. Along any sequence with $`M\to\infty`$, pass to a subsequence and approximate **all** test limits to any prescribed tolerance by the limits from one deterministic table of colors depending only on residue class and membership in a finite regular partition of the normalized interval. Tables work at every large size by ordinary Riemann summation.

See the source's [mathematical audit and exact scope](https://itsdavis.com/solved-conjectures/results/costello-elvin-interval-limit/audit/) and [orbit proof](https://itsdavis.com/solved-conjectures/results/costello-elvin-interval-limit/orbits/). We use the multicolor written statement including spatial restrictions. The Lean result there concerns one homogeneous equation with two colors. [Candela–Sisask, Theorems 1.7–1.8](https://arxiv.org/pdf/1212.3681#page=4) give a related cyclic transference theorem for one set or one function. We do not use that theorem alone to justify V2.

## V3. A bounded problem as a table of colors

Fix integers $`C\ge1,T\ge3`$, $`M=Cm`$. Give each depth $`1\le d\le M`$ a color in $`\{0,2,\ldots,T\}`$, zero for retained, otherwise the multiplier. Exactly m positions have a nonzero color. Write $`G_{C,T}(N,m)`$ for the minimum normalized price with these restrictions. It is independent of Q. The following reduction to color tests is independent of V2.

Use [W2](blueprint.md) and [J3](local.md). For each $`1\le d\le M,\ 1\le\Delta\le TM`$ require nonzero color at d and $`(N-d,\Delta)=1`$. For $`d\le\Delta`$ use the single, $`0<z<d/\Delta`$. For $`\Delta<d`$ require nonzero color at $`d-\Delta`$ and use $`0<z<1`$ in place of $`d/(N-d+\Delta)<z<1`$. In both cases subtract the **union** of blockers

```math
e=d-\frac j u\Delta,\quad \text{color}(e)=u,\qquad
|uz-j|\le1,\quad 2\le u\le T,\quad 0\le j\le u. \tag{11}
```

Nonintegral e or $`e\notin[1,M]`$ makes a test false. Multiply the remaining widths by $`2/m^2`$ and sum. The uniform error in normalized price is $`O_{C,T}(m/N)`$ because the weight $`N/(N-d)`$, the lower pair endpoint and all blocker endpoints differ from their limits by that order, and only boundedly many blockers occur per cell. No appeal to genericity of the colors or gains from independent blockers is made.

## V4. A finite list of tests suffices

Replace coprimality by exclusion of primes through a fixed B. The lost accuracy is $`O_{C,T}(1/B)+o_{C,T,B}(1)`$, uniformly over all colorings, by summing $`(1+M/p)(1+TM/p)`$ over $`B<p\le TM`$. At fixed B only the residue of N modulo $`R=\prod_{p\le B}p`$ matters. Discretize z by a uniform midpoint grid of J points. Each width now differs by $`O_T(1/J)`$ since there are boundedly many endpoints. The test $`z\Delta<d`$ is linear at fixed z.

Expand each finite Boolean combination into signed intersections of required colors. For a term with slope fractions $`j/u`$ take h to be the least common multiple of their reduced denominators, or 1 for the empty list. Put $`\Delta=h v`$. The arguments are $`d,\ d-hv`$ where required, and $`d-(hj/u)v`$. They are integral forms on $`(d,v)`$. Combine duplicate slopes at a single site, discarding conflicting colors. The first coefficient is one in every remaining form, so distinct forms are pairwise nonproportional. This is the reason the interval lemma applies. In particular there is **no** additional color at a proportional copy of a site.

Restrict to the intersected ranges of the forms and other inequalities. These are bounded convex polygons in $`(d,v)/M`$, with fixed congruences on d and v. Open edges and degenerate polygons can be discarded at $`O_{C,T,B,J}(1/m)`$ total cost. If closed polytopes bounded away from zero are desired, first cut each required form at a small positive normalized value, losing only a bounded multiple of this value, then send it to zero. The normalizing factor in V2 is converted by $`M^2/m^2=C^2`$. Add the one-variable count of nonzero colors as a test. This reduction involves only finitely many tests and all tolerances may be fixed before taking m to infinity.

## V5. Exact count and the moving modulus

Changing one color affects $`O_T(M)`$ cells: for each $`\Delta`$ there are only boundedly many d where that site occurs. Thus an error $`\eta M`$ in the desired nonzero count is repaired by changing exactly that many colors at price $`O_{C,T}(\eta)`$, including when $`C=1`$. Use a zero or a double as appropriate.

For the sieved **integrated** expression of V3, any two residues of N have minima differing by $`o_{C,T,B}(1)`$ at the same m. Indeed take a shift $`0\le r<R`$ carrying the first residue to the second. Move the colors from d to $`d+r`$, padding the bottom with zeros and clipping the top. Each retained argument in (11) moves by r when d moves by r, without changing the congruence test. Only $`O_T(R M)`$ cells touch a changed edge, leave the d range, or change between singles and pairs. For the rest, the single cap changes by at most $`r/\Delta`$, with total normalized cost $`O_{C,T}(R\log(2M)/m)`$. The exact count is restored by the preceding observation. Reverse the roles of the residues. For discretized expressions include also $`O_{C,T}(1/J)`$ from integrating back. All these bounds keep B fixed before increasing m.

## V6. The limit of each bounded problem

Take a subsequence of minimizers realizing the lower limit over $`m\to\infty,\ m=o(N)`$. Freeze B,J and pass to a fixed residue class of N. Apply V2 to the tests of V4, using a sufficiently fine tolerance after all coefficients in the finite linear combination are known. The table has near-correct nonzero density. On every large target size $`M'=Cm'`$, its values approximate the same finite list by Riemann summation. Restore the exact count and shift the positions as in V5 to match any target N residue. Hence the upper limit on **every** sequence is at most the original lower limit plus $`O_{C,T}(1/B+1/J)`$ and arbitrarily small tolerances. Sending B,J to infinity proves a common limit $`\Gamma_{C,T}`$. With V2 this gives a variational description by finite periodic and interval tables, with arbitrarily small mass corrections. Using O1 alone, instead use the approximating coloring at every target size in place of this table. The limit still follows, without the assertion on tables. It supplies no effective bound on the needed table period.

## V7. Unrestricted increments and locations

Set $`\Gamma=\inf_{C,T}\Gamma_{C,T}`$. If $`\log^*N=o(m)`$, the upper limit of G is at most each $`\Gamma_{C,T}`$. For the lower limit take near minimizers. Consecutive doubling gives a bounded normalized price. By [K2–7](compact.md), for any prescribed error a fixed C,T suffices to approximate from below with m actual changes. Therefore the lower limit is at least $`\Gamma`$. In the full range the same proof applies on a subsequence where $`N^2|S(V)|/s^2`$ is bounded, now extracting a list with s actual changes. If no such subsequence exists the claimed lower bound already holds.

The common constant must be positive. Otherwise take $`m=\lfloor\sqrt N\rfloor`$ and near minimizers with normalized price tending to zero and apply [K8.2](compact.md) on the whole circle. For the strict upper estimate use [P1–4](../placement/blueprint.md) with a small fixed positive allowance and all doubles. There the first variation of the price in m units is strictly negative. Taking the integer C large enough to include that allowance proves the strict inequality.

## V8. Equality along arbitrarily long towers

A finite bounded color assignment on $`[1,Cj]`$ with j actual changes can be surrounded by arbitrarily many extra omissions of zero additional cost. Fix $`h\ge1`$, take $`D_1=Cj+2`$, $`D_{i+1}=D_i+\prod_{p\le2D_i}p`$ and $`N=D_{h+1}`$. Use the assignment for this N. Also omit the labels at depths $`D_i,\ 1\le i\le h`$, and double each of these extra labels. Take $`j\to\infty`$ at fixed C,T. The integral assignments are distinct and valid since $`D_h=o(N)`$ uniformly, and $`TCj=o(N)`$.

Each extra $`q_i=N-D_i`$ is divisible by all primes through $`2D_i`$. Its singles cannot survive since they require a unit $`D_i\le F<2D_i`$. No pair with a shallower hole at depth d is possible, because $`2\le D_i-d<D_i`$ has a prime divisor shared by $`q_i,q_i+D_i-d`$. Conversely the extra doubles cannot affect any surviving original cell by K4. The set is unchanged up to endpoints. This adapts the earlier [primorial example](../../r2/inverse/rigidity.md) and the project's [grid edge construction](../../../../blueprints/THM_GRID_EDGE.md).

Uniformly $`\log^*N=h+\log^*D_1+O(1)`$, by the elementary exponential bounds on the prime product. To see the uniformity, for large d the next depth lies between $`\exp(c d)`$ and $`\exp(C' d)`$ with absolute positive constants. Multiply the iterates by a small constant below c or a large one above $`C'`$ to compare with ordinary exponential iteration in the two directions. Consequently $`s=j-\log^*D_1+O(1)\sim j`$. Choose $`h=j^2`$, minimize on the first $`Cj`$ depths and use V6. A diagonal sequence of fixed C,T problems with limits tending to $`\Gamma`$ proves sharpness in (10). This is an existence construction over N. It does not evaluate the optimal price for every prescribed N in the exceptional range.
