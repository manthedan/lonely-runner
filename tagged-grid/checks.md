# Finite checks

[Theorems](README.md) · [Python checker](check.py)

Run with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

Expected output

~~~
pairs (324, 6376, 3130)
menus (12, 48, 6, 22127)
normals (8856, 34556, 10257, 12081, 2250, 2512)
classes (3559, 5038)
masses (1830, 137, 1156)
steps 5580
~~~

* **Pairs.** Unique numerator classes and counts of nonzero displacements divisible by a given integer.
* **Menus.** Three disjoint collections of prime products. The script checks the second moment against the lcm formula at six cutoffs, including cutoffs too small to represent all products.
* **Normals.** Numerator divisor transformations and the coarea scaling constants. It checks the prime-product conditions on 34,556 nonzero-coordinate normals. Cases include 2,250 terms rejected by a common factor of the normal and 2,512 that would pass the transformed test if the common speed factor were ignored.
* **Classes.** Enumeration of solutions to the primitive cross product equation on a fundamental range in the first coordinate.
* **Masses.** Divisibility expansion and recombination for reciprocal gcd marks, including negative coefficients. The script also counts accepted residues for the main density factor.
* **Steps.** Grid containment and enlargement inequalities in the last transfer.

These tests check finite identities. Power savings, limiting arguments and uniformity in the theorems depend on the proofs.
