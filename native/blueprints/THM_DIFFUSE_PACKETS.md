# The complete records on diffuse speeds

[THM_DIFFUSE_PACKETS](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_CLOCK_RECORD, THM_PACKET_PAIRS].** Use [Joint records](THM_PACKET_PAIRS.md) on a list $`D`$ with

```math
\sup_{B>0}|D\cap[B,2B]|=o(N).
```

In any joint limit the packets of $`D`$ form a Poisson random measure of their actual intensity $`\kappa`$, independent of all the centered frames $`\mathcal L`$. At a single center one keeps the whole ordered record. This permits dependence between its letters. The list is sparse in translated progressions: among the positive terms of a progression of length $`\le CN`$ and step $`g`$, at most $`\delta N+1`$ are below $`\delta Ng`$. The rest lie in a bounded number of dyadic intervals since the ratio of extreme terms there is at most $`1+C/\delta`$.

**Step 2 [uses THM_ADELIC_ATLAS].** Include finitely many frames, of scales $`Ng`$. Divide $`D`$ in increasing order into $`k`$ parts of size at most $`\lceil N/k\rceil`$. At every cut and every frame scale remove the speeds within a factor $`L_N`$ on either side, with $`L_N\to\infty`$ sufficiently slowly that this costs $`o(N)`$ labels for fixed $`k`$. For a cut take the last speed of the lower part. Split also at the frame scales. On extraction the remaining consecutive blocks $`D_i`$ are separated by ratios tending to infinity, and each lies entirely above or below each frame scale by such a ratio. Include their membership in the colors.

On each fixed gate, discarded letters disappear in probability by their raw mean. No packet meets two blocks in the limit. Such an occurrence would give a letter from the slower block with real error tending to zero, since two real errors at a center are proportional to their speeds. The expected number of letters with absolute error $`\le\epsilon`$ in the gate of denominator $`d`$ is at most $`2d\epsilon`$. Consequently the intensities of the blocks sum to $`\kappa`$ after dropping auxiliary colors.

**Step 3 [uses THM_SPARSE_POSTERIOR Step 5].** The frames faster than block $`i`$ are independent of the packets through that block jointly with the slower frames. To see this, take the fastest class among those frames, grouping scales with finite positive limiting ratios after extraction. Let $`B`$ be one scale there and shift time by $`s/(NB)`$. In the limit this shears each frame of this class by $`s\lim Ng/B`$ and fixes the slower data. Indeed a bounded observation on packet windows with continuous tests is stable by their small real changes, the first-moment boundary estimate and tightness. Their equal-center relations and finite residues are preserved. One may always work on a multiple of the finitely many periods in use.

The product Haar law of the fastest frames is ergodic for this flow. Use the ordinary case of [Sparse Posterior Step 5](THM_SPARSE_POSTERIOR.md), conjugating the positive multiples of the shear by real diagonals in the respective factors. Thus it factors off from the fixed data by disintegration. Repeat until all faster frames are removed.

**Step 4 [uses LEM_ADELIC_PREFIX, THM_AFFINE_SCALE_CUT].** For a bounded score $`f`$ on a fixed gate, the first moment on block $`i`$ is unchanged given all preceding packets and all the frames. By Step 3 test just earlier packets and slower frames. Use bounded continuous cylinder tests of these data, giving a bounded multiplier $`H_N`$. If $`B`$ bounds their speeds and frame scales, with $`\min D_i/B\to\infty`$, the multiplier is stable in $`L^1`$ at every shift $`o(1/(NB))`$, by the same boundary argument. Empty test families use the unconditional assertion.

Here are details for the extension to scores. Reduce by [Prefix Steps 2–4](LEM_ADELIC_PREFIX.md) to a rank test at $`v`$ with error interval $`I_v\subset[-K,K]`$, in time $`t'=dt`$ with $`d`$ fixed. Suppress the index $`i`$. As in [Atlas Step 7](THM_ADELIC_ATLAS.md), delete the negligible internal-length parts of this block before taking prefixes. At fixed $`T>2K`$ average each individual label term, multiplied by $`H_N`$, over shifts $`y/(Nv)`$ in $`t'`$ with $`|y|\le T`$. Inside the expectation the multiplier may then be replaced by its value at the original point with $`o(1)`$ total error. Indeed use [Scale Cut Step 5](THM_AFFINE_SCALE_CUT.md), smoothing on an intermediate length and bounding the centered maximal function in $`L^2`$. The majorant for the sum of the original absolute terms has bounded second moment since it is at most the enclosing distinct count times the rank bound.

**Step 5 [uses 4, INPUT_MARKED_PAIRS].** The resulting averaged sum without the multiplier has the original mean and variance $`O(1/T)+o_N(1)`$. The kernel at scaled error $`z`$ is

```math
(2T)^{-1}\int_{-T}^T1_{I_v}(z+y)\,dy.
```

Distinct-center products cancel the squared mean up to $`o(1)`$ by the unconditional prefix pair calculation, with the two shifts fixed first, then integrated by bounded convergence using the enclosing second moment at radius $`K+T`$. At one center the sum of kernels is $`O(1/T)`$ by the rank bound and their total expected sum is $`O(1)`$. This proves the variance estimate. Cauchy and then $`T\to\infty`$ prove the assertion of Step 4. Uniform integrability and bounded cylinder approximation give it on the limiting sigma fields.

**Step 6 [uses 1–5].** For nonnegative bounded $`f`$ on a common gate put $`b_i=\kappa_i(1-e^{-f})`$, $`u_i=\kappa_i\{\text{meets gate}\}`$ for the respective intensities. We have $`u_i\le 2Rd/k`$ and $`\sum_i u_i\le2Rd`$. For the block packet count $`C_i`$,

```math
0\le e^{-X_f^i}-1+X_{1-e^{-f}}^i\le (C_i)_2/2
```

by the two union bounds. Its expected upper bound is $`u_i^2/2`$ by the unconditional pair formula. Against any frame test bounded by one peel off the blocks in reverse order using Step 4. The Laplace functional times this test differs from $`\prod_i(1-b_i)`$ times its mean by at most $`\sum_i u_i^2/2`$ for large $`k`$. As $`k\to\infty`$ the product tends to $`\exp[-\kappa(1-e^{-f})]`$. This identifies the joint law by increasing the gates and frame systems.
