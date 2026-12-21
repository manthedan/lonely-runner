# A rectangle with one reference

[Statement](README.md#1-statement) · [Frequent changes](levels.md) · [The other primes](branches.md)

## 1. Distant triples

For any two labels $`y,z`$, the probability of hits at two different centers is at most $`4r_y r_z/N^2`$, by [the pair overlap bound](../ratio-root/unequal.md#2-pair-and-variance-bounds). It follows by summing the even decreasing overlap over nonzero multiples of the displacement spacing, with their common multiplicity. Thus the mass at any fixed pair is $`O_{K,R}(N^{-2})`$.

Put $`M=N^{a+5}`$. At any triple with $`D_0>M`$ in the support of the scores,

```math
\mu(x,y,z)\le \pi(x,y,z)+o(N^{-3}) \tag{3}
```

uniformly. Permute so $`H(y,z)\le N^a`$ and put $`Q=(y,z)`$, $`u=Q/(Q,x)`$. If $`u>N^2`$, condition on $`Qt\bmod1`$. The pair test including distinctness is determined, and the conditional probability of an $`x`$ hit is at most $`2r_x/N+1/u`$ since there are $`u`$ equally spaced possibilities. This proves (3) in this case.

Otherwise $`\max(y,z)/G\le N^{a+2}`$, so $`x>N^3\max(y,z)`$. There are $`O_R(\max(y,z)/N)`$ interval components of the distinct-center pair test. Indeed after division by $`Q`$, there are $`O_R(H(y,z)/N)`$ nonzero displacements by [the pair calculation](../exterior-scores/normals.md#1-a-pair), each giving at most one interval on the circle. Lift these by $`Q`$. On any interval the measure of $`x`$ hits differs from $`2r_x/N`$ times its length by $`O_R(1/(Nx))`$, by whole periods and the two ends. This gives (3).

## 2. Passing to one reference

Work on the disjoint union of the role lists, retaining separate copies of a label if necessary. Join labels of height at most $`M`$. Fix a small $`\delta>0`$. While some vertex has at least $`\delta N`$ remaining neighbors, record it as a reference and remove it and these neighbors. At most $`3/\delta`$ references occur. Use the rectangle for each reference consisting of all labels in each role at height at most $`M^2`$ from it. For $`D_0\le M`$ all three pair heights are at most $`M`$, so if one label was removed all three lie in the associated rectangle. Here we used $`H(v,w)\le H(v,b)H(b,w)`$ by reducing the product of the two ratios.

Among the remaining vertices there are $`O(\delta N^2)`$ adjacent pairs and thus only $`O_{K,R}(\delta)`$ score at $`D_0\le M`$. On triples outside the union of the rectangles use (3) for $`D_0>M`$. Take $`\delta`$ small in terms of the excess in (1). Partition the union by membership in the finitely many rectangles, using membership of each coordinate in each factor separately. One of the resulting rectangles must retain a fixed positive excess on a subsequence. Restrict to it and use any reference covering it. This gives property 1 with $`C=2(a+5)`$. We call this the reference rectangle. The rest of the proof works within it and uses its three lists.

## 3. Two comparisons

Within any rectangle $`X\times Y\times Z`$, count $`X`$ hits with multiplicity at each center truncated to $`K`$, calling the sum $`T_X`$. This is realized by retaining the $`K`$ widest intervals at each center before the time test, breaking ties by label. They are nested, so their count is the required minimum. The decision on $`v,n`$ depends only on $`v`$ and $`(v,n)`$, since the labels incident at the center are the multiples of $`v/(v,n)`$. We have $`\mathbb E T_X\le\sum_{x\in X}2r_x/N`$. Also $`\|T_X\|_2=O_{K,R}(1)`$ by the bound at a common center and §1.

For fixed $`J`$ let $`F`$ count raw $`Y,Z`$ hit pairs at distinct centers, clipped at $`J`$. The total score on the rectangle is bounded by $`T_X F`$ outside the event that the unclipped count exceeds $`J`$. This uses the completion cap for each fixed pair even when hits at multiple centers in $`X`$ are available. By §1 the exceptional measure is $`O_R(1/J)`$, so by uniform integrability its score cost tends to zero as $`J\to\infty`$.

Call a sequence of rectangles comparable if on **every** sequence of subrectangles $`A`$, also after passage to subsequences,

```math
\mu(A)\le\pi(A)+o(1). \tag{4}
```

Each of the following suffices, allowing permutations.

* For some $`B>0`$ and fixed $`\sigma>0`$, all $`y,z\le B`$ and all $`x>N^\sigma B`$.
* For some positive integer $`q`$, all $`y,z`$ are multiples of $`q`$ and
  $`\Pr_{k\bmod q}\{\exists x\in X:q/(q,x)\mid k\}=o(1)`$.

For the second test $`F`$ is measurable in $`qt\bmod1`$ and [Projection Cuts, Theorem 1](../projection-cuts/README.md#1-the-projection-theorem) gives $`\mathbb E[T_X F]=\mathbb E T_X\,\mathbb E F+o(1)`$ at fixed $`J`$, using weights divided by $`K`$. For the first, $`F`$ changes only at $`O(NB)`$ endpoints. Use the [fast averaging calculation](../step-separation/products.md#2-treating-one-role-separately) with ratio $`N^\sigma`$. Indeed averaging $`T_X`$ on shifts of absolute size at most $`1/(NB N^{\sigma/2})`$ costs $`o(1)`$ against $`F`$ by the boundary bound and Cauchy–Schwarz. The averaged count has upper and lower approximations by centered intervals of this radius times $`1+O_R(N^{-\sigma/2})`$, each with weight equal to its original length divided by twice the averaging radius. The total weight per center is $`O_{K,R}(N^{-\sigma/2})`$, so the [variance bound (3)](../projection-cuts/scales.md) applies. This gives the same comparison. In each case §1 bounds $`\mathbb E F`$ by the product of the two single masses. Send $`J`$ to infinity. All arguments still apply on subrectangles.
