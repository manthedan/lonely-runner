# Lifting dense sections of prime-index lattices

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A list of vectors in a three-dimensional lattice can occupy large parts of many sections cut out by linear congruences. We give an obstruction at the scale where counting independent triples by their determinants stops saving a power. We allow very unequal lengths in a lattice basis. The key step is to lift to one auxiliary lattice in which the sections become distinct real planes after projectivization.

## 1. Statement

Write $`\lesssim,\gtrsim,\asymp_*`$ to allow factors $`P^{o(1)}`$ along a sequence $`P\to\infty`$, uniform throughout each configuration. Fix $`g>0,\delta>0`$. Take a rank-three lattice $`\Lambda`$, a centrally symmetric convex body $`K`$ centered at zero in its real span, and a set $`Y\subset\Lambda\cap K`$ of nonzero vectors. Suppose

```math
\frac{\operatorname{vol}K}{\det\Lambda}\lesssim P^{1+g},
  \qquad |Y|,\ |Y+Y|\lesssim P^{g+2/3}.
\tag{1}
```

Take distinct sublattices $`L\subset\Lambda`$ of prime index $`p=p_L\asymp_*P`$, allowing repeated primes. For each, distinguish a subset $`Y_L\subset Y\cap L`$ of size $`\gtrsim P^g`$ with the following properties.

* Any real line through zero contains at most $`P^{g-\delta}`$ points of $`Y_L`$.
* At least $`\gtrsim P^{3g}`$ ordered triples of $`Y_L`$ are independent over the reals with **each pair** independent in $`\Lambda/p\Lambda`$.

**Theorem 1.** There cannot be $`\gtrsim P^2`$ such sublattices.

For instance the conditions hold for primitive vectors if at most one tenth of each distinguished set lies in any real plane through zero and at most one tenth reduces into any given residue line through zero. Choose a first vector, a second avoiding its residue line, and a third avoiding both residue lines and the real plane of the pair. Primitive vectors have nonzero reduction and a real line contains at most two.

We do not need any restriction on multiplicities along rays beyond the two conditions above. Only the distinguished points have to pass the tests. All parameters and sets may vary with the sequence, except for the fixed exponents.

## 2. Proof outline

1. [Sums of sections](sums.md). A bounded sum of full lattice sections grows little when we add one more section. Counting independent triples forces this sum to have nearly as many points as the whole list. Three translates capture many independent triples on many sections.
2. [The auxiliary lattice](lift.md). Form a direct sum of the selected lattices and add coordinates for the translations. Divide out a span of short relations. Large intersections must now span exactly three dimensions, and the congruence holds throughout the lattice in each such span.
3. [Counting planes](planes.md). Distinct congruences give real subspaces with bounded multiplicity. A count of rich lines followed by the Elekes–Tóth theorem contradicts the number of these subspaces.

## 3. Checks

[Finite checks](checks.md) illustrate the lift and the counting steps.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
