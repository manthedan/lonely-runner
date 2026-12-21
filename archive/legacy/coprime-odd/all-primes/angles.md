# Angular comparisons with the new prime list

[Main results and proof index](../README.md)

Use the notation and estimates of [the supplement](README.md), including $`p=3k+1\ge13`$ and $`\sigma=p/(3\ell)`$. We verify the hypotheses for the angular proofs with the larger arithmetic tails. The character obtained is $`\phi:G_0\to\mathbf R/p\mathbf Z`$, taking the value one on a generator of the subgroup of order $`p`$. All angular conclusions below apply to the **entire support** over qualifying labels.

## 1. Common lifting argument

At a repeated prime we use the median rows as in [the projection argument](../axis/hidden/angles.md#1-repeated-visible-prime). At a simple prime attach the same [auxiliary cyclic coordinate](../axis/hidden/angles.md#2-simple-visible-prime), using a large odd order and testing primitivity only on $`H`$. The two marker choices, at the actual added coordinate of the minimum and at a coordinate nearest $`1/2`$ for arbitrary support points, are unchanged. In particular the pair comparison with an arbitrary marker applies in the latter case, and reflection of the added coordinate gives a character factoring through $`G_0`$.

Write $`\mathbb E'`$ for the auxiliary mean. In addition to the same comparison rules for nonnegative or nonincreasing row statistics we have

```math
\mathbb E'(r-k)\ge
  \frac{1/3+\sigma-1/(2p)-T_1}{1-1/(2p)},\qquad
D'=\mathbb E'(k-r)_+\le\frac{2p}{2p-1}D.
```

These hold in the limit as the added order tends to infinity. At a fixed input take the order sufficiently large for each strict comparison. In the sequential version let it grow. The only distributional error is the discrepancy of uniform grid points on intervals, summed over a bounded number of shapes in a row at fixed $`p`$.

Use the active labels $`S`$ specified in each case, writing $`\delta`$ for the inactive fraction. We record a common verification of the connectivity step for [the center argument](../axis/center.md). In each case $`\delta<.139`$, and either

* $`\delta<.106`$ with $`\gamma'_x\le.145`$ on $`S`$, or
* $`\gamma'_x\le.096`$ on $`S`$.

For a fixed sum $`t`$, use [the graph of decompositions](../axis/small/nineteen.md#1-the-character) on vertices $`u\in S`$ with $`t-u\in S`$. A neighbor $`w`$ requires $`u-w\in S`$ and the two partner tests on $`u,w`$ and $`t-u,t-w`$. The vertex set has density at least $`1-2\delta`$. Each vertex has neighbors of density above $`.248`$, since

```math
1-3\delta-1/7-2g>.248
```

with $`g=.145`$ or $`.096`$ as applicable. At seven the two partner tests exclude at most one residue. If the graph is disconnected, take a component $`U`$ of size at most half the vertex set and write $`V`$ for the remaining vertices. The ordered pairs between the two parts with difference in $`S`$ have density at least

```math
2\mu U(\mu V-\delta)>2\cdot.248\cdot(.5-2\cdot.139)>.11.
```

Here both orientations are counted since $`S=-S`$. Such pairs all fail one of the two partner tests. The total probability of these failures is at most $`2\sum_{q\mid |H|}q^{-2}<.0753`$, a contradiction. The other extension tests $`2\delta+.23<1`$ and $`3\delta<1`$ hold. Thus in each case we need only the regular-triangle and harmonic bounds to use the character and real lifts.

## 2. Repeated primes

Use the usual admissibility cutoffs $`.145,.087`$, and retain a label if admissible and its median row has size at least $`k`$. By (1) and (3) of [the supplement](README.md),

```math
\delta\le b+2D<.0032+7/(6\ell)+2(.0513-\sigma)<.106.
```

Every retained row has span at most $`k`$ and at most one hole. The [repeated-prime triangle bound](../axis/small/repeated.md) gives errors of absolute value at most $`1.5`$. The harmonic comparison holds since $`18\cdot.106+4\cdot.52<4`$.

For [the repeated endpoint argument](../axis/hidden/angles.md#1-repeated-visible-prime) the probabilities $`P_2,Q`$ of two and one active endpoints in a partner sample satisfy

```math
P_2-Q\ge1-.23-4\delta>.346,\qquad Q\le2\delta<.212.
```

In particular $`(P_2-Q)(k-p/4)>Q`$ since $`k-p/4\ge.75`$. Both applications of that argument go through, giving $`\|\phi(g)/p\|>1/4`$ for every support point above an admissible label.

## 3. Simple primes from thirty-one upwards

Use the [usual active rows](../axis/hidden/angles.md#3-simple-primes-at-least-31) in the auxiliary distribution, with the same arithmetic cutoffs $`.145,.087`$ and sizes from $`k-2`$ through $`k+1`$. By the comparison above and (2)–(3) of the supplement,

```math
D'<.221,\qquad \mathbb E'(r-k)>.322,\qquad
\mathbb E'(r-k-1)_+<10^{-5}.
```

Indeed $`.21735\cdot62/61<.221`$. Thus

```math
\delta<.0084+(.221-D'_S)/3<.083
```

where $`D'_S`$ is the contribution of active rows to $`D'`$. The [regular-triangle estimate](../axis/center.md#1-triangle-errors) is unchanged by the width bounds in §4 of the supplement. We have $`18\delta+4\cdot.52<4`$.

In [the endpoint averages](../axis/angles.md#2-averages) the exceptional maximum width now costs at most $`4\cdot.041`$ by §4 of the supplement, since that width requires $`\gamma_x>.17`$ independently of the threshold. The lower bound after subtraction of $`(P_2-Q)p/4`$ becomes

```math
\tfrac94\cdot.77-10\delta-.678-10^{-5}-3D'_S-4\cdot.041>.06.
```

Indeed insert the displayed bound for $`\delta`$ and use $`D'_S\ge0`$. Also $`.23+2(\delta+D')<1`$, as needed to exclude a lift in $`[0,2)`$. This gives the same angular conclusion as in §2.

## 4. A simple nineteen

Keep the [arithmetic cutoffs at nineteen](../axis/small/nineteen.md#1-the-character), $`.096,.04`$ on $`\gamma'_x`$, and require auxiliary row size at least five. With nineteen omitted the arithmetic loss $`b_{19}`$ satisfies

```math
b_{19}\le B_h(.096,.04)<.019+.46\sigma
```

by the range check of [verify.py](verify.py). Here and below $`h`$ is the lower endpoint of the range containing $`\ell`$. Thus

```math
\delta\le b_{19}+D'/2<.019+.46\sigma+\frac{19}{37}(.221-\sigma)<.133.
```

The regular-triangle bound $`4.5`$ is unchanged, and $`18\delta+4\cdot.375<4`$.

As in [the projected argument at nineteen](../axis/hidden/angles.md#4-a-simple-nineteen), empty the rows over $`\gamma_x\ge.295`$ in the score calculation. The cost in mean size is below $`19\cdot.000024`$ by the revised tail. Hence the mean excess after this trimming is greater than

```math
\frac{1/3+\sigma-1/38-10^{-5}}{1-1/38}-19\cdot.000024>.314+\sigma.
```

The nonincreasing feature used there retains its upper bound $`.507+1.154`$. The probability of a masked endpoint is at most $`b_{19}`$. Therefore [the pair inequality](../axis/small/nineteen.md#2-pair-inequality) now gives

```math
48\mathbb E'W\ge
  56-84\cdot.23-360(.019+.46\sigma)+166(.314+\sigma)-46(.507+1.154)>0.
```

The two-active samples required to exclude $`s<1.5`$ exist since $`.314+\sigma>.23+2(.019+.46\sigma)`$. This gives the angular bound above every label with $`\gamma_x\le.23`$, in particular every admissible label.

## 5. A simple thirteen

Use [the shapes and integer tests at thirteen](../axis/small/thirteen.md), with [the projected proof](../axis/hidden/thirteen.md) and its cut between high and low at $`Z_0=1/5`$. Keep the usual trimming of rows at $`\gamma_x\ge.295`$. Its cost in mean size is below $`13\cdot10^{-6}`$ since thirteen is omitted. We describe every change of feature bounds in these tests.

**Mean excess.** Let $`r`$ in the rest of this section count the retained entries. We now have

```math
\mathbb E(4-r)\le-.333-\sigma,\qquad
\mathbb E'(4-r)\le-.306-\sigma.
```

The first follows from the trimming cost. For the second use the first and remove the initial $`1/26`$ of thresholds, on which the excess is at most one because the retained rows have span at most four.

**Sparsity.** Keep the original shape indicator $`I`$ for a row of size at most two or a row of size three and span four. In the high case we still have

```math
\mathbb E I<.125.
```

Indeed in [the four marker tests](../axis/small/thirteen.md#3-excluding-sparse-shapes-in-the-high-case) keep the original bounds on the bad-sample probabilities. In the second test increase the bound on feature 12, membership in the first family, from $`.024`$ to $`.024+\sigma`$. This suffices since, with thirteen omitted,

```math
R_h(.160)<.024+\sigma,\qquad R_h(.230)<.001
```

by [the checker](verify.py). Write $`\lambda_i`$ for the integer price of feature $`i`$, numbered from zero as in those tests. The checker verifies $`\lambda_{12}\le\lambda_2`$ in every row of the certificate. The increase in the weighted bounds is thus covered by the decrease of $`\sigma`$ in the bound on feature 2. All other bounds in the four tests hold unchanged. Their conclusion and the same final contradiction follow.

In the low case $`\mathbb E I<.1184`$ as in the projected calculation. Thus

```math
\mathbb E'I\le
\begin{cases}
  .130 & \text{high},\\
  .124 & \text{low}
\end{cases}
```

using the factor $`26/25`$. For $`\ell<47`$ we can use $`.124`$ in both cases. Indeed $`\ell\le41`$, so the mean deficit on the retained rows in the original distribution is at most

```math
D+13\cdot10^{-6}<.224-\frac{13}{3\cdot41}+13\cdot10^{-6}<.119.
```

It dominates $`\mathbb E I`$, and $`.119\cdot26/25<.124`$.

**Arithmetic cutoffs.** Require $`I=0`$ and use the cutoffs $`.080,.065`$ on $`\gamma'_x`$ according as $`7\nmid x`$ or $`7\mid x`$, for both distributions. Active labels still satisfy $`\gamma_x<.208`$. The arithmetic loss $`b_{13}`$ satisfies

```math
b_{13}\le B_h(.080,.065)<.009+\sigma/8,
\qquad
b_{13}<
\begin{cases}
  .0131 & \ell<47,\\
  .0084 & \ell\ge47
\end{cases}
```

with thirteen omitted, by the range check. Thus the missing fraction $`\delta`$ in the auxiliary distribution is less than $`.139`$ in both cases, using the preceding bounds on $`\mathbb E'I`$. On every regular triangle the sum of the three $`\gamma`$ values is at most

```math
2\cdot.080+.065+1/7<.368
```

if one label is divisible by seven, and at most $`3\cdot.080`$ otherwise. Hence $`18\delta+4\cdot.368<4`$. The [triangle and tetrahedron checks](../axis/small/thirteen.md#4-lifting-the-centers) apply without change since they use only the shapes with $`I=0`$ and the same zero-sum restrictions. This gives the required character.

**Angular tests.** In modes 5–7 of the original certificates and modes 5–6 of the auxiliary certificates, increase the bound on feature 1, the mask on good samples, from $`.009`$ to $`.009+\sigma/8`$. This suffices by the arithmetic loss estimate. In both files the checker verifies

```math
\lambda_1\le8\lambda_2.
```

The increase in the weighted bounds is therefore covered by the decrease in feature 2. All other feature bounds remain valid by the sparsity estimates and the monotonicity and rank arguments of [the projected proof](../axis/hidden/thirteen.md#1-feature-bounds). In particular $`P-Q\ge1-.208-4\delta>0`$ for the two-active and one-active probabilities, in either distribution. Consequently the auxiliary tests still put every support entry over $`\gamma_x\le.208`$ in the open arc of lifts $`(2.5,10.5)`$. The [return to the original thresholds](../axis/hidden/thirteen.md#3-a-common-real-lift-for-the-original-threshold-rows) applies since their active labels still meet this same cutoff.

We conclude for every support point $`(j,x)`$ with vertical coordinate $`j`$ that

```math
\|\phi(j,x)/13\|>
\begin{cases}
  1/4 & j\ne0,\ \gamma_x\le.208,\\
  1/4 & j=0,\ \gamma_x\le.09,\\
  2.95/13 & j=0,\ \gamma_x\le.208.
\end{cases}
```

This is the original angular bound. See [the vacancy argument](vacancy.md) for the last step.
