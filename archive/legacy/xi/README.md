# Collinear completions of pairs of hits at arbitrary speeds

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Let $`A,B,C`$ be three sets of at most $`N`$ positive integers each. The integers have no upper size bound. The sets may overlap or coincide. Suppose at least one of them has additive energy $`o(N^3)`$, where

```math
E(A)=\#\{(x,y,z,w)\in A^4:x+y=z+w\}.
```

We give two estimates for the probability of completing a pair to a collinear triple. The first uses uniform time in the Lonely Runner problem. The second uses a uniform residue at each pair. Neither estimate requires almost coverage.

## 1. The completion problem

Fix $`K>0`$. At uniform time $`t`$ modulo one a speed $`a`$ hits if $`|at-n_a|\le K/N`$ for an integer $`n_a`$. Use a common real lift of time to choose the numerators. The center of a hit is $`n_a/a`$ modulo one. The numerator is unique for large $`N`$.

For $`a\in A`$, $`b\in B`$ with $`a<b`$, consider the event that both hit at distinct centers and some $`c\in C\cap(a,b)`$ satisfies

```math
(b-a)\mid(n_b-n_a)(c-a).
```

This is exactly the condition for the straight segment from $`(a,n_a)`$ to $`(b,n_b)`$ to pass through an integer point at speed $`c`$. The point is automatically a hit at that speed, since its error is a convex combination of the two other errors.

**Theorem 1.** The expected number of such pairs is $`o(1)`$. In counting pairs we use all hits before any merging of intervals. There is no bound required on the number of possible completing labels.

For the same anchors but without sampling a time, put

```math
\Xi_{ab}=\frac1{b-a}\#\{m\bmod(b-a):
\exists c\in C\cap(a,b),\ (b-a)\mid m(c-a)\}.
```

**Theorem 2.** We have

```math
\sum_{a\in A,\ b\in B:\ a<b}\Xi_{ab}=o(N^2).
```

For example when $`A=B=C`$ has small additive energy, the uniform residue estimate also controls the chance of seeing any interior completion for a pair chosen uniformly from $`A`$ if $`|A|\gg N`$. In Theorem 1 the distribution of $`n_b-n_a`$ conditional on the two hits need not be uniform on the indicated residues. We will prove both estimates from a common weighted argument.

## 2. A more general restriction

On each simultaneous triple of hits at three different centers let $`\mathbf x=(a,b,c)`$ and $`\mathbf n=(n_a,n_b,n_c)`$. Their primitive integral normal is the unique vector $`\mathbf r`$ up to sign with relatively prime entries satisfying

```math
\mathbf r\cdot\mathbf x=\mathbf r\cdot\mathbf n=0.
```

Indeed the two rows are independent and every entry of their cross product is nonzero.

**Theorem 3.** Give these ordered triples nonnegative measurable scores, periodic in $`t`$. At any fixed pair of labels in any two positions assume that the scores summed over the third label are bounded pointwise by a constant independent of $`N`$. Assign an arbitrary real number $`z_v`$ to each label in each role. Then the expected total score on triples with

```math
\mathbf r\cdot(z_a,z_b,z_c)=0,\qquad
z_a/a,\ z_b/b,\ z_c/c\ \text{not all equal}
```

is $`o(1)`$.

In particular each prescribed line of normal directions in the projective plane carries negligible score, uniformly in the line. For that conclusion take constant marks in each role, given by the coefficients of the line. The few triples excluded by proportionality have negligible total contribution as well. More generally one may use marks in any vector space over $`\mathbb Q`$.

The [completion arguments](projective.md) give Theorem 3 in §1, Theorem 1 in §2 with all marks one, and Theorem 2 in §3. The extension in §4 concerns any large family with one prescribed normal per triple. Up to arbitrarily small loss it splits into boundedly many large blocks. On each block the normal equations have the speed vector as their only solution direction over the rationals. This persists under sufficiently small losses at every vertex and forces all speed ratios in the block to have reduced numerator and denominator at most $`\exp(O((\log N)^5))`$.

## 3. Proof guide

The [marked-score theorem](marked.md) is the central input. Even without any energy hypothesis its conclusion holds if the minimum height of the normals in use tends to infinity. The first step is to replace each speed by a large integer multiple of itself plus a scalar mark. This preserves the equations and makes every participating pair have arbitrarily large reduced height. We change only the integers used in the algebraic argument. The scores and their congruences still use the original speeds and numerators.

Three ingredients make this possible.

* [Primitive congruences](test.md) give an upper bound for every modulus at a fixed pair, including those barely large enough in reduced height to hit at distinct centers. The proof uses the nonzero integral displacement of the pair. A second estimate controls the chance of finding a divisor in a short logarithmic interval. It uses a [large-prime bound](scale.md) for reduced linear forms.
* The [earlier grouping, entropy and regrouping method](../rescaled-triples/README.md) treats the case of many groups of labels. The proof in [the marked theorem](marked.md#4-when-there-are-many-groups) checks the size changes needed to cover normals of arbitrary height.
* For fewer groups, [a small set of random anchors](sample.md) gives a rational representation of all group equations with short numerators and denominators. A nonzero minor at each pair then restricts the prime factors of the opposite coefficient, so the entropy argument applies there too.

The estimates concern a restricted class of triple configurations. They do not settle the Lonely Runner Conjecture.

## 4. Finite checks

Run the [arithmetic examples](check_xi.py) with Python 3.10 or later from this directory.

```sh
python3 -IB check_xi.py
```

The script enumerates 34,440 primitive forms on nonzero displacements, 16,369 anchor and completion sets with 2,047,945 numerator tests, 37,660 equations before and after changing the algebraic labels, and 354 finite quotient groups. These checks illustrate the identities used by the proofs.
