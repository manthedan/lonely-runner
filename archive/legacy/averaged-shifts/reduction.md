# Reading an average at the original time

[Main results and proof index](README.md)

## 1. Scales and moving frames

We prove [Theorem A](README.md#1-the-averaged-shift-theorem). On subsequences work with finite products of colors at fixed rational columns in local charts, with continuous compactly supported frame weights. Such tests span a dense space by [the chart description](../index-colors/observations.md) and compact exhaustion. The averages in question contract $`L^2`$ by translation invariance. Approximation errors for tests at a single time thus suffice.

Use the linear form $`a_i`$ on physical horizontal coordinates, with $`h_i`$ the offset speeds. The shift by $`b_N u`$ acts on the observations by the shears

```math
(x,z,k)\longmapsto
(x,z+u(\lambda_{i,N}x+\xi_{i,N}k),k),
  \qquad
\lambda_{i,N}=N b_N a_i,\qquad
\xi_{i,N}=N b_N h_i^T.
```

Each color stays attached to its column with the same original index. Put $`R_N=\max_i(|\lambda_{i,N}|+|\xi_{i,N}|)`$. If $`R_N`$ stays bounded, pass to limits of all the rows. The integral reads directly as an original-time test. Indeed one can apply the limiting shears to the original colored observations and integrate a fixed continuous test over $`[a_0,a_1]`$. This is continuous by continuity of the group action and bounded convergence. The difference from the actual integral tends to zero in $`L^2`$ by tightness and uniform convergence of the shear action on compacta. This also explains how to keep all finite levels and column colors.

Otherwise we may assume $`R_N\to\infty`$. Divide the rows by $`R_N`$ and take limits, denoting these by $`\lambda_i,\xi_i`$. At least one row is nonzero. Write $`S_s`$ for [the limiting flow](flows.md#1-active-directions) and consider a shorter average

```math
A_{T,N}F_N(t)=\frac1T\int_0^T
F_N(t+s b_N/R_N)\,ds.
```

For any fixed $`T`$ this average is read on the actual colored observations by the normalized shears, which converge to $`S_s`$ uniformly for $`0\le s\le T`$. In particular any fixed collection of such integrals passes to its corresponding limiting law, including products with bounded continuous observations. Define the remaining systems as in [the flow lemma](flows.md#1-active-directions).

## 2. Cancellation on a moving line

We claim that, to each fixed accuracy $`\epsilon>0`$, on a further subsequence there is a test $`G_N`$ of the **remaining** systems at the original time such that

```math
\limsup_{T\to\infty}\limsup_N
\|A_{T,N}F_N-G_N\|_2<\epsilon. \tag{1}
```

First combine colors on each rational line of the chart, ignoring the zero column. We distinguish active and inactive lines as in the flow lemma. Split the colors on each active line into structured part and residual by [the horizontal decomposition](../colored-factors/one.md#1-splitting-a-horizontal-test). The color at any fixed rational column is covered by the same argument after clearing its fixed denominator, incorporating the horizontal congruences as needed. More explicitly take the original horizontal index of a primitive integral representative of the line as the argument. Every color on fixed rational multiples is then a bounded function of this index, for the fixed layer of that representative.

Consider any term $`D_N`$ after expansion with a residual on an active line. We show

```math
\lim_{T\to\infty}\limsup_N\|A_{T,N}D_N\|_2=0. \tag{2}
```

For a fixed gap $`s>0`$ test the product at the two times $`t`$ and $`t+s b_N/R_N`$, with conjugation at one time. Use source charts. Since both weights have compact support and the shear at this gap is bounded, only finitely many integral rechartings are needed for this fixed $`s`$. In each, all columns in both tests are fixed rational columns on the same source chart. The horizontal indices are those of the source, since the shears act only on the vertical coordinate. Ordinary weights may be taken continuous by using the original compact cutoffs on both charts, with the uniformly converging normalized shears.

If the distinguished source line does not occur in the second list, the contribution tends to zero. Indeed [joint isolated-line cancellation](../colored-factors/merge.md#5-conclusion) applies against arbitrary horizontal colors on the other lines of this and every other factor. Include the additional colors in the single-time observation before extraction. Products of chart weights suffice by approximation. These uses are at the original time only.

On the remaining event a primitive representative of the source line has bounded coordinates both at the source and after the shear. Indeed the primitive representatives differ at most by sign under the integral recharting, and the lists of column positions are fixed. For its source coordinates $`(x,z,k)`$ in factor $`i`$ we therefore have

```math
|(\lambda_{i,N}x+\xi_{i,N}k)/R_N|\le C/s
```

with $`C`$ independent of $`s`$. Bound the product on the whole event at once. The upper limiting probability is bounded by the ordinary Haar probability in this chart of $`|\lambda_i x+\xi_i k|\le C/s`$, with the fixed compact chart cutoff allowed to be enlarged a little. As $`s\to\infty`$ this tends to zero. If $`\lambda_i=0`$, then $`\xi_i k\ne0`$ by activity. Otherwise the nonzero column in the zero layer has an absolutely continuous physical position locally by the linear group action, and in nonzero layers this follows from translation in an offset. The limiting equation thus has probability zero in either case. Expanding the squared norm, applying translation invariance and integrating these bounds on the gap proves (2) by boundedness and Cesàro summation. This uses $`N\to\infty`$ before $`T\to\infty`$.

## 3. Projecting the structured terms

For a term with no residual on an active line approximate all its active colors in $`L^2`$ by fixed-complexity polynomial nilmanifold marks. The error remains small under each average. This uses the original-time [chart bound for the decomposition](../colored-factors/one.md#1-splitting-a-horizontal-test), with bounded approximants. After a fixed choice of accuracy these marks can be read using the combined [coefficient observation](../nil-marks/coefficients.md#2-the-observation) and continuous chart tests, up to errors tending to zero. The physical shear action fixes the original coefficient, which uses only horizontal variables. At any fixed shorter averaging time the approximation is valid in the transformed chart by time invariance.

We can write each such approximating term as a finite sum of products

```math
B_N\, D_N,
```

where $`B_N`$ is a bounded test of the remaining colored systems and $`D_N`$ is a bounded continuous function of the full ordinary and coefficient observations. Indeed subdivide the compact ordinary chart until each projection to a retained system lies in a chart with a fixed integral recharting. The inactive columns belong to the retained system, so their rational positions in the projected chart are fixed. Include their colors in $`B_N`$, with a continuous compact cutoff in the projected chart equal to one on the relevant projection. Use a partition of unity on the original chart in $`D_N`$. In the original presentation the projection is literal restriction to retained layer coordinates. In the limit it is the corresponding projection of frames and attached colors. It is continuous in charts. No independence of $`B_N`$ and the coefficient data is required.

Take a joint limit including the extra readings needed. Since $`S_s`$ acts trivially on the remaining systems, for fixed $`T`$ the shorter average of $`B_ND_N`$ differs in $`L^2`$ by $`o(1)`$ from $`B_N A_{T,N} D_N`$. This follows from the continuous reading in §1 on the retained systems, or directly by uniform convergence to the identity there on compacta. By [the invariant-functions lemma](flows.md), in the limiting ordinary and coefficient law the time averages of $`D`$ converge in $`L^2`$ to a function of the retained ordinary and coefficient observations alone. Approximate that function by continuous compact chart tests there. These can in turn be approximated in $`L^2`$ by retained original-time tests with additional horizontal colors, using [interpolation on a finite column grid](../ray-colors/colors.md#4-reading-coefficient-tests-as-column-colors). Indeed restriction of the physical coefficient discards the omitted variables, leaving the original polynomial in the horizontal index at every column of the retained system. Thus at each fixed accuracy the approximating tests are read as stated. Taking the upper limit in $`N`$ at fixed $`T`$ and then $`T\to\infty`$ transfers the same approximation to (1), multiplying errors by at most the uniform bound on $`B_N`$.

Combining the finitely many terms with (2), and taking the initial approximations sufficiently accurate, proves (1).

## 4. Finite descent

Apply (1) and observe that at every fixed $`T`$

```math
\|P_NF_N-P_N A_{T,N}F_N\|_2
  \le\frac{2T}{(a_1-a_0)R_N}\,\|F_N\|_2\to0.
```

Indeed each shift under $`A_{T,N}`$ translates the interval of averaging in $`P_N`$ by at most $`T/R_N`$ in the $`u`$ variable. Since $`P_N`$ is a contraction, $`P_NF_N`$ is therefore approximated by $`P_NG_N`$ within the prescribed tolerance in upper limiting $`L^2`$.

The remaining system again satisfies the hypotheses. The horizontal bases are unchanged in all surviving factors, and their offset coordinates are obtained by a fixed integral change of basis followed by restriction to a subset. Every primitive vector in the new offset coordinates thus maps to a fixed primitive vector in the old coordinates. Each new one-offset restriction, as well as the horizontal restriction, occurs already among [the original restrictions](../colored-factors/README.md#1-presentations).

At least one factor or offset was removed since at least one limiting row was nonzero. Apply induction on the number of factors plus the total number of offsets, keeping the original averaging length $`b_N`$. The empty system is trivial. Any test obtained on a retained system is a test of the original system, by restriction and fixed recharting. Use sufficiently small errors at each of the finitely many steps. This proves the claim at any prescribed accuracy. To obtain one subsequence for all accuracies, repeat on nested subsequences with errors tending to zero and take a diagonal. The tests from an earlier step and their upper limiting bounds remain valid on the resulting subsequence, after disregarding a finite prefix. This proves [Theorem A](README.md#1-the-averaged-shift-theorem).
