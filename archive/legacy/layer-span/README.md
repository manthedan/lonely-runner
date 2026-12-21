# Bounded total rank in the progression alternative

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

The [progression shape theorem](../rank-cutoff/README.md) bounds the number of shapes and their ranks, while allowing an unspecified bounded number of translates. Here we absorb the translations into the rank. We get one symmetric proper progression per shape, with an absolute bound on the sum of their ranks. The numerical rank bound is large. The key point is that the two-time argument survives splitting an individual class according to the span of its offsets.

## 1. Result

Use the notation and hypotheses of [the shape theorem](../rank-cutoff/README.md#1-the-result). In particular $`V`$ consists of at most $`N`$ distinct positive integer speeds,

```math
p_N(V)=\Pr_{\theta\in\mathbb R/\mathbb Z}
(\|v\theta\|>1/N\text{ for every }v\in V),
  \qquad H(v,w)=\max(v,w)/\gcd(v,w).
```

Fix $`\mu>b=2.702762943\ldots`$ as in [the four-omission bound](../four-omissions/README.md#1-weighted-triples).

**Theorem.** There are $`\delta>0,C<\infty,N_0`$ such that for $`N\ge N_0`$ and $`p_N(V)<\delta`$ at least one of the following holds.

1. At least $`\delta N^2`$ ordered pairs from $`V`$ have height at most $`N^{\mu-\delta}`$ and for some positive integer $`g`$,

```math
|V\cap g[1,N^{\mu-\delta}]|
  \ge N\exp(-C\log N/\log\log N)
```

where $`g[1,X]`$ denotes positive multiples of $`g`$ up to $`gX`$.
2. More than $`(5/18+\delta)N`$ speeds lie in a union of at most **18 symmetric proper generalized arithmetic progressions** of volume at most $`CN`$ each. Their ranks sum to at most $`32768`$. On each progression at most 127 side lengths exceed $`C`$. One of the progressions contains more than $`(1/37+\delta)N`$ speeds.

Each progression consists of the sums $`\sum_j a_j n_j`$ with integral coefficients and indices, $`|n_j|\le L_j`$ for positive integers $`L_j`$. The sums are distinct, the rank counts the indices and the volume is $`\prod_j(2L_j+1)`$. In particular there is no additional shift outside this description. Constants other than the explicit ones are ineffective.

## 2. Projection of layer coordinates

We use the following elementary lemma. Give finitely many vectors in a real vector space positive masses $`p_i`$, of total mass $`s`$, allowing the zero vector and repetitions. Fix a number $`\rho>0`$. There is a subspace $`L`$ spanned by some of the vectors, of dimension at most $`s/\rho`$, with the following property. Project modulo $`L`$ and discard the zero projections. Some Euclidean coordinates on this quotient, after normalization of each remaining projected vector to unit length $`u_i`$, satisfy

```math
\sum_i p_i u_i u_i^T\ \le\ \rho I. \tag{1}
```

Consequently each line in the quotient carries mass at most $`\rho`$. Given a unit vector $`u`$, total mass at $`|\langle u_i,u\rangle|\ge1/2`$ is at most $`4\rho`$.

**Proof.** Choose $`L`$ maximizing the mass in $`L`$ minus $`\rho\dim L`$, breaking ties by largest dimension. It suffices to consider spans of subsets, since replacing a space by the span of the given vectors it contains keeps the mass. Comparing with the zero subspace gives the dimension bound. In the quotient every nonzero subspace carries mass strictly less than $`\rho`$ times its dimension, by adjoining it to $`L`$ and using the tie rule. This concerns only the retained projections $`v_i`$.

In any initial Euclidean coordinates on the quotient of dimension $`l>0`$ maximize

```math
\rho\log\det A-\sum_i p_i\log(v_i^T A v_i)
  \quad\text{over }0<A\le I.
```

This expression tends to minus infinity at the singular boundary. Indeed take any sequence approaching that boundary. Pass to converging orthonormal eigenbases, with eigenvalues $`1\ge\lambda_1\ge\cdots\ge\lambda_l>0`$ and $`\lambda_l\to0`$. Assign each $`v_i`$ to the first nonzero coordinate in the limiting basis. For a vector assigned to $`j`$ we have $`v_i^T A v_i\gg_i\lambda_j`$. If $`r_j`$ is the mass assigned to $`j`$, then $`\sum_{j\ge h}(\rho-r_j)>0`$ for every $`h`$ by the subspace condition. Thus the objective is at most

```math
O(1)+\sum_{h=1}^l \log(\lambda_h/\lambda_{h-1})
\sum_{j\ge h}(\rho-r_j),\qquad \lambda_0=1,
```

which tends to minus infinity. This subsequence argument proves attainment.

At a maximizer vary $`A`$ to $`A^{1/2}(I-huu^T)A^{1/2}`$, $`u`$ unit, $`h\ge0`$ small. The right derivative is nonpositive. This gives (1) with $`u_i=A^{1/2}v_i/|A^{1/2}v_i|`$. The case of a zero quotient is immediate.

## 3. Applying the lemma

Suppose the theorem fails and use the [reduction and progression classes](../rank-cutoff/README.md#2-reduction-and-progression-classes) unchanged, with the counterexamples now violating the present conclusion. Keep the same almost covering minimal prefix, sparse list $`W`$, structural classes, separate elections and displacements $`h_s`$. Let the sparse winning mean be $`m_0>1`$ and the total winning mean $`3/2\le M\le2`$ as there. Put

```math
\rho=1/30000.
```

We work with a sequence of **finite approximations** indexed by $`j`$, each taken to a limiting law as $`N\to\infty`$ first. Keep only a fixed finite collection of structural parts, and impose $`Nvh_s\le R_j`$ at every required displacement for each retained label, sparse or structural. Use a further subsequence and a sufficiently large fixed $`R_j`$ so that the upper limiting proportion omitted is at most $`2^{-j}`$. This is possible by [tightness at the shifts](../rank-cutoff/counts.md#1-two-times). Include all left-over sparse labels satisfying the cutoffs. Elect afresh in the remaining part of each list. Use the merged presentations for each of the finitely many classes, dropping layers of zero limiting size. Make joint extractions for these countably many approximations. Both the single means and the displacement means converge to their full values as $`j\to\infty`$ by [the approximation argument](../rank-cutoff/counts.md#2-moment-proof).

Fix one such approximation. In each class of dimension $`d\le127`$ apply §2 to the layer vectors $`k`$ with masses

```math
p_k=\lim_{N\to\infty}\frac{2}{N}
\#\{\text{retained labels on layer }k\}.
```

Their sum over all classes is at most one by sparse strictness. Call all the labels on layers in $`L`$ the **core** of this class. The remaining labels of this class are grouped according to the lines of their nonzero projected layers in the quotient. The cores are defined using all the approximate data before choosing any of them. We do not split the classes of dimension at least 128 and do not count any of their layers in a core.

Order the finitely many cores by decreasing winning mean and append zeros. Extract so the ordered means converge termwise as $`j\to\infty`$. This does not assume consistency of the subspaces or of the ordering between approximations. Choose an initial segment of fixed length. At a uniform time let $`T`$ count retained winners in the chosen cores, $`X`$ all other retained winners. This is a partition of the counts, keeping the original election of each approximating class. Write $`t`$ for the limit of the mean of $`T`$ as $`j\to\infty`$, $`m=M-t`$, $`z`$ for the limiting mean of the first unchosen core.

By [the count bounds](counts.md) and [the certificate comparison](comparison.md) we have the very same step as in [the shape iteration](../rank-cutoff/README.md#3-forcing-successive-shapes). Whenever $`t\le5/9`$,

```math
z>\frac{G(t)}{k(1-t)}, \tag{2}
```

where $`G,k`$ are the piecewise cubic and the parameter of that iteration. Here the scalar $`k`$ is unrelated to layer vectors.

Apply the [iteration](../rank-cutoff/certificates.md#3-counting-the-steps) starting with no chosen core. At most 18 cores suffice to exceed $`5/9`$. The first already exceeds $`2/37`$. Hence in one sufficiently large fixed approximation, the labels in these cores have limiting proportion strictly above $`5/18`$, with more than $`1/37`$ from the first. Each label contributes at most $`2/N`$ to the mean.

Finally, each retained core lies in a single symmetric proper progression. In its merged presentation use the same [reduced horizontal basis](../rank-cutoff/README.md#3-forcing-successive-shapes) and take the corresponding box of volume $`O(N)`$. The finitely many integral layer vectors in the core generate a free abelian group of rank at most $`\dim L`$. Use a basis of this group and bound the integer coordinates of the retained layers by fixed constants. The resulting additional directions in the speed progression are the images of these basis vectors under the layer functional. Any collision would give a bounded relation in the merged presentation since all layer indices involved are bounded and all horizontal positions stay bounded. Thus the combined box gives the required proper progression with fixed bounds on the extra lengths. Summing the dimensions in §2 over the chosen classes bounds the total number of directions by

```math
18\cdot127+\rho^{-1}<32768.
```

Restoring the common factor gives the claimed conclusion for the original speeds and contradicts the counterexamples.

## 4. Exact checks

Run the [coefficient checks](check_projection.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_projection.py
```

The proof also uses the [shape certificates](../rank-cutoff/README.md#4-proof-map-and-checks). The new checks verify coefficient restrictions and rational margins used in the comparison, together with finite illustrations of the exceptional-pair estimates.
