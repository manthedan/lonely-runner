# A small prime in the projected coefficient

[Main results and proof index](README.md)

We complete the proof of [Theorem 1](README.md#1-statements). Suppose $`e>0`$ and use the [extremal family](rows.md#1-maximal-excess), with signs fixed. The row degrees have exponent $`r>0`$ in each of the three positions by (7). Choose

```math
0<\ell<\min(r,\mu-2).
```

Take ordered pairs of different completions at fixed $`x,y,c`$ as in [Rows §3](rows.md#3-a-projection).

## 1. Pairing with an auxiliary prime

Use every prime $`p\in[N^\ell,2N^\ell]`$. For each prime omit the individual records with $`p\mid bc`$. Each record excludes only boundedly many primes by polynomial size. Thus all but boundedly many primes keep at least half the records.

At each such prime pair the remaining records by rows, requiring that

```math
a_1/b_1\equiv a_2/b_2\pmod p.
```

There are at most $`N^{2+h+e-r+o(1)}`$ original rows. By Cauchy–Schwarz over rows and residues there are at least $`N^{2+h+e+r-\ell-o(1)}`$ ordered pairs at this prime, still true after removing repeats by $`r>\ell`$. We have forced the prime into the determinant $`a_1 b_2-a_2 b_1`$. That determinant is nonzero by (6). By the prime number theorem and the subpower divisor bound on the determinant we obtain a family of pairs of the full exponent $`2+h+e+r`$, each with an auxiliary prime.

## 2. Contradiction

Project by (6). The records

```math
A' x+J b_2 z_1-J b_1 z_2=0
```

again attain the extremal excess at height exponent $`h`$, by [the multiplicity comparison](rows.md#3-a-projection). We have $`p\mid A'`$ and $`p\nmid J b_1 b_2`$, since $`p\nmid b_1 b_2 c`$ and $`J`$ is subpower. Pass to primitive equations as in [Rows §1](rows.md#1-maximal-excess). This preserves both the extremal exponents and the prime in the first position alone.

The [divisor bound (10)](divisor.md) applies to this extremal family with $`z_1`$ as anchor. The coefficient of $`x`$ retains $`p`$ on removing its gcd with the coefficient of $`z_2`$, impossible since $`\ell<\mu-2`$. This contradiction proves (3).
