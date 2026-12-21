# Repetitions of lifted paths

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

In the high-degree case of [Active Lifts](../active-lifts/README.md), four-step paths lead to rank-three lattice sections when a volume comparison reaches equality. We prove that any obstruction continuing through this transition requires many auxiliary primes yielding the same projected path and the same choice of preimages at all three rows. This leaves a repeated-label problem.

## 1. A lattice consequence

Write $`\lesssim,\gtrsim,\asymp_*`$ to permit uniform factors $`P^{o(1)}`$ as $`P\to\infty`$. Fix $`g>0`$ and let $`K`$ be a parallelepiped centered at zero in a real space with rank-three lattice $`\Lambda`$. Suppose

```math
\frac{\operatorname{vol}(K)}{\det\Lambda}\lesssim P^{1+g},
  \qquad Y\subset K\cap\Lambda,\qquad |Y|\lesssim P^{g+2/3}
```

and $`Y`$ consists of pairwise nonproportional nonzero vectors. Take distinct sublattices $`L`$ of prime index $`p_L\asymp_* P`$, allowing repetitions of the prime. In each choose $`Y_L\subset Y\cap L`$ of size $`\gtrsim P^g`$ with at most $`10^{-3}|Y_L|`$ points in any real linear plane through zero.

**Theorem 1.** There cannot be $`\gtrsim P^2`$ such sublattices.

