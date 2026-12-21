# THM_SPARSE_MEDIAN

[THM_SPARSE_MEDIAN](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses THM_AFFINE_MEDIAN, OBJ_SPARSE_CLOCK]. Suppose $`V`$ is an almost cover by at most $`N`$ distinct positive integers, with $`o_C(N)`$ labels on every centered grid $`g[CN]`$ uniformly in $`g`$ for each fixed $`C`$. No height bound is imposed. Use winning mass in the original list, two divided by $`N`$ times the fraction of numerators assigned to that speed by least speed at the center. On a further subsequence of **every** subsequence there is a list $`X\subset V`$ with

```math
E_+(X)=o(N^3),\qquad m=\lim M(X)>1+c
```

for some absolute $`c>0`$, and raw mass tight in $`0<v/B<\infty`$ for one speed scale $`B`$. Thus a majority of the original labels lies on one speed scale even after removing any fixed number of bounded-rank progressions of volume $`O(N)`$. The scale also works for any ordinary median since more than $`N/2`$ labels have speeds in one fixed compact multiple of $`B`$.

Step 2 [uses THM_MEDIAN_EXCESS]. The construction provides a second list $`S`$ with speeds $`o(B)`$ uniformly, $`E_+(X\cup S)=o(N^3)`$, and mean winning count $`s`$. Write $`Y`$ for this count on $`S`$. At a uniform start let $`x`$ count original winning intervals on $`X`$ covering both the start and a deterministic displacement $`\tau=c_0/(NB)`$ later, using the same lift. Choose $`c_0`$ fixed so the limiting mean is $`h=m-\min(m-1,1/8)`$. In the limiting law at least one strict inequality holds:

```math
\mathbb E(x)_3>h^3,\qquad \mathbb E(x)_2Y>h^2s.
\tag{1}
```

Here the factorials are falling and strict excess survives fixed clipping. Both positions forced into the median scale now come from an additively sparse list.

