# The sparse remainder and the structural counts

[Statement and proof index](README.md)

## 1. Reduction

Use a subsequence on which the minimum in the [statement](README.md#1-the-theorem) is bounded below. As in the [minimal-sublist construction](../residual-grid/README.md#3-finding-gaps-in-the-original-list), pass to a weak limit of the empirical measure of original winning fractions, with mass $`1/N`$ per label. Remove the labels with fractions below $`\epsilon_N\downarrow0`$ sufficiently slowly that the removed proportion tends to the limiting atom at zero. The removal costs at most $`2\epsilon_N`$ in covered probability. Among the survivors the proportion below any threshold tending to zero now tends to zero, even on further subsequences.

Take an almost-covering sublist on a grid of fixed polynomial length by [polynomial reduction](../fixed-height/README.md). Among all further subsequences and almost-covering sublists minimize the limiting cardinality divided by $`N`$, as in the cited construction. Every deletion of $`\delta N`$ speeds then costs a positive miss probability bounded away from zero for each fixed $`\delta>0`$. This property persists on any further almost-covering sublist. Divide out the grid step for the argument, preserving hits in law and the comparisons of centers by multiplication of uniform time.

Use the [minimal-prefix and presentation reduction](../grid-blocks/cover.md#1-what-is-needed-at-arbitrary-heights). Cardinality minimality implies the prefix hypothesis. Denote the reduced almost cover by $`U`$, partitioned as

```math
U=W\sqcup G\sqcup P.
```

Here $`W`$ has additive energy $`o(N^3)`$, $`G`$ is the one-dimensional part and $`P`$ the higher-dimensional part. Use finite mergers and exhaustion as in [the presentation setup](../mixed-subcover/setup.md#1-lists-and-presentations). The list $`W\cup P`$ has $`o_J(N^2)`$ pairs with $`H(v,w)\le JN`$ for each fixed $`J>0`$.

Write $`e`$ for the indicator of any hit from $`G`$ and $`g`$ for its limiting mean. Take all further subsequences for limits as needed. We have $`g<1`$ since otherwise [the one-dimensional conclusion](../step-separation/conclusion.md) yields concentration on one grid, also after restoring the step, contrary to the hypothesis.

## 2. Partition into two sparse lists

Divide $`W`$ into $`A=A_0\sqcup A_1`$ and $`B`$, with these conditions.

1. $`A_0`$ lies on $`N^{o(1)}`$ grids of length $`N^{1+o(1)}`$.
2. Every grid of length $`N^{B_*}`$ contains $`o(N)`$ elements of $`A_1`$ uniformly.
3. Every grid of length $`N^{1+o(1)}`$ contains $`o(N)`$ elements of $`B`$, also on further subsequences.

At each rational center elect the least speed in $`W`$, and do this separately within each class in $`P`$. Denote by $`X,Y,T`$ the counts of active elected intervals from $`A,B,P`$ respectively. We will prove it is impossible in a limiting law to have

```math
\Pr(e=X=T=0,\ Y=1)=0. \tag{2}
```

We explain why this suffices. Suppose we cannot find a grid as in (1) supplying $`cN`$ labels of $`W`$ with $`q_U(v)\ge c`$ and the stated degree bound. In the degree bound use the original units and original $`V`$, writing each label after division by its earlier name. Pass to a diagonal with $`c_N,\xi_N\downarrow0`$ on which the conclusion fails. By [the grid extraction](../sole-winners/extract.md#1-the-extraction), put in $`A_0`$ all members of $`W`$ with $`d_{\xi_N}(v)\ge N^{1-\xi_N}`$ together with a slowly growing number of initial short-grid blocks of $`W`$. The [anchor argument](../many-grids/README.md#4-neighbors-and-uniform-thresholds) works even with the degrees taken before division and deletion. Put the remaining labels with $`q_U(v)\ge c_N`$ in $`A_1`$. The remaining labels form $`B`$. This gives the three list conditions, since every grid in divided units multiplies back to a grid of the same length.

If $`e=X=T=0`$ and $`Y=1`$ then that $`B`$ hit is the sole winner in $`U`$. Indeed no competing label from $`G`$ or $`P`$ can hit. This passage also holds on exhausting the finite parts of $`P`$, since any omitted hit has probability at most the omitted raw mean. The total probability is at most $`2\sum_{v\in B}q_U(v)/N`$ in the full list, giving (2) in the limit.

Thus ruling out (2) supplies the grid. The additive condition can be imposed at a cost of $`o(N)`$ labels by Hölder as in [the restriction argument](../residual-grid/README.md#2-a-limit-lemma), since $`W`$ is sparse even in original units. Indeed $`\sum_{v\in W}a_V(v)=o(N^3)`$, so take a sufficiently slowly vanishing cutoff for $`a_V(v)/N^2`$. Also impose a sufficiently small fixed positive lower bound on the original winning fractions, losing less than half the certified population by §1. Restore the original step and decrease $`c`$ as necessary.

## 3. The limiting law

We keep (2) as a hypothesis and take limiting laws. Use

```math
a=\mathbb E X,\qquad r=\mathbb E Y,\qquad t=\mathbb E T,\qquad
w=\lim 2|A|/N,\quad R=\lim 2|B|/N,\quad \sigma=\lim |P|/N.
```

All single means pass to limits as in [the count setup](../mixed-subcover/setup.md#2-counts-and-conditioning). By counting lengths,

```math
a\le w,\quad r\le R,\quad t\le2\sigma,\quad
w+R+2\sigma+g\le2.
```

Almost surely $`e+X+Y+T\ge1`$ by almost coverage. On $`e=X=T=0`$ we must have $`Y\ge2`$ by (2).

Use [the conditional laws at polynomial height](../free-colors/README.md#1-substitution-lemma) and [the line law](../raw-common/laws.md#1-the-midpoint-and-the-earlier-indicator). Write $`(x)_j`$ for falling factorials. Given $`e`$ the expectations of

```math
X,\ Y,\ T,\ (X)_2,\ (Y)_2,\ (T)_2,\ XY,\ XT,\ YT,\
X(T)_2,\ Y(T)_2
```

are respectively

```math
a,\ r,\ t,\ a^2,\ r^2,\ t^2,\ ar,\ at,\ rt,\ at^2,\ rt^2.
\tag{3}
```

There is a sequence of line probabilities $`Z=(p_i)`$ independent of $`e`$. Conditional on $`Z,e`$, $`T`$ is a sum of indicators of means $`p_i`$, independent on any group of at most three. The first and second formulas for the sparse counts $`X,Y`$ alone in (3), including $`XY`$, remain true given $`Z,e`$. The two first moments remain unchanged after observing any two line indicators. These simultaneous assertions follow by using both sublists with the unchanged election in the conditional laws and the [sorted exhaustion](../line-probabilities/limit.md). Conditional means involving several indicators use the actual conditional moments of their sum.

Here are the further **unconditional** inputs.

```math
\mathbb E (X)_3\le w^3,\qquad
\mathbb E (X)_2 Y\le w^2R,\qquad
\mathbb E (X)_2 T=a^2 t. \tag{4}
```

The first two are [the two sparse estimates](../sole-winners/inputs.md#2-two-cubic-bounds) with $`W`$ and this partition. In particular the first applies to centered shortened intervals of varying widths, replacing $`w`$ by the corresponding raw mean. The presence of $`G,P`$ does not alter the election in $`W`$ or either calculation.

For the last use [the estimate with one structural position](../residual-grid/mixed.md). We spell out the restriction needed here. Use the entire sparse $`W`$ for all elections, enclosing cutoffs, and unmarked conditional pair laws. Restrict both tested sparse positions to $`A`$. In the notation of that estimate its two-grid case applies on $`A_0\times A_0`$, using the [mixed score with restricted roles](../grid-blocks/scores.md#1-lists-and-measures). On every other rectangle its first position can be chosen in $`A_1`$. This supplies the sole $`o(N)`$ grid condition needed there in the low range. The high range and second-position boundary argument allow the other sparse position to be unrestricted. The compact bounds, early comparisons and passage to the marked answer on those rectangles use just the linear pair cutoff on the full $`W`$, preserved under every prescribed common fixed dilation. The full-box equality for the restricted positions follows by the conditional pair law, and subtraction on the complementary structural selection again gives equality. Thus [passage to structural winners](../step-separation/moments.md#3-structural-winners) gives the last formula in (4). This proof also supplies it for the centered common intervals at displacements used below.

## 4. Displacements

For any $`0\le\tau\le2/N`$ used below, assume tightness of $`N\tau v`$ with mass $`1/N`$ per label. We verify tightness at each use. Conditional on the $`G`$ indicators at any fixed finite set of multiples of $`\tau`$, single and distinct-pair products in $`W,P`$ at these times have their usual means by [the displacement argument](../mixed-subcover/setup.md#3-displacements-and-mixed-products) and [the polynomial substitution](../free-colors/README.md). In particular for departures and arrivals keep the disjoint interval tests at the two endpoints. This uses just (3) and the corresponding conditional product laws there. At the midpoint use (3) and the line law with $`X,T`$ replaced by their counts of intervals containing both endpoints, their means changed accordingly, and $`e`$ still read at the initial time. This is [the midpoint argument](../raw-common/laws.md#1-the-midpoint-and-the-earlier-indicator) with (4) on the two sparse positions in $`A`$. It includes the first weighted pair law on the structural lines.

Here is the common tightness test. If tightness fails, split into slow and fast labels along a subsequence as in [the slow prefix argument](../sole-winners/inputs.md#3-displacements-with-the-indicator). The fast scaled velocities tend uniformly to infinity and the gap between the two scales tends to infinity as a ratio, with only $`o(N)`$ labels between and a positive fraction fast. If the total **raw** fast mean is bounded below one by a fixed margin, the period comparison on the slow miss set forces the slow prefix alone to almost cover. This contradicts minimality.
