# Fourier order of a union of congruence tests

[Main results and proof index](README.md)

Take any integer $`A\to\infty`$ and put $`L=\operatorname{lcm}(1,\ldots,A)`$. Let $`J(m)`$ indicate that **at least one** test $`m\equiv a\bmod q`$ in a collection with $`1\le q\le A`$ holds. There are at most $`A^2`$ distinct tests. Expand $`J`$ on uniform $`m\bmod L`$ using the characters $`e(m\alpha)`$ for $`\alpha\in L^{-1}\mathbb Z/\mathbb Z`$, with $`e(x)=\exp(2\pi i x)`$.

We prove two energy estimates, uniform in the collection. The first is

```math
\sum_\alpha \log\operatorname{den}(\alpha)
|\widehat J(\alpha)|^2\le\log A. \tag{1}
```

The second, with an absolute $`C`$, is

```math
\boxed{\displaystyle
  \sum_{\alpha:\ \log\operatorname{den}(\alpha)>C(\log A)^2}
  |\widehat J(\alpha)|^2\le A^{-20}
  \quad\text{for all sufficiently large }A.} \tag{2}
```

For avoidance of all the tests, $`1-J`$, the same conclusions hold.

## 1. Charging one test

Use the independent prime-power coordinates modulo $`L`$. For each $`p^i\mid L`$, $`i\ge1`$, resample the base-$`p`$ digits from position $`i`$ onward independently, numbering from position one at the least significant digit. Keep all other digits fixed. Conditional averaging keeps exactly the characters whose denominator has $`p`$-adic valuation below $`i`$. Thus the energy removed is half the expected squared difference between the old and new values, which by symmetry is the probability of going from one to zero.

At each input with $`J=1`$ fix any one satisfied test. A change to zero requires $`p^i`$ to divide its modulus $`q`$. Summing the probabilities with weight $`\log p`$ costs at most $`\log q\le\log A`$ at this input. Integrating proves (1).

## 2. A binary representation that detects order

To prove (2), represent a uniform $`m\bmod L`$ using independent fair bits. We want characters of large order to be orthogonal to all low-degree polynomials in the bits, while each individual test is easy to decide using the same bits.

For every positive integer $`l`$ there is a surjective binary linear map from $`16l`$ bits to $`l`$ bits such that any nonzero linear combination of its outputs uses at least $`l`$ input bits. Indeed for a matrix of independent fair entries, every specified nonzero row combination is uniform on the $`16l`$ positions. By the union bound the failure probability is at most

```math
2^l 2^{-16l}\sum_{j<l}\binom{16l}j
  \le 2^{2l} (3/4)^{16l}<1.
```

The inequality follows by summing the binomial expansion with weight $`2^{-j}`$. This property ensures full row rank. In particular the output stays uniform after fixing fewer than $`l`$ of the input bits arbitrarily.

For each $`p\mid L`$ divide the positions of the base-$`p`$ digits of $`m`$ into blocks

```math
j,\ldots,2j-1,\qquad j=1,2,4,8,\ldots
```

as far as needed, padding the last block by unused random digits. For each block independently use

```math
M=p^j,\qquad l=\lceil\log_2 M\rceil.
```

Read an infinite sequence of words, each of $`l`$ output bits of the preceding map on a fresh set of $`16l`$ fair input bits. The concatenated output represents a uniform $`x\in[0,1)`$ by its binary digits. Decode the block by the $`j`$ base-$`p`$ digits of $`\lfloor M x\rfloor`$. The resulting $`m\bmod L`$ is uniform. The null set of ambiguous expansions can be ignored.

Take a character with denominator $`d`$. For each $`p^i\Vert d`$ it has mean zero on the block containing position $`i`$, even conditional on every other block. Indeed varying the digit in position $`i`$ alone averages a nonconstant character of order $`p`$. This block has $`l\ge(i/2)\log_2 p`$. Consequently any choice of fewer than $`\frac12\log_2 d`$ input bits leaves at least one of these blocks uniform and independent of the others, even conditional on those chosen bits. It follows that

```math
e(m\alpha)\ \text{is orthogonal to every polynomial of degree }
  <\tfrac12\log_2\operatorname{den}(\alpha)
\text{ in the input bits}. \tag{3}
```

Here and below polynomials involve finitely many bits.

## 3. Decoding with bounded width

For each block read complete words until the value $`\lfloor Mx\rfloor`$ is known. After $`r\ge1`$ words the probability that it remains undecided is at most

```math
(M-1)2^{-rl}\le2^{-(r-1)l}.
```

