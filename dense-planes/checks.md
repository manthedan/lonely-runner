# Finite checks

[Main results and proof index](README.md)

Run with assertions enabled in Python 3.10 or later.

```sh
python3 -IB check_points.py
python3 -IB check_box.py
python3 -IB check_divided.py
```

The scripts use the Python standard library and exact arithmetic.

* [Points and lattices](check_points.py) checks the integral normalization and signed minor formula on 98,171 primitive examples. Of these 54,109 use a nontrivial clearing of pair denominator gcds. For 2,736 independent vector pairs with entries of total gcd one, it exhibits a cyclic residue test and checks 221,616 choices of a third point.
* [Area and boxes](check_box.py) checks 65,000 determinant strip cutoffs, all 256 sets of triples on three two-element lists and 40,096 enclosed points in reduced lattice bases. It tests the projection kernel and the height bound from a collision in 23,040 cases, including 14,126 noninjective enlargements.
* [Arbitrary heights](check_divided.py) checks 22,100 rational triples for the simultaneous numerator and denominator normalizations. It tests 1,976 fractional linear maps and 19,760 triples on those maps, including the two orthogonality identities. For finite divided progressions it checks 7,814 triples with distinct numerator indices, and 10,489 additive equalities in the energy calculation.

The counts refer to the listed finite ranges. The passage from full exponents to a common projective representation and the limiting arguments are mathematical proofs.
