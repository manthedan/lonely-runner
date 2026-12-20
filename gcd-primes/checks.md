# Finite checks

[Main results and proof index](README.md)

Run from this directory using Python 3.10 or newer.

~~~sh
python3 -IB check.py
~~~

The [script](check.py) uses only standard-library integer and rational arithmetic. Its recorded output covers the following tests.

* On $`34\,256`$ triples, compare the map [(5)](narrow.md#3-the-map-and-its-inverse) against direct nearest integers at the new times. Check all three ranks, signed displacements, the prescribed radius and the inverse using the first output label. The cases include nonzero changes of lift, negative displacements and nontrivial pair gcds after triple gcd removal.
* At prime powers from $`2`$ to $`125`$, form the images of every reduced residue for each admitted row. Check the weights at $`43\,173`$ projected centers and compare $`396`$ conditional sums over the actual preimages with periodized row sums, including rows of radius exceeding one. Some choices attain the stated weight cap.
* Compare the individual prime contributions by level with direct arithmetic on the quotient of gcds for $`2\,040`$ triples and ten thresholds.
* Check the strict savings and intermediate exponents at $`29\,799`$ rational parameter choices.

These tests address the finite identities and normalization. The uniform estimates and limiting arguments are proved in the preceding chapters.
