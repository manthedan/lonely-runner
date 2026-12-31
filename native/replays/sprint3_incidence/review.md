# Check before import: sprint3_incidence

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_SPRINT3_FOUR_CLASSES
Passed after corrections (the deciding steps rebuilt, the others sampled).
Steps 1–5 were checked: the collision condition for the four forbidden classes, the residue counts 2,3,3,2 and 0,1,1,0 from the short-path table (recounted by hand), coprimality of the high parts, and the removal argument giving k/4000 successful choices. The common ratio was replayed and recomputed independently in floating point (0.99736 before the prime tail, against the certified 0.99835 and the required 0.999). The sparse case inherited the missing O(√n) bound for odd omissions above n/4 from the stripes proof; the added sentence supplies it for all four classes.
Proof corrected in blueprint.md: Same sparse-case point as in stripes Step 11, here for all four forbidden classes and with the coprimality that M_r requires.

## THM_SPRINT3_RESTORING_DOUBLES
Passed as written (the deciding steps rebuilt, the others sampled).
Steps 6–9 were reconstructed by hand: the budget of at most k+o(n) selected speeds above n outside 2B, the uniqueness of the selected hit once one parity is sparse, the O(δn²+n) cost of the strip removal for both test families, monotonicity of the signed distances on the short intervals, and the bounded overlap. Restored labels and added low omissions cannot block a retained index because its row meets [1,n] only at x. No correction was needed.

## THM_SPRINT3_EXACT_INCIDENCE
Passed after corrections (the deciding steps rebuilt, the others sampled).
Step 10 was checked in full with complete doubling as now stated on the card (y or 2y selected for every y≤n, which includes the doubles of upper omissions): P1 is then automatic, the first-grid gap gives linearly many speeds above n, and k=o(n) is excluded by the rows at even and at odd upper omissions. The hypotheses of the restoring-doubles card hold with zero exceptional pairs and zero misses. The proof takes its row count from Step 13 of the stripes proof, so that card was added as a dependency.
Dependencies added: THM_SPRINT3_STRIPES_STABILITY.
