# Unequal angular parameters

[Main theorem](README.md) · [Expansion](expansion.md)

We specify two changes to the earlier angular consequences at the endpoint. The multiplier in the graph will be strictly below exponent $`3/8`$. The label height can reach $`11/8`$ with subpower slack.

## 1. Multiplier estimate

**Lemma 2.** The graph assertion of [Anchor Determinants §1](../anchor-determinants/README.md#1-results) holds for

```math
1\le h\le N^{3/8+o(1)},\qquad
1\le P\le N^{3/8-\delta}
\tag{3}
```

for each fixed $`\delta>0`$.

Here $`P`$ denotes a graph multiplier parameter, separate from the three lengths in the main result.

**Proof.** Use [Parallel Classes, Application §§1–2](../parallel-classes/application.md#1-two-legs-at-one-vertex). We give the parameter checks to account for allowing the larger $`h`$.

In [Finer Rows, Ranges §1](../finer-rows/ranges.md#1-normalization), minimization retains the exponent of $`h`$ and only reduces the exponent of $`P`$, taking limits on the sequence. We can suppose $`[P]>0`$ by the positive lower bound on the exponent of row degree in a counterexample. Put

```math
\nu=1/[P],\qquad \beta=3-\nu,\qquad
k=2+\nu[h].
```

Here $`k`$ temporarily denotes the row count exponent to base $`P`$. Thus $`\nu>8/3`$ by a fixed gap, and

```math
k\le2+(3-\beta)\tfrac38.
```

This permits all initial changes in the normalization. Indeed the condition $`\nu>2.6`$ holds, the bound on $`t,\rho_0`$ there is $`\max(0,\beta)<1/3`$, and the four-edge comparison below $`1/4`$ uses $`2-3(3/8)-3/4>0`$ when $`0<\beta<1/4`$. At $`\beta\le0`$ the surviving range has $`k=2`$ as there. Thus we may take $`1/4\le\beta\le1/3-\epsilon`$ with $`\epsilon>0`$ fixed, decreased to at most $`1/120`$.

At these parameters $`k<3.032`$ and for every $`c\ge1`$,

```math
k+c\beta\le 3+c/3-(c-3/8)\epsilon
  \le 3+c\beta_0,\qquad
\beta_0=1/3-\epsilon/2.
```

These are precisely the bounds used for (5)–(6) of [Anchor Determinants](../anchor-determinants/groups.md#1-initial-ranges) and in Parallel Classes, including the strict second four-edge margin. The resulting $`5\beta_0-1<2/3`$ permits the parallel-class incidence bound and $`7\beta_0-1<4/3`$ the lifted candidate comparison. The high-degree restrictions use $`t\le2\beta-1/2<1/6`$. In the other case use $`\sigma\le\beta-t<1/12`$ and $`7\beta_0-2+2\psi<13/9`$ there. Thus the two graph contradictions in the cited application still apply.

In particular [Active Lifts, Corollary 3](../active-lifts/README.md#1-results) holds at coefficient exponent $`\gamma`$ and reduced height exponent $`\mu`$ with

```math
0<\gamma,\qquad 1+\gamma<\mu\le11/8.
\tag{4}
```

Indeed its [reduction to a single list](../prime-paths/README.md#2-graph-form) uses just $`[P]\le\gamma`$ and $`[h]\le\mu-1`$ in the graph, as well as $`\gamma<1/2`$.

## 2. High counts

Use the setup of [Cluster Heights](../cluster-heights/README.md#1-the-result). We may add the following line to the table there, also for [additional counts at a single center](../cluster-heights/axis.md):

```math
h_i\le N^{3/8+o(1)},\qquad L_i\le N^{3/8-\delta}
\tag{5}
```

for each fixed $`\delta>0`$.
 Indeed [Samples §2](../cluster-heights/samples.md#2-one-large-fourier-value) uses the graph at $`h=h_i`$, $`P\asymp_* L_i`$, so (3) with smaller $`\delta`$ suffices. The remaining arguments use the common bounds $`h_i\le N^{2/3-\epsilon}`$, $`[L_i]\le3/8`$ with $`\epsilon`$ sufficiently small, including separation at the second center, and the polynomial bound on heights. Keep the original fixed positive lower bound on each $`[A_i]`$. For the extension at a single center use the same common $`M,A`$ in each role as in that result.

Thus the joint exclusion in [Product Residuals §1](../product-residuals/README.md#1-hypotheses) holds under either condition of Theorem 1. With a common multiplier length $`W`$ there and $`[A]>0`$ we have $`[W/A]<3/8`$. The tolerances in hit widths are handled by dividing $`W,A`$ by the same sufficiently large subpower, truncating $`A`$ to $`W`$ if necessary. One may normalize all lists using a common $`N'\asymp_*N`$ below $`\min_i Y_i`$ and split the lists into subpower many subsets of size at most $`N'`$, with the following precaution concerning deletion.

If a list has at least $`T`$ hits left after deleting a largest center, divide its hits into classes by center. In a partition into $`s`$ sublists, either one sublist still has at least $`T/(4s)`$ left after one deletion, or two different centers each have at least $`T/(4s)`$ hits. Indeed if at most one center were that large, deleting it removes at most the largest class. In each sublist avoiding it the single largest class costs at most $`T/(4s)`$ more than that sublist's residual after a largest deletion. Summing would give fewer than $`T`$ hits. In the second case some **pair** of sublists has at least $`T/(4s^2)`$ hits surviving one deletion, since the two large centers have that many hits each somewhere. Taking sublists initially of size at most $`N'/2`$ therefore suffices. A subpower union costs only subpowers.

For condition O the conclusion of Cluster Heights would be a common (1) for roles 2,3. Under condition G the third role alone cannot have these residual hit counts. Write its labels $`g j`$ with $`1\le j\lesssim N`$. The pairs $`(j,n)`$ in the hit test lie in a parallelogram of area $`\lesssim N/W`$. If two nonparallel vectors occur there are $`O(1)`$ times this area many points by triangulation, whereas on a single line all hits have the same center. Neither case can give $`\gtrsim N A/W`$ surviving hits.

We also use (5) for three lists themselves scaled by subpower integers and with a common $`M`$ of exponent $`3/8`$. At simultaneous positive levels of the required order it forces a common centered progression of volume $`\lesssim N`$ with $`\gtrsim N`$ labels of each role, even if one uses hits **at** one center in exactly one role. Such a progression for the scaled lists would imply one for the original ones by [Cut Harmonics, Expansion §1](../cut-harmonics/expansion.md#1-the-scales), clearing the three scaling factors and using an integral basis for the divisibility condition on two coordinates. This contradicts the plane exclusion of either O or G.
