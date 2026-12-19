# Three roles with at least two grid indices

[Statement](README.md) · [Decomposition](groups.md) · [Cubic estimates](moments.md)

## 1. Tests and cutoffs

Use the lists of [the decomposition](groups.md). The scaled errors are $`N(vt-n)`$, tested in arbitrary label intervals inside $`[-R,R]`$ for fixed $`R`$. We have either three sparse roles in $`W`$, or two sparse roles in $`W`$ and a raw role in a fixed structural box of $`P`$. Sparse roles may be sublists, retaining the winner masks of the whole sparse list. The raw role is any selection of distinct positive labels in this box, assigned to its grid index. We may multiply **all** sparse labels by a fixed positive integer $`b`$ with unchanged numerator masks, keeping the same grid indices. In the three-sparse case take $`b=1`$.

Take nonnegative scores on ordered triples of hits at three distinct centers, bounded by one and with a fixed pointwise cap $`k`$ through any pair of positions and labels. We first keep scores only when the count on the full sparse list at enclosing radius $`R`$ is at most $`K`$ and, if used, the count on the full raw box of positive labels there is at most $`K`$. Both constants are fixed. In the applications the scores need only be given on this event. We will remove cutoffs [in the cubic argument](moments.md).

Partition each role into groups by its grid index. Use the **within-group** sparse election, made on the whole sparse part of the group. At cost $`o(1)`$ in the expected score we may require the within-group and global sparse winning hits to agree throughout the enclosing intervals, by [the election estimate](groups.md#1-cleaning-the-indices) and boundedness on the cutoff. Multiplying all sparse speeds by $`b`$ preserves this estimate by time dilation. Discard the exceptional raw labels for (4) there as well, at cost $`o(1)`$ by their first moment and the cutoff. For group $`i`$ in role $`l`$ let $`m_{li}`$ be the sum of the individual hit probabilities using the group election for sparse roles and all numerators for the raw role.

We claim that the expected sum of scores on products with at least two different indices is bounded by

```math
\sum_{(i,j,h)\ {\mathrm{not\ all\ equal}}} m_{1i}m_{2j}m_{3h}+o(1).
\tag{7}
```

Here the inequality with $`o(1)`$ means the upper limit of the difference is nonpositive.

## 2. Treating one role separately

Choose $`D=N^{\gamma_N}`$ with $`\gamma_N\to0`$ so slowly that all subpower losses below, including the number of products, are $`D^{o(1)}`$. This is possible by taking $`\gamma_N`$ to dominate the finitely many uniform subpower exponents, including the polynomial-height divisor bound and the losses in (4). Require $`D\to\infty`$. For each product apply the first available one of the following tests, with a fixed tie rule.

* One step exceeds both others by a factor at least $`D`$. Use its role as the outside role.
* Two steps have gcd $`Q`$, and the third step $`a`$ satisfies $`Q/\gcd(Q,a)\ge D`$. Use the third role as the outside role.

If exactly two indices coincide, a test always applies for large $`N`$. Indeed with repeated step $`a_i`$ and single step $`a_j`$, either $`a_i/\gcd(a_i,a_j)\ge D`$ or (1) forces $`a_j/a_i\ge N^\delta/D`$. The tests use the assigned steps, with fixed $`b`$ absorbed into the inner indices.

For a product passing one of the tests, bound its scores by $`F X`$. Here $`F`$ counts pairs from the two inside roles at distinct centers with the prescribed intervals, clipped at $`K^2`$, using the group elections and the raw selection if present. The outside count $`X`$ uses its group election if sparse. For an outside raw role keep just the first $`K`$ labels in speed order at each center of that role. This covers every contributing raw hit on the cutoff, since any smaller speed there also hit at enclosing radius. The resulting mask is gcd-dependent with total weight at a center at most $`K`$. Thus $`\mathbb E X`$ is at most the corresponding single mean. By [the weighted variance estimate](../projection-cuts/scales.md) $`\|X\|_2=O_{R,K}(1)`$. All estimates allow lists of size $`O(N)`$ by splitting into boundedly many lists, preserving masks.

We have for an absolute $`c>0`$,

```math
\mathbb E F X =\mathbb E F\,\mathbb E X+O_{R,K}(D^{-c})
\tag{8}
```

with fixed size and dilation bounds also allowed in the constant. Crucially, the clipping in $`F`$ uses only the two inside roles. It does not retain any cut or selection depending on the outside count.

For the second test, $`F`$ is measurable in $`Qt\bmod1`$, since $`Q`$ divides both inside steps. Indeed the shifts by $`1/Q`$ preserve their group elections, errors and comparisons of centers. Write $`d=Q/\gcd(Q,a)`$. The possible outside denominators relative to $`Q`$ are $`d/\gcd(d,u)`$ for the outside indices $`u`$, including any fixed factor $`b`$. They are at least $`D^{1-o(1)}`$ by (4), and their number is at most the divisor count of $`d`$, which is $`D^{o(1)}`$. Thus [the projection theorem](../projection-cuts/README.md#1-the-projection-theorem) gives (8) by its power bound and Cauchy–Schwarz.

For the first test we give the rates in the [fast-speed estimate](../relative-grid/outer.md#2-faster-speeds). The smallest outside speed exceeds a common upper bound $`B`$ for inside speeds by a factor at least $`D^{1-o(1)}`$, by (4). The function $`F`$ has $`O(NB)`$ boundary points on the circle, from the original intervals. Average $`X`$ over translations of size at most $`r=1/(NB\sqrt D)`$. Against $`F`$ this costs $`O_{R,K}(D^{-1/4})`$ by the boundary measure and Cauchy–Schwarz. The average is bounded above and below by sums of centered intervals of radii $`r(1\pm O_R(D^{-1/2+o(1)}))`$ with each weight the original marked length divided by $`2r`$. The total weight at a common center is $`O_{R,K}(D^{-1/2+o(1)})`$, constant on reduced numerators of a given denominator. The two means differ from $`\mathbb E X`$ by $`O_{R,K}(D^{-1/2+o(1)})`$. Apply [the variance bound (3)](../projection-cuts/scales.md) with exponent $`1/2`$ to obtain (8), for example with $`c=1/10`$.

## 3. Summing the inside pairs

The errors of (8) sum to $`o(1)`$. We justify replacing $`\mathbb E F`$ in the upper bound by the product of the two inside means with total error $`o(1)`$ after weighting by the outside means.

For two sparse roles remove the clipping for an upper bound. Use [the marked pair formula (6)](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) with the within-group gcd masks. The small-pair condition is [our (6)](groups.md#3-presentations), unchanged by a common fixed dilation. The total absolute error over the label pairs is $`o(1)`$. Indeed at each pair the overlap of the error intervals as a function of the displacement, scaled by the larger length scale $`2/(N\min(v,w))`$ and divided by the smaller, has bounded support, norm and total variation. Its integral in unscaled units is the product of interval lengths. Apply the pair formula in each orientation with the sign of the error chosen separately for each pair. This estimate suffices since the outside means sum to $`O(1)`$ for any given inside pair and choice of roles.

For one sparse and one raw role in **different** groups the identical argument applies to those cross pairs. They satisfy (5) of [the decomposition](groups.md#1-cleaning-the-indices), also with a fixed dilation on one side. Only the cross pairs need this property. Explicitly, in the proof of the pair formula the small-height exceptions are discarded only where the test is nonzero, each at cost $`O_R(N^{-2})`$ at distinct centers. The exceptional-prime estimate is on the entire union and does not use a lower bound on heights. All other estimates are per pair. Multiplicities of at most two in combining lists are harmless, or one can split into the roles and keep the two marks separate.

For the same grid index in a sparse and a raw role there is only one possible inside pair of groups, since the raw box is fixed. Bound the clipped pair count by the product of the two single counts clipped separately at $`K^2`$. In a joint limiting law the sparse count here can use the original sparse election by Section 1. The raw count has its limiting single mean by the structural full-window bound. The conditional first moment with [one extra structural line](../free-colors/README.md#1-substitution-lemma) gives the product of the single means for the expectation of the **unclipped** product in the limit. Indeed sum the individual raw column tests, each involving just one line, first on compact charts and then by nonnegative exhaustion. The same comparison works for a fixed dilation of the sparse speeds by applying that lemma to the dilated sparse list. The clipped single products are bounded, so this gives the needed upper limit for $`\mathbb E F`$. The sum of the remaining outside means is bounded.

## 4. Remaining products

There are three different indices. Divide out the common gcd of their steps. Since both tests in Section 2 failed, the two largest reduced steps agree up to a factor $`D=N^{o(1)}`$ and every pair of reduced steps has gcd at most $`D`$. The largest is at least $`N^\delta`$ by (1), and at most $`N^{1/2+o(1)}`$ by (2). Thus the [three-grid product theorem](../grid-lifts/README.md#1-product-upper-bound) applies to all remaining ordered products at once. Use the within-group sparse masks, which are nonincreasing in divisibility of the gcd also on multiplying the sparse speeds by $`b`$ with numerator masks unchanged. Use unit marks in the raw role. The products are disjoint, their number is subpower, and total scores are bounded on our cutoff. This proves the remaining part of (7).
