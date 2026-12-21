# A majority of polynomial height in the Lonely Runner problem

**AI-assisted preprint for independent review, 17 December 2026.** If the forbidden intervals in the Lonely Runner problem almost cover the time circle, a majority of the speeds can do almost all the covering on their own. After dividing by their common divisor these speeds are polynomially bounded, even if the original list has no size bound.

## Results

Let $`N`$ be a positive integer and $`V`$ a set of at most $`N`$ distinct positive integers. Write

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}\big(\|vt\|>1/N\text{ for all }v\in V\big)
```

for normalized length, with $`\|\cdot\|`$ denoting distance to the nearest integer. Keep $`N`$ unchanged on all sublists.

**Theorem 1.** For each $`\eta>0`$ there are $`c>0`$, $`C`$ and $`N_0`$ such that if $`N\ge N_0`$ and $`p_N(V)<c`$, some $`U\subseteq V`$ satisfies

```math
|U|>0.51N,\qquad p_N(U)<\eta,\qquad
  \frac{\max U}{\gcd U}\le N^C. \tag{1}
```

With the additional input of the [computational 5.5 percent preprint](../../../gain55-preprint/), the threshold $`0.51`$ becomes $`0.5275`$.

For example, this applies to any putative sequence of counterexamples with $`N-1`$ moving runners. More generally it applies to equality at the conjectured clearance $`1/N`$. The conclusion allows the polynomial exponent to depend on the target tolerance $`\eta`$. We do not obtain one fixed exponent for which the extracted avoidance necessarily tends to zero. Nor do we bound the speeds left outside $`U`$, obtain a linear bound on the normalized speeds, or resolve the conjecture.

The main arithmetic step produces a single denominator even though the initial relations allow separate denominators at each speed.

**Theorem 2.** With the same quantifiers, allowing different constants, there are a sublist $`T\subseteq V`$ with $`p_N(T)<\eta`$, a vector $`g`$ of $`r\le C`$ speeds drawn from $`V`$, a positive integer $`D\le N^C`$ and integral vectors $`b_v`$ with

```math
Dv=b_v\cdot g,\qquad |b_v|_\infty\le N^C\qquad(v\in T).
\tag{2}
```

Moreover for all integers $`h_v`$ with $`\sum_{v\in T}|h_v|\le N^3`$,

```math
\sum_v h_v v=0\quad\Longleftrightarrow\quad
\sum_v h_v b_v=0. \tag{3}
```

## Proof index

1. [Choosing the pivots and treating the remaining speeds](remainder.md). Capture as much of the list as possible by rational combinations of a bounded number of speeds at polynomial height. A [weighted inverse theorem](../short-span/#1-an-inverse-theorem-for-weighted-relations) then controls the third moment on the rest of the list. We can compare one or two external hits with the rational part, but have only a global upper bound on the external third moment.
2. [Rational rows, §§1–3](denominators.md). Choose $`D`$ and split each remaining denominator into two factors. Use a real base coordinate and residues modulo polynomially bounded integers. No bound on the least common multiple of all the input denominators is needed.
3. [Concentration, §§4–5](concentration.md). Control the sum of the hit probabilities after exposing some of the congruences. The arithmetic input is [Koukoulopoulos, Maynard and Yang, Theorem 2](https://arxiv.org/pdf/2404.14628v2#page=3).
4. [Masking and moments, §§6–7](moments.md). Keep the longest interval at each common center. Prove moment estimates in a model with independent prime coordinates.
5. [Transfer to runner time, §§8–9](transfer.md). Compare just the necessary decisions in small tuples, including when weighted by external hits. Obtain an event of positive probability on which the first two moments and part of the third moment are controlled.
6. [Combining the two lists](conditioning.md). A cubic inequality uses the global third moment together with these restricted estimates. Almost all times would have exactly one or four hits after merging intervals with identical centers.
7. [The displacement obstruction](displacement.md). A local average bounds the contribution of fast speeds. A single further comparison at a prescribed time shift rules out the distribution on one and four. This finishes Theorem 2.

## Proof of Theorem 1 from Theorem 2

Choose the tolerance $`\tau`$ in Theorem 2 sufficiently small in terms of $`\eta`$ and the absolute threshold in the [torus theorem, common-start corollary](../torus-lines/#the-direction-that-almost-covers). Compare the phase vectors $`(vt)_{v\in T}`$ and $`(b_v\cdot x)_{v\in T}`$ for uniform $`t`$ on the circle and uniform $`x`$ on the $`r`$-torus. Their joint Fourier coefficients agree through total degree $`N^3`$ by (3). Add independent circle shifts with Fejér density of order $`N^2`$ to all coordinates. The smoothed laws agree exactly, since there are at most $`N`$ coordinates and the shifts cut off every individual frequency of magnitude at least $`N^2`$.

Every marginal before smoothing is uniform since $`v`$ and $`b_v`$ are nonzero. The kernel is bounded by $`\min(N^2,1/(4N^2\|s\|^2))`$, so each shift has mean distance $`O(\log N/N^2)`$. By the union bound the probability that any of the tests changes is $`O(\log N/N)`$. Thus the avoidance probabilities agree to $`o(1)`$ **uniformly for every sublist** of $`T`$.

The covectors $`b_v`$ are distinct up to sign by (2). Their torus avoidance is below $`\tau+o(1)`$. For $`\tau`$ small the torus theorem gives a line containing a set $`U`$ of more than $`0.51N`$ rows with avoidance at most $`50(\tau+o(1))`$. It follows that $`p_N(U)<\eta`$ if $`50\tau<\eta`$. On that line any nonzero column of the matrix of rows is proportional to the speed vector, hence is a nonzero integer multiple of the primitive vector $`(v/\gcd U)_{v\in U}`$. This proves (1). For the computational version use the corresponding torus corollary with factor $`1/0.055`$. $`\square`$

## Multiplicative expansion
**Corollary.** There is an absolute $`c>0`$ with the following property. If $`p_N(V)<c`$ and $`N`$ is sufficiently large, then, simultaneously for every $`V'\subseteq V`$ obtained by deleting at most $`N/2`$ speeds and every nonempty finite set $`A\subset\mathbb Q_{>0}`$ of cardinality at most $`N^D`$,

