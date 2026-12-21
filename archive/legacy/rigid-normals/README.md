# Bounded certificates for short integer relations

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Give each speed a variable. A short integer relation on three speeds gives a linear equation on the variables with the speeds themselves as a solution. We show that in a large weighted family, a bounded number of other equations usually force the three variables to be proportional to their speeds. In fact there are many disjoint ways to do this. The result applies to relations at simultaneous hits without any assumption of almost coverage.

## 1. Weighted relations

Take three lists of at most $`C N`$ distinct positive integers each. The lists may overlap. Use separate variables for the three positions even where labels coincide. A record is a choice of $`x_1,x_2,x_3`$, one in each position, and a primitive integer row $`(a_1,a_2,a_3)`$ with

```math
\sum_i a_i x_i=0,\qquad a_1>0,\qquad a_2 a_3\ne0.
```

Put

```math
\begin{aligned}
  G&=(x_1,x_2,x_3),\qquad D=\max_i x_i/G,\qquad h=\max_i|a_i|,\\
  u_i&=(x_j,x_k)/G,\qquad f_i=|a_i|/u_i
    \quad(\{i,j,k\}=\{1,2,3\}).
\end{aligned}
```

Here parentheses on integers denote gcds. Each $`u_i`$ divides $`a_i`$ by the relation divided by $`G`$. Fix positive $`B,\sigma`$ and assume

```math
D,h\le N^B,\qquad \max_i f_i\ge N^\sigma.
\tag{1}
```

There is no absolute height bound and no smallness requirement on the $`u_i`$. Use nonnegative weights $`w`$ on the records. For every position $`i`$, fixed pair of labels in the other two positions and positive integer $`d`$, require

```math
\sum_{x_i,a:\ d\mid f_i} w\le 1/d.
\tag{2}
```

We can use any number of normals per triple subject to this bound. A uniform factor $`N^{o(1)}`$ in (2) is harmless by rescaling.

## 2. Local rigidity

A record gives the equation $`\sum_i a_i Y_{i,x_i}=0`$. A **certificate** for a record is a set of other positive-weight records whose equations force

```math
Y_{1,x_1}/x_1=Y_{2,x_2}/x_2=Y_{3,x_3}/x_3
\tag{3}
```

over the rationals. This definition requires only the equations in the set. We measure disjointness of certificates by their records. We can also require disjoint sets of auxiliary variables outside the three target variables.

**Theorem 1.** There are constants $`R<\infty,\ \delta>0`$, depending only on $`B,\sigma,C`$, such that outside total weight at most $`N^{2-\delta}`$, every record has at least $`N^\delta`$ pairwise disjoint certificates, each of size at most $`R`$, for all sufficiently large $`N`$.

In particular for **any** assignment of vectors over a field of characteristic zero, the total weight of records whose own equation holds but (3) fails is at most $`N^{2-\delta}`$. Apply the theorem to this subfamily alone. Rational row span implies the same linear implications over every such field.

For a further consequence fix $`\epsilon>0`$. For each record outside the same exceptional weight there is a list of $`O_{B,\sigma,C,\epsilon}(1)`$ primes such that for **every** other prime $`p\ge N^\epsilon`$ the equations in one of its certificates imply the two cross-multiplied equalities in (3) modulo $`p`$. Indeed take one certificate. Outside primes dividing one nonzero maximal minor of its matrix the rational rank is preserved, and adjoining either integral target row cannot increase rank modulo any prime beyond its rational rank. The minor has size at most $`R!N^{BR}`$. One may divide each target row by the gcd of its two coefficients before reducing.

## 3. Hits and related results

At uniform time $`t`$ modulo one take simultaneous hits $`|x_i t-n_i|\le T/N`$ at three distinct centers $`n_i/x_i`$, for fixed $`T>0`$. Use the primitive normal to the two rows $`(x_i),(n_i)`$ with first entry positive. For each triple use a nonnegative measurable periodic score supported on these hits with a fixed pointwise bound on the sum over completions at every pair in any two positions.

**Corollary 2.** Under (1), for any vectors $`Z_{i,v}`$ over a field of characteristic zero assigned in advance, the expected total score on

```math
\sum_i a_i Z_{i,x_i}=0,\qquad
Z_{1,x_1}/x_1,\ Z_{2,x_2}/x_2,\ Z_{3,x_3}/x_3
\ \text{not all equal}
```

is $`O(N^{-\delta})`$. One may also use the existence of any qualifying triple as the event, by selecting a single witness.

Indeed take weights equal to the expected scores on individual records multiplied by $`N^2`$ and divided by a sufficiently large constant. By the [common divisor identity](../common-factors/README.md#1-the-estimates), $`f_i`$ divides the nonzero displacement $`(x_j n_k-x_k n_j)/(x_j,x_k)`$. Thus (2) follows from the [pair estimate](../prime-gap/inputs.md#1-projection-to-a-pair).

The [arbitrary mark theorem](../xi/marked.md#1-statement) gives a qualitative conclusion without the two power cutoffs in (1) when the least $`h`$ tends to infinity. See also the [block rigidity argument](../xi/projective.md#4-rigid-components-at-arbitrary-speeds). Here the bounded certificates and the power saving use polynomial reduced heights and a large reduced coefficient. The result also applies to the weighted constraints in [Two ranges, (2)–(3)](../critical-triples/README.md#1-statement) where $`h`$ grows at least as a fixed power and $`D`$ is polynomial. It does not exclude triples with no second coordinate.

## 4. Guide

* [Propagation](propagation.md) uses the weights to express many variables by a bounded number of starting variables.
* [Small determinants](minors.md) rules out two independent directions on most records in this representation and finishes the proof.
* [Smaller coefficients](short.md) gives a certificate of size $`O((1+(\log N)/T)^2)`$ when $`\max f_i\ge e^T`$, $`(\log N)^\theta\le T\le\log N`$ and the relative gcds are small.
* [Finite checks](checks.md) test the arithmetic and local linear implications.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
