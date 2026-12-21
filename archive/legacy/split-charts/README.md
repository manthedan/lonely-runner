# Collinear triples without recurring displacements

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A change of just the $`2`$-adic coordinate can make all finite recurrence invisible to the [tree chart test](../tree-charts/README.md#1-charts). We give a second example defeating every fixed finite allowance of extra levels at that prime. In both examples every point still belongs to arbitrarily long collinear configurations.

## 1. The tests

Use the [stationary model](../finite-poles/README.md#1-statement) on

```math
G=\mathbb R\times F,\qquad F=\mathbb A_f,\qquad K=\prod_p\mathbb Z_p,
```

with Haar measure giving $`[0,1]\times K`$ volume one. The point process $`X`$ has first intensity $`c\,dg`$ and ordered distinct pair intensity $`c^2\,dg\,dg'`$ with $`0<c<\infty`$. Its law is invariant under translations and simultaneous dilations by positive rationals.

Recall the [two lists](../independent-inputs/README.md#3-application-to-two-recurrence-tests) $`Y_R,Y_F`$ of points with recurring real and finite differences respectively. Recurrence means membership in an ordered pair whose corresponding difference is an atom of the displacement measure per unit volume in the ergodic component for that translation action. Use increasing compact windows in the other coordinates. Three points are collinear if their three pairs agree simultaneously at infinitely many primes, with agreement at $`p`$ meaning that the difference of their $`p`$-coordinates belongs to $`p\mathbb Z_p`$. By [Finite Poles](../finite-poles/README.md#1-statement) the three pairs then have the same valuations except at finitely many primes.

A chart $`\Phi`$ here is a homeomorphism of $`F`$ acting coordinate by coordinate, fixing zero and preserving Haar measure. Write

```math
X^\Phi=\{(s,\Phi(z)):(s,z)\in X\}.
```

Allow dependence on the entire sample. For a coupled law, require that $`X^\Phi`$ be stationary under finite translations and that the joint law of $`X,\Phi`$ be invariant under

```math
(s,z)\mapsto(s,z-a),\qquad
\Phi(b)\mapsto\Phi(a+b)-\Phi(a)\qquad(a\in F). \tag{1}
```

In particular all [admissible tree charts](../tree-charts/charts.md#1-the-new-translations) are allowed. In our positive constructions the joint law will also be invariant under time translations and scalings, with $`\Phi`$ unchanged under time translations and sent to $`b\mapsto q\Phi(b/q)`$ under dilation by $`q`$.

Say that a chart has loss at most $`m`$ at $`2`$ if

```math
|\nu_2(\Phi_2(a)-\Phi_2(b))-\nu_2(a-b)|\le m
  \qquad(a\ne b\ \text{in }\mathbb Q_2).
```

Thus zero loss means a $`2`$-adic isometry. We impose no such bounds at any other prime.

## 2. Examples

**Theorem 1.** For each $`c>0`$ the stationary model admits the following two examples.

1. Every chart of zero loss at $`2`$ has $`Y_F(X^\Phi)=\varnothing`$ almost surely. A chart of loss at most one at $`2`$ makes **all** points belong to $`Y_F(X^\Phi)`$ almost surely.

2. Every chart with almost surely finite loss at $`2`$, allowing a random bound, has $`Y_F(X^\Phi)=\varnothing`$ almost surely. A chart changing only the $`2`$-adic coordinate makes **all** points belong to $`Y_F(X^\Phi)`$ almost surely.

In both examples the chart giving recurrence changes only the $`2`$-adic coordinate. Both also have the following properties.

* Almost surely $`Y_R=\varnothing`$. In fact for every $`k\ge1`$ and every Lebesgue null Borel subset of $`\mathbb R^k`$, almost surely no ordered tuple of $`k`$ distinct points has its real times in that set.
* Almost surely every point belongs to sets of arbitrarily large finite size in which every triple is collinear. For a point with label in $`K`$ the sets can be taken inside that same cell.
* No fixed bounded radius gives almost sure coverage of the real line by the intervals at points in the cell $`K`$.

In particular $`Y_R=Y_*=\varnothing`$ for the combined list of [Tree Charts](../tree-charts/README.md#1-charts) does not exclude collinear triples under the symmetry and pair assumptions alone. These examples leave open the corresponding question for covers.

[The construction](maps.md) changes both the times and the finite coordinates of a single lattice coset. At the prime $`2`$ it preserves a stationary random set of digit levels. [The separation argument](separation.md) compares the missing levels at a point and at a translate of that point. It uses the ordinary pair law to pass from a statement for Haar measure to one uniform over observed charts.

## 3. Finite checks

Run `python3 -IB check.py` with Python 3.10 or later. [The script](check.py) uses only the standard library. These checks concern finite identities used in the proof. The conclusions about infinite levels and sampled point processes use the arguments above.

* The script enumerates 7,286 permutations fixing zero on five finite trees. Both changes of origin in [(2)](maps.md#1-the-map-at-one-prime) preserve the uniform law, over 149,296 choices including the two directions. There are 81,936 unordered input pairs with changed valuation, all within the maximum gap minus one.
* For $`0\le m\le3`$ and $`L=2m+2`$, the split counts over 69,564 ordered child pairs yield 8,521,760 combinations of first and last digit separation. In each tree their proportion is $`2^{L-1}/(2^L-1)^2`$. The script checks all 84 pairs of allowed valuation errors.
* With four children, 512 choices of permutations and offsets give a separating test. For 32,768 cases including both subsequent isometries, none of the 98,304 nonempty displacement fibers contains all four children.
* On nonempty subsets of the cyclic group of order 12, the script compares the weighted measures in [Separation §3](separation.md#3-a-stationary-finite-list) across 12,285 cells. It tests 122,880 choices of translation by a point and threshold, with 12,166 selected atoms counted before translations.
