# What other recurrent blocks can predict

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

In an interval covering process of mean at most two with the prime projection symmetries and factorial product pairs, the union of all points having recurring real gaps must miss a positive fraction of the line in probability. We prove a bound uniform over the interval lengths. The main step is a conditional intensity theorem. Other recurrent blocks, even fully observed with all their marks, leave the first intensity of a block unchanged.

## 1. Setting

Use a real-stationary point process with points $`(s_i,\lambda_i,x_i)`$ in $`\mathbb R\times K\times E`$, where $`K=\widehat{\mathbb Z}`$ has Haar probability and $`E`$ is a standard Borel mark space. The first intensity is $`ds\,d\lambda\,\alpha(dx)`$, $`0<c=\alpha(E)<\infty`$, and the ordered distinct pair intensity is its product square. For every prime $`p`$ and residue $`0\le j<p`$ retain just the points with $`\lambda_i\equiv j\bmod p`$ and apply

```math
(s,\lambda,x)\longmapsto
(s/p,(\lambda-j)/p,x).
```

Assume the result has the original law.

In a real ergodic component, a gap recurs if it is a nonzero atom of the measure of time displacements per unit time of roots. The points with some recurring real gap split into [positive classes, rational cosets and blocks](setting.md#1-the-component-data). Blocks group classes whose arithmetic directions are linked by a real scaling. Let $`Y`$ be the union of all such blocks. A point outside $`Y`$ has no recurring real gap to any other point.

## 2. Conditional intensities

**Theorem 1.** Order the occupied cosets in the positive classes by decreasing point rate, breaking ties uniformly, and pass to real ergodic components of this ordered law. Within almost every component the conditional intensity of each positive block, given all the observed processes of the cosets in the other positive blocks, is its original component intensity. This includes all marks.

More precisely the same holds separately for each occupied coset, conditioning on all cosets outside its block. Also the lattice phase of that coset is independent of the observed tuple outside its block in the [finite marked laws](setting.md#1-the-component-data).

The assertion concerns the first intensity. It does not give joint independence of the actual point processes and does not allow conditioning on points outside $`Y`$.


## 3. A bound for covers

Give each point an interval of length $`\ell(x_i)`$ centered at $`s_i`$, with $`0<a\le\ell\le b<\infty`$. Write $`m=\int\ell\,d\alpha`$ for the mean multiplicity, and $`w_i`$ for the analogous mean contributed by each positive block, using its component intensity.

**Theorem 2.** Suppose $`m\le2`$ and the intervals almost surely cover the real line. Then

```math
\Pr(Y\text{ misses zero})\ge\frac{15}{16384},\qquad
\sum_i w_i\le m-\frac{15}{16384}
  \quad\text{almost surely}.
```

The miss bound holds even conditionally on the block intensity measures. In particular recurrent points alone cannot suffice for coverage. By [the real spectral criterion](../prime-peaks/README.md#2-results) these are precisely the actual points predicted at atoms of the time intensity conditional on the real Kronecker factor.

By [the single block bound](../prime-ratios/coverage.md#1-the-classes-to-be-removed), each $`w_i\le m-1\le1`$ in such a cover. This is the only use of coverage for the miss bound itself. Thus it suffices for that bound to assume $`\sum_i w_i\le2`$ and $`\max_i w_i\le1`$. The contribution from the remaining points is an open issue for the covering problem.

## 4. Proof guide

1. [Marked laws](setting.md) recalls the lattice phase and the list of potential points from one rational coset. The phases are independent across blocks, while the occupancy choices could carry information about other blocks.
2. [Characters](characters.md) proves that a fixed character in the projected coordinates pulls back to a character involving a fresh $`p`$-digit, with controlled exceptional probabilities.
3. [Local decoding](decoding.md) supposes some other blocks predict this character. Each prime projection would then give many disjoint short queries for reading such a character. A random sample of a vanishing fraction of the candidate states would allow one to predict too many independent characters at once.
4. [Conditional means](means.md) uses phase independence and equality in a squared norm to remove the remaining possible dependence at the first moment.
5. [Gaps](gaps.md) controls the disappearance of a miss when adding one block. A two-time estimate treats the two largest weights.


## 5. Finite checks

Use [the diagnostics](check.py) with assertions enabled.

~~~sh
python3 -IB check.py
~~~

They test 26,560 character rows with 600 nontrivial pulled back characters, 1,104 padded retention patterns, 14,304 word and target comparisons, 65,536 squared norm identities, 32,768 integer states, 2,708 interval shifts and 435 weight transfers. They also verify the rational constants in §3. The asymptotic, conditioning and ergodic arguments need separate proof review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
