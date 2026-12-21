# Almost coverage on grids of length $`5N`$

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Let $`A_N`$ be a set of at most $`N`$ distinct positive integers. Suppose

```math
\left|A_N\setminus[1,5N]\right|=o(N),\qquad
\Pr_{\theta}(\exists w\in A_N:\|w\theta\|\le 1/N)\longrightarrow1,
```

where $`\theta`$ is uniform modulo one and the norm denotes distance to the nearest integer.

**Theorem.** Under these hypotheses

```math
\rho=\liminf_N |A_N|/N>\frac{94}{125}=0.752.
```

By invariance of uniform measure under multiplication by a positive integer, the result also applies to grids of any integral step, varying with $`N`$. Discarding the exceptional labels costs at most $`o(1)`$ in hit probability in either formulation. The result does not impose any restrictions on choices of labels within residue classes.

We extend [the earlier argument](../above-four-half/README.md) for grids of length $`9N/2`$. The proof includes the residue at five among the coordinates used for shifted tests. In the count near reduced fractions we apply two partitions at once, one by the divisors of six and one by the divisors of thirty. Both charge the same unknown selection counts.

## 1. Proof and checks

[Keeping the residue at five](proof.md) gives the proof. It uses the [shifted sampling theorem](../rough-grid/transfer.md#1-the-test) for general heights. Two finite checks verify the cost of a family of required multiples and the final inequality using the supplied [prices](prices5.txt).

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_groups.py
python3 -IB check_prices.py
```

The checks use only the standard library and exact integer and rational arithmetic. The search for the prices is separate from their verification.
