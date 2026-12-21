# Exact checks

[Main results and proof index](README.md)

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_gaps.py
python3 -IB check_optimum.py
```

[The finite gap tests](check_gaps.py) check inheritance of adjacency into dyadic classes, counting short pairs by their first endpoint and the pointwise dual majorants. [The optimization check](check_optimum.py) computes the quadratic coefficients from the active intervals, brackets both algebraic roots using rationals and verifies the displayed barriers at $`c=2/5`$. The limiting process arguments and sharpness analysis are written proofs.
