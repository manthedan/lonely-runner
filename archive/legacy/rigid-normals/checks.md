# Checking the local implications

[Results](README.md)

Run [the integer tests](check.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

In the first test each label is the first coordinate of a rational vector in the plane. Clearing denominators and taking minors gives 7,995 triples with a primitive relation having all coefficients nonzero. The code checks the fixed slope divisibility, the two relative gcd conditions, and both the determinant and divisor list steps in all 23,985 positions. In 6,571 of these the relative gcd reduces the absolute coefficient strictly.

For the second test fix three target speeds $`5,7,11`$, and take twenty disjoint groups of three auxiliary speeds. In each group choose one original or auxiliary variable in each position, using at least one auxiliary. On these seven triples take equations on the variables divided by their speeds, with coefficients $`1,t,-1-t`$ for positive integers $`t`$. Clear denominators and take primitive rows.

Among the sets of five rows, 400 have a nonzero minor on the first five columns. They all imply the target equalities over the rationals. Each of the twenty groups provides at least one such certificate, giving twenty ways to force the same target with no shared auxiliary variables. For thirteen small primes there are 5,200 modular tests. In 2,271 the selected minor vanishes, and in 1,813 the target implication actually fails. All failures are among the vanishing cases.

These are examples of the linear and arithmetic steps. They do not check the asymptotic weight estimates.
