# THM_DILATION_RENEWAL

[THM_DILATION_RENEWAL](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_DILATION_RENEWAL]. Fix $`0<\epsilon<1/10`$, polynomial scales

```math
h\ge1,\quad Y=Nh,\quad N^\epsilon\le A\le W,\quad W^2,hW\le N^{1-\epsilon},
  \qquad M=W/A,\quad T=N/M,\quad \sigma=1/(TA^2).
```

Use subpower comparisons $`\lesssim,\gtrsim,\asymp_*`$ and limiting base-$`N`$ exponents $`[\cdot]`$. A sample on $`V\subset[Y/2,Y]`$, at most $`N`$ distinct integers, at parameters $`W,A`$ means a set of measure $`\gtrsim\sigma`$ with $`\gtrsim T`$ hits $`|vt-n|\lesssim1/W`$ surviving deletion of all hits at one most populated center. Take $`D\ge1,\ D\lesssim\sqrt W,\ S=W/D`$ and $`0<\tau<\epsilon/10`$.

Step 2 [uses Step 1, OBJ_TRANSVERSE_SPECTRUM]. On any comparison list in $`[Y/2,Y]`$ define $`R(y;L)`$ as in Transverse Spectrum Step 1 with cutoff $`\tau`$, common coefficients and smooth profile. The list, coefficients and profile are fixed per $`N`$. Let

```math
\Phi(y)=\sup_{L\asymp_* S}|R(y;L)|,
```

over any fixed finite family of scales with a common subpower allowance, allowing different maximizers per point. We can enlarge this finite family by retaining all actual scales in use. Suppose $`V`$ has no translated arithmetic progression of length $`\lesssim N`$ containing $`\gtrsim N`$ labels on any subsequence.

Step 3 [uses Steps 1–2]. Suppose a measurable set $`E`$ satisfies the count condition of Step 1, with no lower bound on its measure. Let $`\mathcal D`$ be any set of positive integers $`d\asymp_*D`$ with all prime factors $`\lesssim1`$. If

```math
\int_E\sum_{d\in\mathcal D}\Phi(dt)\,dt\gtrsim\sigma A, \tag{1}
```

then $`V`$ admits a sample at $`W',A'`$ with

```math
W'\lesssim W,\qquad A'\asymp_* A,\qquad W'/A'\lesssim S.
```

In particular, a small-prime **divisor** of the tested multiplier suffices. The comparison residual at scale $`S`$ uses unrestricted harmonics.

