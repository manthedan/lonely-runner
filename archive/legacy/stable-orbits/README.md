# Independent prime shifts at three selected hits

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Consider the [individual hits and pair displacements](../split-anchors/README.md#1-result) of at most $`CN`$ distinct positive integer labels with fixed $`T>0`$. We use the actual time model with no height bound. At the narrower windows below we show that on a large part of any bounded-count selection of triples one can expose independent digits throughout a growing range of primes. The control concerns the total measure of the resulting families after removing the selection.

## 1. Two results

**Theorem 1.** For every $`A>0`$, the exceptional probability in [Split Anchors, Theorem 1](../split-anchors/README.md#1-result) with $`P_N=P\ge16`$ and $`p\le d^{1-\delta}`$ is $`O_{A,C,T,\delta}((\log\log P)^{-A})`$.

Use now $`B,U\to\infty`$ and the [averaged triple measure (6)](orbits.md#1-the-product-spaces) at windows $`s=T/Q`$ for primes $`Q`$ with $`B\le\log\log Q<2B`$. Write $`R_s`$ for the number of individual hits at radius $`s/N`$. For every ordered triple $`x,y,z`$ at distinct centers take simultaneously all primes

```math
U\le r\le\exp(\exp(B/4)),\qquad
1\le v_r(z)\le\min(v_r(x),v_r(y)),\qquad r\nmid D_{xz}.
```

Here $`v_r`$ is prime valuation. Use translations by multiples of $`1/r^{v_r(z)}`$. In each coordinate mark two possible residues of $`n_z`$ modulo $`r^{v_r(z)}`$, independently uniform respectively among units and nonunits. Choose between them independently with nonunit probability $`1/r`$. This represents uniform translation on each orbit.

**Theorem 2.** Fix any $`K\ge1`$ integral and $`0<\tau<1`$. Except on a set of lifted triple measure $`\ll_{C,T} K\tau+o(1)`$, every lifted input with $`R_s\le K`$ is on a marked orbit where, with conditional probability at least $`\tau/2`$ over the independent bits,

* $`z`$ has rank at most $`K`$ among labels hitting at its center, in increasing order,
* there are at most $`K`$ individual hits at other centers.

The total marked-orbit measure of all orbits satisfying this conditional bound is $`O_{C,T}(K^3/\tau)`$. This measure integrates **all** bit choices. The little-oh is at fixed $`C,T,K,\tau`$.

In particular the original bounded-count restriction need not hold at every new choice of bits. Counting triples without a cutoff by the pair bound alone would require an additional moment of the number of hits.

## 2. Proof guide

* [Rate](rate.md) proves Theorem 1 by counting shared agreements in each of the two pairings.
* [Narrow windows](windows.md) transfers that estimate through the later prime.
* [Orbits](orbits.md) uses the summable error to compare events under simultaneous translations and proves Theorem 2.

## 3. Finite checks

With Python 3.10 or later and assertions enabled run

~~~sh
python3 -IB check.py
~~~

The [script](check.py) uses 99 block chains with 2,500 descent steps including 49 steps to one eighth of the parameter. It checks 6,561 assignments for the nested pairing, including 6,480 nonempty cases and 78,732 Cauchy inequalities on the two flags. With activation probabilities $`1/2,1/3,1/5`$ it tests all 20 decreasing sets and 775 splits of those sets, counting 3,174 cut edges with multiplicity and 30 nontrivial equality cases. In 2,625 pair systems it tests 12,395 residue tuples and 6,630 activated coordinates, with 8,442 checks of unequal-level agreement. The 9,455 choices of marked residues include 9,493 bit configurations in which at least one additional bit is forced to zero. These illustrate finite steps in the proofs and do not verify the asymptotic estimates.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
