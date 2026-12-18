# Structural hits on the shifted segment

[Main results and proof index](README.md)

Fix $`R>1`$ and $`0<\epsilon<1/10`$. For each finite nonempty $`J`$ use [the prime construction](denominators.md), with assignments $`a=(\mathbf h,r)`$. We shall prove

```math
\mathbb E_\circ\,\operatorname{avg}_{a,\ j\in J}
w_{\mathbf h}\,1_{\{\text{a structural hit at }
t_{a,j}+s/(NB)\}}
  \ll\epsilon
  \qquad (|s|\le R). \tag{7}
```

The constant in (7) is absolute. All estimates use limiting laws after $`N\to\infty`$ at fixed $`J`$ and fixed finite parameters. We use one choice of these parameters for the whole segment. The number of assignments and the weight bound $`K`$ of [Candidates §4](candidates.md#4-averaging-the-bits) will be independent of $`J`$.

## 1. Windows and choices

Choose a finite prefix of parts leaving total unsigned density less than $`\epsilon`$. Represent exactly its classes. Take the marker radius $`\delta`$ sufficiently small for the prefix estimate below. Use the positive sets $`G_i`$ of [Candidates §3](candidates.md#3-sampling-candidates) and choose $`L`$ large enough that $`bK/\sqrt L<\epsilon`$. Then take the candidate windows as there. For every ordinary array $`0\le H_{a,j}\le1`$ we have

```math
\left|\mathbb E_\circ\operatorname{avg}_{a,j}
(w_{\mathbf h}-1)H_{a,j}\right|\le\epsilon \tag{8}
```

by averaging (2) of that chapter over repetitions and $`j`$. For the array one this shows that the mean weight is between $`1-\epsilon`$ and $`1+\epsilon`$.

Choose a longer finite prefix leaving density less than $`\epsilon/K`$ and call its additional parts the middle list. Choose the repetition count $`M_0`$ so large that $`K/\sqrt{M_0}<\epsilon`$. Finally, after $`J`$ is given, take all prime pools sufficiently far out and with sufficiently large reciprocal sums. We explain as we go exactly what small errors they need to ensure.

For each fixed part and $`s`$ use the ordinary [conditional first intensity](../progressions/incidence.md#1-conditional-counts) on rational columns. The original error test at (6) becomes

```math
|z+s\lambda(x,k)|\le1
```

where $`\lambda`$ is the limiting normalized speed function on that part. The functions converge uniformly on the fixed compact horizontal window by the per-layer velocity bounds and extraction. The conditional formula applies since the boundary is null by the Lebesgue error factor. The conditional probability of each recorded selection at an individual point is its horizontal density from the empirical law of that part, with the vertical integrality and window tests imposed separately. These probabilities are unchanged on conditioning on all ordinary data, auxiliary choices and primes as in [Candidates §1](candidates.md#1-ordinary-data-and-line-colors), by (3) and the invertibility of the change of time. In particular they are functions of the ordinary data of their own class at the target.

A structural hit on the marked line of a represented class of dimension at least two is impossible whenever $`w_{\mathbf h}>0`$. Indeed (3) preserves the horizontal indices of every rational multiple, and the chosen bit excludes them all. These lines are omitted throughout the upper bounds. In dimension one the zero layers were discarded. Thus in the represented classes all counts used below are on independent linear columns or nonzero layers.

## 2. Two consequences of the one-marker comparison

At a given $`a,j`$, consider an ordinary test in one class bounded by one, involving the chosen candidate if represented. Take tests independent of the prime choices other than $`p_a`$, except where explicitly retaining a second repetition. Use [the comparison (5)](denominators.md#3-forgetting-other-prime-tests-in-one-class) to omit all but the retained divisibilities there. For nonnegative tests the resulting expectation is bounded by four times the one-marker reference expectation of [Denominators §4](denominators.md#4-law-at-a-target-time). In every use of (5) below the test is bounded before applying it. Unrepresented classes have the unchanged ordinary law throughout.

First, for the initial finite prefix use the unmarked event that any point on one of the indicated layers, outside the omitted lines, occurs in the enlarged fixed compact window containing hits for all $`|s|\le R`$. Impose its fixed denominator conditions but no selection. For a represented class under its one-marker reference law this probability is $`O(\delta)`$ with constants depending only on the initial prefix and $`R`$. If such a point occurs, adding the marked column repeatedly makes $`\gg1/\delta`$ distinct points of the same fixed denominator bound in an enlarged compact window. On the zero layer all of them remain independent of the marker. Their expected count is bounded uniformly by the independent or offset intensity in the reference law. Here one may enlarge all denominators to a fixed common multiple and count the resulting full windows. Choose $`\delta`$ to make the sum of the resulting bounds including the factor four less than $`\epsilon`$. Use (5) separately in each represented class with the errors summing to less than $`\epsilon`$. The indicator of a union of these ordinary events is an array eligible for (8), so its weighted cost is below $`3\epsilon`$.

Second, for any collection of remaining parts of total unsigned density $`\tau`$ let $`P_{a,j}`$ be the conditional mean number of their selected hits outside the omitted lines. Use the same class by class comparison on this conditional count capped at one. Its reference expectation is at most twice the total density in the class, since the shifted error window has length two, the vertical finite integrality test has measure one, and the horizontal selection density integrates to the unsigned density. The capping can be dropped inside that reference upper bound. Thus

```math
\mathbb E_\circ\min(1,P_{a,j})\le8\tau+\epsilon/K. \tag{9}
```

For this require the errors from (5) summed over represented classes to be smaller than $`\epsilon/K`$. Use subadditivity of the cap and the unchanged law on unrepresented classes. Increasing finite subsums suffice for countable collections. No unaccounted hits occur in the limit, since at each fixed choice of rational time and shift the original probability of a hit outside any finite prefix is at most twice its remaining density in upper limit. The resulting null event persists by absolute continuity. One can take further joint limits for each fixed $`s`$.

The part beyond the longer prefix contributes at most $`9\epsilon`$ in (7), simply by $`w_{\mathbf h}\le K`$ and (9) with $`\tau<\epsilon/K`$. The middle list needs a bound avoiding the factor $`K`$ on $`\tau`$.

## 3. Excluding repeated lines

For each fixed tuple $`\mathbf h`$ and each fixed $`j\in J`$ consider two distinct repetitions $`r,r'`$ with respective primes $`p,p'`$. All primes in the pools may be taken larger than the fixed denominators and the nonzero layer numerators of the middle list. At each repetition the enlarged windows containing all possible middle-list hits on the segment are fixed and bounded independently of the primes. For a column at the target of $`p`$ write $`(u,l,k)`$ for its original finite coordinates there. Delete any such point outside the omitted lines that has

```math
p'\mid l\qquad\text{or}\qquad
p\mid (u,k), \tag{10}
```

with divisibility by the current prime $`p`$ applied to every coordinate in the latter test. Make the corresponding deletions in all ordered pairs of distinct repetitions. These are ordinary tests. Their cost is arbitrarily small. In the represented classes retain both primes in the comparison (5), which is allowed since they impose conditions on the **same** chosen column. In this reference incidence the first test in (10) costs $`O(1/p')`$ in expected count of points by the independent or offset intensity. The second is impossible on nonzero layers and costs $`O(1/p^d)`$ on the zero layer. These estimates use full unselected compact windows, with horizontal finite coordinates in a fixed bounded-denominator set and integral vertical coordinate. The constants may depend on the longer prefix and $`R`$. The same bounds hold in unrepresented classes by ordinary intensity. Use the indicator of existence before applying (5), sum over the finitely many middle parts and the other repetitions, and bound the weight by $`K`$. We can make the total weighted deletion probability below $`\epsilon`$ by increasing the prime lower bounds and the harmonic sums. This estimate is uniform over $`j`$ even when $`|J|`$ grows, since we average over $`j`$.

Now each surviving rational line in the source can contribute in at most one repetition. Indeed if two points are on the same source line then in the respective target frames their original finite vectors obey

```math
u'=t u,\qquad k'=t k,\qquad l'=t(p/p')l
```

for some $`t\in\mathbb Q\setminus\{0\}`$ by (3). At $`p'`$ the original $`l`$ is a unit by the first deletion, so integrality of $`l'`$ forces $`p'\mid t`$ locally. Since $`u,k`$ are integral there, all coordinates of $`u',k'`$ are divisible by $`p'`$, contrary to the second deletion at the repetition of $`p'`$.

## 4. Conditional variance across repetitions

Continue to fix $`\mathbf h`$ and $`j`$. In repetition $`r`$ let $`\xi_{r,\ell}`$ be the indicator of a remaining middle-list hit from a rational source line $`\ell`$, indexed also by class. All positions, eligibility and finite constraints are ordinary information. The indicator itself uses just the decisions on that line. The calculation involves only finitely many lines on each compact chart, and one may exhaust these charts. Put

```math
m_{r,\ell}=\mathbb E_\circ[\xi_{r,\ell}\mid\mathcal O],\qquad
M_r=\sum_\ell m_{r,\ell},\qquad
H_r=\min(1,M_r).
```

The indicators for distinct lines with the same class are pairwise conditionally independent by [Candidates §1](candidates.md#1-ordinary-data-and-line-colors). This also holds for two lines in different classes by the separate-factor assertion there. By §3 we never need two line decisions on the same line in distinct repetitions. Thus the conditional mean of

```math
U=\frac1{M_0}\sum_{r=1}^{M_0}
1_{\{M_r\le1\}}\sum_\ell(\xi_{r,\ell}-m_{r,\ell})
```

vanishes and its conditional variance is at most $`1/M_0`$. This uses only the variance bound $`m_{r,\ell}`$ for each indicator.

The average existence indicator for these hits is at most $`\operatorname{avg}_r H_r+U`$, since when $`M_r\le1`$ one may count all successful lines. Multiplying $`U`$ by $`w_{\mathbf h}`$ costs at most $`K/\sqrt{M_0}<\epsilon`$ in expectation, even though the weight can depend on the colors. For the ordinary array $`H_r`$ use (8) and then (9) with $`\tau\le\epsilon`$, since each $`M_r`$ is bounded by the conditional mean count before deletions. The middle list thus costs at most $`12\epsilon`$ including the deletions. Together with §2 this proves (7), for example with constant $`24`$.

The choice of the pools uses no information about the displacement $`s`$. The unmarked deletion tests and prefix tests use windows covering the whole segment. The estimates for actual counts at each $`s`$ use the same conditional line laws and intensity with error windows of length two.
