# Highly divisible pairs in the presence of arbitrary colors

[Main results and proof index](README.md)

## 1. Reduction by shifts

We prove the second assertion in the [theorems](README.md) by induction on the total number of factors and offsets. At a fixed level $`m`$, for any bounded chart test $`b_N(t)`$ as in [Colors §1](colors.md#1-the-form-of-a-test), our target is

```math
\mathbb E[Y b_N]-\mathbb E Y\,\mathbb E b_N=o(1). \tag{1}
```

We use (1) on smaller systems for arbitrary colors and with the intervals empty outside arbitrary sublists in either position. No observations gives the base case. Subscripts on $`b`$ will often be omitted.

Use the notation of [the common-divisor step for nilmanifold marks](../marked-pairs/pairs.md#1-common-prime-divisors),

```math
e_p=\min_i\nu_p(\gcd(a_iB_i,h_i^T)),
  \qquad J_p=\{(v,w):p^{e_p+1}\mid v,w\}.
```

Here $`p\equiv1\bmod m`$ is prime. For a Boolean combination $`\mathcal R`$ of at most a fixed $`D_0`$ rectangles of labels let $`Y_*`$ be the restriction of the pair count to $`\mathcal R\cap J_p`$. From any subsequence we can extract a further subsequence along which

```math
\lim_{p\to\infty}\limsup_N\sup_{\mathcal R}
|\mathbb E[Y_* b]-\mathbb E Y_*\,\mathbb E b|=0. \tag{2}
```

Indeed we may replace $`b`$ by the average of its translates by $`s m/p^{e_p+1}`$ for $`0\le s<p`$ at cost $`O(1/p)`$, as in the cited argument. Relax the winner tests at $`p`$ while requiring distinct centers. The relaxed count is invariant, and the additional terms require one numerator divisible by $`p`$. The masks, pair counts and centers are unrelated to the particular choice of colors here.

First take a common subsequence in $`N`$ on which the bounded color functions in $`b`$ have the [decompositions](colors.md#2-approximation-on-the-box). For all the countably many fixed approximations in use we may further assume that the nilmanifold reductions apply with convergent data as in [Collecting marks](../nil-marks/reduction.md). Also take the residue classes of the rows

```math
\alpha_i=p^{-e_p}(a_iB_i,0,h_i^T)
```

constant modulo $`p`$ eventually for each fixed $`p`$. It suffices to handle a further subsequence of any sequence of primes tending to infinity. Apply the selection in [the shift lemma](../marked-pairs/shifts.md#2-statement), with a fixed unimodular change of layer coordinates when required. In each factor either a horizontal entry of $`\alpha_i`$ is a unit at all these primes or we need only consider its action on omitted offset directions. In the former case the whole presentation is dropped. In the latter case the retained space is $`F_0=E\oplus\mathbb R^{r_0}`$ in the notation there. At least one factor or offset is dropped. The smaller system still satisfies all hypotheses.

We may multiply $`m`$ by any fixed integer $`l`$ in the shift average of $`b`$, once $`p\nmid l`$. This permutes the shifts, since translation by $`m/p^{e_p}`$ itself leaves all original observations unchanged at level $`m`$. Thus if an approximation uses a finer fixed level, we can take it in the shifts before replacing $`b`$ by the approximation. The error in the unweighted $`L^2`$ norm of the shift averages is at most the original approximation error by translation invariance. The shift lemma only needs primes coprime to this finer level.

## 2. Changed columns

Expand the product in $`b`$ using (2) of the color decomposition. In any one term call a column retained if it belongs to a retained factor and has zero omitted layer coordinates, and changed otherwise. These are conditions on a fixed column of a moving frame since changes of frame preserve the layers. We first treat a term with a residual $`r_N`$ on a changed column. Its shift average tends to zero in $`L^2`$ in the order of (2).

Indeed compare two distinct shifts, rebasing the first to time $`t`$ by translation. The difference of shifts gives a right shear

```math
C=I+(s m/p)e\alpha_i,\qquad p\nmid s,
```

in the factor containing this column. If the two ordinary chart frames in that factor are $`M(t)\gamma_1`$ and $`M(t)C\gamma_2`$, the change of columns from the second frame to the first is

```math
Q=\gamma_1^{-1}C\gamma_2.
```

Horizontal indices of columns in the second are calculated by $`TQ`$ using the first horizontal matrix $`T`$, since the vertical shear does not affect horizontal rows. At fixed $`p`$ the comparison is made on a finer ordinary cover. Conjugation by $`C`$ loses at most two powers of $`p`$. All frame and index tests are exactly of the [rational chart form](frames.md#4-forms-on-the-index-matrices). Where the distinguished column $`u`$ in the first chart is nonproportional to all the columns from the second, its contribution tends to zero by [cancellation on a line](colors.md#3-cancellation-on-a-line). Within its own chart no other marked column is proportional to it. The proportionality conditions are locally constant on refined charts.

For a collision we have $`Q u'=\lambda u`$ for primitive integral columns. Both $`pQ`$ and $`pQ^{-1}`$ are integral, so $`|\lambda|\in\{1/p,1,p\}`$. On the compact frame supports with the finite sets of nonzero columns, the norms of the two physical vectors are bounded above and below. Thus $`|\lambda|=1`$ for all sufficiently large $`p`$. In particular $`Q^{-1}u`$ is integral and

```math
\alpha_i\gamma_1 u=0\bmod p. \tag{3}
```

In a factor with a horizontal unit, the left row $`\alpha_i\gamma_1`$ under the finer-level law is uniform modulo $`p`$ among rows nonzero on $`E`$, conditionally on the first ordinary chart at level $`m`$. This follows from reduction of the principal group as in [the shear calculation](../marked-pairs/shifts.md#4-a-unit-in-the-horizontal-row), using the inverse change of frame if necessary. The probability of (3) is $`O(1/p)`$ because $`u`$ is primitive. If only the offsets are changed, (3) would require the nonzero omitted part of the fixed layer of $`u`$ to be annihilated modulo $`p`$. By the prime selection this is impossible for all sufficiently large $`p`$.

The bounded products therefore have unequal-shift correlations $`O(1/p)`$ in upper absolute limit, uniformly in the nonzero shift residue. Equal shifts cost $`O(1/p)`$ in the mean square. This proves the asserted cancellation.

## 3. The surviving columns

It remains to treat terms with residuals only on retained columns. Approximate all the $`g_N`$ terms by fixed-complexity nilmanifold tests to arbitrarily small unweighted $`L^2`$ error. Since products have bounded length and factors are bounded, the error tends to zero with the individual errors. On smaller ordinary charts, each residual term is a color of the reduced observation, multiplied by an ordinary cutoff if needed. Indeed a frame restricts to a frame in the retained coordinates, and the column in question is present there with exactly its original horizontal index.
For precision, subdivide the original compact chart using a partition of unity so its projection lies in one reduced chart with a fixed integral recharting matrix. Take a reduced cutoff equal to one there. This uses only the original frame supports and the fixed projection. The residual term so extended is invariant under the time shifts, because the retained ordinary observations undergo only integral vertical shears at the chosen level. The horizontal indices and layers are unchanged.

We are averaging, therefore, a product of a bounded invariant reduced color test and a test of the full nilmanifold observation. The latter is approximated on compacta by a continuous coefficient test on a fixed higher level using [the nilmanifold reduction](../nil-marks/reduction.md). In this passage one can use bounded extensions on chart supports. Indeed the reduction writes the values on the actual columns as continuous functions of the frame, coefficient and fixed congruence data with uniformly vanishing error on compacta. By [the shift lemma](../marked-pairs/shifts.md#2-statement) the average of this coefficient test can be replaced in unweighted $`L^2`$ by its conditional expectation on the reduced system. The shift on the actual coefficient space is the required one because the defining physical polynomial uses horizontal coordinates alone. The projected test is readable by the reduced arbitrary-color system by [evaluation on a grid](colors.md#4-reading-coefficient-tests-as-column-colors). This allows direct use of the induction hypothesis (1). The assumption on rectangular restrictions suffices, since $`J_p\cap\mathcal R`$ is a disjoint union of boundedly many rectangles at each fixed prime.

To pass through the approximations, first truncate the pair multiplier $`Y_*`$ at any large fixed bound. All unweighted $`L^2`$ errors then cost at most a fixed multiple of their norms. The shift averages and the reduced tests before any uniform chart approximation can be taken uniformly bounded independently of the accuracy. Restore the full pair multiplier by the [uniform integrability bound](../joint-moments/triples.md#2-uniform-integrability). The same approximations hold without a multiplier. The induction result for the reduced tests now proves (2), since the error can be made arbitrarily small.
