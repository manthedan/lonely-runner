# Finite arithmetic checks

[Main results and proof index](README.md)

Use standard-library Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_projection.py
python3 -IB check_transport.py
python3 -IB check_endpoint.py
```

* [Projection](check_projection.py) takes sample points from the interval decomposition and uses complete digit orbits at primes 2, 3 and 5. It checks the adapted assignments, the conditional means on the transformed grids, the denominator recovery from $`d`$, and examples of different classes contributing to one center. At the stopping rule it tests the product of $`(L+Z_j)/(L+C_j)`$ over the tail classes. Its conditional expectation is at most one by the same iteration as for the exponential bound.
* [Dilation](check_transport.py) runs the inverse branches at the same three primes. It checks the recovered valuation, distinctness, the numerator congruence, the change of globally least speeds, divisibility in the new displacement and the bound on inverse mass.
* [Endpoint](check_endpoint.py) counts primitive rows on 240 rational boxes. In each it constructs an explicit time and tests the distinct reduced centers, the comparable speeds and the hit inequalities.

These finite samples do not establish the uniform or asymptotic estimates.
