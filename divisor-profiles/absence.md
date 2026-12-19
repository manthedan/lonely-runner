# Independence and conditioning on an empty set of hits

[Statements](README.md) · [Sampling identity](marks.md) · [Eliminating groups](elimination.md)

Use [the limiting record](marks.md), conditioning on the displacement parameter when present. Call the hits with $`0<a_i<1`$ interior points. We call a tuple independent below in the matroid sense.

## 1. A direct sum over frequencies

For an ordered tuple $`S`$ of different interior points, put

```math
b(S,y)=d(S+y)/d(S),\qquad d(\varnothing)=1,
```

when the denominator is positive. We claim that almost surely all such denominators are positive and, for each other interior point $`y`$, the ratio is either $`a_y`$ or one.

First restrict to marks in $`[\epsilon,1-\epsilon]`$ with $`0<\epsilon<1/2`$. At stage $`k`$ suppose the number of ordered tuples of length $`k`$ in this range has finite expectation and $`d(S)\ge\epsilon^k`$. Start at zero. In [equation (5)](marks.md#2-sampling-the-record) take the sum over such tuples in $`K`$ weighted by $`f(S)/d(S)^s`$, with $`f`$ bounded and nonnegative on the tuple data. Let $`g`$ first be a bounded nonnegative test on the same mark range. Taking expectations over the sample gives

```math
\mathbb E\sum_S f(S)\sum_{y\notin S}g(y)(1-b(S,y)^s)
  =\mathbb E\sum_S f(S)\int g(y)(1-a_y^s)\,d\rho(y).
\tag{6}
```

Let $`s\to\infty`$ by monotone convergence. This replaces $`1-b^s`$ by $`1_{\{b<1\}}`$ and $`1-a_y^s`$ by one. After subtraction, on extensions with $`b<1`$, the sums with weights $`b^s`$ agree in expectation with the integrals with weights $`a_y^s`$. Taking $`f=1`$ and using $`s=1,2`$ with the mark weights $`a_y`$ and one, as well as the limiting identity with weight $`a_y^2`$, makes the expected sum of $`(b-a_y)^2`$ on these extensions zero.

Let $`B=\bigcap_{i\in S}A_i`$ in the auxiliary space of the record, and $`d=d(S)`$. For $`b=1`$, $`A_y`$ contains $`B`$ up to null sets. Bessel's inequality for $`1_B-d`$ against the orthogonal centered indicators from [equation (4)](marks.md#1-limiting-records) gives

```math
\sum_{y:\,A_y\supseteq B}\frac{1-a_y}{a_y}\le\frac{1-d}{d}
```

over the restricted marks. This bounds the number of extensions with $`b=1`$ on this range. The induction closes by (6) in the limit and the ratio description. Exhaust the interior by countably many such ranges.

For a subset $`S`$ of the interior points define

```math
\operatorname{cl}(S)=\{y:d(S+y)=d(S)\},
```

taking $`y`$ only in the interior. In terms of events this asks that $`A_y`$ contain the intersection for $`S`$. The operator is extensive, monotone and idempotent. For exchange, suppose $`y`$ is in the closure after adding $`x`$, but was not there before. Then $`x`$ also was outside, and

```math
d(S+x+y)=a_x d(S).
```

If $`x`$ were outside the closure of $`S+y`$, this would equal $`a_xa_y d(S)`$, impossible. This proves exchange, hence gives a matroid. It is simple by (4). On independent sets $`d(S)=\prod_{x\in S}a_x`$. In a circuit, a minimal dependent set, deleting any one point gives an independent set with unchanged $`d`$. Comparing the products shows all its marks $`a_x`$ are equal. Thus the matroid is the direct sum of its restrictions to individual frequencies. At each frequency $`a`$ the formula $`d(S)=a^{r(S)}`$ holds by taking a basis.

## 2. Testing the closure

In the limiting record, the sampled interior points form a flat. For each $`S`$ and $`y\in\operatorname{cl}(S)`$ the probabilities of keeping $`S`$ and keeping $`S+y`$ are identical. There are only finitely many tests per record. Thus whenever $`S`$ is kept, its entire closure is present and can be recovered inside $`K`$ by comparing the recorded $`d`$ values. The entire subrecord of frequency one is present as well.

Consequently we may use weights $`f(S)`$ determined by the tuple, its full closure and the frequency-one subrecord, with their induced data. Applying (5) again to the sum of $`f(S)/d(S)^s`$ over tuples in $`K`$ and taking $`s\to\infty`$ gives

```math
\mathbb E\sum_S f(S)
\sum_{y\notin\operatorname{cl}(S)}g(y)
  = \left(\mathbb E\sum_S f(S)\right)\int g\,d\rho.
\tag{7}
```

Here $`S`$ ranges over ordered interior tuples of fixed length, and $`g`$ is supported on frequencies below one. The sums over $`y`$ now allow frequency zero, where $`d(S+y)=0`$. Only nonnegative tests and monotone convergence are needed, since the sampling identity for nonnegative tests holds already in the limit. The identity includes the empty tuple. In particular the expected number of ordered independent tuples with successive mark requirements $`E_1,\ldots,E_k`$ in the interior is $`\prod_i\rho(E_i)`$, by adjoining points successively.

## 3. Conditioning on absence

Let $`U,W`$ be disjoint Borel sets of interior **frequencies**, including all types at each chosen frequency. Write $`F`$ for the event of no points from $`U`$, intersected with any event on the frequency-one subrecord. For mark requirements $`E_i`$ on $`W`$, let $`I(E_1,\ldots,E_k)`$ count ordered independent tuples satisfying them. Then

```math
\mathbb E[1_F I(E_1,\ldots,E_k)]
  =\Pr(F)\prod_{i=1}^k\rho(E_i).
\tag{8}
```

We may also use a single count at frequency zero in place of the independent tuple count, with the corresponding single mean.

To prove this, restrict the matroid to the points of $`U`$ with their inherited order. A broken circuit is a circuit with its least point removed. Let $`B_j`$ count $`j`$-element subsets containing no broken circuit. Then

```math
1_{\{\text{no points from }U\}}=\sum_{j\ge0}(-1)^j B_j.
```

Indeed start with the alternating sum over all subsets. If some broken circuit is present, toggle the greatest possible missing head of a circuit, meaning the greatest point $`x`$ such that a circuit with least point $`x`$ has all its other points in the subset. The point $`x`$ itself can be present or absent. Eligibility of $`x`$ and of every greater point is unchanged, giving cancellation.

All subsets counted by $`B_j`$ are independent. Membership in this count is determined by the subset and its closure, since any head under consideration lies in that closure. Append independent points of $`W`$ successively. The direct sum property makes the combined tuple independent, and at each step the original closure in $`U`$ is still recoverable from the larger closure. Therefore (7) gives the required product identity termwise with $`B_j`$ and the frequency-one test in place of $`1_F`$. For frequency zero use just one extension. Finally

```math
\mathbb E B_j\le \frac{\rho(U)^j}{j!},
```

where $`\rho(U)`$ counts all types in $`U`$. The same bound times the product of the required means holds with the appended tuple. Thus these alternating sums converge absolutely in expectation. This proves (8).

## 4. Third moments

At either single endpoint, triangles of frequency $`a`$ with $`1/a`$ not a prime power are absent almost surely. It suffices to check atoms of $`\mu`$, since (7) gives product intensity on pairs of interior points, and a pair of equal frequencies outside these atoms has zero product measure.

For each such atom take the corresponding slowly shrinking frequency band from [the limiting construction](marks.md#1-limiting-records), extracting further if needed. The labels there satisfy the [homogeneous hypotheses](../divisibility-panels/README.md#1-the-theorem). Use the original winning intervals on those labels. The [transport proof](../divisibility-panels/transport.md) applies unchanged. Indeed the masks are still gcd-dependent and nonincreasing, no center is counted twice, and the square bound holds by domination by the original winners. The growth argument uses only the single-frequency containment probabilities and pair count on the band. Its triangles are exactly those of the full matroid restricted to these points. The endpoint marginal is uniform in time also when fixing the displacement parameter. This establishes the assertion simultaneously for the countably many atoms.

Thus at any such fixed frequency the first three falling factorial moments at one endpoint under (8) are the three powers of the mean whenever $`\Pr(F)>0`$. On the union of the two endpoints we use only second moments, for which simplicity suffices.
