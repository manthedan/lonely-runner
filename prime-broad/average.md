# Broad windows at a block of primes

[Results](README.md) · [A common center](shared.md) · [Projection](shifts.md)

## 1. Statement

Use the fixed horizontal box, bit $`r`$, vertical interval $`J`$ and numerator condition $`m\mid l`$ from [Theorem 2](README.md#2-the-support-condition). Include the observations $`\mathcal Z`$ from [the common-center lemma](shared.md#1-conditional-means) and form the centered bit

```math
\widetilde r_i=r_i-\mathbb E[r_i\mid\mathcal Z]
```

at each ordinary column $`i`$ of the layer in the box. Exclude the zero column as usual. For any dyadic $`P`$ take any subset $`\mathcal B_P`$ of the primes in $`[P,2P)`$ not dividing $`m`$. Let

```math
R_p=\sum_i \widetilde r_i 1_{\{z_i\in pJ,\ mp\mid l_i\}},
  \qquad z_i=N(v_N(j_i)t-l_i)
```

in the limiting law, with the finite integers read at the indicated levels. Write $`T_p`$ for the same count with weight one.

For a sparse test at width multiplied by $`p`$ write $`F_p`$ for its count, and similarly $`G_p`$ for another such test. Each comes from a fixed sparse list and a fixed test as in [Theorem 1](README.md#1-the-mixed-count), using the same label conditions for all primes. Thus the labels may vary with $`N`$, but only the dilation of the intervals changes with $`p`$. Let $`H_p`$ count a third sparse test at the **original** width on at most $`O(1/p)`$ mass of labels per $`N`$ in the limit. Its labels, test and containing election may all depend on $`p`$. Use any of the sparse lists as here, with all undilated intervals uniformly bounded. For a count $`X`$ write $`B_X=X-\mathbb E X`$. Work in joint extractions at each fixed block, as always passing to the limit in $`N`$ first.

**Lemma.** For a fixed $`\gamma>0`$ depending on dimension one has

```math
\begin{split}
\sum_{p\in\mathcal B_P}p^{-2}
|\mathbb E[R_p B_{F_p}B_{G_p}]| &\ll P^{-\gamma},\\
\sum_{p\in\mathcal B_P}p^{-1}
|\mathbb E[R_p B_{H_p}B_{G_p}]| &\ll P^{-\gamma}.
\end{split} \tag{4}
```

Constants may depend on the windows and the bound in $`O(1/p)`$. The first estimate uses the concentration of the centered bit across many columns in a common broad window. The second uses cancellation for arbitrary choices of the smaller lists, even if their hit records share many centers.

## 2. Column moments

We use

```math
\mathbb E T_p^2\ll1,\qquad
|\mathbb E[R_p R_q]|\ll 1/P\quad(p\ne q). \tag{5}
```

Indeed independent columns in the first estimate give $`O(1)`$ from the unmarked [position and residue law](../pair-incidence/positions.md) since the two windows of length $`O(P)`$ have numerator restrictions costing $`1/p`$ apiece. Independent columns in the second give zero by [conditional independence of two marks](../pair-incidence/README.md#2-conditional-independence).

In a nonzero layer, proportional extended columns coincide. The single intensity gives $`O(1)`$ for the first estimate and $`O(1/P)`$ for the second using the simultaneous divisibility by $`p,q`$. In the zero layer, write the columns as nonzero integer multiples $`i,j`$ of one primitive column. Use $`D=d+1\ge3`$ for the linear frame dimension. The expected number at given $`i,j`$ for the second estimate is at most

```math
C\frac{P}{\max(|i|,|j|)^D}
  \frac{(i,p)}p\frac{(j,q)}q. \tag{6}
```

Use [the linear intensity](../pair-incidence/fiber.md) over all nonzero columns with the simultaneous conditions on their last integer, enclosing the horizontal box in a centered box. Here $`(i,p)`$ denotes the positive gcd. Summing over $`\max(|i|,|j|)\asymp M`$ costs at most $`O(P M^{2-D}/(pq))`$ since $`\sum_{1\le i\le 2M}(i,p)\le4M`$. For the first estimate keep only the single divisibility factor $`(i,p)/p`$ in (6), giving $`O(P M^{2-D}/p)`$. The dyadic sums converge. This proves (5).

## 3. One small list

For any $`|e_p|\le1`$ we have

```math
\mathbb E\left|\sum_{p\in\mathcal B_P}
e_p R_p B_{H_p}\right|^2\ll 1. \tag{7}
```

Indeed we may first use $`H_p`$ in place of its centered version, since $`\mathbb E H_p\ll1/p`$ and (5) bounds the $`L^2`$ norm of $`R_p`$. Expand the square. The distinct-center part in $`H_p H_q`$ is nonnegative with conditional mean $`\mathbb E H_p\,\mathbb E H_q`$ given $`\mathcal Z`$, by [the sparse covariance theorem](../slope-colors/README.md#1-statement). Bound $`|R_pR_q|\le T_pT_q`$ and use (5), for total cost $`O(1)`$.

For the shared-center part $`S_{p,q}`$, expansion in columns gives exactly

```math
\mathbb E[R_p R_q S_{p,q}]
  =\mathbb E[R_p R_q]\,\mathbb E S_{p,q}.
```

This uses [the common-center lemma](shared.md) at each pair of columns and also for proportional ones. We may cap $`T_p,T_q`$ using $`\mathcal Z`$ first, then exhaust since $`T_pT_q S_{p,q}`$ is integrable by the unmarked mean and (5). Now $`\mathbb E S_{p,q}\ll 1/P`$ by domination by the first count. Thus the diagonal and the off-diagonal each cost $`O(1)`$ by (5), proving (7).

## 4. Two broad lists

We give the needed consequence of [the broad interval bound](../marked-profiles/broad.md). Take any $`|e_p|\le1`$ and put $`R=\sum_{p\in\mathcal B_P} e_p R_p`$. Let $`F,G`$ be two fixed sparse tests with interval lengths and endpoints bounded by $`O(P)`$, common for all $`p`$ in the sum. With $`c=1/(32 D^2)`$ we claim

```math
P^{-2}|\mathbb E[R B_F B_G]|
  \ll P^{-c/2}. \tag{8}
```

Use $`Y_0=|B_F B_G|/P`$. By conditional Cauchy and the sparse variance formula $`\mathbb E[Y_0\mid\mathcal Z]\ll1`$. Also $`\|Y_0\|_{5/4}\ll P`$ by the [distinct-center tail bound](../ratio-root/unequal.md#1-statement) giving $`\|F\|_{5/2},\|G\|_{5/2}\ll P`$ as in [the broad-window calculation](../prime-families/aggregate.md#1-replacing-the-residue-conditions). These bounds suffice for the argument even though the absolute product need only have **bounded** conditional mean and the second bound grows polynomially.

In detail, for any sum $`R_*`$ of the centered bits on this box and a vertical window $`[-C P,C P]`$ with $`\mathcal Z`$-measurable coefficients of modulus at most one, we have

```math
P^{-1}\mathbb E[|R_*|Y_0]\ll P^{-c}.
```

On the [bad frames](../marked-profiles/broad.md#2-removing-short-vectors) use the enclosing ordinary count $`T_*`$, whose normalized first moment there is $`O(P^{-1/(16D^2)})`$, and the conditional bound. On the other frames $`T_*/P`$ is polynomially bounded and
$`|R_*|/P\le P^{-1/(4D)}`$ off an event of probability $`O_A(P^{-A})`$ for every fixed $`A`$, by [parallel line concentration](../marked-profiles/broad.md#3-parallel-lines-on-a-good-frame). The same proof on each line uses just conditional independence and bounded centered summands, hence allows these coefficients. Hölder with the polynomial bound on $`\|Y_0\|_{5/4}`$ handles the exceptional event. This proves the estimate.

The coefficient at a column in $`R`$ is bounded by
$`k(l)=\sum_{p\in\mathcal B_P}1_{\{p\mid l\}}`$. On $`k(l)\le P^{c/2}`$ divide the coefficients by $`P^{c/2}`$ and apply the preceding estimate. On the complement use the ordinary majorant with weights $`k(l)1_{\{k(l)>P^{c/2}\}}`$. Its mean is $`O(P^{1-c/2})`$ by single intensity and $`\int k(l)^2\,dl\ll1`$ on the integral labels by CRT. Use the conditional mean bound on $`Y_0`$ again. This proves (8).

## 5. Mesh

Partition $`[1,2]`$ into intervals of length at most $`\rho=P^{-c/4}`$ and number $`O(1/\rho)`$. In $`F_p,G_p`$ replace $`p`$ by $`P`$ times an interval representative at $`p/P`$. Each error in the centered counts has conditional $`L^2`$ norm $`O(\sqrt{\rho P})`$ given $`\mathcal Z`$, by the variance formula using the endpoint changes of length $`O(\rho P)`$. The original and modified centered counts have conditional norms $`O(\sqrt P)`$, while $`B_{H_p}`$ has conditional norm $`O(P^{-1/2})`$. Thus using $`|R_p|\le T_p`$ the replacement cost in either sum in (4) is $`O(\sqrt\rho)`$ by (5).

Take signs realizing the absolute values, including the appropriate factors $`(P/p)^j`$ with $`j=1,2`$. On each mesh cell the first sum is bounded by (8). For the second apply (7) and Cauchy against the common new $`B_G`$, costing $`O(P^{-1/2})`$ per cell after division by $`P`$. Summing these bounds proves (4) with $`\gamma=c/8`$.