Step 3 [uses THM_AFFINE_MEDIAN, THM_PROGRESSION_PARTS_INPUT]. Start with a split into a part tight in translated progressions of length $`O(N)`$ and a remainder sparse in all such progressions. This is the maximal limiting proportion construction of [Progressions §1](../../archive/legacy/progressions/README.md#1-separating-the-speeds) restricted to rank one. Use the scale $`B`$ of Affine Median and its upper cut in Steps 4–5. The retained list still almost covers, has the same winner masks, and has tight raw mass at finite $`v/B`$ (allowing zero). The vanishing-speed part of that remainder has winning mass $`\le1-c_1`$ for absolute $`c_1>0`$, since its finite positive-scale mass exceeds $`1+c_1`$. Make the lower cut as in Affine Median, dropping an intervening $`o(N)`$ labels at cost $`o(1)`$ without changing masks.

Step 4 [uses Step 3, THM_PROGRESSION_PARTS_INPUT]. Split the retained remainder into a list of energy $`o(N^3)`$ and a part tight on bounded-rank progressions of volume $`O(N)`$ by [Progressions §1](../../archive/legacy/progressions/README.md#1-separating-the-speeds). Let $`X,S`$ be the parts of that sparse list at the positive scale and at the vanishing scale. Call **all other retained labels** $`P`$. Thus $`s\le1-c_1`$ and $`P`$ is tight on bounded-rank progressions. Its raw hit bit is $`e`$, with limiting mean $`g`$. The probability $`1-g`$ is positive by [Progressions, Theorem 1](../../archive/legacy/progressions/README.md#results). Use joint limits and retain all centered intervals of width parameter one at winning centers on $`X,S`$. The limiting union of these and the $`P`$ hits covers at every fixed time under consideration, by the original election and the negligible deletion.

Step 5 [uses THM_ALL_COLORS, THM_PROGRESSION_PARTS_INPUT]. In time units $`1/(NB)`$, let $`e_j`$ denote the $`P`$ bits at any countable list of fixed displacements from the start. We have the conditional first and ordered distinct-center pair identities for $`X\cup S`$ given these bits, with arbitrary deterministic interval tests of bounded scaled error $`N(vt-n)`$, using the original masks. Indeed take arbitrarily accurate finite approximations of $`P`$ by the [merged presentations](../../archive/legacy/progressions/bases.md#1-presentations). Omit zero-density layers. Each positive layer has a bounded affine formula for $`v/B`$ on its fixed window: a fixed positive proportion has $`v/B`$ bounded, so the linear part in normalized horizontal coordinates is bounded by the shrinking mesh and the slab volume estimate. The constant part is then bounded as well. Pass to coefficient limits. Thus its hit decisions at those times are ordinary window tests with horizontal selections and bounded shifts, read from the full colors. Boundaries are null by ordinary vertical intensity, excluding the zero column.

Step 6 [uses Step 5]. The omitted labels cost arbitrarily little probability by the raw means at each of finitely many times. Uniform integrability of the sparse singles and pairs permits replacing these approximations in joint tests. Extend to the full countable conditioning by finite cylinders. For shifted sparse tests first restrict $`X`$ to compact speeds relative to $`B`$. Restore by tightness and the single and factorial pair identities at each shifted time, which give vanishing second moment for the omitted counts as the compact range increases. The slow count $`Y`$ is constant across every fixed displacement in the limiting law, since $`v/B=o(1)`$ there.

Step 7 [uses Steps 5–6]. Put $`H=1_{\{Y=0\}}`$ and $`a=\Pr(H=1,e=0)\ge(1-s)(1-g)>0`$. If $`x`$ is the count of Step 2 at **any** fixed nonnegative displacement (in these units) with mean $`h`$, then

```math
\mathbb E[x H(1-e)]=ha.
\tag{2}
```

For a compact restriction of $`X`$ use means of that restriction. Translate the whole test to the successive integer times $`i=1,\ldots,L`$. Write $`x_i,e_i`$ for the translated quantities. By stationarity and invariance of $`H`$, the centered expectation is bounded by the $`L^2`$ norm of

```math
L^{-1}\sum_{i=1}^L (1-e_i)(x_i-h).
```

Conditionally on all $`e_i`$ each covariance is zero except for the same winning interval recorded at both times, and that contribution is at most two. Indeed two shifted interval tests are just tests in bounded windows for fixed $`L`$. On the compact restriction each interval has bounded length, so the squared norm is $`O(1/L)`$. Let $`L\to\infty`$, then restore the compact restriction. This proves (2).

Step 8 [uses Step 7, THM_W22B_UNIFORM_GAP]. At displacement zero, coverage gives $`m\ge1`$. Now $`2|P|/N\le1+o(1)`$ since $`2|X|/N\ge m+o(1)`$. Hence $`1-g`$ has an **absolute** positive lower bound: otherwise along a diagonal the elected count on $`P`$ would tend to one in probability and in mean, excluded by [the single-change argument](THM_W22B_UNIFORM_GAP.md) Step 3 exactly as in Affine Median Step 5. Consequently $`a`$ is bounded below absolutely.

Step 9 [uses Steps 5–6, THM_MEDIAN_EXCESS]. Choose any $`0<u<m`$. By tightness one can lose mean $`u`$ in $`X`$ at a finite positive displacement $`b`$ as in Median Excess Step 2. With $`h=m-u`$, we claim

```math
\Pr(x=0,H=1,e=0)\le u^2/2. \tag{3}
```

Use mesh $`b/J`$, and record all integer mesh times in the limiting law. The bits $`e_i`$ form a stationary sequence. Let $`r_i`$ be the mean loss of initial $`X`$ intervals by step $`i\ge0`$, equal to mean arrivals since the start. Write $`d_i=r_i-r_{i-1}`$. Then $`r_0=0,\ r_J=u,\ d_i`$ are nonnegative decreasing, and $`d_1\to0`$ as $`J\to\infty`$. By Step 5 the conditional product mean of initial departures at step $`i`$ and arrivals present at step $`l`$ but absent at zero is $`d_i r_l`$ for every fixed $`i,l\ge1`$. The two tests are disjoint on one interval.

Step 10 [uses Step 9]. On $`e_0=0`$, let $`n(i)`$ be the first index $`l\ge i`$ with $`e_l=0`$. It is finite almost surely by recurrence. On the event of (3), the last initial $`X`$ interval departs at some step $`i\le J`$. At $`n(i)`$ there is an arrival by coverage. Thus the probability in (3) is at most

```math
\sum_{i=1}^J d_i\,\mathbb E[1_{\{e_0=0\}}r_{n(i)}].
```

The conditional product identity is used on countably many bit events, dropping $`H`$ in this upper bound. One may first restrict to finite $`n(i)`$ ranges before passing to the sum.

Step 11 [uses Step 10]. For any stationary binary bits,

```math
\mathbb E[1_{\{e_0=0\}}(n(i)-i)]
  \le\sum_{l\ge1}\pi_l\sum_{b=1}^{\min(l,i)}(l-b+1)
  \le i g,
```

where $`\pi_l`$ is the probability a run of $`l`$ ones begins at a specified place. Indeed on $`e_0=0`$ its age $`b`$ at step $`i`$ is at most $`i`$, and $`\sum l\pi_l\le g`$. Concavity gives $`r_{n(i)}\le r_i+d_i(n(i)-i)`$ and $`i d_i\le r_i`$. The expression in Step 10 is therefore at most $`\sum_i d_i r_i=(u^2+\sum_i d_i^2)/2`$. This gives (3).

Step 12 [uses Steps 7–11]. Equations (2)–(3) give $`(1-m+u)a\le u^2/2`$. Take $`u=a`$ by continuity if necessary. Thus $`m\ge1+a/2`$, proving Step 1.

Step 13 [uses Steps 5–7,9–12, THM_MEDIAN_EXCESS]. Take now $`u=\min(m-1,1/8)`$, $`y=Y+e`$, $`w=1-s-g\ge m-1`$. We have $`a\ge w`$, $`\mathbb E x=h`$, $`\mathbb E(x)_2=h^2`$, $`\mathbb E(x)_2e=h^2g`$, $`\mathbb E xy=h(s+g)`$ and $`\mathbb E[x1_{\{y=0\}}]=ha`$. These are exactly Median Excess (2). Its (3) holds by our stronger (3), independently of $`g`$. Thus Steps 8–10 there give (1).
