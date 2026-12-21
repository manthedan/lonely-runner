# Uniqueness of coordinates predicting a ratio

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

At a pair of points, use the two marks to predict the ratio of a third point in a chosen set of coordinates. Allow a change of coordinates before making the prediction. We show that even one triple admitting such predictions in two systems forces the two systems to agree up to a scalar at every chosen place. The ratios can therefore be used to identify the coordinate system from the point process.

## 1. Comparing two systems

Use the process $`X`$ of [Point Charts](../point-charts/README.md#1-differences-on-points). Its position space is

```math
G=\mathbb R\times F,\qquad F=\mathbb A_f,\qquad K=\widehat{\mathbb Z},
```

with $`[0,1]\times K`$ of Haar volume one. The marked intensity is $`dg\,\alpha(db)`$ for a finite positive measure on a standard Borel mark space. The ordered factorial pair intensity is its product with itself. The joint law including any auxiliary data is invariant under translations and under simultaneous positive rational dilations, which keep the marks unchanged.

We allow extra standard Borel marks traveling with each point under both symmetries. Take all data on standard probability spaces. Let $`\mathcal I`$ be the field invariant under the translations and these dilations. Condition on this field to get the [first and pair laws](../pair-criteria/observations.md#1-mark-rates-and-invariant-data) with the enlarged mark rate. Predictions may use $`\mathcal I`$ as well as the two enlarged marks.

Let $`S`$ be any nonempty set of places. Use $`k_v=\mathbb R`$ or $`\mathbb Q_p`$ at a place $`v`$. A system $`J`$ consists of one chart $`J_v:k_v\to k_v`$ at each $`v\in S`$. These are measurable maps modulo null sets, invertible modulo null sets with pushforward of additive Haar measure a positive finite multiple of that measure. Use the following rules jointly on all maps.

* Translations outside $`v`$ leave $`J_v`$ fixed.
* Subtracting $`a`$ at $`v`$ replaces $`J_v`$ by $`J_v(\cdot+a)-J_v(a)`$ for Haar almost every $`a`$.
* Dilation by $`q`$ replaces $`J_v`$ by $`q J_v(\cdot/q)`$.

We always require the joint invariances with the process. For a countably infinite set of places the formulas below are coordinatewise. No compatibility of the maps with a restricted product is needed. We can in particular take the local maps from [Free Charts](../free-charts/README.md#1-charts).

For distinct points $`i,j,k`$ let $`u_{i,v}`$ be the original local position of $`i`$ and $`J_{i,v}=J_v(u_{i,v})`$. Use the ratio

```math
R_J(i,j,k)_v=\frac{J_{k,v}-J_{i,v}}{J_{j,v}-J_{i,v}},
  \qquad v\in S. \tag{1}
```

These evaluations on all the points are unambiguous almost surely by [the conditional moment argument](comparison.md#1-local-positions).

**Theorem 1.** Take two such systems $`J,L`$ with the joint symmetries. Let $`a,a'`$ be Borel predictions in $`\prod_{v\in S} (k_v\setminus\{0,1\})`$, using the same ordered pair of input marks and any invariant data. Almost surely, if any ordered triple satisfies

```math
R_J(i,j,k)=a(b_i,b_j),\qquad R_L(i,j,k)=a'(b_i,b_j), \tag{2}
```

then $`L_v=c_v J_v`$ almost everywhere for each $`v\in S`$ with a nonzero scalar $`c_v`$, and the two predictions agree at the triple.

This holds simultaneously for any countable list of systems and predictions, including different predictions in different systems. The second system $`L`$ may even consist of arbitrary forward maps with the three transformation rules, with no invertibility or volume hypothesis, testing (2) only when defined. This includes any assignment of differences on the points as in [Point Charts, Theorem 1](../point-charts/README.md#1-differences-on-points). To use an assignment for just one prime, take the original differences at the other finite places.

## 2. Conditional atoms

Work with the measure counting ordered pairs and taking expectation. For each system consider the ratios (1) at all third points on the [line through that pair](../finite-poles/README.md#1-statement). The line consists of points with adèlic ratio in the **original** coordinates. Given both original positions, the two enlarged marks and $`\mathcal I`$, call a value an atom if its conditional probability of occurring anywhere on this list is positive.

**Corollary 2.** Almost surely, for any ordered triple with third point on the line, if the actual ratios are atoms in two systems, these systems agree up to scalars as in Theorem 1. Also every triple with even one successful prediction in the setting of Theorem 1, in an invertible system, is on the original line.

## 3. A countable family determined by the process

Keep $`S`$ fixed. In any joint extension take countably many systems and predictions as in Theorem 1, requiring invertibility and the volume condition for each system. Record the ordered triples admitting a successful prediction, always observing the marks of the first two points.

**Theorem 3.** A largest such list of triples exists. One countable family in a joint extension realizes it, and every other such list is contained in it almost surely. Both membership of each triple and the class of its predicting system modulo multiplication by a scalar at each place are measurable on the original process. For any successful prediction in any such extension the predicting system belongs to that assigned class.

The theorem determines the system on the chosen places only. A different third point or a change of observed pair may give a different system. We do not prove that the list is empty in the absence of recurrence. For the more restrictive one-mark predictions in the original coordinates, [Marked Slopes](../marked-slopes/README.md#1-model-and-conclusion) forces recurrence there.

[Fragments](fragments.md) proves a local linearity test using a positive-measure set of equations and rational dilations. [Comparison](comparison.md) applies this test to the two systems and proves Theorem 1. [Assignments](assignments.md) gives the two line assertions and the maximal family.

## 4. Finite checks

With Python 3.10 or later and assertions enabled run [the diagnostics](check.py).

~~~sh
python3 -IB check.py
~~~

* On the field with 307 elements a function differs from an affine one at one input. Across five ratios the equation of [Fragments](fragments.md) holds on 466,655 pairs and fails on 4,590. The dominant increments include 306 nonzero values. The script tests the simultaneous identity bound for 1,535 changes of the two inputs and additivity on 94,249 pairs of shifts.
* On five elements the 24 permutations fixing zero form six classes under nonzero scalar multiplication. The script checks 14,400 reanchoring identities for comparison with an inverse. For the 96 pairs of maps in a common class all 60 ordered triples have equal ratios. Each of the other 480 pairs also gives 12 coincidences. In the continuous problem the proof uses the scaling law to exclude accidental coincidences.
* At moduli $`2^6,3^4,5^3`$, 404 choices of a subgroup and image of its generator give 2,820,350 checks of additivity and the scalar description. There are 16 zero maps and 134 noninjective maps.

The finite diagnostics test parts of the argument. The differentiation, conditional moment and maximizing arguments require the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
