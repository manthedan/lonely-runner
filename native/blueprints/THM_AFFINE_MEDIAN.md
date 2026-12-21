# A stationary cover at the median speed

[THM_AFFINE_MEDIAN](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [OBJ_AFFINE_MEDIAN].** Use the lists, election and notation of [Affine Scale Cut](THM_AFFINE_SCALE_CUT.md). Assume $`V`$ almost covers and is sparse on every grid **through zero**:

```math
\sup_{g\ge1}|V\cap g[CN]|=o_C(N)\qquad(C>0\text{ fixed}).
\tag{1}
```

Write $`m=\lim M(W)`$ after extraction. Choose a weighted median $`B`$ of the speeds in $`W`$ with weights $`m_v`$. On any subsequence extract further so the finite measures

```math
\sum_{v\in W}m_v\,\delta_{v/B}
```

converge weakly on $`[0,\infty]`$. Write $`s,\mu,r`$ for the limiting masses at zero, in $`(0,\infty)`$ and at infinity. Thus $`m=s+\mu+r`$, $`s,r\le m/2`$. We obtain an absolute $`c>0`$ with

```math
\mu\ge1+c,\qquad m\ge 3/2+c,\qquad
\mu\ge1+(1-s)/2. \tag{2}
```

In particular a majority of the *original* budget is on one scale even after removing any fixed number of translated progressions of lengths $`O(N)`$. The scale factor bounding the speed ratios can depend on the sequence.

**Step 2 [INPUT_AFFINE_COLORS].** $`G`$ alone has miss probability bounded away from zero. More precisely, on each subsequence and to any fixed tolerance $`\epsilon>0`$, choose finitely many progressions covering all but $`\epsilon N`$ members of $`G`$. Remove pieces of vanishing density, allowing $`2\epsilon N`$ exceptions. Group steps of fixed rational ratio on extraction and take their gcd $`g`$ per class. Each piece lies in $`h+g[-CN,CN]`$ for fixed $`C`$. Its offset has no relation $`dh=g j`$, $`d\ge1`$ bounded and $`j=O(N)`$. Otherwise that piece lies on a bounded linear grid of step $`g/\gcd(g,d)`$, contrary to (1).

For any fixed $`K`$ there is a joint positive-probability patch of the **centered** frames such that, conditionally, the probability of any hit from the finite pieces at radius $`K/N`$ is at most $`\epsilon`$ in the limit. For each piece separately use [the ordinary frame law](../../archive/legacy/progressions/bases.md#1-presentations) with its one offset and all other centered steps. Given the frames its translate is Haar uniform in the torus of the corresponding lattice. Near the lattice with basis $`(x,0),(0,1/x)`$, $`x>0`$ sufficiently small, a random translate meets $`[-C,C]\times[-K,K]`$ with arbitrarily small probability. At that lattice the upper bound is $`2Kx`$, and the probability is continuous there by null boundary for the random translate. Choose small open patches with null boundaries in the finite independent product and use a union bound. This argument needs no joint assertion for several offsets of the same step.

**Step 3 [2, INPUT_GRID_MEAN].** By the [outside first moment](../../archive/legacy/grid-remainder/moment.md#1-setup), given this centered patch the remaining $`2\epsilon N`$ labels have limiting hit probability at radius $`1/N`$ at most $`4\epsilon`$, electing internally. They satisfy the outside condition by (1). Hence $`\liminf\int F>0`$ by taking a fixed small $`\epsilon`$ and arguing along a putative vanishing subsequence. Affine Scale Cut with $`S=\varnothing`$ implies $`m>1`$. Thus $`\limsup 2|G|/N\le2-m<1`$ and in particular the [common-start bound](../../archive/legacy/uniform-turnover/transfer.md#1-a-common-comparison) gives $`\liminf\int F\ge p_*>0`$ absolutely. Applying that cut again gives $`m\ge1+\delta(p_*)`$.

**Step 4 [3, THM_AFFINE_SCALE_CUT].** Also take the weak limits of the *raw* size measures for $`G,W`$ at scale $`B`$. Choose $`J_N\to\infty`$ so slowly that the two bands $`[B/J_N^2,B/J_N]`$ and $`[J_N B,J_N^2B]`$ have $`o(N)`$ speeds and the mass and raw size of each exterior tail converge to their respective atoms. This follows by choosing increasing fixed cutoffs with continuity endpoints and diagonalizing. If $`r<1`$, Step 11 of Affine Scale Cut at the upper band shows that $`V\cap[1,J_NB]`$ still almost covers. The case $`r=1`$ requires $`m=2`$, hence $`|G|=o(N)`$. At this cut $`S`$ has mass at most $`1+o(1)`$ and $`\int HF`$ is bounded below absolutely as explained next. This contradicts Step 2 of Affine Scale Cut at $`M(X)\to1`$. Thus $`r<1`$ and the restriction always works. Winners below an upper cutoff do not change. Use the restricted lists henceforth. They have no escaping upper tail of positive raw proportion.

**Step 5 [THM_W22B_UNIFORM_GAP].** At either cut if $`|G|/N`$ is sufficiently small and $`M(S)\le1+o(1)`$, the asserted absolute bound on $`\int HF`$ follows from [Uniform Gap Step 3](THM_W22B_UNIFORM_GAP.md). Indeed a count with the winner masks on $`S`$, of mean at most $`1+o(1)`$, cannot be positive with probability tending to one. Otherwise it converges to one in probability, contrary to the single-change argument there, which uses only the retained masks, mean tending to one and $`N\to\infty`$. This gives a uniform positive lower bound by contradiction over sequences. A raw $`S`$ hit on $`F`$ gives a winner in $`S`$ as all competitors from $`W`$ with smaller speed are in $`S`$. In general

```math
\int HF\ge (1-M(S))\int F-o(1)
```

by [Affine Pairs](THM_AFFINE_PAIRS.md) with the approximable $`F`$. At the lower cut $`M(S)\to s\le m/2\le1`$. If $`s`$ is close to one, $`2|G|/N\le2-m+o(1)\le2-2s+o(1)`$, so the first bound applies. Otherwise the second and Step 3 apply. Thus at this cut $`\int HF`$ is bounded below absolutely. Step 2 of Affine Scale Cut gives $`\mu\ge1+c_0`$ for an absolute $`c_0>0`$.

**Step 6 [2–5].** We construct a stationary process of intervals of mean total length $`\mu`$, with product upper bound on marked pairs, covering on an invariant event of probability $`a\ge1-s`$. Write $`S=\{v\in W:v<B/J_N^2\}`$, $`X=\{v\in W:v>B/J_N\}`$ after the upper restriction. Use units $`1/(NB)`$ and record each retained center $`c`$ in $`X`$ at $`NB(c-t)`$ with length mark $`d=2B/v`$. The length-weighted intensity measures on $`(0,\infty)`$ tend to a tight measure $`d\,\lambda(dd)`$ of mass $`\mu`$ by Step 4. Here use the bit $`H(t)`$ that no **retained** $`S`$ interval covers $`t`$. This still has the same boundary bound as the raw miss bit.

**Step 7 [2–3,6].** Fix $`T\ge1`$ and $`\epsilon>0`$. From the restricted $`G`$ take the finite pieces in Step 2 with $`v\le C' B`$, allowing $`3\epsilon N`$ exceptions by raw tightness. Each positive piece now has $`g N=O(B)`$ by spacing. Condition on the centered patch in Step 2 at $`K=1+TC'`$. Then at a time shifted by $`z/(NB)`$, $`|z|\le T`$, the limiting probability of a hit from $`G`$ is at most $`7\epsilon`$. Indeed a hit of a finite piece implies a hit at the enlarged radius at the original time. For the exceptions apply Step 3 at the shifted time. The patch translated back to that time is still a centered test, by real shear of parameter $`-zNg/B`$ on each lattice, bounded and converging on extraction. This works at each fixed $`z`$, also under integration over $`z`$ by bounded convergence for upper limits.

**Step 8 [4–7, THM_AFFINE_PAIRS].** After conditioning, recenter by uniform $`z\in[-T,T]`$, keeping the bit $`H(t)`$ recorded before recentering. At the new origin the unconditional first and ordered distinct-point second moments of the marked process converge on bounded rectangles with length bounded away from zero and infinity to

```math
dx\,\lambda(dd),\qquad dx\,dx'\,\lambda(dd)\lambda(dd')
```

at continuity endpoints. Here unconditional means under this sampling, without restricting to $`H=1`$. Indeed these are precisely the affine pair tests for $`X`$ against the translated patch, since on each rectangle the corresponding intervals in $`N(vt-n)`$ are bounded. The probability that $`H=1`$ has lower limit at least $`1-s`$ by the conditional first moment for $`S`$. It is unchanged up to $`o(1)`$ by recentering because $`S`$ is slow. Moreover the first moment with $`H`$ inserted is the first moment above times the probability of $`H=1`$, up to $`o(1)`$. Use (2) of Affine Scale Cut with the translated patch, subdividing bounded windows and rescaling its interval bound by any fixed constant in Steps 4–8. The argument for (2) only uses scale separation, with no coverage hypothesis. These comparisons hold for each fixed $`z`$ and pass through averaging by the unconditional enclosing second moment and the fixed positive patch probability.

**Step 9 [8].** Extract in the vague topology jointly with the bit. Local tightness follows from the first moments on compact rectangles. First moments persist by bounded second moments and the factorial upper bound persists by truncation of nonnegative tests. At the origin the event $`H=1`$ without coverage by $`X`$ costs at most $`7\epsilon`$ in the limit. Indeed the finite unconditioned miss and middle-band errors tend to zero even after division by the fixed patch probability. A lost center covering the point is covered by the smaller winning label. For length marks outside any compact truncation, the expected number covering zero is at most the omitted mass in the limit by the first moment for those labels, using the fixed error window $`[-1,1]`$. Hence truncate before passage, then exhaust the marks. Window boundaries have zero probability by the first moment.

**Step 10 [9].** Now take $`T\to\infty,\epsilon\to0`$ and extract once more. First moments with and without the bit, the pair upper bound and tightness of the covered length persist by exactly the same compact truncations. The law is stationary with unchanged bit, since recentering uniformly on $`[-T,T]`$ costs at most $`|h|/T`$ in total variation under each translation $`h`$ of the configuration keeping the bit fixed. On $`H=1`$ it covers the origin almost surely. This proves Step 6 with $`a=\Pr(H=1)\ge1-s`$.

**Step 11 [10, THM_VARIABLE_PALM].** Condition on $`H=1`$, so the intensity is unchanged and the factorial upper bound is product divided by $`a`$. Here $`a>0`$ since $`\mu>1`$ and $`m\le2`$. Apply [Variable Palm Steps 2,4–7](THM_VARIABLE_PALM.md), clipping lengths to total $`b=a`$. For clarity, truncate marks to a compact interval losing $`o(1)`$ length and hence at most $`o(1)`$ coverage. The core cost tends to at most $`\mu-b`$, the exposed-end cost vanishes by Cauchy and the expanded-count second moment, and the only pair charge is multiplied by $`1/a`$. More explicitly at expansion $`1<u<L<2`$, these bounds before averaging are $`u(\mu-b)`$ for the cores and $`u^2 b^2/(2a)`$ for pairs. Integrating against $`du/u^3`$ controls the ends at fixed $`L`$ before sending $`L\downarrow1`$. Thus

```math
1\le\mu-b+b^2/(2a)=\mu-a/2.
```

In particular $`m\ge3/2+s/2+r`$.

**Step 12 [10–11].** The gap above $`3/2`$ is absolute. Otherwise take the unconditioned processes of Step 10 for examples with $`m\downarrow3/2`$. Then $`s,r\to0`$, $`a\to1`$, $`\mu\to3/2`$. They have product-bounded pairs and vanishing uncovered probability, contradicting the stationary assertion of Variable Palm Step 1. This proves (2).
