# Recurrence after changing the labels

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A permutation of the branches of each prime's residue tree can destroy every repeated finite displacement while preserving every prime agreement. We allow the permutations to depend on the entire process. We show that all the points detectable by recurrence in the new coordinates can be set aside at once in a lower bound on the weight needed to cover. We also give a finite observation test for whether a sublist contains any of these points.

## 1. Charts

Take the [stationary marked process](../recurrence-weight/README.md#1-coverings) $`X`$ on

```math
G=\mathbb R\times F,\qquad F=\mathbb A_f,
  \qquad K=\widehat{\mathbb Z}.
```

We use Haar volume with $`|K|=1`$. A point has position $`(s,z)`$ and a mark $`x`$ in a standard Borel space. The process is invariant under translations and simultaneous dilations $`D_d`$ by positive rationals, keeping the marks. Its intensity is $`ds\,dz\,\alpha(dx)`$ with finite positive total mark rate. The ordered distinct pair intensity is the product of the two first intensities.

Write $`T_{t,a}`$ for subtracting $`(t,a)`$ from each position. A **chart** $`J`$ consists of an isometry of $`\mathbb Q_p`$ fixing zero at every prime $`p`$. These act coordinatewise, giving a volume-preserving bijection of $`F`$ which preserves all the subgroups $`dK`$ and their coset partitions. The charts form a compact metrizable group $`\mathscr T`$ with the topology of agreement on finite trees. Indeed at a fixed prime use the permutations on all finite quotients $`p^{-n}\mathbb Z_p/p^m\mathbb Z_p`$ that preserve the levels and fix zero. Compatible permutations give isometries by passage to the inverse limits on balls and exhaustion.

An **admissible law** couples $`X`$ to a chart. Require invariance under the simultaneous actions on the process and the chart, the latter given by

```math
T_{t,a}J:z\mapsto J(a+z)-J(a),\qquad
D_d J:z\mapsto dJ(z/d). \tag{1}
```

These are continuous transformations of the chart for fixed parameters. In particular the constant identity chart is admissible. Write

```math
X^J=\{(s,J(z),x):(s,z,x)\in X\}.
```

Use $`Y_F^J`$ for the list of the original points whose images have a [recurring finite displacement](../prime-dual/README.md#2-results) in $`X^J`$. That is, in the ergodic component for translations of the new finite coordinates, some displacement from that point to a different one is an atom of the displacement measure per unit finite volume in a bounded time window containing both points.

**Theorem 1.** There is a measurable selection $`Y_*`$ of $`X`$, equivariant for both translations and positive rational dilations, with the following properties.

1. In every admissible law, $`Y_F^J\subset Y_*`$ almost surely. In one joint law invariant for (1) with countably many charts, $`Y_*`$ is almost surely the union of their lists $`Y_F^J`$.
2. In every admissible law the process $`X^J`$ again has the stated hypotheses. Under the point correspondence the selections $`Y_*`$ for the two marginal laws coincide almost surely.
3. One can identify the membership of each point using only the times and extra marks of all points in $`G`$ and the valuations at each prime of all pairwise finite differences, with the points presented in any measurable enumeration.

## 2. Coverings and finite tests

Write $`Y_R`$ for the list with [recurring real gaps](../residue-phases/README.md#1-setting-and-observations), and

```math
Z_*=X\setminus(Y_R\cup Y_*).
```

The original finite list $`Y_F`$ is contained in $`Y_*`$ by the identity chart. This enlargement can matter even after taking the union with $`Y_R`$. In the [four-coset model](../four-cosets/README.md) the points of the doubly changed list belong to neither original list, but they all belong to $`Y_*`$. See [Charts §4](charts.md#4-an-example).

**Theorem 2.** Let a point at $`g`$ with mark $`x`$ cover $`g+D_x`$, where the sets are jointly Borel and $`\int |D_x|\,\alpha(dx)<\infty`$. Suppose almost surely at least $`k`$ points cover zero, for a fixed positive integer $`k`$. Then almost surely

```math
w(Z_*)=\int |D_x|\,\alpha_{Z_*}(dx)\ge k. \tag{2}
```

Here $`\alpha_{Z_*}`$ is the invariant mark rate of the indicated selection. The sets can have arbitrary shapes. We use the covering hypothesis in the original coordinates throughout.

**Theorem 3.** For any equivariant selection $`W`$ from $`X`$, almost surely no point of $`W`$ belongs to $`Y_*`$ if and only if all the [finite tests (9)](tests.md#2-maximization-on-finite-observations) tend to zero in mean. In particular this holds for $`Z_*`$. This criterion does not require coverage.

In the tests one sees points in a growing window with only finitely many levels of the residue trees. After seeing the data one chooses a common permutation of the branches of each tree. The statistic rewards repetitions of the same displacement to high precision in finite volume, averaged over many translations and changes of scale. No compatibility of the optimizing permutations from one window size to the next is required.

## 3. Argument

* [Charts](charts.md) proves Theorem 1. Reanchoring at a new coordinate translation preserves probability because on each sufficiently large compact subgroup the two translation averages agree.
* [Several charts](several.md) proves Theorem 2. The same averages give a common field for the estimates in all the charts. The simultaneous short vector argument still applies even if several of the finite families are related.
* [Finite observations](tests.md) proves Theorem 3 by optimizing over finite trees and taking limits of the resulting laws.

## 4. Finite checks

Run [the diagnostics](check.py) here with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

* For 184 charts on finite trees the checks cover 544 subgroup choices, 13,288 input pairs and 191,552 compositions with reanchoring.
* On 6,561 words describing the points and selected roots on eight leaves, the tests check 78,732 convex averaging steps and 78,732 displacement refinements. Maximizing the finest displacement score over charts gives 157,464 invariance checks and improves the identity score strictly for 752 words.
* The finite averaging parameters give 6,932 scale inclusion tests and 120 exponent translations.

These are finite calculations. The component results, limiting optimization and simultaneous lattice argument require the proofs above.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
