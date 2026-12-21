# Two finite applications

[Main results](README.md)

For $`n`$ points on a circle of circumference $`n`$, with $`n>G`$, [inequality (3)](lower.md#marking-the-endpoints) holds with cyclic gaps and all ordered pairs measured at positive forward distances. Indeed repeat the list on the line through many periods, apply (3), divide by the number of periods and let it tend to infinity. The boundary error involves only the end periods. The same proof works for any circumference greater than $`G`$.

## Cyclic perfect difference sets

For a cyclic perfect difference set of size $`k`$ in $`\mathbb Z/v`$ with $`v=k^2-k+1`$, **some cyclic step is larger than $`1.51k`$ whenever $`k\ge100000`$**. This gives explicit constants in the problem considered by [MathLab, Section 4.3](https://hexagonmath.org/pdf/2612.01079v1#page=20). We only need that every nonzero ordered difference occurs once.

Scale the points by $`1/k`$ on the circle of length $`v/k`$. Each distance $`j/k`$ for $`1\le j<v`$ appears once. Per point the left side of (3) is

```math
\frac1k\sum_{j=1}^{v-1}P(j/k)\ \le\ \int_0^G P+\frac{\operatorname{Var} P}{k}
```

by comparing to the integral on each grid interval. The total variation on the nonnegative axis, using $`P(0)=K(0)`$, is $`1521+2D(G-b)<5D/2`$. If all scaled steps were at most $`G`$, the right side per point would be $`D(1-1/k+1/k^2-b)`$. This contradicts the margin in (4) since $`7/(2k)<1/25000`$.

## A narrow range of speeds

Let $`V`$ consist of at most $`N`$ distinct positive integer speeds. At each center $`m/v`$ on the unit circle retain just the longest interval, belonging to the smallest speed there. Let $`S`$ be the number of distinct centers. Suppose along a sequence with $`N\to\infty`$,

```math
\#\{(v,w)\in V^2:\max(v,w)/\gcd(v,w)\le R N\}=o_R(N^2)
  \quad\text{for every fixed }R,\qquad V\subset[B,CB]
```

for fixed $`C`$ and $`B=B_N>0`$. If the intervals $`|vt-m|\le1/N`$ cover all but $`o(1)`$ of the unit circle, then

```math
\liminf\frac{2S}{NB}\ \ge\ 1.51003. \tag{5}
```

For example, if the largest to smallest speed ratio tends to one, the total retained length is at least $`1.51003-o(1)`$.

Indeed $`S\ge (1-o(1))NB/2`$ by the length bound, and $`S\le CNB`$. Also $`B`$ tends to infinity since there are at least $`(1-o(1))N/2`$ labels. Scale the circumference to $`S`$. These center sets have limiting unit pair density at positive distances. To see this, let $`\alpha_v`$ be the retained fraction at speed $`v`$, and apply [the marked estimate (6)](../scale-mass/#3-marked-pair-correlation-away-from-identical-centers) to count forward displacements $`x`$ in $`I/S`$ for any fixed bounded interval $`I\subset(0,\infty)`$. The test $`S^{-1}\mathbf1_{Sx\in I}`$ is allowed since all lengths $`2/(Nv)`$ are comparable to $`1/S`$ and the masks depend only on the numerator gcd. Rescaling the integral in (6) gives main term

```math
S^{-2}\sum_{v,w}vw\alpha_v\alpha_w\,|I|=|I|.
```

This also covers intervals open at zero. Apply the periodic form of (3) with any fixed $`G'\in[1.51,1.51003]`$ to obtain (4) with a positive lower bound at $`G'`$.

If $`2S/(NB)`$ stays below $`1.51003`$ by a fixed amount along a subsequence, choose $`G'`$ in this range strictly above that subsequence bound. A scaled gap $`g>G'`$ leaves at least $`g-2S/(NB)`$ uncovered, since the distance to the closest center on either side exceeds the largest radius in the middle of this gap. This is at least a fixed positive fraction of $`g-b`$. Summation contradicts almost covering, proving (5).
