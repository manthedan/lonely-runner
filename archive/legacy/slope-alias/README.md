# Conditional sparse pairs below the cubic lattice threshold

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We weaken the size condition in [the arithmetic-free conditional pair theorem](../slope-radial/README.md). The proof counts additional Fourier coincidences, called aliases here, at which the difference of the lifted frequencies is a nonzero vector of the old dual lattice. In horizontal dimension two the exponent on the speed scale improves from $`4`$ to $`11/4`$, with an arbitrarily small positive allowance in each bound.

## 1. Statement

Use the setting of [the earlier result](../slope-radial/README.md#1-statement). In particular $`W_N`$ consists of at most $`N`$ distinct positive integer speeds, meeting every generalized arithmetic progression of bounded rank and volume $`O(N)`$ in $`o(N)`$ elements uniformly for fixed bounds. The winner at a center $`m/v`$ is the least speed with that center, with the election allowed to use a containing list.

Take uniform $`t`$ modulo $`N!`$. For intervals $`I_v,J_v`$ in a fixed bounded range let $`Y_{I,J}`$ count ordered pairs of winning hits in $`W_N`$ at distinct centers, with errors $`N(vt-m)`$ in the respective intervals. Take a joint limit with first means $`m_I,m_J`$. Observe the ordinary lattices, offsets and principal levels of finitely or countably many pairwise noncomparable presentations with bounded horizontal dimensions $`d\ge2`$, subject to the no-bounded-relation condition including offsets in the cited result. Denote the limiting observations by $`Z`$. At a single factor the underlying linear lattice is

```math
\big\{(Bj,N((aB j)t+n)):j\in\mathbb Z^d,\ n\in\mathbb Z\big\}
```

where $`B`$ shrinks with determinant $`1/N`$ and $`aB`$ is integral.

**Theorem.** Let $`W_N\subset[M/C_0,C_0 M]`$ for fixed $`C_0`$, with $`X=M/N\to\infty`$. At each factor require

```math
\|a\|\ll M,\qquad X^{\,3-1/(2d)+\epsilon}\|B\|\ll1 \tag{1}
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
\lambda<\frac{2}{6d-1}.
```

This permits any $`\lambda<2/11`$ at $`d=2`$ and any $`\lambda<2/17`$ at $`d=3`$. In each case one applies the local form, since every scale to be tested has $`M\ll N^{1+\lambda}`$. The general conditional identity at arbitrary scales remains open.

## 2. Proof and checks

[Counting the nonzero aliases](shape.md) changes the shape estimate at each occurrence in the proof of [the earlier theorem](../slope-radial/README.md#2-proof-of-the-comparable-case). The new count uses the least common multiple of the four denominators in the fourth moment. Each fraction then has a separate congruence obtained from primes whose maximum valuation occurs there alone.

[Directions in one congruence](degrees.md) counts the solutions by their linear span. In rank one the possible aliases occupy short parts of congruence classes attached to single primitive directions. [Averaging in the omitted denominator](free.md) uses the fact that these classes are independent of one denominator. Averaging over its available multiples gives a saving even when each fixed class contains only a few choices. [Averaging the three losses](balance.md) in [the exponent comparison](shape.md#4-exponent-comparison) shows that all additional contributions are negligible.

Run [the alias checks](check_aliases.py) and [exponent checks](check_balance.py) with Python 3.9 or later and assertions enabled.

```sh
python3 -IB check_aliases.py
python3 -IB check_balance.py
```

The first script checks 49,518 character tuples, including 49,500 with nonzero alias, and 9,720 cyclic boxes. The second tests 325,515 exponent comparisons on finite grids up to the limiting value of the improvement. These illustrate the discrete calculations. The bounds in the theorem use the written proof.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
