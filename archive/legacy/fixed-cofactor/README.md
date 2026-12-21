# The Davenport problem with a fixed cyclic cofactor

**AI-assisted research preprint for independent review, 17 December 2026.**

[Repository index](../../../README.md)

A tuple of $`4p-2`$ elements of $`\mathbb F_p^3\oplus C_2`$ has a nonempty zero sum for all sufficiently large primes $`p`$ **if its projection contains $`p-1`$ copies of each of three independent vectors**. The marks in $`C_2`$ are arbitrary, even among identical projected vectors. This is the main result of [Three full basis stocks](full-stocks.md).

We also prove a criterion using only the number of nonzero marks. The two criteria leave the unrestricted cofactor-two problem unresolved here. We give no effective threshold for the large-prime results and make no priority claim.

## The critical length

Write $`C_n=\mathbb Z/n\mathbb Z`$. Fix integers $`d,q\ge2`$ and let $`p`$ run through primes with $`p\nmid q`$. For a term $`(x,c)`$ in

```math
G=\mathbb F_p^d\oplus C_q\simeq C_p^{d-1}\oplus C_{pq}
```

call $`x`$ its projection and $`c`$ its mark. A tuple can have repetitions. A zero sum uses a nonempty set of indexed positions and must vanish in both components. The Davenport constant $`D(G)`$ is the least length forcing such a sum in every tuple. The critical length here is

```math
N=1+(d-1)(p-1)+(pq-1)=(q+d-1)p-d+1.
```

Taking one fewer copy than the order of each cyclic generator gives a zero-sum-free tuple of length $`N-1`$. The question is when $`N`$ suffices. In rank two equality is classical, as is $`D(\mathbb F_p^r)=r(p-1)+1`$. See [Pop, Rad and Ţurcaş, §1](https://arxiv.org/pdf/2611.20197#page=1).

## Four results

1. [Three full basis stocks at cofactor two](full-stocks.md) proves the main theorem above for $`d=3`$, $`q=2`$. In a hypothetical counterexample, correcting each subset of the remaining $`p+1`$ positions with basis copies produces a zero-sum-free tuple in $`C_{2p}`$ whose subset sums also avoid one. A cyclic inverse theorem gives positive weights. Comparing all the correction lengths rules out every multiplier of those weights.
2. [Sparse marks and mixed cyclic orders](sparse-marks.md) proves that for each fixed $`d,q`$ there is an $`\varepsilon(d,q)>0`$ such that every tuple of length $`N`$ with at most $`(q+\varepsilon(d,q))p`$ nonzero marks has a nonempty zero sum for all sufficiently large $`p`$. No hypothesis is made on the projected multiplicities. The proof includes a [mixed-order flag lemma](sparse-marks.md#1-cancellation-along-a-flag) with each row size capped at its order minus one.
3. [Dense odd marks](dense-notes.md) gives necessary conditions on a hypothetical zero-sum-free tuple at $`d=3`$, $`q=2`$. For $`p\ge5`$ it must have at least four even marks. With exactly four, a quadratic identity forces their projections into an affine plane missing zero and forces projected zeros of lengths $`p+1`$ and $`3p-2`$. This leaves the four-even-mark case undecided.
4. [A scalar parity classification](scalar-parity.md) describes three lists of $`p`$ nonzero field elements each for which each nonempty subset has zero sum in either zero or two lists. For sufficiently large primes the only possibilities, up to scaling and permutation, are two explicit patterns involving $`1/2`$. The [diagonal application](scalar-parity.md#6-the-diagonal-application) gives a second proof of a special case of the main theorem.

The full-stock proof uses [Savchev and Chen, Theorem 8](https://arxiv.org/pdf/math/0602568#page=7) and the classical Davenport formulas. The sparse-mark proof and the asymptotic row description in the dense case rely on the [ordinary flag stability theorem of Gao, Geroldinger, Wang and Zeng, v5, Theorem 5.9](https://arxiv.org/pdf/2611.24775v5#page=27). The exact four-mark calculation and the scalar classification are independent of that input.

In rank three, the [large-cofactor theorem](../rank-three/) gives the full equality above a uniform cofactor cutoff. Its [separate signed-lift criterion](../rank-three/small.md) requires absolute lift sum strictly below $`pq`$. Each nonzero mark contributes at least one to that sum. The sparse-mark result here therefore also reaches tuples with $`qp`$ or slightly more nonzero marks for fixed $`q`$ and large $`p`$.

## Why approximate row sizes are insufficient on their own

For an odd prime $`p`$, take $`p-1`$ copies each of

```math
e_1,\quad e_2,\quad e_3,\quad e_1+m(e_2+e_3),
  \qquad m\in\mathbb F_p^\times,
```

all marked one. A nonempty projected zero takes $`1\le r<p`$ copies of the last vector, $`p-r`$ of the first and equally many of the second and third. Its length is odd, so the tuple is zero-sum-free. Deleting one copy of each of the first two vectors leaves just two projected vectors of multiplicity $`p-1`$ in a tuple of length $`4p-6`$. Yet the four augmented columns $`(x,1)`$ are independent, with determinant $`-2m`$, and each still occurs $`p+O(1)`$ times. The example lies below the critical length. It shows why the approximate row sizes alone cannot supply three full stocks.

## Finite checks

Run these from this directory with Python 3.10 or later and assertions enabled. All four use only the standard library.

```sh
python3 -IB check_full.py
python3 -IB check_flags.py
python3 -IB check_moments.py
python3 -IB check_scalar.py
```

- [Full stocks](check_full.py) exhausts the positive-representative model for $`p=3,5,7`$ before the cyclic inverse theorem. There are no survivors at depth $`p+1`$.
- [Mixed flags](check_flags.py) checks every stock and exterior multiset for seven ordered decompositions and tests an example showing why deficits must be nonnegative.
- [Moments](check_moments.py) verifies the integer linear systems for two through four even marks and the binomial identities at every prime from 5 through 997.
- [Scalar parity](check_scalar.py) exhausts normalized tuples for $`p=3,5,7`$ and tests the two patterns and the diagonal obstruction at every prime from 5 through 997.

These checks test finite consequences. The limiting arguments rely on the proofs in the chapters. The [repository license](../../../LICENSE) covers the original code only.
