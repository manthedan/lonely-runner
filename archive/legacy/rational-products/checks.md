# Finite checks

[Statements](README.md)

Run [check.py](check.py) under Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

Expected output follows.

~~~text
projection (2628, 2628, 76519, 10640)
walks (17851, 75864, 64225, 19412)
pieces (3330, 27000, 37800, 101910)
fibers (60, 17702)
~~~

* The first line checks the integer-scaled projection kernel, idempotence, invariance under unit dilations and cancellation along proper residue fibers at moduli through 72.
* The walk test compares all two-step walks with the same starting and ending cells in six finite matrices. It checks products around closed walks for 75,864 large-order and 64,225 real-coordinate cases. In 19,412 cases the first two labels differ.
* The multiplier test checks the transformed gcd, reduced numerator divisibility and Möbius recombination for small denominators and both multiplier signs in the explicit inverse-image counts.
* The last line tests residue sums of squares for one rational coefficient list at sixty different moduli, with 17,702 contributing ordered pairs in total.

The checks exercise finite identities used in the proof. The limiting estimates rely on the arguments in the text.
