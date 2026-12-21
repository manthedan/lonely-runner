# A simultaneous count for conditional sparse pairs

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We sharpen the size condition in [the previous conditional pair theorem](../slope-alias/README.md). In every horizontal dimension the new exponent on the speed scale is $`5/2`$ with an arbitrarily small positive allowance. The proof chooses some denominators together with frequency vectors, using their determinants to bound the choices. No gcd hypotheses on the speeds are needed.

## 1. Statement

Use the setting of [the earlier result](../slope-radial/README.md#1-statement). In particular $`W_N`$ consists of at most $`N`$ distinct positive integer speeds, meeting every generalized arithmetic progression of bounded rank and volume $`O(N)`$ in $`o(N)`$ elements uniformly for fixed bounds. The winner at a center $`m/v`$ is the least speed with that center, with the election allowed to use a containing list.

Take uniform $`t`$ modulo $`N!`$. For intervals $`I_v,J_v`$ in a fixed bounded range let $`Y_{I,J}`$ count ordered pairs of winning hits in $`W_N`$ at distinct centers, with errors $`N(vt-m)`$ in the respective intervals. Take a joint limit with first means $`m_I,m_J`$. Observe the ordinary lattices, offsets and principal levels of finitely or countably many pairwise noncomparable presentations with bounded horizontal dimensions $`d\ge2`$, subject to the no-bounded-relation condition including offsets in the cited result. Denote the limiting observations by $`Z`$. At a single factor the underlying linear lattice is

```math
\big\{(Bj,N((aB j)t+n)):j\in\mathbb Z^d,\ n\in\mathbb Z\big\}
```

where $`B`$ shrinks with determinant $`1/N`$ and $`aB`$ is integral.

**Theorem.** Let $`W_N\subset[M/C_0,C_0 M]`$ for fixed $`C_0`$, with $`X=M/N\to\infty`$. At each factor require

```math
\|a\|\ll M,\qquad X^{\,5/2+\epsilon}\|B\|\ll1 \tag{1}
```

for some fixed $`\epsilon>0`$, possibly depending on the factor. Then in every such joint limit

```math
\mathbb E[Y_{I,J}\mid Z]=m_I m_J. \tag{2}
```

For a common interval this gives a conditional variance equal to the mean.

As before, (2) holds for arbitrary such sparse lists when (1) is required at each factor separately on every subsequence and every scale $`M\ge\|a\|`$ with $`|W_N\cap[M/C_0,C_0 M]|\gg N`$ for fixed $`C_0`$. The constants may depend on the scale sequence and factor. This follows immediately from [the reduction to a comparable range](../cusp-extra/README.md#1-statement), since sparsity forces $`M/N\to\infty`$ there.

In particular for one balanced lattice with $`\|B\|\ll N^{-1/d}`$, (2) holds under the speed bound

```math
\max W_N\ll N^{1+\lambda},\qquad
\lambda<\frac{2}{5d}.
```

This permits any $`\lambda<1/5`$ at $`d=2`$ and any $`\lambda<2/15`$ at $`d=3`$. In each case one applies the local form, since every scale to be tested has $`M\ll N^{1+\lambda}`$. The general conditional identity at arbitrary scales remains open.

## 2. Proof

Follow [the shape argument](../slope-alias/shape.md). A nonzero alias there is a Fourier coincidence whose lifted vector is a nonzero point of the old dual lattice. Keep §§1–3 through (8), replacing $`1/(2d)`$ by $`1/2`$ throughout and decreasing $`\epsilon`$ to be below $`1/100`$ if necessary. The lower bound in §1 at a nonzero alias becomes $`H\gg X^{1/4}`$, since (3) there gives

```math
1\ll X^{-3/2+\theta} H^4,\qquad
\theta=1/2-\epsilon/2.
```

This still forces vanishing of the alias in the small ranges and suffices to absorb subpower losses in §5.

[The simultaneous count](count.md) verifies (7) there with the new parameters. One can choose an integral vector before choosing its denominator and use the determinant with the alias to restrict that denominator. In the other direction, choosing the denominator and vector first restricts the alias to a lattice. After the denominators are fixed we choose the numerator-vector products successively, gaining stronger congruences whenever the remaining least common multiple drops. The proof counts nonparallel and parallel cases separately.

This argument replaces the remainder of §3 and the exponent comparison of §4 in the previous proof. The [final moment summation](../slope-alias/shape.md#5-final-fourth-moment) and the deduction of the two assertions then apply.

## 3. Finite checks

Run [the modulus checks](check_moduli.py) and [the lattice and exponent checks](check_all.py) with Python 3.9 or later and assertions enabled.

```sh
python3 -IB check_moduli.py
python3 -IB check_all.py
```

The first script tests 20,736 denominator tuples in dimension two with 1,492,992 steps across all possible orders, including 1,306,368 with a nonzero determinant. The second checks 405 lattice intersections in dimensions two through four and 980,981 exponent comparisons on a finite grid at the limiting threshold. The bounds for all dimensions and parameters follow from the proof.
