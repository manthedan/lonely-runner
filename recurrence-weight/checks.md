# Finite tests for the covering inequalities

[Statement](README.md) · [Nineteen tests](tree.md) · [Script](check.py)

Run Python 3.10 or later with assertions enabled.

```sh
python3 -IB check.py
```

The nineteen vertex upper bound uses the exact sum

```math
\sum_{k=1}^{18}(19-k)h_k=
  \frac{2748221366151256075}{1566788056329177}<1755.
```

The script checks all 46,233 trees on two through nine ordered vertices in which each vertex after the first attaches to an earlier one. There are 273 ties with the path bound. It also tests the integer lower bound for every possible number of misses among nineteen positions.

For a direct test of the choice of positions, take all 1,013 unions of at least two of ten consecutive half-open unit intervals. The lost measure under translation is piecewise linear between consecutive integer displacements. For 744 of these shapes it decreases somewhere. Use the level $`3/2`$, successively choosing the first time past all the preceding times at which every lost measure is at least the level. Whenever a previous time fails its test, advance to the next rising crossing for that constraint. Each such advance skips only forbidden points. The crossings have denominators dividing 5,040, a common multiple of the integers $`2j`$ for $`1\le j\le10`$. There are 34 trees in which at least one vertex has multiple children. These examples test the choice and distance bounds separately from the numerical level in the proof.

The script checks 1,728 cases of the deterministic two-position inequality. It tests the weight implications on 187,270 feasible choices of total, residual, real and intersection weights in steps of $`1/40`$. There are 5,130 equalities in the middle bound of (2) on this grid. These scalar choices are not claimed to occur as point processes.
