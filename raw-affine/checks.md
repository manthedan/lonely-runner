# Finite checks

[Main results and proof index](README.md)

With Python 3.10 or later and assertions enabled, run

```sh
python3 -IB check.py
```

[The checker](check.py) uses integer and rational arithmetic throughout.

* The signed walks test allocates prime factors between four numerators and denominators at a time. It checks coprimality, the products attached to earlier steps and the prescribed residue of every remaining row or column product in the tested odd-index selections.
* Anchor changes include all orderings of signed offsets and normalization by additional rational labels. The progression checks enumerate short triples in translated subprogressions and exact two-step intersections.
* The tag tests rescale by all nonzero entries or use the two-entry case after a zero. The path test verifies recovery of the reduced ratio of combination coefficients and counts distinct normals obtained at each path.
* The projections use a cyclic variable of modulus 60 with two possible lists of witnesses. They check change of priority under individual prime-power resampling, the corresponding squared projection losses and preservation of the support residue. The supported approximations have negative entries in the sample. Their sums can differ from the full projection.
* Frequency lifts check clearing of divisors and recovery from the primitive direction and multiplier. Pair meshes use both signs of each multiplier. The final tests check the integer polynomial, the one-change inequality and the loss of clipped products under coordinatewise decrease.

These are finite consistency checks. They do not verify the asymptotic estimates or constitute a proof of the theorems.