Indeed [Lemma 1](energy.md#1-hypotheses) would give a subset $`A\subset Y`$ with $`|A+A|\lesssim P^{g+2/3}`$, retaining at least half of each distinguished set on $`\gtrsim P^2`$ sublattices. The lemma gives a fraction below $`.01`$ on each real plane and on each line modulo $`p_L`$ among the retained sets there. This contradicts [Lifted Planes, Theorem 1](../lifted-planes/README.md#1-statement). Real lines contain at most one element here. For the independent triples in that theorem first avoid reduction to zero, then the first residue line, then the two residue lines and the real span of the first two entries. Each step leaves a fixed positive fraction.

## 2. The graph

Use now $`K`$ for a count and $`Y`$ for a resolution. The parameters are fixed exponents

```math
1/4\le\beta,\qquad 2\le k,\qquad 0\le t\le\beta/2
```

and scales

```math
K\asymp_*P^k,\qquad \ell\asymp_*P^{1-t},\qquad
R=K(\ell/P)^2,\qquad Y\asymp_*P^{k+1-\beta},\quad X=PY,\quad T=PX.
```

Take the following normalized graph data as in [Active Lifts](../active-lifts/normalize.md#2-pairs-and-classes).

* There are $`\asymp_*K`$ original rows $`x\in[0,1)`$, mutually separated modulo one by $`\gtrsim1/X`$. Each has $`\asymp_*\ell`$ distinct prime labels $`q\asymp_*P`$ with $`q x\bmod1`$ in one of $`\lesssim R`$ chosen bins in a partition into equal intervals of width $`\asymp_*1/Y`$. For fixed bin and label at most $`\lesssim P^t`$ edges occur.
* Choose $`\gtrsim K\ell^2`$ ordered pairs of distinct labels at rows as in [Normalization §2](../active-lifts/normalize.md#2-pairs-and-classes). When $`t>0`$ require (3) there for some fixed $`\xi>0`$. When $`t=0`$ require [the assignment ratio](../dense-completion/assignments.md#1-an-assignment-ratio) at resolution $`X`$ and count $`K`$ to be $`\lesssim P^{-c_0}`$ for some fixed $`c_0>0`$. In this last case all pairs may be used.

Use [paired systems](../active-lifts/systems.md#1-the-vertices) with ordered distinct first labels $`(r,p)`$. Thus two original rows $`x,z`$ with $`r x,p z`$ hitting the same chosen bin give a lifted row $`u\in[0,1)`$, and

```math
p u=x+d+O(P^{o(1)}/X),\qquad
r u=z+d'+O(P^{o(1)}/X)
```

with integral $`d,d'`$. Each common second label $`q`$ in the chosen pairs at those two rows joins $`u`$ to the ordered pair of bins hit by $`q x,q z`$. Use one edge per such choice.

A path consists of a middle lifted row and two lifted endpoints. Each endpoint shares a right vertex with the middle row, using four distinct prime labels for the four edges. Count ordered paths, including their system, row and label choices. Their projection uses the first rows $`x`$ and the first bins only, keeping the four labels in their given order. Call two paths equivalent if they have

* the same prime $`p`$ and the same projected path, and
* the same $`d\bmod p`$ at each of the two endpoints and the middle row.

In particular the lift to the common fine scale $`T`$ agrees up to errors $`\lesssim1/T`$ on the circle. The equivalence does not prescribe $`r`$.

**Theorem 2.** For every $`\gamma>0`$ there exists $`\eta>0`$ such that if

```math
\beta\le 1/3+\eta,\qquad
k\le 2+(3-\beta)(3/8+\eta),
```

then for all sufficiently large instances there are at least

```math
P^{k+16/3-\gamma}
```

ordered paths whose equivalence class uses at least $`P^\eta`$ distinct $`r`$. The exponents $`\xi,c_0`$ can depend on the sequence.

**Proof.** Suppose the assertion fails, taking sequences with $`\eta\downarrow0`$ and a fixed $`\gamma`$. Pass to instances violating the stated conclusion. For each sequence use [the rank-two alternative and overlap estimates](alternative.md) before passing to [the diagonal sequence](alternative.md#4-a-reduced-family-of-planes). The bounds in §1 of that proof hold since for $`\eta`$ sufficiently small and $`c\ge1`$,

```math
k+c\beta\le2+(3-\beta)(3/8+\eta)+c\beta
  \le2+(8/3-\eta)(3/8+\eta)+c(1/3+\eta)\le3+.34c.
```

On the diagonal we retain $`\asymp_*P^{2k+2}`$ indexed endpoint pairs. Here $`k`$ denotes the limiting exponent. Each pair carries $`\asymp_*P^g`$ records with $`g=10/3-k`$ and at most one thousandth in any plane. The number of projected records at their original endpoints is $`\lesssim P^{4-k}`$. The distinct-sublattice possibility at the end of [§4](alternative.md#4-a-reduced-family-of-planes) contradicts Theorem 1, as $`4-k=g+2/3`$. Thus on a subsequence almost all these indexed pairs have at least $`P^\delta`$ repetitions with the same original endpoints and the same sublattice for some fixed $`\delta>0`$.

Within one group of repetitions there are only $`\lesssim P^g`$ different projected records. Indeed they lie in the same index-$`p`$ lattice in a body of volume $`\lesssim P^{1+g}`$ and span three dimensions, so triangulation applies. They give only $`\lesssim P^g`$ possible equivalence classes of paths. For one record the ordered labels follow up to bounded multiplicity by factoring the first two entries. The lifted endpoints are fixed within $`\lesssim1/T`$ by the two digits. Thus for the middle vertex $`u`$ its two incident primes $`q_i`$ prescribe $`q_i u\bmod1`$ to within $`\lesssim1/X`$, by the edge equations at the paired right vertices. For two choices of $`u`$ the nearest integers to $`q_i`$ times their difference are exactly proportional by $`P/X`$ saving a power. Coprimality then fixes $`u\bmod1`$ within $`\lesssim1/T`$. Spacing gives only subpower choices of the middle original row and of its digit. The projected bins follow from the labels and rows.

At a fixed $`r`$ the multiplicity within an equivalence class is subpower, by the local counts for lifted rows and fixed-label edges. Hence classes using fewer than $`P^{\delta/2}`$ choices of $`r`$ contribute at most $`\lesssim P^{g+\delta/2}`$ paths per group. This is negligible against the count $`\gtrsim P^{g+\delta}`$ there. Summing gives $`\gtrsim P^{2k+2+g}=P^{k+16/3+o(1)}`$ paths in the required classes, a contradiction.

## 3. Finite checks

Run with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The [script](check.py) checks 70 prime-index sections, 18,598 independent triples, 12,576 translated pairs of triples and 7,880 distinct witnesses indexed by prime. In a complete rational graph, 1,656 lifted paths give 1,584 changes of the third record entry and 552 classes, each using three auxiliary primes. Exact rational comparisons test 16,310 exponent settings including 922 admissible second counts. These checks illustrate finite steps in the proofs and do not verify the limiting arguments.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
