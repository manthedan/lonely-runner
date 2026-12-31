# Check before import: sprint9_witness

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## OPEN_S9_HALF_PREFIX_DENSITY
Passed after corrections (every step rebuilt).
The question is stated precisely (n counts the observer, n−1 speeds in [1,3n] with gcd 1, strict witnesses with denominator at most 6n, fixed ε, all large n), and the equivalence with a lower bound for the strict safe length follows from THM_S8_FAREY_LINEAR with H=3n, whose hypotheses were checked. The package's theorems give only finite minima and necessary conditions, and no repository card bounds K from below by a multiple of n² on this class, so it is open. The summary of the finite evidence was aligned with what two programs confirmed.
Card fields corrected: conclusion.

## THM_S9_WITNESS_MINIMA
Passed after corrections (every step rebuilt).
The search code was read for soundness (rows, branching partition, the three pruning bounds, cap and gcd handling, denominators through 6n inclusive, 64-bit masks for speeds up to 63) and no error was found. All 87 stored lists were recomputed from the definition. A second program with a different method (satisfiability with z3) re-proved the lower bounds for part of the table within a 20-minute limit, and the card now says which values were confirmed twice and which rest on one program.
Card fields corrected: conclusion, source.
Proof corrected in blueprint.md: records which minima were confirmed by a second, independent method

## THM_S9_WITNESS_WINDOWS
Passed after corrections (every step rebuilt).
Every step was re-derived: the list of possible blockers in each window, the multiplicities 3, 5, 1, 0, the coprime count with the divisor-function error, the bound Σx/φ(x)<3n/2, the half-set trick for the third and fourth windows, the passage to the o(n²) statements, and the admissibility of the 24|n family. The exact finite inequality was tested on 3,000 random sets with n≤26 (no violation) and the family values at n=24, 48, 96 were recomputed. One wording fix: x ranges over positive integers.
Card fields corrected: hypotheses.
