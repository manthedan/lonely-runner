# Finite checks

[Main results and proof index](README.md)

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_projection.py
python3 -IB check_shifts.py
```

These computations check finite identities and estimates. They do not establish the asymptotic factorization.

## Two shifted copies

[The shift check](check_shifts.py) uses $`p=2,3,5`$, periods $`M=1,\ldots,4`$ and valuations in $`[a,a+1]`$ for several choices of $`a`$. It verifies the multiplication rule for simultaneous marks, reads the original residues from the lifted numerators on period $`M p^K`$, and compares all translated center sets with a direct computation. The radii vary with the numerator residue and the label. For every regular shift the two lifted center families are disjoint and the sum of the elected widths doubles.

The 28 families give 1,040 shifts with 320,484 lifted numerators. In this test there are 304 exceptional shifts and each of them indeed has a common center before imposing the radius masks.

## Conditional projection

[The projection check](check_projection.py) tests the pair identity (9) on 108 finite cyclic arrays, with a periodic multiplier and a separate step function. It verifies the fixed multiplier identity and the Cauchy–Schwarz upper bound after clearing all denominators. The projected squared norm is positive in 104 cases.
