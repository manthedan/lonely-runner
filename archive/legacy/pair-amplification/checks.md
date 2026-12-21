# Exact finite checks

[Main results and proof index](README.md)

Use Python 3.10 or later with assertions enabled, keeping both scripts in the same directory.

```sh
python3 -IB check_transport.py
python3 -IB check_mass.py
```

* [The predicate check](check_transport.py) compares the finite tests (11) and (12) against direct inversion on rational centers. It also forms images from pairs of unit numerators with shared centers allowed elsewhere in the label list. It checks 11,986 proposed pairs, recognizes 5,075, and tests six examples where the excluded valuation gap loses more denominator powers than the finite list of bits could cover.
* [The mass check](check_mass.py) uses $`p=2,3`$ and $`Q=p,p^2`$. It integrates the source and target pair counts both with and without the simultaneous slow miss on integer endpoint meshes of sizes 116,480 and 1,990,170. It verifies the factor $`\varphi(Q)`$ exactly in each integral. On 832 and 7,377 endpoint cells it also checks the pointwise packing inside the large square and the conditional variance inequality.

These checks concern the changes of variables and the finite inequalities. The limit arguments use the estimates in the proof.
