# Passing to the covering inequalities

[Statement](README.md) · [The outside estimate](outside.md) · [The rectangle](corners.md)

## 1. The two estimates

First work on each counterexample sequence at fixed $`k`$ in [the preparation](README.md#3-merging-the-grids). Allow arbitrary restrictions followed by division by a common divisor of the retained speeds. Allow further restrictions at will. Write $`G,W`$ for the resulting lists. We still have at most $`C_k`$ translated progressions of length $`C_kN`$ and a sparse list. Elect the least speed at a center within any sublist of $`W`$ and allow subsequent restrictions keeping the same masks. A count uses one interval per speed in the scaled error $`N(vt-n)`$, in a fixed bounded range.

* For two such counts $`Z_1,Z_2`$ write $`Y`$ for the count of their ordered pairs with distinct centers in a common real lift. Write $`M_i=\mathbb E Z_i`$. For any fixed Boolean combination $`U`$ of hits of sublists of $`G`$ at displacements $`u`$ with $`N|u|v`$ bounded for the labels tested at each displacement, we have

```math
\mathbb E[1_U Z_i]=\Pr(U)M_i+o(1),\qquad
\mathbb E[1_U Y]=\Pr(U)M_1 M_2+o(1).
\tag{1}
```

* Use [the outside estimate (3)](outside.md#1-the-claim) for the choices given there with the separation ratio at least $`\log N`$. Only the initial time is used for the translated tests here. Impose fixed polynomial bounds on the speeds and moduli and fixed bounds on the numbers of tests and counts and the ranges of the error intervals.

For (1) apply [the two-count theorem and Corollary 2](../slope-colors/README.md#1-statement). Multiplying a numerator preserves losses. All translated factors are one-dimensional after [merging comparable bases](../progressions/bases.md#1-presentations). On any fixed layer of a merged factor write the labels in the form $`(a j+h)/l`$, where $`l`$ is fixed, $`|j|=O(N)`$ and $`h`$ is the offset combination for this layer. Discard tests with $`o(N)`$ labels at cost $`o(1)`$ in probability, passing to subsequences. For a positive limiting proportion the spread is at least a constant times $`Na`$, taking $`a>0`$. Thus $`N^2|u|a`$ is bounded. By one tested label, $`N|u h|`$ is also bounded. The shifted error differs from the original by

```math
\frac{N^2 u a}{l}\,\frac jN+\frac{Nu h}{l}.
```

Pass to limits of these coefficients. The marked observation at the initial time suffices, by compact truncation and the Haar null boundaries for nonzero points. This uses bounds on the actual offset combination only. Uniform integrability in the two-count theorem permits the approximation.

Both estimates are uniform by contradiction along arbitrary sequences of the choices. Choose one example for each $`k`$ with $`N`$ increasing, $`E(W)\le N^3/k`$ before restriction, the size conditions of [the preparation](README.md#3-merging-the-grids), and errors at most $`1/k`$ for all these choices with the fixed bounds up to $`k`$. This includes bounds on the displacement products in (1) and the polynomial exponents in the second estimate. On this diagonal we may carry out the whole preparation and use both estimates although the number of translated progressions can grow.

A useful consequence of (1) is [conditioning on the binary path](../gap-grids/laws.md#2-conditioning-on-a-path) of hits of $`G`$. Whenever $`N\tau v`$ is tight in mass $`1/N`$ per label, use any fixed mesh of spacing $`\tau/J`$. For a fixed finite number of sites, truncate the speeds of both lists to $`N\tau v\le A`$. The ordinary, common, departure and arrival tests there are then interval tests in a bounded range at time zero. Preserve all election masks. Remove the cutoff by tightness and uniform integrability. In detail, every omitted sparse count is bounded by an ordinary count at one endpoint and its mean is small. The full endpoint counts have uniformly integrable squares by the unconditional two-count theorem on the diagonal, using a single election in each square. Products are controlled by these squares. Omitted tests of $`G`$ cost small probability. This proves the cylinder identities and thus the conditional identities of the cited argument, including for different elections. Take the limit in $`A`$ before refining the mesh. The same reasoning allows these sparse tests in the second estimate above, with $`G`$ still tested only at the initial time.

## 2. One or two grids

Suppose that at most two enlarged grids remain, each of length at most $`N^{4/3+o(1)}`$. No separation is assumed. We prove the cubic bound in [the criterion for shortened intervals](../raw-common/README.md#1-criterion). Give all of $`W`$ a **single** election. For any $`\tau\ge0`$ put $`a_v=(1-N\tau v/2)_+`$ and use centered hit tests of scaled radius $`a_v`$ at a uniform time. Write $`x`$ for the total winning count and

```math
H(S)=\frac2N\sum_{v\in S}a_v.
```

In any limiting law we claim

```math
\mathbb E(x)_3\le\lim H(W)^3. \tag{2}
```

Here and below take subsequences for the finitely many required limits. Split $`W`$ into disjoint families assigned to the grids. In each ordered triple of family choices there are two positions in the same family, say $`U`$ assigned to the enlarged grid $`C`$. Split the third family into the part inside $`C`$ and the part outside. We bound the contributions by the products of the corresponding $`H`$ values, with limits understood.

For the inside part $`S`$, truncate the total triple count to $`x\le K`$. All contributing centers are distinct and all the contributing winners still win within $`C`$. Divide by its step and use [the centered score estimate](../residual-grid/widths.md) on $`U,U,S`$, permuted as necessary. The cutoff bounds completions of any pair by $`K`$. Additional data can be averaged over the lifts of time. The reduced height pruning and sparsity pass to the divided labels. This gives the bound $`H(U)^2H(S)+o(1)`$.

For the outside part $`S`$, dominate the two counts by the elections within $`U`$ and within $`S`$ separately, writing $`L,Z`$ for these counts. For the truncated triples an upper bound is

```math
Z\min\big((L)_2,K^2\big).
```

The bounded factor is periodic with period the reciprocal of the step of $`C`$, with $`O(NB)`$ boundaries for its speed bound $`B`$. The [ordinary outside estimate](../gap-grids/projection.md#3-application-to-an-enlarged-grid) with no short tests therefore factors this expectation up to $`o(1)`$. It works without the separation needed for translated observations. The first factor has mean at most $`H(S)`$ and the second at most $`H(U)^2+o(1)`$ by (1). This proves the same bound for the outside part.

Sum and let $`K\to\infty`$ in the limiting law by monotone convergence. The decomposition counts even triples with all three positions in one family just once per ordered triple. This proves (2).

To see the contradiction, use [the proof of the shortened interval criterion](../raw-common/README.md#2-counts-and-a-preliminary-bound) with the higher-dimensional list empty. Here are the inputs in that proof. The indicator $`e`$ of a hit from $`G`$ has limiting mean $`g\le1-\epsilon`$. The initial sparse count has mean at least one by (1) on $`e=0`$ and almost coverage. Its conditional second factorial moment is the square of its unconditional mean by (1). The other mixed identities involving higher-dimensional counts vanish. Thus (2) at zero gives the preliminary inequalities there, including $`g<3/5`$ and $`\lim 2|W|/N>11/8`$. The same slow-prefix argument gives velocity tightness at the four chosen displacements, since it uses only the raw budget, minimality and those preliminary inequalities. At each displacement use (1) and the conditional path laws of §1, with (2) at the midpoint. These give the common count identities and [the bound for a miss starting outside the translated union](../raw-common/laws.md#2-starting-outside-the-one-dimensional-union). The structural miss bound is immediate with no higher-dimensional list. The [remaining scalar inequalities](../raw-common/README.md#3-common-intervals) exclude these parameters. This argument uses only the specified conditional moments of the translated tests throughout.

## 3. Three separated grids

Take three surviving grids. Use the notation and definitions of [the loss scale and the order](../gap-grids/README.md#3-the-loss-scale-and-the-order). Write $`F`$ for the initial miss of $`G`$, $`\pi=\lim\Pr(F)\ge\epsilon`$, $`w=\lim 2|W|/N`$ and $`w_C=\lim 2|C|/N`$ for any enlarged grid $`C`$.

Again $`w_C<1`$. Otherwise the [simultaneous cut](../projection-cuts/README.md#2-simultaneous-restrictions-by-winning-mass) at its step and speed bound gives an almost-covering sublist on a grid of length $`N^{4/3+o(1)}`$, using slow subpower losses. Apply [the single-grid theorem at this height](../mixed-subcover/README.md#1-the-theorem) and drop the sparse labels on the resulting arbitrarily slowly growing linear scale, contradicting $`\pi>0`$.

We also have $`w-w_C\ge1`$. Intersect $`F`$ with the miss of $`C`$. This has positive limiting lower probability by (1) on the elected count of $`C`$. Assign $`W\setminus C`$ to the other two grids and elect **separately** in those two families. Each count has its ordinary mean on this intersection up to $`o(1)`$ by the second estimate in §1. They must cover it up to $`o(1)`$, giving the assertion. Thus $`p=w-1`$ satisfies $`1/2\le p\le\pi`$.

Choose $`\tau`$ at total raw loss $`s=2/5`$ on $`W`$. As in the cited loss-scale argument there are at least $`(.55-o(1))N`$ labels with $`N\tau v\le2`$. The speed cutoff and minimality give tightness of $`N\tau v`$ on the entire list. Use the same greedy order on the three grids and elect within each assigned family. The rest of the proof is the [three-grid comparison](../gap-grids/README.md#4-finishing-the-proof). We specify how the estimates used there are supplied in this setting.

1. The conditional first and distinct-pair products on the mesh follow from §1. For departures and arrivals used together the centers must be distinct by nesting. The [unconditional cubic costs](../gap-grids/laws.md#3-unconditional-cubic-costs) hold for each enlarged grid by its length and the pruning, just as in §2.
2. In [the pair estimates](../gap-grids/pairs.md#2-a-shared-part-of-two-grids), both factorizations (7) use the second estimate of §1, restricting to the unshared part when the earlier family is tested against the later one. To use a count on the inside, truncate it first, then use uniform integrability of the squares. The proof of (8) there is unconditional. The outside estimate with no translated tests and (1) give the same negligible probability for coincidences, and the centered score comparison applies inside the later enlarged grid.
3. In [the mesh argument](../gap-grids/mesh.md#2-different-families), the inside events are Boolean functions of finitely many common, ordinary, arrival or departure counts at fixed mesh. Each uses one family election. The other count, possibly restricted but keeping its own family masks, uses a different grid and is outside the first. This includes the optional saving (11). The only translated observation in these applications of the outside estimate is $`F`$ itself. Passage through runs of hits of $`G`$ uses the path pair law and stationarity.

Consequently the same [final inequalities and exact comparisons](../gap-grids/balance.md#3-verification) give a contradiction, completing the proof.
