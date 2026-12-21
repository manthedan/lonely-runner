# THM_CP_GAPS

[THM_CP_GAPS](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses THM_CP_COMPLETION].** Write $`\nu`$ for the infimum of limsup gaps of deterministic unit-density sequences with Poisson pair correlations as in [Poisson Gaps](../../archive/legacy/poisson-gaps/README.md). Let $`X`$ be a stationary simple point process on $`\mathbb R`$ of finite intensity $`m`$ with no empty unit window in probability, i.e. $`\Pr(X(0,1)=0)=0`$. Write $`D=m^2 dx\,dy-\alpha^{(2)}`$ for its ordered factorial deficit. Then

```math
\nu=\inf_{D=0} m=\min_{D\ \mathrm{CP}}m,
```

where CP means [complete positivity](THM_CP_COMPLETION.md) on bounded cells. In particular the weaker restriction $`D\ge0`$ in OBJ_MU_STAR_G2 gives $`\mu_*\le\nu\le19/12`$. No equality of $`\mu_*`$ and $`\nu`$ is asserted.

**Step 2 [uses Poisson Gaps algorithm §§1–3].** Suppose $`D=0`$. Multiply coordinates by $`m`$ to get unit intensity and gaps at most $`m`$ almost surely, the latter by testing all rational translates of the unit interval before dilation. If $`m\ge2`$ use [the known upper construction](../../archive/legacy/poisson-gaps/upper.md). Otherwise use $`q\to\infty`$ and $`k=\lfloor qm\rfloor+1\le2q`$. Counts in $`2q^2`$ consecutive cells of length $`1/q`$ have means and raw second moments exactly as in [the word test](../../archive/legacy/poisson-gaps/algorithm.md). No run of $`k`$ cells is empty. The capping and reweighting in §1 apply verbatim since $`\mathbb E\max_i X_i^2\le 4q^2`$, and the word test therefore passes. By (2) there, $`\nu\le m`$. No ergodic assumption is needed. If $`D`$ is CP, use independent additions from THM_CP_COMPLETION, which preserve coverage, then let their intensity decrease to zero.


**Step 3 [uses same algorithm §§2–3].** Conversely stationarize the construction at the first feasible $`k=k_q`$. Use its notation $`L=q^2`$, $`\rho=1/q+1/(8L)+2/L`$. On all of $`\mathbb Z`$ partition into blocks of $`L`$ sites with uniform shift modulo $`L`$. Independently per block use one or four marks as in §3. Start a fresh corrected word at each distinct marked site and truncate it before the next start, adding the marks themselves. Formula (3) there holds conditional on the block shift by the same covariance computation, and the resulting counts are stationary on $`\mathbb Z`$. Place uniform independent points inside each unit cell given its counts, then add an independent uniform phase. This gives stationary intensity $`\rho`$ and ordered factorial measure $`\rho^2 dx\,dy`$, by (3) both within and between cells. Every gap is strictly below $`k_q+1`$ almost surely. Divide locations by $`k_q+1`$. The new intensity $`(k_q+1)\rho`$ tends to $`\nu`$ by the two-sided word bounds. Hence the infimum with equality is $`\nu`$.

**Step 4 [uses 1–3].** Extract a local weak limit along these latter processes. Bounded first moments on compact sets ensure tightness by imposing successively larger bounds on the numbers of points in $`[-j,j]`$ for integer $`j`$, with summable error probabilities. It is stationary, has intensity $`\nu`$, is simple and has CP deficit by THM_CP_COMPLETION. Its hit probability in $`(0,1)`$ is one since its endpoint probabilities are zero. This proves the minimum in Step 1. It leaves open whether an optimizer with $`D=0`$ exists.

**Step 5 [uses THM_CP_COMPLETION, scale-mass].** As in [the narrow-range application](../../archive/legacy/poisson-gaps/applications.md#a-narrow-range-of-speeds), let $`|V_N|\le N`$, $`V_N\subset[B,CB]`$ for a fixed $`C`$, with uncovered measure at radius $`1/N`$ tending to zero. Suppose that for every fixed $`R`$ only $`o_R(N^2)`$ pairs have $`\max(v,w)/\gcd(v,w)\le RN`$. Let $`S`$ be the number of distinct centers. Then

```math
\liminf\frac{2S}{NB}\ge\nu.
```

In particular this implies the full deterministic gap threshold even though only a vanishing missed fraction is assumed. When $`\max V_N/\min V_N\to1`$ take $`B=\min V_N`$ to get $`\liminf 2k_{\mathrm{eff}}/N\ge\nu`$.

**Step 6 [uses 5].** Scale the circle to circumference $`S`$ and randomize its origin uniformly. Lift the distinct centers periodically to a stationary process of intensity one. We have $`S\asymp NB\to\infty`$ by the length bound. Its ordered factorial measures converge vaguely to product by [the marked displacement estimate](../../archive/legacy/scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) applied exactly as for (5) in the narrow-range application, including intervals open at zero. Indeed each forward difference contributes Lebesgue measure in the first location divided by $`S`$. Pass to a subsequence with $`2S/(NB)\to d`$. Extract a limit as in Step 4. Each fixed centered window of length $`d+\epsilon`$ is nonempty with probability tending to one by coverage, since every interval length is at most $`2S/(NB)`$. Taking $`\epsilon\downarrow0`$ and using null endpoints gives unit hit probability at length $`d`$. Divide coordinates by $`d`$ and apply Step 1, preserving CP by change of variables. Finally the total unscaled retained length lies between $`2S/(N\max V_N)`$ and $`2S/(N\min V_N)`$, giving the last assertion.