Indeed an undecided binary interval must contain an interior boundary between two decoded values. If $`T`$ is the number of words read, this gives

```math
\mathbb E\,2^{lT/2}\le 8\cdot2^l.
```

For example bound the first term by $`2^{l/2}`$ and the terms for $`T=r\ge2`$ by $`2^{l(2-r/2)}`$, and sum the geometric series.

For a test of modulus $`q`$, read all blocks up to and including the block containing position $`i`$ for every $`p^i\Vert q`$. The sum of $`l`$ over these blocks is at most $`4\log_2 q`$, by $`l\le2j\log_2 p`$ and summing powers of two. Independence therefore gives

```math
\mathbb E\,2^{\sum lT/2}\le A^{16}.
```

Stop and declare failure of the test if reading the next word would take the total number of input bits above $`w=\lceil2048\log_2 A\rceil`$. The chance of such a truncation is at most $`A^{16}2^{-w/32}\le A^{-48}`$ per test. Each truncated test is a disjunction of conjunctions of at most $`w`$ literals, by using all accepting paths of this deterministic procedure. Their union $`J'`$ is thus a Boolean formula in disjunctive normal form of width at most $`w`$, using finitely many bits, and

```math
\Pr(J'\ne J)\le A^{-46}. \tag{4}
```

## 4. A low-degree bound

We include the Boolean estimate used here, by the decision tree argument for [Håstad's switching lemma](https://cics.umass.edu/~immerman/cs601/HastadSwitchingLemma.pdf#page=1) and the Fourier method of Linial, Mansour and Nisan. For a disjunction $`f`$ of conjunctions of width at most $`w\ge1`$, let $`\widehat f(S)`$ denote the coefficient of the product of bit signs indexed by $`S`$ under the uniform law. For each integer $`t\ge1`$ we have

```math
\sum_{|S|\ge256wt}|\widehat f(S)|^2\le 2^{1-t}. \tag{5}
```

Independently leave each bit free with probability $`\lambda=1/(64w)`$ and otherwise fix it to a fair value. Fix orders on the terms and positions within each term, with repeated variables and inconsistent terms removed. For the restricted formula repeatedly choose the first term not falsified. If none exists return zero, and if the chosen term has all bits fixed return one. Otherwise query every free bit of that term in one batch and continue. This gives a decision tree.

If its depth is at least $`t`$, choose a path deterministically reaching that depth and retain whole batches up to the first one where at least $`t`$ queries have been made. Say there are $`h\ge t`$ queries in these batches. Modify the restriction by fixing each of these bits to satisfy the literal in its querying term. For each query record its position within the term, a bit ending the batch or continuing it, and its answer on the path. There are at most $`(4w)^h`$ records.

This encoding is injective. In the modified restriction the first chosen term is the first one not falsified, since all earlier terms already had a false fixed literal and this term is now satisfied. The record for its batch specifies the queried positions. Temporarily give them their path answers and continue to the next batch. At each step the earlier rejected terms retain a false literal and the next chosen term is satisfied. This recovers the queries. Setting them all free recovers the original restriction.

For each modified restriction the probability ratio of original to modified is $`(2\lambda/(1-\lambda))^h`$. Thus the chance of depth at least $`t`$ is at most

```math
\sum_{h\ge t}\left(\frac{8w\lambda}{1-\lambda}\right)^h
  \le2^{-t}.
```

At smaller depth the restricted formula has degree below $`t`$ by its accepting paths. In all cases its total Fourier energy is at most one. Averaging the energy in degrees at least $`t`$ over the restrictions therefore yields

```math
\sum_S|\widehat f(S)|^2
\Pr(\operatorname{Bin}(|S|,\lambda)\ge t)
  \le2^{-t}.
```

Indeed for each fixed free set, averaging over the values of the fixed bits annihilates all cross terms between distinct original characters having the same restriction on the free bits. If $`|S|\ge256wt`$ the binomial has mean at least $`4t`$, so the displayed probability is at least $`1/2`$ by Chebyshev. This proves (5).

Apply (5) to $`J'`$ with $`t=\lceil40\log_2 A\rceil`$. Its truncation $`P`$ to degrees below $`256wt`$ satisfies

```math
\mathbb E(J-P)^2\le2A^{-46}+2^{2-t}\le A^{-20}
```

for large $`A`$, by (4). The characters $`e(m\alpha)`$ remain orthonormal on the space of the input bits. If $`\log_2\operatorname{den}(\alpha)\ge512wt`$, their inner products with $`P`$ vanish by (3). Bessel's inequality applied to $`J-P`$ proves (2).
