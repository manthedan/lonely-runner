# Wave 71E

All three results are **AUDITED**. The unrestricted problems remain open.

## Dense rows

THM_W71E_LOAD_ROWS and THM_W71E_DENSE_GRIDS extend the prime-row and strict-failure arguments beyond √X steps. The grid conclusion still assumes a majority on boundedly many designated steps and bounded near counts around them. Under the shell tests, strict failure forces Ω(n/log n) uncovered speeds. When at most cn are uncovered, those alone require Ω(n/log n) further grids.

* Group steps by reduced numerator A of u/g. A sum of squared group sizes ≤K X^(1−γ) allows X^(1−γ) distinct numerators.
* Alternatively group speeds by reduced numerator a of um/g=a/b. Small sums of min(1/b,n/a) per group suffice after a power-small deletion. Step 16 exhibits order X^(2−γ) steps. The two tests can be mixed in one shell.

The Wave 70E shared-denominator family has persistent load. Whether such families can cover every lift remains open.

## Edited grids

THM_W71E_TOP_ORDERS removes the seed-length and large-core restrictions and permits **10% of insertions outside G multiples** at height 20(n−1) for G in {2,4,6,12}. It tests selected multiples of holes as specified in Step 17. The earlier short bans suffice, and the new test allows both 2q and 3q to remain on a positive density of missing indices q. Arbitrary edits without the selected tests remain open.

The exact upper envelope peaks at 692231/700000 before a further 1/1000 allowance. Run `python3 -OB verify.py` and `sha256sum -c manifest.sha256` here. The verifier covers finite arithmetic and oracle controls. The blueprint gives the analytic and limiting arguments.
