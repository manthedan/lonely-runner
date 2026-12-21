# Supported cyclic marks and the rank-three Davenport constant

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

Write $`C_q=\mathbb Z/q\mathbb Z`$. The Davenport constant $`D(G)`$ of a finite abelian group is the least length forcing a nonempty zero-sum subsequence in every list over $`G`$. Repetitions are allowed. We prove, as $`p`$ tends to infinity through primes,

```math
\boxed{\displaystyle D(C_p\oplus C_p\oplus C_{pq})
  =pq+2p-2+o(p)\quad\text{uniformly for }q\ge1.}
```

The error is additive. In particular the supremum over all positive integers $`q`$ of the difference from $`pq+2p-2`$, divided by $`p`$, tends to zero. The proof first fixes $`q`$ and counts the marks attained by vector zero sums. Uniformity in this display then follows from the [exact theorem at large cofactors](../rank-three/). For general small cofactors the exact upper bound remains a separate question.

The geometric result used in the proof is exact. In rank at most three it allows arbitrary cyclic marks, positive weights, and concentrations on lines or planes.

## 1. What the finite count says

Fix integers $`1\le m\le q`$ and $`1\le r\le3`$. Take a list of vectors in $`\mathbb F_p^r`$, giving every position a mark in $`C_q`$. A *vector zero* here is a nonempty subset of positions whose vectors sum to zero. Its mark is the sum of its marks in $`C_q`$.

**Finite theorem.** For every $`\epsilon>0`$, if $`p`$ is a sufficiently large prime and the list has more than

```math
(r+m-1+\epsilon)p
```

positions, then some vector zero has mark zero or the vector zeros attain at least $`m`$ distinct marks. For $`r=1,2`$ it suffices to have $`(r-1)(p-1)+mp`$ positions at any prime.

The leading constant is sharp. Take $`p-1`$ copies of each of the first $`r-1`$ field basis vectors with mark zero and $`mp-1`$ copies of the last with mark one. At $`p`$ coprime to $`q`$ the attainable marks are precisely $`jp\bmod q`$ for $`1\le j<m`$. This also gives sharpness at the indicated integer thresholds for $`r=1,2`$ when $`p`$ is coprime to $`q`$.

**Davenport consequence.** Put $`m=q,r=3`$. Attaining $`q`$ marks includes zero. When $`p>q`$, the marked group is isomorphic to $`C_p^2\oplus C_{pq}`$, so the finite theorem gives the required asymptotic upper bound for each fixed $`q`$. Taking one fewer copy of each cyclic generator than its order gives the lower bound $`pq+2p-2`$ for all $`p,q`$. For $`q`$ above an absolute cutoff the [large-cofactor theorem](../rank-three/) gives equality at every prime, including when $`p\mid q`$. There are only finitely many remaining $`q`$, so the fixed-$`q`$ estimates give the displayed uniform conclusion. We do not claim uniformity in $`q`$ for the intermediate counts. At cofactor two there is a [separate proof of exact equality for sufficiently large primes](../parity-exact/).

## 2. What the lattice result says

Let a finite list of nonzero vectors $`v_i`$ generate a lattice $`\Gamma`$ of rank $`1\le r\le3`$. Give the columns positive real weights $`\lambda_i`$ and arbitrary marks $`c_i\in C_q`$. A supported selection consists of real counts and integers satisfying

```math
0\le t_i<\lambda_i,\quad \sum_i t_i>0,\quad n_i\in\mathbb Z,\qquad
\sum_i t_i v_i=\sum_i n_i v_i,\qquad t_i=0\ \Longrightarrow\ n_i=0.
```

Its mark is $`\sum_i n_i c_i`$. The integers may be negative. Requiring their support to be available is what permits rounding on a boundary face.

**Lattice theorem.** For $`1\le m\le q`$ and $`\sum_i\lambda_i>r+m-1`$, there is a supported selection of mark zero or at least $`m`$ distinct marks occur. In particular the strict bound $`r+q-1`$ forces zero. On a lattice basis with weights $`1,\ldots,1,m`$ and marks $`0,\ldots,0,1`$, the only attainable marks are $`1,\ldots,m-1`$. Thus equality in the weight bound does not suffice.

## 3. Proof map

1. [Minimal failures and boundary faces](lattice.md) uses [supported selection at order three](../supported/) and [translated cyclic counts](../cyclic-colors/). An induction on $`m`$ shows that every accessible nonzero lattice point in a minimal failure would have to cost more than one unit of weight.
2. [Three and four marks](parities.md) uses [saturation and four-point reflection](../three-colors/saturation.md). At three marks, two surviving colors give an affine labeling. At four or more, averaging reduces a failure to exactly seven columns, one of each nonzero parity. The [degree-one moment theorem](../lattice-trace/moments.md) then excludes a single color on any affine plane of parities.
3. [Finite projections](finite.md) adapts the [cofactor-two transfer](../parity-limit/transfer.md) to arbitrary cyclic marks and a prescribed set of permitted marks. A full-rank projection uses the lattice theorem on just the selected support.
4. [Integer levels in the remaining plane](levels.md) uses the finite induction after deleting one unit of weight. A long boundary segment forces whole cosets of marks to occur. Shorter segments in a half-plane give disjoint packets of actual positions.

## 4. Finite checks

Run in this directory with standard Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_bounds.py
python3 -IB check_facets.py
python3 -IB check_finite.py
python3 -IB check_reflections.py
python3 -IB check_survival.py
python3 -IB check_transfer.py
```

* [Facet inequalities](check_bounds.py) verifies 27 strict or weak affine inequalities by rational elimination. [Facet boxes](check_facets.py) enumerates 18,340 boxes in cyclic extensions of the plane lattice and checks 4,095 projected-height identities with weights.
* [Finite lists](check_finite.py) enumerates reachable subset-sum sets for eight small groups, recording 72,592 states and 3,364,186 one-term extensions. In these examples the longest failure has length $`(r-1)(p-1)+mp-1`$ at each $`m`$. These finite tests give no general exact rank-three upper bound.
* [Parity planes](check_reflections.py) tests all 4,032 surjective three-colorings of the eight parities with no monochromatic plane. The possible reflection equations reduce to 15 systems and 480 choices of relations on the two generating color differences. Every pairwise determinant annihilates both differences, so the cyclic order divides the gcd of the determinants. Its odd part is always one or three, independently ruling out the nonprogression case at every odd order above five.
* [Survival of marks](check_survival.py) checks 26,109 quotient inequalities, 35,989 pairs of planar shifts, 67,086 boundary cases, 91,757 terminal runs and 86,197 cases of shortening a segment.
* [Transfer](check_transfer.py) checks 1,500 exchange spans, 20,090 systems of quotient marks, 68,880 primitive normals, 482,160 projected inequalities and 41,472 families of disjoint packets.

The proofs are independent of these computations.