```math
|V'A|\ge N^{1-o(1)}|A|. \tag{ME}
```

Here $`V'A=\{va:v\in V',a\in A\}`$ and $`D`$ is any fixed constant. The rate can depend on $`D`$. No size or height bound on the elements of $`A`$ is needed.

*Proof.* Fix any one tolerance in (1). Put $`X=(U\cap V')/\gcd U`$, so $`|X|>N/100`$ and every element of $`X`$ is an integer at most $`N^C`$, $`C`$ fixed. Give the finitely many relevant primes independent uniform complex phases and extend completely multiplicatively to the positive rationals, writing $`F_X,F_A`$ for the sums of these characters on the two sets. For fixed $`l\ge2`$ the $`2l`$-th moment of $`F_X`$ is at most $`|X|^lN^{o(1)}`$. Choose the first $`l`$ factors and bound the number of factorizations of their product by the divisor bound, since that product is at most $`N^{Cl}`$. Hölder with exponents $`l`$ and $`l/(l-1)`$ gives

```math
\int |F_X|^2 |F_A|^2 \le |X|\,|A|^{1+1/l}N^{o(1)}
```

using $`\int|F_A|^2=|A|`$ and $`|F_A|\le |A|`$. The left side counts collisions in $`XA`$. Cauchy–Schwarz followed by taking $`l`$ arbitrarily large proves the assertion. $`\square`$

## Scope of the checks

Theorems 1 and 2 are written arguments. The [Lean file](Conditioning.lean) checks the cubic implication from the stated moment hypotheses and the roots of its final test. The [exact Python checks](check.py) exercise the projected grids, divisibility tests, moment identities and numerical bounds in the displacement argument. They do not verify the limiting arguments. From the repository root run

```sh
python3 -IB polynomial-height/check.py
lake env lean polynomial-height/Conditioning.lean
```

For Lean use the root toolchain and Mathlib dependencies. The axiom checks use only `propext`, `Classical.choice` and `Quot.sound`.
