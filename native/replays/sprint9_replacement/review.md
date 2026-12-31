# Check before import: sprint9_replacement

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_S9_REPLACEMENT_FAMILY
Passed after corrections (every step rebuilt).
Every step of the blueprint (1–12) was rederived by hand, including the two sentences repaired on import (the strip formula in Step 3 and the size bound of the factorial tower in Step 11), the exponent bookkeeping of Steps 7–9 and the necessity example of Step 12; all hold. Two wordings were corrected: the card said the fractional mask number never rises by exactly one, which is proved only for the first change (what is proved in general is C(V)<m+1 and a rise of 1+O(n^(−1/64))); and the necessity example was stated for n≥65536, although its proof needs no size bound and the theorem's own range starts at 2^32. The statement was compared with the replication cards already in the repository and is not contained in any of them.
Card fields corrected: conclusion.
Proof corrected in blueprint.md: The proof of Step 12 uses no lower bound on n, and 65536 is not the size range of Step 1 (4≤n^(1/16) needs n≥2^32).
Proof corrected in blueprint.md: States correctly which instances lie in the range of the theorem.
Proof corrected in blueprint.md: The off-grid points are placed in M(q,0) by the first sentences of Step 3, not by Step 2.
Proof corrected in delta_objects.yaml: Same correction as in Step 12; the example lies in the range of the theorem only for n≥max(n₀,2^32).

## THM_S9_REPLACEMENT_74
Passed as written (every step rebuilt).
Both safe sets were recomputed with independent exact rational code written before reading the package verifier: for the list with 140 the closed safe set is exactly the 36 reduced points a/74 and the strict length is 0; for the list with 141 it is those 36 points plus 24 intervals of total length 3494428553612824113053524/2728970551217288740876639983, with the three stated intervals strictly inside. That two masks are the minimum was confirmed twice, by checking Step 16 by hand and by an exhaustive exact test of every mask frequency that the longest safe interval allows (u≤274, none covers). The bounds 3/2 and 145/73 were checked by hand (the case split in Step 17 covers every frequency without the computer) and the load 2/3 at u=333 was recomputed.