Step 4 [uses THM_TRANSVERSE_SPECTRUM Steps 4–5, THM_LIFT_TAIL]. Uniformly for $`1\lesssim Q\lesssim D`$ and any separated sample at resolution $`YSQ`$, the number of points with $`\sum_{a\asymp_* Q}\Phi(ay)\gtrsim1`$ is $`\lesssim h(SQ)^2`$. At resolution $`YS`$ the number with $`\Phi(y)\gtrsim1/L_0`$ is $`\lesssim h S^2 L_0^2`$ for $`1\lesssim L_0\lesssim D`$. Indeed for the full sums use the absolute multiplier bound after merging products by divisors, with $`W^2/N`$ saving a power. For the omissions use [Reduction (4)](../../archive/legacy/product-residuals/reduction.md#2-central-envelopes-and-single-rows) at scales $`SQ`$ and $`S`$ with perturbations by one cell. Its proof works for all $`a\asymp_*Q`$ since $`\sum_{g\mid a,\ a\lesssim D}1/a\lesssim1/g`$ at fixed $`g`$, and the lifted reduced fractions are disjoint at these widths by Step 1. These envelopes are simultaneous over all scales allowed in Step 2. The corresponding measures are $`\lesssim SQ/N`$ and $`\lesssim SL_0^2/N`$. Also

```math
|\{\Phi\gtrsim C\}|\lesssim S/(NC^3)
  \qquad (C\gtrsim1).
```

Indeed for $`C`$ of positive exponent use Step 4 of Transverse Spectrum at the actual selected scale, then the raw tail with common enlarged widths.

Step 5 [uses Steps 1–4, THM_LIFT_TAIL]. Under (1) minimize $`[W]`$ over subsequences with the same $`[A]`$, $`\Phi,S,V,h`$ and with (1) at $`D=W/S`$, allowing subpower slack in the power conditions and $`D\gtrsim1`$. This minimum exists by diagonal selection with successive tolerances on all losses. We can finish either by finding the desired sample directly or by excluding $`D/A`$ of positive exponent at this minimum and using Step 7. Throughout $`|E|\lesssim\sigma`$ by the raw tail.

Step 6 [uses Steps 4–5]. Consider any measurable marks $`t\in E`$, $`p\sim P`$ positive integers with prime factors $`\lesssim1`$, $`1\lesssim P\lesssim D`$, $`pt`$ in a common set $`Z`$ of measure $`\lesssim W/(NP C^3)`$ for some $`1\lesssim C\lesssim S`$, with integrated count

```math
I\gtrsim\sigma A/C. \tag{2}
```

We may suppose $`L=A/C\lesssim P`$ by the count bound. We first pass to $`\gtrsim T`$ distinct centers in the original rows, retaining (2). Use [Spectral Renewal](THM_SPECTRAL_RENEWAL.md) Steps 5–7 with $`\mu=NP/W`$. A dyadic surviving multiplicity $`b\gtrsim T`$ costs $`\lesssim P\sigma/T`$ integrated count, negligible since $`P C\lesssim W`$ and $`M^2/N`$ saves a power. At $`T/b`$ growing by a power the shorter list of denominators gives, as in Step 7 there,

```math
P(T/b)^2 I \lesssim |Z|(\mu/b^2)^2+|Z|^{1/3}(\mu/b^2)^{4/3}
  \lesssim \mu/(C b^{8/3}).
```

Here $`I`$ denotes the retained count on one band giving (2). Since $`\mu=P T^2\sigma A`$, we have $`b\lesssim1`$ as claimed.

Step 7 [uses THM_TERMINAL_FLOW, Steps 4–6]. Now Terminal Flow at comparison excess $`C`$ gives $`L\gtrsim1`$, $`R_*=P/L\gtrsim1`$, $`T R_*\lesssim N`$ and a sample at $`W'=W/R_*`$ and the same excess exponent. This uses its first case $`hW\le N^{1-\epsilon+o(1)}`$ with smaller slack. If $`P\asymp_*D`$ this already proves Step 3 since $`W'/A=W/(PC)\lesssim S`$. Cap $`A`$ at $`W'`$ if needed at subpower cost. Thus if the terms with $`\Phi(dt)\ge1`$ carry (1), dyadic selection of $`P\asymp_*D`$ and $`C`$ by Step 4 finishes. Otherwise retain the terms below one. They force $`D\gtrsim A`$. If $`D\asymp_* A`$ they also give $`|E|\gtrsim\sigma`$ and Step 3. Assume $`D/A`$ grows by a fixed power.

Step 8 [uses THM_SMOOTH_SPECTRUM Steps 3–5, Steps 4,7]. On the retained small terms perform the first sparse-prefix selection in Smooth Spectrum, with the products now being $`d`$, their amplitudes $`\Phi(dt)`$. The same polynomial bounds and subpower branching give marks with $`C=1`$ satisfying (2) and

```math
\sum_{a\asymp_* D/P}\Phi(apt)\gtrsim1. \tag{3}
```

Here the $`a`$ used are the **actual continuations** with prime factors $`\lesssim1`$. Form the common set $`Z`$ of $`y=pt`$ satisfying (3) with all such $`a`$. It has measure $`\lesssim W/(NP)`$ by Step 4.

Step 9 [uses THM_SPECTRAL_RENEWAL Steps 8–9, Steps 5–8]. We show $`P\asymp_* A`$. The inverse construction for the marks in Step 8 is exactly Spectral Renewal Step 8 after Step 6 above. On measure $`\gtrsim\sigma/R_*`$ of $`z`$ with $`\gtrsim T R_*`$ distinct centers at width $`\lesssim R_*/W`$, $`R_*=P/A`$, it supplies $`\gtrsim A`$ different $`e\asymp_* A`$ with $`y=ez\bmod1\in Z`$ and each $`e`$ dividing some $`p`$. This follows by selecting one inverse per $`y`$ and integrating as in its Step 9. Thus for each such $`e`$ we have (3) with $`pt=ez`$. The products $`ea`$ are subpower-smooth, of size $`\asymp_* D/R_*`$, and cost at most their divisor counts in merging. We obtain (1) again at $`W'=W/R_*`$ and $`D'=D/R_*`$ with the **same** function $`\Phi`$, since $`W'/D'=S`$. The new inequalities hold since $`D'\gtrsim A`$ and $`(D')^2\lesssim W'`$. By Step 5, $`R_*\lesssim1`$, as claimed.

Step 10 [uses THM_RAW_COLLAPSE, THM_ROUGH_TRANSFER Steps 3–5, Steps 6,8–9]. At $`P\asymp_* A`$ the integrated count in (2) gives $`\gtrsim\sigma`$ original times. Write $`Q=D/P\asymp_* M/S`$. Select $`\gtrsim\sigma A`$ integrated marks with $`\gtrsim L_0`$ different actual $`a\asymp_* Q`$ per mark satisfying $`\Phi(apt)\gtrsim1/L_0`$, for a common $`1\le L_0\lesssim Q`$. Indeed take a dyadic band in (3), retaining terms of size $`\le1`$ from the original selection. Step 4 confines $`pt`$ to $`\lesssim K=hM^2`$ cells at resolution $`YM`$. By Rough Transfer Steps 3–5 obtain $`\asymp_* K`$ spaced such images with a power saving in the assignment ratio. Their assignment argument stops at the translated progression excluded by Step 2 and needs no minimality of raw samples.

Step 11 [uses THM_DENSE_GRAPH_INPUT, Steps 4,10]. At each such image $`y`$, the $`L_0`$ labels $`a`$ send it into $`\lesssim h S^2 L_0^2`$ cells at resolution $`YS`$. Apply Dense Graph with multiplier $`Q`$, $`N'=NQ/M,\ h'=h M^2/Q^2`$. Then $`h'\asymp_* h S^2`$ grows by a power, $`Q^3/N'=Q^2 M/N\lesssim W^2/N`$ saves a power using $`D^2\lesssim W`$, and $`N'h'Q=YM`$. Thus $`L_0\lesssim1`$. Each of the marks from Step 10 now yields an actual $`d=pa\asymp_*D`$ with $`\Phi(dt)\gtrsim1`$ at subpower threshold. Merging repeated products costs subpowers. By Step 4 these are marks of Step 6 at $`P\asymp_* D,\ C=1`$. Step 7 proves Step 3.
