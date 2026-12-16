# Second implementation

These checks share the paper's reductions and input tables. They provide computational cross-checks within this project. Independent review is still needed.

Run from the package root.

```bash
bash review/check.sh
uv run --no-project review/arb_check.py --row 234
uv run --no-project review/arb_check.py
```

The first command uses the [primary toolchain](../gain55/README.md). The last two use [python-flint](https://python-flint.readthedocs.io/) 0.8.0. With that package installed, `python3` can replace `uv run --no-project`.

* [profile_check.py](profile_check.py) integrates clipped affine quantiles exactly and solves for the exterior cutoff.
* [arrangement_check.cpp](arrangement_check.cpp) uses the three Bernstein coefficients of the quadratic upper bound on each rising edge. If necessary, it divides the edge and checks both pieces. A depth or denominator limit fails the test.
* [lattice_check.cpp](lattice_check.cpp) uses actual gcds, counts all admissible dilates of each primitive mixed pair at once, sorts the low rows and uses mesh width 1/4200 for the integrals. The same transport radii as in the paper apply. The bounds can differ from the primary ones because the enclosures differ.
* [arb_check.py](arb_check.py) checks the rectangle partition by areas and pairwise intersections, recomputes prime caps and geometric bounds, and verifies the printed scalar comparisons using 160-bit real balls. It sums the integral on each successive interval directly. Row 234 gives the smallest printed final margin.
