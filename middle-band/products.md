# Finding an excess on products outside common planes

[Results](README.md) · [The height cut](height.md)

## 1. The sparse lists

Suppose that at some prescribed $`H_N\to\infty`$ the minimum miss probability on a grid of length $`NH_N`$ stays bounded away from zero along an almost cover. Before any scaling, keep the original fractions $`\omega_v`$ defined in [the statement](README.md). As in [Intermediate Pairs §3](../medium-pairs/README.md#3-the-limit-argument), take a weak limit of the empirical measures $`N^{-1}\sum_{v\in V}\delta_{\omega_v}`$ and remove the atom at zero by deleting $`\omega_v<\epsilon_N`$ for a sufficiently slowly vanishing threshold. The lost probability is at most $`2\epsilon_N`$ since each time originally covered had at least one winning interval. Thus in the retained list

```math
\lim_{c\downarrow0}\limsup_{N\to\infty}
N^{-1}\#\{v:\omega_v<c\}=0. \tag{1}
```

Keep an almost-covering sublist on one $`g[N^C]`$, with $`C>1`$ absolute, by [the polynomial reduction](../fixed-height/README.md), and divide by $`g`$. This preserves reduced heights, energy and miss probabilities. Any grid found for the divided sublist would lift to the original one. Work at the original parameter $`N`$.

Use [the positive excess and localization through (11)](../critical-triples/reduction.md#1-a-positive-excess). Its mixed alternative in (9) is now impossible by [the mixed identity at arbitrary heights](../prime-mixed/README.md#1-the-theorem). Thus we have a common list $`W`$ of at most $`N`$ divided labels with $`E_+(W)=o(N^3)`$ and $`o_J(N^2)`$ pairs of height $`\le JN`$ for each fixed $`J`$. We recall the output on a further subsequence.

* Elect winners in $`W`$. Use the shortened intervals $`|N(vt-n)|\le r_v`$ with $`0\le r_v\le1`$ from [the criterion](../raw-common/README.md#1-criterion). Let $`\mu`$ be expected counts of ordered triples of winning hits with distinct centers, restricted to times with at most $`K`$ winners at the enclosing radius $`1/N`$. The cutoff $`K`$ is fixed. Let $`\pi`$ be the product measure on labels with masses $`2r_v/N`$ at each position.
* There are a rectangle $`Q`$ of three sublists, a constant $`\eta>0`$ and $`\beta>0`$ with

```math
\mu(Q\cap L)>\pi(Q)+\eta,\qquad
L=\{(x_1,x_2,x_3):\min_{j<k} H(x_j,x_k)>N^{1+\beta}\}. \tag{2}
```

In particular the contributing score is at most one at each triple and has cap $`K`$ on completions at every fixed pair and time. Each pair has $`\mu`$-mass $`O_K(N^{-2})`$ by [the displacement bound](../exterior-scores/normals.md#1-a-pair). All restrictions below keep the same election and cutoff.

## 2. Selecting the products

**Lemma.** After passage to a subsequence and a permutation of positions, (2) holds with some possibly smaller fixed $`\eta>0`$ and $`Q`$ replaced by a disjoint union $`\mathcal U`$ of $`N^{o(1)}`$ products inside $`Q`$ with both of the following exclusions for fixed $`\kappa>0`$ on each product $`X_1\times X_2\times X_3`$.

1. Neither $`X_1`$ nor $`X_2`$ has at least $`N^{1-\kappa}`$ labels on one $`b[N^{1+\kappa}]`$.
2. No centered integral progression $`\{a i+b j: |i|\le I,\ |j|\le J\}`$ of volume $`(2I+1)(2J+1)\le N^{1+\kappa}`$ has at least $`N^{1-\kappa}`$ labels from each of the three positions.

**Proof.** Suppose that every such family on every subsequence has the product upper bound $`\mu(\mathcal U\cap L)\le\pi(\mathcal U)+o(1)`$. Permutations varying with the product are then allowed by splitting into at most six families.

Apply [the partition into grids and planar parts](../relative-grid/parts.md) to $`W`$ with $`P=N^C`$, $`G=1`$, so all the numerator coordinates are the actual labels and their denominators are one. Intersect each ordered product in the [aggregation argument §§1–3](../relative-grid/aggregate.md#1-products-with-grid-positions) with $`Q`$. The partition concerns only the labels. Use it with an arbitrarily small fixed deletion tolerance $`\varepsilon`$. The checks in [the larger scale argument §4](../taller-grid/descent.md#4-proof-of-the-local-claim) for Classes and Parts apply for this fixed polynomial $`P`$ as well, choosing $`2\rho C<1`$ in the translate intersection estimate. Indeed $`P^{o(1)}=N^{o(1)}`$, and the divisor bounds there hold on $`[1,NP]`$. No iteration in the size of the grid is needed.

We specify the comparisons in this use of aggregation.

* Two positions in one fixed class give heights at most $`NP^{o(1)}`$, so their score on $`L`$ is zero. The height cut in the aggregation is already available, using for instance $`0<\lambda<\beta/C`$. The cap bounds the loss at all deleted pairs, and at deleted labels the loss is $`O_K(\varepsilon)+o(1)`$.
* On products with two positions in grids, [Two Grids](../two-grids/README.md#1-the-estimate) gives the required upper bound in aggregate. Its height hypothesis is polynomial, and its pair gap holds on the score. All the grid pieces in a role are disjoint and their number is subpower. Winning single means are bounded by the raw means.
* On the other [exterior configurations](../relative-grid/exterior.md#1-the-configurations), use [the geometric argument for boxes](../taller-grid/boxes.md). Only the geometric conclusion of that argument is used here. It gives exactly the two exclusions of this lemma. The proof uses ordinary grid exclusions, cardinalities, volumes, compatibility and the translate conditions, all with fixed gaps against subpowers. The size of an individual label is immaterial. The assumed product bound therefore applies.

* In particular the incompatible boxes in [aggregation §3](../relative-grid/aggregate.md#3-ordinary-products) have the fixed-tolerance version of this bound. For a given incompatibility exponent, failure at one tolerance for every small fixed count and volume exponent would, by letting those exponents decrease slowly, contradict the bound just obtained for subpower losses. Choose this exponent first. The products with a rank-two exclusion on one position are handled for the resulting fixed exponent, on each entire remainder.
* Finally the products (1)–(2) in that aggregation have the plane comparison [in the pure case](../critical-triples/local.md#2-the-score-comparisons-we-need). In each plane at least two rows are shifted. The relative height is bounded below by a fixed positive power of $`P`$, and the generators have polynomial size by [Parts §§2–3](../relative-grid/parts.md#2-planes-at-each-fixed-step). The upper bound uses separate centered radii and the original scores. Only finitely many such planes are involved at the fixed truncations.

Thus after sending the auxiliary tolerances to zero in that argument, disjointness bounds $`\mu(Q\cap L)`$ by $`\pi(Q)+O_K(\varepsilon)+o(1)`$. This contradicts (2) and proves the lemma.

## 3. Removing neighbors of small height

On all the products of the lemma the first two roles can be restricted to labels whose original speeds lie outside $`D_\xi(V)`$, for some fixed $`\xi>0`$. Indeed for every $`\xi_N\downarrow0`$, [sampling anchors and then dividing](../many-grids/README.md#4-neighbors-and-uniform-thresholds) puts all divided survivors of $`D_{\xi_N}(V)`$ on $`N^{o(1)}`$ grids of lengths $`N^{1+o(1)}`$. This uses the polynomial bound only after division, and the anchors can be taken from the entire input. The first exclusion therefore bounds their total number across the first two roles by $`N^{1-\kappa+o(1)}`$. The cap loses $`o(1)`$ in the comparison. A fixed $`\xi>0`$ losing less than half the excess exists by diagonalization.

Likewise by (1) impose $`\omega_v\ge c`$ throughout all three roles with $`c>0`$ sufficiently small, losing less than half of the remaining excess by the pair bound. All restrictions reduce the right side as well. This proves the assertion with fixed positive excess after both cuts.
