# Order estimates on seven gaps

[Main results and proof index](README.md)

Use the [three alternatives](local.md#2-forced-and-flexible-gaps). For $`k=9,10`$ put $`h=k-6`$ and let $`X`$ be uniform on the central section $`\sum_i X_i=k/2`$ of the unit cube. For a word $`s`$ of seven bits and a set $`U`$ of gaps define

```math
C(X,s,U)=\min_{i_0<\cdots<i_{h-1}}
\sum_{j=0}^{h-1}|X_{i_j}-s_{i_j-j}|,
```

allowing each gap in $`U`$ at most once. Slots and gaps start at zero. Number a word or set of gaps by the integer with bit $`i`$ indicating $`s_i=1`$ or membership of $`i`$ respectively.

We show that the expected minimum over available words and placements is at most $`.6013`$ in either alternative at nine slots and $`.9261`$ at ten. Complement every word for the calculation. This preserves the expectation by $`X\mapsto1-X`$ and makes the last bit zero. Thus words have numbers from 0 through 63.

## 1. Nine positions

With one flexible gap $`i`$ check all $`64\cdot6=384`$ pairs consisting of a word $`s`$ with unrestricted placements and the word obtained by changing bit $`i`$, with that gap usable at most once. The maximum upper bound on the expected minimum is $`757627649/1260000000<.6013`$.

With at least two flexible gaps suppose some family $`\mathcal W`$ has available minimum with expectation greater than $`.6013`$. Then every pair of different words in $`\mathcal W`$ survives the following deletions in a graph on the 64 words.

* Begin with all edges. For each pair use $`U=\{0,\ldots,5\}`$ so that only the last gap can repeat. Delete the edge when the upper bound on the expectation of the minimum of the two costs is at most $`.6013`$.
* At each subsequent round test every surviving edge $`\{s,t\}`$ with Hamming distance at least two. Form a set consisting of $`s,t`$ and all their common neighbors in the current graph. Use for $`U`$ the gaps on which at least two words of this set disagree. Delete that edge under the same test. Keep the graph fixed until the end of the round.

Indeed if $`\mathcal W`$ still spans a complete graph and $`s,t\in\mathcal W`$, every word of $`\mathcal W`$ is in the indicated set. Thus $`U`$ contains all the flexible gaps, since every flexible bit varies in $`\mathcal W`$. The placements used by the test are available. Deletion is impossible for this pair.

The successive numbers of tests and deletions are

```math
(2016,1714),\quad(116,102),\quad(14,12),\quad(2,2).
```

No edge at distance two or more survives, contrary to the required variation of $`\mathcal W`$.

## 2. Ten positions

There is one word with unrestricted placements. Up to complement and reversal it suffices to check 36 words, keeping the smallest integer in each orbit. Reversal acts by reversing the slot order and the seven gaps. For all representatives other than $`3,7`$, ordinary ranks give an upper bound of $`140018856533/151200000000<.9261`$.

For $`3,7`$ use the signed ranks of Section 3. The word has $`a=2,3`$ initial ones respectively. For a placement with $`j`$ sign-one extras, those extras can occupy any $`j`$ of the first $`a+j-1`$ slots. The remaining $`4-j`$ extras can occupy any $`4-j`$ slots starting at index $`a+j`$. These statements follow from the last sign-one position and first sign-zero position, using gap indices $`i_l-l`$. Hence the minimum is invariant under permuting the first $`a`$ slots and independently the last $`7-a`$ slots. It suffices to take orders sorted within each of these two groups. The bounds are respectively

```math
\frac{19371636241460322817}{21159871488000000000},
  \qquad
  \frac{16324258268652870643}{17633226240000000000},
```

both below $`.9261`$.

## 3. Reproduction

The minimum in each test is concave, being the minimum of affine functions on the cube. Thus using the mean coordinates of a cell gives an upper bound on its conditional expectation.

The [Python checker](check_placements.py) computes these means by the [ordinary order formula](../three-omissions/clipping.md#2-orders-and-the-midpoint-split) on the central section or the [signed order formula](../three-omissions/clipping.md#3-orders-of-distances-to-the-midpoint). Ordinary ranks condition on the increasing order of the coordinates. Signed ranks order their distances to the midpoint and record their signs relative to the midpoint. This gives 520 positive-weight sign choices at ten positions. Each mean list is averaged over all permutations of its labels with the symmetry reduction of Section 2 when applicable.

Round each mean to the nearest multiple of $`10^{-6}`$, adding $`h/(2\cdot10^6)`$ to the resulting upper bound to allow for rounding. Each admissible cost uses exactly $`h`$ different slots. In [the integer loop](placements.cpp) an array holds the best cost for each number of extras placed so far. Process gaps in order. In gap $`g`$ one may add a new extra after $`j`$ others by paying the cost in slot $`g+j`$. Process $`j`$ in increasing order when repetitions are allowed, and in decreasing order when the gap may be used at most once. This gives precisely the required minimum. Each sum before division is at most $`4\cdot10^6\cdot10!`$, within signed 64-bit range. All weighting across cells is rational.
