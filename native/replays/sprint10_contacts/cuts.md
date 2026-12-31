# An actual-list consequence without a prescribed grid

<!-- Sprint 10 (29 December 2026) source file round1/overlap/cuts.md, copied on import. Links to files outside this package were reduced to their text and replay commands removed. Where it disagrees with blueprint.md, the blueprint is the packaged statement. -->

1. Let $`N\to\infty`$, let $`V`$ consist of $`N-1`$ distinct positive integers, and let $`Y\subset V`$ have $`|Y|/N\to1/2`$. Here $`Y`$ denotes the labels, $`Z`$ their retained count after widest-center election at radius $`1/N`$, and $`X`$ the analogous count for $`V\setminus Y`$. Suppose that for some fixed $`K`$ the graph on $`Y`$ joining distinct speeds of reduced height $`H(v,w)=\max(v,w)/\gcd(v,w)\le KN`$ has this property.

   For every fixed $`\epsilon>0`$, every cut of $`Y`$ with at least $`\epsilon N`$ vertices on each side has at least $`c_\epsilon N^2`$ crossing edges, for some fixed $`c_\epsilon>0`$ and all sufficiently large $`N`$.

   If strict safe length tends to zero then for some $`D<\infty,\sigma>0`$ and all sufficiently large $`N`$ **one grid $`d[DN]`$ contains at least $`(1/2+\sigma)N`$ labels of $`V`$**. The step may vary. Step 5 below uses the existing shifted-grid input. With $`\int Z(Z-1)\to0`$ this holds independently of that input.

2. **A self-contained sufficient condition** for both hypotheses is that all but $`o(N^2)`$ pairs in $`Y`$ satisfy

```math
v+w\le N\gcd(v,w).
```

Then the graph condition holds with $`K=1`$, and intervals at distinct centers for such a pair have disjoint interiors by the displacement mesh. For any exceptional pair the unmasked overlap at distinct centers is at most $`4/N^2`$, by comparing the even decreasing trapezoid of overlap lengths on both nonzero half-meshes with its integral. Thus $`\int Z(Z-1)\to0`$. This is a condition on the original integer list, with no step or height bound.

3. **Obtaining an initial grid.** Suppose the majority conclusion fails, and take a subsequence where every fixed linear grid size captures at most $`(1/2+o(1))N`$ labels uniformly in the step. Since $`\int X\le1+o(1)`$, [Report §12](report.md) and the excess identity give $`\liminf\Pr(X=0)>0`$. Hence $`\int Z\gg1`$. A positive fraction of the labels of $`Y`$ have winning fraction at least a fixed $`\lambda>0`$. Put half of these labels on one side of a cut and all others on the other side. Apply [Arithmetic §12](arithmetic.md) to its crossing edges with retained weights on the first side and unit weights on the second. Only the first side needs the denominator cut, since we want a grid there alone. Explicitly, (3) gives $`\gg N`$ weight there in a box of area $`O(N)`$, and §11 permits fixing a bounded denominator, yielding $`\gg N`$ labels in $`g[C N]`$.

4. **The cut criterion propagates this to all of $`Y`$.** Use $`D_g(L)`$ from Report §9. Pass to limits of $`|Y\cap D_g(L)|/N`$ for fixed positive integer $`L`$. Take $`L_N\to\infty`$ slowly so the same proportion at $`L_N`$ tends to the increasing limit. If this limit is below half, the cut at $`L_N`$ would require $`\gg N^2`$ edges. Yet only $`o(N^2)`$ join the exterior to any fixed $`D_g(L)`$. Indeed this interior lies on $`d[O_L(N)]`$, $`d=g/\gcd(g,L!)`$, and the exterior escapes every fixed rational enlargement at $`d`$ since $`g/d`$ is bounded. The divisor count in [Half §§1–2](half.md) works unchanged with any fixed order cutoff $`O_L(N)`$. The part between $`L`$ and $`L_N`$ costs arbitrarily little as $`L\to\infty`$. This contradicts the cut hypothesis. Now the remaining labels meet each $`D_g(L)`$ in $`o_L(N)`$ speeds, since otherwise a larger fixed enlargement would contain strictly more than half and clearing denominators would give the claimed majority.

5. **Contradiction.** If $`\int Z(Z-1)\to0`$, Step 4 implies both conditions (A) of [Report §4](report.md), since any bounded linear grid containing a positive fraction of $`Y`$ must have bounded reduced ratio to $`g`$ by the common multiple count after clearing bounded denominators. Thus the strict safe length cannot vanish.

   Without the factorial hypothesis use precisely **THM_RETAINED_GRIDS**, quoted with conditions in [Report §16](report.md). The event $`U=\{Z=0\}`$ has probability bounded below by the same uniform argument as for $`X`$ in Step 3. Approximate $`U`$ by missing $`Y\cap D_g(L)`$, with error tending to zero as $`L\to\infty`$ by Step 4 and the union bound. At each fixed $`L`$ this is one permitted grid test (complemented) at step $`d`$ from Step 4. The extra masks meet the required exclusion there, even counting labels. The first-moment factorization against $`U`$ and $`U\cap(U-u)`$ follows by approximation, uniformly in $`u`$, since the square norm bound of Report §7 bounds the error by a constant times the square root of the approximation error. Apply Report §16 with $`\int X\le1+o(1)`$, a contradiction.

6. This deduction gives the majority, not a recovery of the ladder. The part using the shifted-grid input can alternatively be deduced after Step 4 by Grid Alternative B (project file archive/legacy/grid-remainder/README.md at c87e930c) and the uniform half-count gap. The point of the cut argument is to *produce* the grid from an arithmetic hypothesis on pairs even if many labels win very few centers. No assertion is made that a general first failure contains such a half-sized graph.
