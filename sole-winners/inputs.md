# Arithmetic inputs for the counts

[Statement and proof index](README.md)

## 1. Lists

Take at most $`N`$ speeds in $`V`$, bounded by $`N^C`$ for fixed $`C`$. The list almost covers at radius $`1/N`$. We use the following two settings.

* For a sparse $`V`$ let $`W\subseteq V`$ be obtained by deleting labels of total original winning mass $`o(1)`$ so that

```math
\#\{(v,w)\in W^2:H(v,w)\le DN\}=o_D(N^2)
  \quad(D>0\text{ fixed}). \tag{11}
```

This is possible by [Scale mass §2](../scale-mass/README.md#2-reduction-to-large-reduced-ratios). A fixed linear grid with positive relative mass would give $`\gg N^3`$ additive quadruples by Cauchy on its pair sums. Keep the original election of $`V`$ on $`W`$. Set $`e=0`$ identically.
* In the [minimal-prefix and presentation reduction](../raw-common/README.md#1-criterion), suppose the higher-dimensional presentation list has size $`o(N)`$, and discard it. Write $`V=W\sqcup G`$ for the resulting polynomially bounded list with $`W`$ the pruned sparse list satisfying (11) and $`G`$ the one-dimensional presentation classes. Use the internal election of $`W`$. Let $`e`$ indicate any hit in $`G`$ and suppose its limiting mean $`g`$ is below one. The prefix minimality in this setting means that no subsequence may lose a final segment of positive relative size while retaining almost coverage.

In both cases $`E(W)=o(N^3)`$ for additive energy, and $`W`$ with its indicated election together with $`e`$ covers except on a set of times of measure $`o(1)`$. In the second setting, whenever $`e=0`$ every active winner in $`W`$ also wins in $`V`$, since any smaller competing speed at the same center would hit.

Fix the exponent $`2.70<\beta<2.702`$ allowed as $`B`$ in [Residual grid](../residual-grid/README.md#1-statements). Partition $`W=A\sqcup B`$ and $`A=A_0\sqcup A_1`$ with the following properties.

1. $`A_0`$ lies on $`N^{o(1)}`$ grids of length $`N^{1+o(1)}`$.
2. $`\sup_d |A_1\cap d[N^\beta]|=o(N)`$.
3. Every grid of length $`N^{1+o(1)}`$ meets $`B`$ in $`o(N)`$ labels, including on further subsequences.

Write $`X,Y`$ for counts of hits by $`A,B`$ respectively, with the common election on $`W`$. Use limiting laws and means after taking subsequences as needed. Put

```math
a=\lim\mathbb E X,\quad r=\lim\mathbb E Y,\quad
w=\lim 2|A|/N,\quad R=\lim 2|B|/N.
```

The inequalities before [Lemma 1](pressure.md) follow by counting lengths. First and second moments on $`W`$ pass to the limit with the values in (1). With no indicator, this follows from (11) and [marked pair correlation at different centers](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers), including uniform integrability by [the tail bound for distinct centers](../distinct-tails/README.md). For either list of speeds in a pair calculation one may take any centered widths $`0\le a_v\le1`$ for the tests $`|N(vt-n)|\le a_v`$. The overlap kernel has support within twice the larger original length, maximum at most the shorter original length and variation at most twice that shorter length. Thus the same marked pair estimate and [the summed error calculation](../step-separation/products.md#3-summing-the-inside-pairs) apply. With the indicator, use [the conditional laws](../free-colors/README.md#1-substitution-lemma). They allow restrictions with the election unchanged. The joint assertion $`e+X+Y\ge1`$ follows by almost coverage.

## 2. Two cubic bounds

In any limiting law

```math
\mathbb E(x)_3\le
  \left(\lim\frac2N\sum_{v\in A}a_v\right)^3,\qquad
\mathbb E[Y(X)_2]\le Rw^2, \tag{12}
```

where $`x`$ uses centered widths $`a_v\in[0,1]`$ on $`A`$, keeping the election. The first bound includes $`X`$ itself. No test with two roles in $`B`$ is imposed.

For the first inequality one can elect afresh within $`A`$. This preserves every counted hit and increases or preserves the count. Now use [the three sparse positions](../residual-grid/sparse.md) on $`A`$, with $`A_0`$ on the short grids and $`A_1`$ as the part sparse on the longer grids. These bounds on centered tests use only the list assumptions, with no covering hypothesis in their proof. Work first with bounded truncations of the counts and then let the truncations increase.

For the second inequality, count ordered triples in $`B\times A\times A`$ only on times when the full count under the **internal** election of $`W`$ is at most a fixed $`K`$. It dominates $`X+Y`$ and has bounded mean. Pass to joint limits of both counts, so monotone removal of this truncation still gives the full left side. Give each desired triple unit score on retained times. The total score is bounded, there is a fixed pair cap, and each pair projection has atoms $`O_K(N^{-2})`$ by [the distinct-center bound](../divisibility-panels/rank.md#1-sampling-divisors).

Each of the three products meeting $`A_1`$ has the raw product upper bound by [the calculation for products meeting the remainder](../residual-grid/sparse.md#1-products-meeting-the-remainder). We check $`B\times A_0\times A_0`$ separately. Use the [three rectangle tests](../grid-blocks/local.md#2-three-tests-on-rectangles), with $`\mu`$ the expected restricted score and $`\pi`$ the product of raw single means. For the first two tests, [one outside position](../grid-blocks/scores.md#2-one-outside-position) proves the bound using the internal $`W`$ election on every role. Its hypotheses hold since our score is bounded above by that election and has the indicated full count cutoff. The bound by raw means follows immediately. The third test uses [two lists on grids](../two-grids/README.md#1-the-estimate) on every rectangle after assigning $`A_0`$ disjointly to its grids. The election masks are nonincreasing on divisibility of the numerator, and the indicated cutoff makes the scores uniformly integrable. By localization the upper bound follows away from triples entirely in one of the first finitely many blocks, with error tending to zero as the number of blocks increases. Each fixed block has $`o(N)`$ labels in $`B`$ by §1, so its internal triples cost $`o(1)`$ by the pair projection bound.

Summing the four products and passing to the joint limit, then removing the cutoff, proves (12). In particular we have all the hypotheses of (1). The use of raw means throughout (12) allows changes to the election in the comparison arguments.

## 3. Displacements with the indicator

For the second setting of §1 we justify the hypotheses used in [the mesh argument](mesh.md#2-with-the-indicator). Under the assumption of no sole hit as in Lemma 1 we have $`g<1/2`$, $`R<b=3/8-g/2`$, $`w>2-g-b`$, and use $`\tau`$ defined there with $`F_A(\tau)=s=w-(2-g-b)`$.

The values $`N\tau v`$ are tight under mass $`1/N`$ per speed on $`V`$. Otherwise as in [the slow prefix argument](../mixed-subcover/edges.md#3-choosing-the-times) split along a subsequence into slow labels with scaled speeds at most $`a_N`$ and fast ones at least $`b_N`$ with $`a_N,b_N\to\infty`$, $`a_N/b_N\to0`$, $`o(N)`$ intervening labels and positive relative mass on the fast side. The raw mass of fast labels in $`A`$ is at most $`s`$ since each contributes $`2/N`$ to $`F_A(\tau)`$. In $`B`$ it is at most $`R+o(1)`$. For $`G`$ use the raw upper bound $`2-w-R+o(1)`$. Thus the total is at most

```math
s+2-w+o(1)=g+b+o(1)<5/8+o(1).
```

For a fast label the probability of a hit on the slow miss set is its raw rate times that set's measure, up to $`O(a_N/(Nb_N))`$. Indeed the slow hits have at most $`2a_N/\tau`$ boundary points, so one sums the error over the fast periods meeting them, costing at most $`2/(Nv)`$ each at fast speed $`v`$. Consequently the slow prefix alone almost covers. This contradicts prefix minimality.

We can now use the [displacement argument](../mixed-subcover/setup.md#3-displacements-and-mixed-products) with the [substitution at polynomial height](../free-colors/README.md#1-substitution-lemma). Only the conditional first and second moments are needed. Restricting to any fixed finite set of displacements at bounded multiples of $`\tau`$, the indicators on $`G`$ are observed in the one-dimensional data. The sparse interval tests retain their single means and product pair means at distinct centers given those data. This applies separately to $`A,B`$, and to tests of common intervals, departures, arrivals and differences of nested departures. Indeed at bounded scaled velocity these are finite disjoint unions of intervals in the scaled error, depending on the label. Cut off larger scaled velocities first and then exhaust using tightness and the second moment bounds as in the cited argument. In particular at the midpoint we obtain the conditional first and second factorial moments stated in [the mesh comparison](mesh.md#1-the-lower-bound). This also supplies both conditional products used there.
