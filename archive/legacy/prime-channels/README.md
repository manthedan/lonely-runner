# Prime by prime linearity of the hidden labels

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We study the hidden coordinates of [a positive tight real class](../prime-hidden/README.md#2-the-result). At almost every large prime the finite label, up to a permutation, is the reduction of a linear form on the corresponding hidden coordinate. The statement is simultaneous at the observed points. We allow exceptional primes of finite reciprocal sum and finitely many additional errors per point.

## 1. Result

Use the hypotheses of [the hidden coordinate law](compact.md#1-the-hidden-coordinate-setting) with the [label transformation](posteriors.md#1-conditional-independence). Thus a random environment gives a density $`f`$ of integral one on $`H_\infty\times\mathbb A_f^r`$, with $`H_\infty`$ Euclidean and $`r\ge1`$, and a measurable function $`F`$ of Haar law on $`\widehat{\mathbb Z}`$ under this density. Choose a uniform residue $`j\bmod d`$ for any positive integer $`d`$. Conditioning on $`F\equiv j\bmod d`$ and passing by an invertible affine map of volume multiplier $`d`$ to the new coordinates, with label $`(F-j)/d`$, gives the original law. The map acts separately at each place, with integral linear isomorphisms and integral translations outside a finite number of places. The coordinates may be random as specified in the linked hypotheses.

**Theorem.** Almost surely there is a set of primes $`E`$ of finite reciprocal sum, and for every $`p\notin E`$ a nonzero form $`L_p\colon\mathbb F_p^r\to\mathbb F_p`$ and a permutation $`\pi_p`$ of $`\mathbb F_p`$, such that for $`f(x)\,dx`$-almost every $`x`$,

```math
F(x)\bmod p=\pi_p(L_p(x_p\bmod p))
```

at all but finitely many $`p\notin E`$. The set $`E`$ and all the rules are measurable in the environment. The finitely many exceptions at $`x`$ may depend on $`x`$ and include any nonintegral $`x_p`$.

For the [selected cosets of a tight real class](../prime-hidden/README.md#2-the-result) take rational coordinates as there and normalize the Euclidean measure as in [the compactness chapter](compact.md#1-the-hidden-coordinate-setting). By the [residue partition](../prime-hidden/partitions.md#1-a-partition-by-residues) the assumptions hold. The conclusion applies simultaneously to every point of the selected coset by the typical-point law and exhaustion of the real line by bounded intervals. In particular, for any two such points $`i,j`$, outside $`E`$ and finitely many further primes we have

```math
\lambda_i\equiv\lambda_j\bmod p
  \quad\Longleftrightarrow\quad
L_p\big((s_j-s_i)_p\bmod p\big)=0.
```

Here the gap is written in the chosen rational basis of the space $`U`$ from the hidden coordinate construction.

This identifies the first digits. The permutations may be arbitrary, and the result leaves the higher digits and the exceptional prime set open. It uses no covering hypothesis. It does not by itself settle the existence of an almost-covering grid.

## 2. Proof

1. [Compactness](compact.md) compares a conditional density at a large modulus to uniform measure on a single coset in the integral tail. Its index is asymptotic to the modulus.
2. [Posterior probabilities](posteriors.md) proves conditional independence of the labels over any set of hidden places. Comparing two random projections differing at one index controls the posterior of every observed label simultaneously.
3. [Exact additivity](indices.md) shows that the index at each hidden prime is the product of the contributions of the individual labels. A random set of hidden places detects an error at any single coordinate, and a thinning argument excludes accumulated rounding errors.
4. [Capacity](capacity.md) shows that, after invariant conditioning, at most $`r`$ different label primes can ever demand an accurate local hyperplane test at the same hidden prime. This lets us discard all possible composite indices at finite reciprocal cost.
5. [Simultaneous tests](bad.md) proves that the individual hyperplane tests actually hold together. Its proof uses two resamplings of a random subset of the label coordinates.
6. [Matching](matching.md) combines a product probability bound with exact additivity of indices to force the correct primes and the parallel hyperplane partitions.


## 3. Uniqueness up to the prime exceptions

If two systems of rules satisfy §1 in the same environment, their kernels coincide at all but finitely many primes outside their two exceptional sets. Indeed the law of the high coordinates tends in total variation to the uniform integral tail by absolute continuity. For two nonparallel forms the outputs after permutation agree on only $`1/p`$ of the first-digit module. Infinitely many such discrepancies would contradict convergence of the disagreement probabilities to zero, which follows from the pointwise finite exceptions. Moreover the normalized fractions of first digits on which the rules disagree have finite sum outside these sets. Otherwise independent Haar digits would yield infinitely many disagreements almost surely by Borel–Cantelli. This conclusion for an integral tail also holds on the full finite adèles, by a countable exhaustion by products of low-coordinate compact sets with integral tails and absolute continuity.

The same comparison applies after any fixed projection. Indeed transform the old rules into the new coordinates and compose the output with $`z\mapsto(z-j)d^{-1}`$ at primes not dividing $`d`$. The old almost sure property survives restriction to the positive-probability label cell. At all but finitely many primes the coordinate changes are invertible and affine on the integral modules, so these are again rules of the asserted form. Thus the kernels transform by the linear coordinate changes outside the union of the two exceptional sets and finitely many primes.


## 4. Finite checks

Run the [diagnostics](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The checks cover 1,920 posterior identities, 252 rounding examples, 177,604 score comparisons, 5,934 compatible triples of lines, 278,641 finite plane families with 13 perfect partitions, and 4,096 product bounds. These are finite checks of ingredients. The limiting and conditioning arguments require proof review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
