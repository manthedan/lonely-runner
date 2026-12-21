# Checking the finite identities

[Main results and proof index](README.md)

From this directory run

```sh
python3 -IB check_keys.py
python3 -IB check_tuples.py
```

Use Python 3.10 or later with assertions enabled.

* [The key script](check_keys.py) checks the modular reversal with both numerator and denominator assignments, including a nonunit denominator and the larger factor needed to restore the modulus. It also checks distinct-label collisions, the graph restriction and preservation of an auxiliary prime after dividing an equation by its content.
* [The tuple script](check_tuples.py) forms rows of completions on finite speed lists, checks the rank-two identities on tuples of five to eight labels, verifies all equations and primitive reductions, and tests how the same pair entry changes as an opposite coefficient after normalization in two different triangles.

These calculations do not test the asymptotic exponent inequalities.
