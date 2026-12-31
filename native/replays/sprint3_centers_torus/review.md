# Check before import: sprint3_centers_torus

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_SPRINT3_TORUS_MATCHING
Passed as written (the deciding steps rebuilt, the others sampled).
Checked the statement against Steps 1–5: the assembly into pl−1 edges when both shift sets have two elements, and the path-counting argument and both constructions in the singleton case. The splitting lemma of Step 3 and the law on small primes rest on the replay and on the earlier exhaustive check of 32,688 pairs of shift sets.

## THM_SPRINT3_TORUS_SELECTION
Passed as written (the deciding steps rebuilt, the others sampled).
Checked the reduction of the two-group test to the matching law (D>pl/101 forces a singleton, and no opposite pair once pl≥202), the weights c_p, and every case of the tournament sum, recomputing Σ1/(p−1)≈0.6575 and the ratio ≈0.1648<1/6. The removal of o(n) labels in Step 9 uses the statement on k disjoint certificates from the local Hall proof, which is now part of that card. The density law of Step 8 was read but not re-derived.
Contained in the audited THM_SPRINT4_FRACTIONAL_PROFILE, so the card is marked superseded.
