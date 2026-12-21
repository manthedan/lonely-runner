# Finite checks

[Main results and proof index](README.md)

Run [the arithmetic script](check.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

The recorded output includes the following checks.

* At one speed the 115,730 inverse branches over grids of input times give 2,818 distinct outputs. The prescribed multiplicity bound is attained on every fiber in these examples. In 92,910 branches both prime levels are positive.
* Across 61,836 lifts of triples the displacement ratios hold including signs. The 35,562 lifts passing the two unit tests preserve the individual gcds with numerators, including 33,110 nonunit gcds.
* Rational interval intersections verify the averaging majorant in [One fast label](fast.md) over 57,810 individual interval comparisons, including lifts at the ends of a period.
* In 144 translated box examples with ranks zero through three, the tests compare the lifted arc width, the count of distinct rounded relations, the collision count and the residue bound. The largest class meets the required size in 138 cases and the finite bound applies in all 144.

These tests cover finite identities and examples. They do not verify the asymptotic estimates.
