# Which triples share infinitely many prime agreements?

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

A pair of points in a stationary process on the adèles agrees at a prime if the two finite coordinates have equal digits there. We prove that three points either agree together at finitely many primes or agree together at asymptotically every prime where any one of their pairs agrees. We give a version with different speed valuations and arbitrary multiplicity at a shared time. For the simpler translation-invariant model we also describe the shape of a whole line through two points, and give an example from integer speeds showing a limitation of third-moment comparisons.

## 1. The stationary model

Put $`G=\mathbb R\times\mathbb A_f`$, where $`\mathbb A_f`$ is the ring of finite adèles, and $`H=\prod_p\mathbb Z_p`$ in the finite coordinates. Normalize Haar measure on $`G`$ by giving $`[0,1]\times H`$ volume one. Assume a locally finite point process with optional labels, intensity $`c\,dx\,\sigma(db)`$ for a probability measure $`\sigma`$ and $`0<c<\infty`$, and product factorial pair intensity. Assume its law is invariant under translations of $`G`$ and positive rational dilations. These actions fix the labels. Let $`A(x,y)`$ be the primes at which the difference of two positions belongs locally to $`p\mathbb Z_p`$. Write $`L(P)=\sum_{p\le P}1/p`$.

**Theorem 1.** With probability one every pair of distinct points has $`(1+o(1))L(P)`$ agreements through $`P`$. For any triple of different points, its common agreement set

```math
A(x,y)\cap A(y,z)\cap A(z,x)
```

is finite or has $`(1+o(1))L(P)`$ primes through $`P`$. Call the latter triples collinear. Each pair determines a unique maximal set containing that pair in which all triples are collinear. We call this set its line. It may consist of just the original pair.

**Theorem 2.** Under the measure obtained by summing over pairs and taking expectation, consider an increasing real-time pair $`x,y`$. Subtract $`x`$ from all points of its line and normalize **only the real coordinates** by the positive real gap $`s_y-s_x`$. The conditional law of the resulting configuration given the pair depends only on their labels and finite difference. On the portion with integral finite differences the change-of-pair formula has weight equal to the reciprocal real gap in these normalized coordinates.

There is also a normalization by the entire adèle $`y-x`$ wherever that division is possible. Its law, retaining only the points with adèlic ratios, depends just on the pair labels. Any finite selection of further points equivariant under translations and rational dilations necessarily has adèlic ratios at the pair.

## 2. Roots at different valuation levels

Use a stationary real-time process of roots $`(s,b,a)`$ with label $`b`$ and mark $`a\in\mathbb A_f`$, invariant under simultaneous positive rational dilations of $`s,a`$. Use a fixed label restriction of finite intensity with integral finite marks, called the gate. Group together all roots at one real time. Require local finiteness on bounded intervals, the same after finite-coordinate enlargement by any fixed integer denominator, and the following assumptions.

* In the gate the raw intensity is $`ds\,\rho(db)\,da`$, where $`\rho`$ is finite. The ordered pair intensity of distinct times, with all eligible roots attached, is the product of the intensities. In particular summing over individual roots gives product intensity for raw pairs at different times. Use $`c>0`$ for the rate of times in the gate.
* At each prime use the tags and invariance of [valuation levels](levels.md). Namely a level consists of a class in a countable totally ordered set and an integer within that class. Each label has a nonzero $`p`$-adic tag of valuation equal to this integer. At one time the roots share their class and the coordinate $`a_p/u_p(b)`$, where $`u_p`$ is the tag. In each class and all classes above it, jointly, the law is invariant under translation of this coordinate by a fixed rational in the chosen class, fixing higher classes.

These are the properties of [the clock construction](../profile-clocks/clocks.md) on its retained classes. For the intensity one uses the actual raw label measure in the gate. Indeed the raw bound gives local finiteness, and invariance of the individual mark measure under all the indicated translations gives Haar measure at the finite coordinates conditionally on the label, by uniqueness of Haar measure and density of the rational shifts at each prime. The model of §1 is the single level with tag one. There are no distinct points at the same real time there, by the pair law.

