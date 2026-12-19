# Applying the shortened interval criterion

[Theorems](README.md) · [Three bands](bands.md) · [Mixed moments](mixed.md)

## 1. Preparing the lists

We prove Theorem 2. Work along any subsequence. Take the [polynomial-height sublist](../fixed-height/README.md) and divide out its common divisor. The hypotheses on $`B`$ persist, dividing $`M`$ by the same divisor. In a translated progression the indices retained by divisibility lie in a single congruence class, so after division the retained labels lie in a translated progression of at most the old length. A grid found after division scales back with the same length.

Use the [minimal-prefix reduction and progression decomposition](../grid-blocks/cover.md#1-what-is-needed-at-arbitrary-heights) of [the shortened interval criterion](../raw-common/README.md#1-criterion). Keep the original parameter $`N`$. Write $`W`$ for the sparse list, $`P`$ for the higher-dimensional classes, $`G`$ for the one-dimensional classes including their offsets. Keep the elections and subsequent restrictions of that criterion.

The portion of $`W\cup P`$ on the additional list $`U`$ has size $`o(N)`$. In fact for fixed $`C`$ every translated progression of length $`CN`$ meets $`W\cup P`$ in $`o(N)`$ labels uniformly. For $`W`$ this follows by Cauchy–Schwarz on pair sums. For $`P`$ use [the argument for (3) of the presentation reduction](../mixed-subcover/setup.md#1-lists-and-presentations). We give the translated version. If a positive proportion is present, a fixed retained part and layer has such an intersection after passing to a subsequence. Its index box has side lengths comparable to $`L_i\to\infty`$, $`\prod_iL_i\asymp N`$ and at least two dimensions. Write the speed as $`\sum_i a_i j_i+h`$ on this layer. For each direction there is a fiber with $`\gg L_i`$ selected points of the intersection. A bounded nonzero index difference shows that $`q_i a_i`$ belongs to $`g\mathbb Z`$ for some bounded positive $`q_i`$, where $`g`$ is the progression step. A difference of order $`L_i`$ gives $`|a_i|L_i\ll gN`$. Consequently the horizontal box enlarged by any fixed factor $`D`$ gives only $`O(DN)`$ possible speeds, lying in a translated grid of mesh $`g/\prod q_i`$. Yet it has $`\gg D^2 N`$ distinct speeds by absence of relations on fixed enlargements. Taking $`D`$ large gives a contradiction. The finite progressions covering all but arbitrarily small proportions of $`U`$ give the claim.

Thus for every $`\epsilon>0`$ the part of $`W\cup P`$ outside $`\mathcal B_C(M)`$ has size at most $`\epsilon N`$ for a sufficiently large fixed $`C`$ and all large $`N`$. The hypotheses can be taken on the lists after all the reductions, by inclusion.

## 2. Full layers are in single bands

In any fixed finite merger for $`P`$, omit layers with zero limiting proportion. Each remaining layer has a positive proportion of selected labels. For some sufficiently large fixed $`C`$, a positive proportion of this layer is in one of the bands in $`\mathcal B_C(M)`$, along a further subsequence. Write its center as $`uM`$ for fixed positive rational $`u`$.

In the index box from §1, a fiber in direction $`i`$ contains $`\gg L_i`$ such points. Two with index difference $`\gg L_i`$ give

```math
|a_i|L_i\ll M/N.
```

One selected label then gives $`|h-uM|\ll M/N`$. It follows that **the entire layer in any fixed enlarged horizontal box** is in $`[uM-C'M/N,uM+C'M/N]`$ for a fixed $`C'`$ appropriate to the enlargement. All its speeds are positive for large $`N`$. They are distinct by the presentation reduction. This includes the bounding boxes with null boundary for [the mixed moment proof](mixed.md#1-a-full-layer-and-a-selection). Work on simultaneous further extractions for the countably many finite stages needed. Only occupied layers of positive limiting proportion are used for the comparison with full boxes.

## 3. Mixed moments and passage to the limit

We verify input 1 of [the shortened interval criterion](../raw-common/README.md#1-criterion), namely [the unconditional mixed identity (5)](../mixed-subcover/setup.md#2-counts-and-conditioning). Give $`W`$ one least-speed election, and use separate least-speed elections within the classes of $`P`$. Write $`Y_{I,J}`$ for two sparse counts multiplied retaining just pairs at different centers, and $`T_f`$ for the structural winning count with the prescribed intervals and bounded deterministic horizontal weights. We need

```math
\mathbb E[Y_{I,J}T_f]=m_I m_J\,\mathbb E T_f \tag{8}
```

in the limiting law, with $`m_I,m_J`$ the single sparse means. The tests have bounded scaled error windows with possibly varying endpoints.

At a fixed finite stage of the structural list, §2 applies. Use first $`W\cap\mathcal B_C(M)`$ with election within this intersection. For each fixed $`C`$ formula (8) is exactly [the mixed moment formula with elections](mixed.md#3-numerator-tests-and-elections). The band constants can be increased to accommodate the finitely many structural layers. Vanishing-density layers can be omitted in this assertion since together they change hit probabilities by $`o(1)`$ for any fixed enclosing window. At the level of single means, adding or removing labels within an election changes counts only at a center where an altered label lies in the enclosing window. Indeed if a new smaller speed displaces a tested hit, it too is in that window.

Here are details on taking the exhaustion. Use nested intersections at $`C\to\infty`$ and structural elections on increasing finite collections of parts, always within their respective classes. Take joint limiting laws of all truncated and full counts on a further subsequence. Let $`X^*,T^*`$ denote the sparse and structural counts using a fixed common enclosing centered window $`[-K,K]`$, without horizontal weights. Write $`X^*_j,T^*_j`$ for their versions in the exhaustion. These counts increase to the full ones in the joint law. They count covered centers separately in each election, and a smaller-speed winner there has at least as long an interval. Their expected increments to the full lists are bounded by the omitted raw means, at most $`2K/N`$ times the number of omitted labels. These bounds tend to zero in the successive limits. In particular the single means pass. One can also see this from bounded second moments on each finite union of bands and the same $`L^1`$ omission bound.

Applying the finite-stage identity gives

```math
\mathbb E[(X^*_j)_2 T^*_j]=(\mathbb E X^*_j)^2\mathbb E T^*_j
  \le (2K)^3,
  \qquad (n)_2=n(n-1).
```

Thus $`(X^*)_2 T^*`$ is integrable by monotone convergence. For the bounded tests in (8) all product terms at the truncated stages are dominated by this variable times a fixed weight bound. Count decisions change only at centers with a hit of an omitted label in the enclosing window. In particular the errors tend to zero in probability. Use dominated convergence on a further subsequence to pass (8). One may keep the structural stage fixed when passing to the full $`W`$. This proves (8) at every stage, including the full limiting law. The finite unions of interval tests needed at bounded scaled displacements use additivity, and the [usual velocity truncation](../mixed-subcover/setup.md#3-displacements-and-mixed-products) then applies as in the criterion.

## 4. Sparse scores and conclusion

For input 2 use any centered scaled radii in $`[0,1]`$, in particular the common intervals at the four shortenings in the criterion and at zero shortening. Apply a score at most one to each triple of different sparse winners, subject to a fixed cap $`k`$ on the total through every fixed pair. First restrict all three positions to $`W\cap\mathcal B_C(M)`$ with the original masks and scores. By (2) of [Three bands](bands.md#1-the-raw-estimate) the expected sum is at most the cube of the full raw mean plus $`o(1)`$, for fixed $`C`$. Triples using an omitted label have expected score at most

```math
12k\,|W\setminus\mathcal B_C(M)|/N
```

by the [different-center pair bound](../narrow-spread/geometry.md#1-a-pair-at-different-centers) applied with one other position. Sending $`C`$ to infinity removes this error. For a count $`x`$ of the sparse winners the score $`(x)_2\min((x-2)_+,k)`$ is obtained by dividing the per-pair weight equally over the available other winners. This proves the required input by truncation in the limiting law and monotone convergence.

Both inputs now hold on further subsequences as required. The [criterion](../raw-common/README.md#1-criterion) gives (1) with $`V`$ in place of $`U`$. The last step in [the statement](README.md#1-results) removes $`B`$ and proves both theorems.

For clarity, (8) gives **equality** for the mixed moment at the midpoint of every shortened interval. Thus both profile inequalities of [the final certificate](../raw-common/checks.md#2-two-uses-of-the-same-local-inequality) apply as stated. In those inequalities the mixed moment has nonnegative coefficient $`\beta`$ on the local side in both uses, and the quadratic interpolation varies $`z`$ alone. In the first use on the event of an initial miss by $`G`$, the lower bound on the complementary event is the conditional one already derived from first and second moments. The second use appends the initial hit indicator everywhere. Neither step needs the mixed moment identity conditional on that indicator.
