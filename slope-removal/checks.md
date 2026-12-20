# Finite checks

[Statements](README.md) · [Frames](frames.md) · [Conditional shifts](observations.md) · [Exchanges](exchange.md)

Run the [script](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

* For primes through eleven it enumerates all determinant-one frames modulo the prime. It checks the 236 possible ordered pairs of distinct directions across these fields, the annihilator counts for four characters, and the integral correction of the affine phase in 17,556 cases.
* For primitive rows at powers through the cube of two, three and five it checks 16,415 horizontal length multipliers.
* For three distinct primes through seven and fixed integer frames it compares direct local integrality with (5) on all 8,892 coefficient classes in the tests. It verifies primitive multipliers and transport at the third prime on 4,224 signed primitive rows, including 900 in the source hyperplane, testing survival at the target in those cases.

These calculations concern the finite identities. Classification of the joint laws and the limiting estimates use the proofs in the text.