At equal levels test equality of the unit-normalized digits. At unequal levels require divisibility by $`p`$ of the higher mark. The exact formula is in [§1 of the levels argument](levels.md#1-agreement-for-a-pair). At an integer speed pair this agrees with divisibility by $`p`$ of the reduced displacement $`(v_i n_j-v_j n_i)/\gcd(v_i,v_j)`$ when the levels are the speed valuations and the marks come from the corresponding ordinary returns.

**Theorem 3.** The finite or full asymptotic conclusion of Theorem 1 holds for every triple of roots at different real times in this model. Changing the representatives at either of two fixed occupied times changes their agreement set through $`P`$ by $`o(L(P))`$ primes. Further, writing $`C_s`$ for the number of occupied times in the gate on $`[0,s]`$, for $`0<s\le T`$ and $`K\ge2`$,

```math
\mathbb E[(C_s)_2 1_{\{C_s>K\}}]
  \ll_{T,\epsilon} s^2(1+\log^+(1/s))K^{-1+\epsilon}.
```

Constants may depend on the two intensity masses. No moment hypothesis above the pair laws is used. The theorem holds simultaneously for countably many gates and windows. Rational dilations change at most finitely many prime tests, so one can exhaust arbitrary bounded denominator windows where the hypotheses hold.

The [finite unequal-radius estimate](unequal.md) is a separate arithmetic consequence of the same prime-square method. It allows arbitrary phase radii $`r_v>0`$, counting distinct real lifts, even several at one speed. With $`\mu=2\sum_v r_v`$ and $`K\ge\max(2,1024\mu)`$ it gives

```math
\mathbb E[X^2 1_{\{X\ge K\}}]\ll_\epsilon
\mu^2(1+\log^+(1/\mu))K^{-1+\epsilon}.
```

## 3. Proof guide and limitations

1. [Normalization at a pair](palm.md) gives the assertion on adèlic ratios by a one-variable ergodicity argument. [Prime agreement lines](lines.md) proves transitivity and the real normalization in Theorem 2, including the change-of-pair formula. A [measure on triples](obstruction.md) illustrates why one cannot assume all the ratios on a line are adèles merely from prime counts and local bounds on pair densities.
2. [The simpler dichotomy argument](dichotomy.md) first proves the zero or full asymptotic result in the translation-invariant model. It bounds the number of inversions when one lists a pair's agreement primes in increasing order and records whether the third point agrees.
3. [Levels](levels.md) and [projection on pairs of times](cluster-levels.md) give the change of variables in the general model. The [distinct-time tail](abstract-tail.md) follows using both prime and prime-square dilations. The [rest of the cluster proof](cluster-levels.md#2-frequency-comparison-and-tails) gives the zero or full asymptotic conclusion at varying levels.
4. [Small-window estimates](small-windows.md) control the projected configurations at two well-separated prime ranges. [Finite common agreement](finite-common.md) strengthens the zero alternative to finitely many common primes, proving Theorem 3 and hence Theorem 1. The argument takes a small positive power of a weighted sum over all raw choices, to avoid assuming integrability of large multiplicities. See also [the arithmetic version for finite speed lists](../common-factors/README.md), which handles primes varying with the list.
5. An [affine example from integer speeds](affine.md) shows that the triple measure away from the lines need not be dominated by product intensity on general windows. The example leaves open a common centered window upper bound for arbitrary lists. None of these results establishes an almost-covering theorem at unrestricted height.

## 4. Checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_projection.py
python3 -IB check_affine.py
python3 -IB check_unequal.py
```

The [projection checker](check_projection.py) tests 55,296 lifted clusters with prime and prime-square divisors, including partial selections, new eligible roots and recovery at the maximal level. The [affine checker](check_affine.py) tests 21,320 residue branches and 7,800 rational slice sums in the centered interval bound, and verifies numerical inequalities for a choice of the rectangle width. The [unequal-radius checker](check_unequal.py) integrates 1,978 constant configurations on integer meshes, comparing the two sides of the projection on 588 strata including the intermediate level at a prime square and multiple integer lifts. These checks illustrate finite steps. The asymptotic and measure-theoretic arguments require independent proof review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
