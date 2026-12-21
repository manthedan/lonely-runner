# Checking the projection and residue identities

[Main results and proof index](README.md)

Use Python 3.10 or later, standard library only, with assertions enabled. From this directory run

```sh
python3 -IB check_keys.py
python3 -IB check_projection.py
```



* [Checking the keys](check_keys.py) pairs settings having matching enlarged residues. It verifies (13), the auxiliary prime test and the factors guaranteed to survive primitive normalization for these data. There are 237,257 different-label matches with nonzero quotient, 39,429 positive prime tests and 518,070 negative ones. It also tests the exponent inequalities on a rational grid.
* [Checking the projection](check_projection.py) uses small equations with both signs permitted on the second coefficient. On a residue sample of marked settings it checks the elimination, complementary factor divisibilities and the correction by the gcd with the enlarged modulus. There are 330,866 pairs of completions with different labels and nonzero projected quotient, including 37,277 with a common factor of the anchor and mark. On a further sample it tests (14) and the residue used to reverse that projection.

These are finite diagnostics. The asymptotic estimates and the passage to full restrictions require proof review.
