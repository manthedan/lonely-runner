# Sources, scope and reproduction

[Pezzullo v1 §6.1](https://hexagonmath.org/pdf/2612.11205v1#page=12) already gives the terminal doubling example and the upper bound $`2(m/N)^2`$. His Proposition 6.1 evaluates a one-hole problem. [Theorems 1.1 and 1.2](https://hexagonmath.org/pdf/2612.11205v1#page=1) give ordinary clearance and an inverse estimate with a subpower remainder. [D1](blueprint.md) asks for the sharp leading length for **these fixed omission positions**, allowing unbounded replacements and variable scale. It would recover a specific replacement rule for near equality in this length estimate. It is an unaudited research proof. It makes no claim that the terminal positions minimize among *all* omissions. See [the position experiment](../placement/blueprint.md).

## What to review

1. Use [X2–3](../switch/blueprint.md) for the two kinds of intervals. D2 uses one orientation per unordered pair, including both signs by reflection. D4 and D5 charge the intervals at which both missing speeds fail. Dropping them loses the uniform price of moving away from doubling near the top of the progression.
2. Check the odd part in D5 and the weights in D6. [F1–3](bounds.md) is a separate numerical inequality with a rational proof covering the continuum. It assumes the widths and prime densities in D4–6. None of the even-gap contact estimates B or the binary asymptotics Y is an input. The rational logarithm bound is shared with [C1](../beyond/certificate.md).
3. Use [A3–7](../beyond/blueprint.md) with D8 for arbitrarily tall speeds and arbitrary denominators. Test the exceptional-site sum against [one exceptional speed](../beyond/boundary.md). None of the new proofs is an input to the prior results listed above.

## Reproduction

Use Python 3.10+ here with the relative tree intact. [bounds_full.py](bounds_full.py) verifies every leaf of the real-variable bound and [verify.py](verify.py) uses the exact interval oracle and [independent lift calculation](../beyond/cells.py).

~~~sh
python3 -OB ../../../../check_verifier_ast.py --strict *.py
python3 -OB -S bounds_full.py | cmp - bounds.txt
python3 -OB -S verify.py | cmp - results.txt
(cd ../.. && sha256sum -c manifest.sha256)
~~~

[Bounds](bounds.txt) and [small examples](results.txt) include 414 comparisons with arbitrary replacement speeds, 306 with positive contributions from pairs. Every one of five finite menus had a unique all-double minimizer among 4,033 assignments in total. This does not establish finite optimality in general.
