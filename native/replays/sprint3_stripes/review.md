# Check before import: sprint3_stripes

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_SPRINT3_STRIPES_PACKING
Passed after corrections (the deciding steps rebuilt, the others sampled).
Checked in full: the residual-packing implication, Steps 8 and 11–12, the long-progression count of Step 5 and the baseline families. The ratio below 499/500 was replayed and also recomputed independently in floating point from the printed coefficient formulas (0.99498 and 0.99066 against the certified 0.99598 and 0.99165). The sparse case of Step 11 needed an O(√n) lower bound for odd omissions above n/4, which the text did not supply explicitly; a direct family of rows was added. The card now says what the residual packing is.
Card fields corrected: hypotheses.
Proof corrected in blueprint.md: The sparse case needs an O(√n) error for every x in A. Step 2's odd-center rows have odd images only for even x and Step 3 states the error for odd x>n/4 only as o(n) on compact ranges; this direct family closes the case.

## THM_SPRINT3_STRIPES_STABILITY
Passed as written (the deciding steps rebuilt, the others sampled).
Steps 12 and 13 were reconstructed by hand: the reduction of inequality (3) to the density bound, the count |Z_g|≤|A|+b′_g+o(n), the third-shift argument for D=o(n) at q≤n/4, and the removal of even upper omissions by the reciprocal second moment. The density bound itself was replayed and recomputed as described for the packing card. No correction was needed.

## THM_SPRINT3_STRIPES_MIXTURE
Passed as written (the deciding steps rebuilt, the others sampled).
Step 14 was checked in full: the first-grid gap applies because every P1 and P2 test hits and |V|≤n−1, and Step 13 then excludes b′_g=o(n) along any subsequence. The statement is correct, but the repository now contains a stronger result: an exact cover of the same four test families with fewer than n speeds already has linearly many odd upper omissions, each of which is counted in both b′_g.
Contained in the audited THM_SPRINT4_UPPER_ODD_CLEARANCE, so the card is marked superseded.
