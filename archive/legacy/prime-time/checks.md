# Finite checks

[Main results and proof index](README.md)

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_division.py
python3 -IB check_scales.py
python3 -IB check_words.py
```

These exact checks test finite calculations in the argument. They do not establish the limiting laws.

## Time words

[The time word check](check_words.py) uses $`p=2,3,5`$. It tests 97,054 time cells in the parent and child change of variables for (4), and 520,090 translates of fixed blocks, including 257,853 cases where the representative changes by an integer. It verifies the integrality needed for 5,808 changes of the representative in the slow table.

## Division

[The division check](check_division.py) uses 96 pairs of distinct primes $`p,\ell`$. On the positive real unit interval, with $`m=p^k`$ the next $`p`$-power above $`\ell`$, use midpoints on a mesh $`1/m`$ and a uniform outside digit modulo $`\ell`$. Among 610,029 pairs, the 4,223 successful flags give exactly the fraction $`1/m`$ in each experiment. For real bin meshes $`1/7,1/19,1/43`$ the charge to an endpoint band is checked for 4,548 discarded bins with multiplicity.

## Shared lengths

[The length check](check_scales.py) sums the shorter of the two longest lengths at common centers, using the common normalization $`N/2`$. In twelve tests the slow, fast and upper valuation comparisons of (17) each have positive charge, and the loss in the gain from the first list is strictly between zero and their sum.
