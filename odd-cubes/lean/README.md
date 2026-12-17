# Four cycles and the lower limit for symmetric groups of odd degree

This is a **partial formalization** of the [preprint](../README.md). Of the
three declarations in [Challenge.lean](Challenge.lean), only `OddCubes.sharp`
is proved in [Solution.lean](Solution.lean). The signature check fails on
the other two. The project is not ready for registry submission.

The library proves the upper half of the lower-limit statement
(`OddCubes.odd_symmetric_upper`) unconditionally. The proof chooses a fixed
finite set of odd primes for each error tolerance. It uses set stabilizers,
the alternating group and centralizers of permutations with equal-length
cycles. This avoids estimating the number of distinct prime factors.

## Build and check

Use Lean and Mathlib v4.34.0 in this directory. On a fresh checkout with
elan and Lake installed, fetch the pinned Mathlib cache before building.

```sh
lake exe cache get
lake build
lake env lean CheckAxioms.lean
lake env lean --run CheckSignatures.lean
```

The last command loads each module into its own Lean environment. It compares
universe parameters, elaborated types up to binder renaming and definition
bodies. It returns a nonzero exit code on missing declarations. A successful
Lake build by itself does not verify correspondence. The full list of
targets is retained in [comparator.json](comparator.json).

## Proof boundaries

[PaperIndex.lean](OddCubes/PaperIndex.lean) lists the declarations by section.
[Reduction.lean](OddCubes/Reduction.lean) gives a conditional proof of the
lower limit. Its three hypotheses are propositions with explicit quantifiers.

* [UniformRemoval](OddCubes/PrimitiveRemoval.lean) is the common-set case of
  [primitive removal](../../coprime-finite-primes/primitive-removal.md).
  The transition from three deletion sets to a symmetric cleaned link is
  proved. The uniform cutoff and deletion theorem remains open.
* [ProfileConstruction](OddCubes/AdditiveMain.lean) requires constructing the
  profiles for the marked representatives. The CRT prefix estimate, Kneser
  step, cycle matching, profile inequalities, earlier-link estimates and
  final counting argument are available. The overlap and missing-lift
  estimates must still be derived from the actual link counts, with the
  prefix and deletion errors controlled simultaneously.
* [TransitiveTypes](OddCubes/Transitive.lean) isolates the structural use of
  [Eberhard and Mellon, Lemmas 3.1–3.2](https://arxiv.org/abs/2410.06999).
  The cell shapes, repeated parts and singleton parts have proved cardinal
  bounds. The rectangular case also admits a two-cell partition. The
  permutation group argument ensuring this list suffices is missing.

## Reusing Kneser's theorem

Import `OddCubes.Kneser` and open `Finset` and `scoped Pointwise`.
For nonempty finsets `A B` in a finite abelian group with decidable equality,
`OddCubes.Kneser.kneser` gives
`#(A + H) + #(B + H) ≤ #(A + B) + #H`, with
`H = OddCubes.Kneser.period (A + B)`. The development follows
[DeVos](https://arxiv.org/abs/1303.3539) and uses induction on the sumset
size followed by induction on the first summand. Saturating both summands
preserves the sumset. This yields the full inequality without passing to
a quotient. No oddness or cyclicity assumption is required.
