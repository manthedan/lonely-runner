# Recovering activity with a single allowed denominator prime

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

The [ordinary reconstruction theorem](../prime-recall/README.md) recovers certain profinite labels in an all-prime cover. We allow denominators at just one prime. Then arbitrarily sparse disclosure recovers the **exact real times** of the points which can be alone covering an interval, as well as all their labels away from this prime. We use quantitative recovery to produce a covering selection with zero entropy for a lattice of translations. In every minimizing ordinary law, the entire extension has zero entropy for this lattice.

## 1. Setting and activity

Fix any prime $`p`$. Use the [spatial model](../prime-entropy/README.md#1-the-action) with $`S=\{p\}`$, omitting the size assumption there on $`S`$. Explicitly, write

```math
G=\mathbb R\times\mathbb Q_p,\qquad
K=\prod_{q\ne p}\mathbb Z_q,\qquad
D=[0,1)\times\mathbb Z_p,\qquad
L=\mathbb Z[1/p]\subset G
```

with diagonal inclusion. Consider a process $`X`$ of points $`(s,z,\lambda,\ell)\in G\times K\times[a,b]`$, $`0<a\le b<\infty`$. Its intensity is $`dg\,d\lambda\,\nu(d\ell)`$ with $`g=(s,z)`$, Haar measures normalized by $`|D|=|K|=1`$ and $`0<c=\nu([a,b])<\infty`$. The ordered distinct pair intensity is the product square. In particular all times and all coordinates $`\lambda_q`$ are separately distinct between points almost surely.

Assume stationarity under translations of $`G`$ and invariance under multiplication of $`(g,\lambda)`$ by $`p`$. For each positive integer $`d`$ coprime to $`p`$ and $`0\le j<d`$ assume that retaining $`\lambda\equiv j\bmod d`$ and applying

```math
(g,\lambda,\ell)\longmapsto
(g/d,(\lambda-j)/d,\ell) \tag{1}
```

also gives the original law.

Require that the intervals of lengths $`\ell`$ centered at the times of points with $`z\in\mathbb Z_p`$ cover the real line almost surely. This setup is available from every ordinary all-prime cover by [extension at $`p`$](../prime-entropy/README.md#3-from-ordinary-projections). For every $`k\in\mathbb Z`$, every coset $`V`$ of $`p^{-k}\mathbb Z_p`$ and every $`j\bmod d`$ in (1), the points with

```math
z\in V,\qquad\lambda\equiv j\bmod d
```

therefore cover with lengths $`r\ell`$ at their original times, where $`r=d/p^k`$. This follows by applying (1), a translation in $`\mathbb Q_p`$ and multiplication by $`p^k`$, since $`d`$ is a unit there. All these statements hold simultaneously since the family is countable.

A point is **active** if in some such cover it is alone covering a nonempty open interval. Denote the process of these points, keeping all marks, by $`A`$. It has positive intensity if $`\int \ell\,d\nu\le2`$, as follows from the variance of the number of covering points in the ordinary cover [at a single time](../prime-recall/README.md#2-what-can-be-recovered).

## 2. Results

**Theorem 1.** Disclose each point independently with any fixed probability $`0<\theta\le1`$. Observe

```math
(s,\ z+\mathbb Z_p,\ \lambda,\ \ell)
```

of the disclosed points. This determines almost surely the exact set of $`(s,\lambda)`$ of all active points, including undisclosed points. The set admits a measurable enumeration. One may even suppress observations in any fixed bounded window in $`G`$.

**Theorem 2.** Under translations by $`L`$ let $`h_A(m)`$ be the entropy per site of the partition counting the points of $`A`$ in $`D`$ by their real bins $`\lfloor ms\rfloor`$. Then

```math
h_A(m)=o(\log m). \tag{2}
```

Given the Pinsker factor of the whole process for $`L`$, the conditional law of $`A`$ is a sequence of independent experiments on a countable list of locations $`(s,z,\lambda)`$ at distinct times. Each location is used with some positive probability and receives a random length if used. The conditional first intensity supplies these probabilities and length distributions.

We make no assertion that the active points suffice for coverage. Theorem 2 concerns just this selection, whereas the [spatial Pinsker theorem](../prime-entropy/README.md) describes the entire process with sufficiently many denominator primes.

## 3. A covering selection

**Theorem 3.** There is an equivariant covering sublist of $`X`$ whose full locations $`(s,z,\lambda)`$ are measurable in the Pinsker factor for $`L`$. One can shorten its lengths, staying in any fixed closed allowed length set containing the original lengths, to give an equivariant cover measurable in this factor, hence of entropy zero. Equivariance includes all the transformations in §1 and also translations in $`K`$ if those preserve the input law.

Take any [ordinary cover of minimum mean](../prime-removal/README.md#1-result) on a prescribed compact speed set. Apply a common independent Haar translation to all finite labels and extend at **any single prime** $`p`$. Then the entire process, including the lengths, has zero entropy for $`L=\mathbb Z[1/p]`$.

Here the action is the one by simultaneous real and $`p`$-adic translations. Its entropy does not control the entropy for the infinite-index subgroup of integer shifts. We obtain a necessary condition for minimizing laws, without deciding existence of a cover at mean two.

## 4. Proof guide

* [Prime powers and real resolution](scales.md) biases the prime products of ordinary reconstruction by powers of the single allowed prime. The tests now have shrinking real lengths. Large agreement still singles out a single possible partner between adjacent scales.
* [Quantized disclosure](counts.md) compares all candidate points simultaneously. The same comparison proves exact recovery and gives a finite-resolution bound on the number of time bins needed.
* [Entropy cost](entropy.md) uses sparse coding and bounded mean numbers of candidate bins to deduce (2).
* [Conditional locations](locations.md) uses independent restrictions to different residues given the Pinsker factor. An invariant finite measure on differences rules out two possible locations at a common label, and (2) excludes a diffuse part.
* [Witness tiers](tiers.md) treats finite groups contributing together. In an inclusion-minimal sublist each point has a group witnessing its necessity at its assigned tier. Conditional independence now forces the locations to occur with certainty.
* [Minimizing processes](minimum.md) returns to an ordinary law by conditioning on component intensity measures. Minimal mean allows neither deletion nor shortening.

## 5. Checks

Run the [finite diagnostics](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The script checks 1,824 retained and 3,276 rejected prime products, 6,480 pole tests, 4,608 covered and 1,536 extra contributions after rounding, 150 disclosure averages and 375 two-variable inversions. On 4,943 finite families of contributor sets it checks 3,502 restrictions to selected sublists, 14,236 tier witnesses and 8,172 deletions changing surviving tier marks. These calculations concern finite identities. The almost sure recovery, entropy and conditional-law arguments require independent proof review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
