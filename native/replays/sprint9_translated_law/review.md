# Check before import: sprint9_translated_law

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_S9_SHIFT_COUNT
Passed as written (the deciding steps rebuilt, the others sampled).
The card was compared with the statement and the final assembly of the long proof, and the reductions and the role of the fixed θ were checked by hand; the remark that the bound fails when θ may depend on q is immediate from Σ1/φ(q)∼log n. The central lattice-point counting sections were read but not rebuilt. A floating-point sanity check for D=1, λ=1 and n up to 1536 stays bounded (about 4.9). The package verifier was rerun and reproduces its stored output.

## THM_S9_TRANSLATED_LAW
Passed as written (the deciding steps rebuilt, the others sampled).
Checked in full: the interface between the trial law and THM_S9_SHIFT_COUNT (distinct residues, uniform unit up to a bounded factor, window supports and densities, θ and u fixed after the rows), the condition Y>d/(2n) in every window where it is used, the trial invariants, and the hypotheses of LEM_PREFIX_SIEVE and LEM_SHELL_TOWER at each use (interval lengths and ends, coprimality, the number of integers per shell). The constant bookkeeping of the short-row step and the second-moment step were only sampled. The package verifier was rerun and reproduces its stored output.
