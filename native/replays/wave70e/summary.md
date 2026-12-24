# Wave 70E results

Three results are **AUDITED**. Both unrestricted questions remain open.

## Crowded scales

**THM_W70E_JOINT_ROWS** handles masks of total size at most n on up to K X^(1/2−γ) steps of ratio height in [X,2X) from an anchor. The normalized prime mean absolute deviation is O(X^(−γ/20)). Keeping centers by reduced denominator makes the height sum at a shared center harmonic. The proof transfers the square of the entire retained count to primes.

The exponent threshold is sharp for uniform concentration. At √X steps one can put a positive proportion of n distinct speeds on projected fractions r/b sharing a short range of numerators. Over half the units then see no hits. This example makes no claim of strict failure.

**THM_W70E_CROWDED** gives the Ω(n/log n) lower bound on uncovered speeds under strict failure, including the lower bound on extra grids when the exception set is small. It assumes a majority with fixed margin on boundedly many steps, bounded counts up to a sufficiently large fixed height around each of them, and growth O(R^(1/2−γ)) beyond it. A uniform bound on steps per dyadic magnitude band with the neighborhood conditions everywhere suffices without an assumed majority. A majority at step one and n^(1/3) prime steps near n illustrate where summing the previous individual error bounds fails.

## Smooth edits

**THM_W70E_LOCAL_EDITS** gives passage for all large n at height 20(n−1) with G in {2,4,6,12}. It extends divisor-closed seeds through N=6n and allows one in a hundred insertions outside G multiples. The actual hypotheses only forbid multipliers 2 through 10 at holes, plus 12, 14, 15, 16 and 18 at holes above n/2. For G=2, G-multiples must have core ≤6n and only index one above core 3n. Both local restrictions allow a sufficiently small exceptional fraction of cores. Step 24 exhibits nonclosed edits in a positive fraction of cores. For G≥4 there is no seed budget requirement.

An even insertion index can serve several top holes, but it cannot hit the shifted unit tests at even orders. Discounting for shared prime multipliers and counting those two uses together gives a maximum normalized charge of 86905546653/87500000000.

## Replay

Run `python3 -OB verify.py` and `sha256sum -c manifest.sha256` here. The verifier checks the oracle controls, exact finite lift and collision calculations, the obstruction family, shifted unit counts, and 9,629 reciprocal intervals. The blueprint supplies the limiting arguments.
