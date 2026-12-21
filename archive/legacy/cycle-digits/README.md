# Rational assignments on eight-edge cycles

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We study the remaining high-degree graph at the limiting exponent $`\beta=1/3`$. A path between two endpoints gives an approximate linear relation. Two paths between those endpoints allow us to solve for exact rational values on the entire cycle. We show that the denominator has full exponent four and count how often one such cycle can move to another one with the same eight labels. The result also forces many complete bipartite graphs on two pairs of vertices in a graph of these moves.

## 1. The graph and a move

Take the [normalized graph of Path Repetitions](../path-repetitions/README.md#2-the-graph) with

```math
\beta=1/3,\qquad 2\le k\le3,\qquad 0<t\le1/6.
```

Write $`\lesssim,\gtrsim,\asymp_*`$ allowing uniform factors $`P^{o(1)}`$. There are $`\asymp_* K\asymp_* P^k`$ original rows $`x`$ at spacing $`\gtrsim1/X`$, each with $`\asymp_*P^{1-t}`$ distinct prime labels of size $`\asymp_* P`$. An edge with label $`r`$ leads to a bin $`y`$ at resolution $`Y`$ with integer branch $`I`$ given by $`r x-y=I+O(P^{o(1)}/Y)`$, using representatives in $`[0,1)`$. Recall

```math
Y\asymp_*P^{k+2/3},\qquad X=P Y,\qquad T=P X.
```

Use the fixed class exclusion of the cited hypotheses on selected ordered pairs $`\Omega`$.

A **leg** from $`x`$ consists of an edge at $`x`$ with label $`r`$ and an edge at a row $`x'`$ with distinct label $`p`$, both leading to the same bin. We allow $`x'=x`$. If the branches are $`I,J`$, respectively, a rational value $`a/d`$ at $`x`$ in lowest terms, $`d>0`$, admits the leg if

```math
(d,rp)=1,\qquad r a\equiv (I-J)d\bmod p.
```

It gives the value $`a'/d`$ at $`x'`$ by $`r a-p a'=(I-J)d`$. We call the leg compatible at this value. The new numerator is integral and again coprime to $`d`$.

Use ordered closed walks of four legs, hence eight edges, with all eight labels distinct. We call these cycles and specify their starting row. A cycle is **assigned** when the legs carry rational values as above agreeing on returning to the start. A move from one such cycle to another is given by four additional compatible legs, one at each row of the cycle in order, all with the same ordered pair of labels $`(r,p)`$ disjoint from the eight labels. Each of those legs leads to the corresponding row of the other cycle, with its assigned value. The other cycle must have exactly the same eight labels in order.

At a starting row with its assigned value, a **transfer** will mean a move together with both cycles. We keep only transfers for which, at each of the four rows of each cycle, the extra leg's label there followed by either adjacent cycle label there belongs to $`\Omega`$.

## 2. Forced structure

**Theorem 1.** There are $`\gtrsim P^{19/3}`$ distinct pairs $`(x,a/d)`$ with

```math
d\asymp_*P^4,\qquad |x-a/d|\lesssim1/X \tag{1}
```

having the following properties. All values throughout the transfers below have denominator $`d`$ in lowest terms and obey the same approximation bound at their own rows.

1. The number of compatible legs from $`x`$ at this value is $`\asymp_*P`$. There are $`\gtrsim P^{7/3}`$ transfers starting there, using $`\gtrsim P`$ choices of the extra first leg.
2. One can take a list of that many transfers in which each extra first leg occurs at most $`\lesssim P^{4/3}`$ times. The first cycle uses the two legs at $`x`$ in one of $`\lesssim P^{5/3}`$ ordered combinations, viewing both legs from $`x`$ outwards. Thus at least $`\gtrsim P^{7/3}`$ transfers use first cycles each admitting $`\gtrsim P^{2/3}`$ distinct moves.
3. Make a bipartite graph on two copies of the compatible legs. Join the extra first leg to both cycle legs at $`x`$ for every listed transfer. The left degrees are at most $`\lesssim P^{2/3}`$ and the graph contains $`\gtrsim P^3`$ ordered complete rectangles, with both pairs of vertices distinct.

This is a necessary condition. We do not show that this pattern is impossible.

* [Choosing cycles](cycles.md) controls the determinant and the gcd lost on solving for the rational values.
* [Assigning both projections](transport.md) uses the branches on the paired lift for exact integer identities at each corner.
* [Counting assigned legs](degrees.md) uses the planar estimate of Rough Planes to control the losses when pruning vertices of high degree.
* [Projecting to one row](moves.md) gives the bounds in Theorem 1.

## 3. Finite checks

Run the [finite checks](check.py) with Python 3.10 or later, assertions enabled.

~~~sh
python3 -IB check.py
~~~

* In 3,912 cycles with exact or perturbed positions, 1,304 have all four positions perturbed and 3,144 have a proper divisor of the determinant as assigned denominator. Both projections pass the branch and digit checks, with 30,957 adjacent changes of digit. There are 54 excluded choices at the coprimality check before taking numerators and perturbations.
* At denominators $`5,8,15`$ the shift in [Degrees §3](degrees.md#3-counting-after-a-shift) groups 43,776 cycles into 3,360 classes. All have multiple product pairs. The script checks 10,944 product pairs in these classes and 13,536 determinants between them.
* Restricted menus of extra legs yield 298,496 transfers. The rectangle count with first-cycle multiplicities is 1,808,384, giving 345,984 distinct ordered rectangles by direct enumeration.
* A mesh with denominator 60 tests 44,771 settings satisfying the largest-degree variance restriction. Of these, 32,871 pass the two intersection bounds and 12,341 also pass the shifted bound, including 861 at the degree exponent $`2/3`$.

The tests cover finite identities and inequalities. The proofs above address the asymptotic counts.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
