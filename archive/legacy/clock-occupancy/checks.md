# Finite checks

[Main results and proof index](README.md)

From this directory use Python 3.11 or later.

```sh
for f in check_*.py; do echo "$f"; python3 -IB "$f" || exit 1; done
```

[Shifted centers](check_shifted.py) checks 136,416 denominator decisions against direct rational addition, including periodicity, and verifies the discarded fractions against the bound in (6). It rotates a merged list 96 ways to check the leader at every shifted center. It sums distinct-center interval intersections directly for 1,944 parameter choices and compares to (7) with the exact density factor $`d/\varphi(d)`$ on units modulo $`d`$.

[Clocks](check_clocks.py) compares the quotient transformation with (12) on 84,456 choices and tests (13) and the peer residues for 75,900 label and numerator choices, including 26,082 common incidences. It checks the active-window disjointness of [the prime-product argument](influence.md#1-a-cut-on-the-effective-shifts) on 10,680 primary residues for six products of two primes. Finally it checks divisibility of the higher numerator at 6,977 shared ordinary centers with distinct valuations.

These tests use exact integer and rational arithmetic. They check identities and small cases, without testing convergence or the probabilistic comparison at growing scales.
