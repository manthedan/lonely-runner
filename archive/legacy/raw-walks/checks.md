# Finite checks

[Main results and proof index](README.md)

Use Python 3.10 or later with assertions enabled. Run from this directory

```sh
python3 -IB check_keys.py
python3 -IB check_paths.py
```

* [Keys](check_keys.py) enumerates pairs of vertices at the same residue key on five composite moduli. It tests the cross congruence, the equal-label claim under the required magnitude bound, and the inversion by coefficient divisors. It includes both nonunit denominators and nonprimitive equations.
* [Paths](check_paths.py) forms four small graphs of equations with two schemes for choosing the assigned factors. It chooses specified factors using the gcd of the residuals at a vertex. It checks the neighboring-key congruence in both directions and samples walks of three and five steps, checking interior cancellation, the endpoint product and the necessary change of modulus.

See the [earlier projection checks](../raw-relations/checks.md). The limiting exponent and density arguments are separate from these tests.
