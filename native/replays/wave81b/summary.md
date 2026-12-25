# Wave 81B · Polynomial-height almost covers

**The unrestricted supercritical question remains open.** The proposed proofs give a single-grid reduction in two regimes and an explicit obstruction outside them. All three theorems and the barrier are AUDITED. The pre-existing inputs on these proof paths have verified support.

## What collapses

Take polynomial-height lists of distinct positive integers, N = k+1 and a subsequence with vanishing miss at 1/N and effective mass at least 1.504 + ξ for fixed ξ > 0. The conclusions below also apply without that mass lower bound.

- **A box and translated progressions.** Split the list into R, A and X. R is a selection from a fixed-rank centered integer box of volume O(N), rank at least two, all sides growing, with polynomial steps and injectivity after enlarging each side by N^ε. The normalized index directions of R and their negatives omit an open patch, as happens for a positive orthant. A can be covered up to each fixed relative loss by boundedly many translated O(N)-term progressions. X has additive energy o(N³). If R occupies at least a limiting quarter, A alone almost covers. For every T tending to infinity it supplies an almost-covering sublist on a single g[1,NT] of lower limiting relative size at least 211/400. Thus an empty A rules out this regime altogether. Steps 61–70 use primitive auxiliary speeds in the missing directions to control hits even after a time shift.
- **Arbitrary bounded ranks.** On extraction split V into a part G approximable to every fixed tolerance by boundedly many bounded-rank progressions of volume O(N), and a remainder X of energy o(N³). Write c for the limiting size of G divided by N and d for its internal ownership deficit divided by N. The same single-grid reduction holds throughout 1/2 ≤ c ≤ 94/125 + d. If the reduction fails, either G alone almost covers with c−d > 94/125 and a positive fraction on a centered O(N)-term grid, or G has positive limiting miss. In the latter case X carries original winning mass above one on one speed scale. Its total winning mass is at least 3/2 − q²/2, where q is the limiting hit probability of G. Only in this positive-miss branch, every tight subpart of mass x and hit probability y satisfies 4x−1 ≤ y². See Steps 46–60.

The Wave 78B ownership and omission bounds continue to hold on the supercritical subsequence. The cited quantile-spread conclusion requires the additional clearance bound L(V) ≤ 1/N.

## What the grid theorem detects

At width D/W delete one most populated rational center. A fixed positive fraction of labels surviving on measure comparable to 1/(NW²) forces a rank-two box of volume O(N) with injectivity through a fixed multiple of W. Labels often surviving there belong to G up to o(N). With both sides growing, power enlargement and a complement of translated-tight A and energy-sparse X as above, avoiding reduction at a quarter requires positive lower density in every open patch of signed directions. Steps 3–19 prove this fixed-factor inverse statement and its converse for polynomial heights.

The diluted family in Steps 20–22 reaches the return threshold up to subpowers with limiting lower effective mass at least 5/3 and energy o(N³). It defeats a constant-density inference from that weaker sample. The hybrid family in Step 70 has effective mass tending to 3/2 + 1/(2ζ(3)) and positive lower miss. Neither is a vanishing-miss witness.

Steps 23–45 apply Grid Input, its strip criterion and Prime Projection. They also give a separate proof of the additive cylinder conclusion by forcing a divisor in the Fourier multiplier before projection. In the square-root parameter range without a rank-two box even up to subpowers, for each fixed band and scale pair W,A all samples persist on one sublist of energy at most N^(3−δ). The prime records can be required there. OPEN_W81B_POWER_SPARSE_SAMPLE asks whether such a sample exists. Vanishing miss alone has not been shown to force a sample.

## Downstream assurance at cd2faa90

| Claim | Recorded status | Transitive ancestors | Assurance |
|---|---|---:|---|
| THM_GRID_INPUT | AUDITED | 7 | Unconditional |
| THM_GRID_STRIPS | AUDITED | 8 | Unconditional |
| THM_PRIME_NORMAL_SAMPLE | AUDITED | 14 | Unconditional |
| THM_PRIME_PROJECTION | DOUBLE_AUDITED | 15 | Unconditional |
| THM_ADDITIVE_CYLINDER | DOUBLE_AUDITED | 37 | Conditional |

The shortest blocker is THM_ADDITIVE_CYLINDER → THM_LOW_HITS_INPUT. Four further DRAFT_MAIN_REPO inputs occur through THM_PRIME_DESCENT and THM_TRANSVERSE_SPECTRUM. They are THM_DIGIT_GRAPHS_INPUT, THM_PAIRED_PEAKS_INPUT, THM_TAGGED_ENDPOINT_INPUT and THM_PRODUCT_PATH_INPUT. The separate argument changes no existing status.

## Replay

The two deltas contain five new claim cards including one open bridge, four definitions and two example families. The verifier uses the shared oracle and exact integer and rational arithmetic. It tests finite instances of the geometry, projected centers, divisor identities, interval sweeps, auxiliary speeds and both examples. The consecutive grids V=[N−1] have P=0 and violate the tight-subpart inequality at x=y=1 in the limit. This regression checks its scope.
