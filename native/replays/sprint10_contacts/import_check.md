# Check before import: sprint10_contacts

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_S10_FOUR_CONTACTS
Passed after corrections (the deciding steps rebuilt, the others sampled).
The card was compared word by word with the thin-interval proof and its review. The four-corner cancellation identity, the reduction of the contact condition to it, and the capacity step that forces both numerator ranges to grow at fixed s were rederived; the graph and summation estimates were sampled. Corrected: the hypothesis text carried a hit convention (radius 1/N) that does not apply to freely placed strips, and now says that each list is one side of a signed family. Both restrictions (N first then s, no joint rate; distinct centers only) are in the card.
Card fields corrected: hypotheses, conclusion.

## THM_S10_SIGNED_GAP
Passed after corrections (the deciding steps rebuilt, the others sampled).
The card was compared word by word with the general statement and its proof. Rederived in full: the deductions from the gap statement (bounded-below miss of the core, the case M_X≤j, consecutive counts) and the departure argument that yields the gap on the whole circle; the equal-center and core-scale sections were read with the sprint review and sampled. Corrected: the hit convention in the hypotheses, the fixed constant C, and a sentence recording that the result inherits the order of limits and the distinct-center restriction of THM_S10_FOUR_CONTACTS.
Card fields corrected: hypotheses, conclusion.

## THM_S10_HALF_GRID_GAP
Passed after corrections (the deciding steps rebuilt, the others sampled).
The card was compared word by word with the half-grid statement, its deduction from the signed gap theorem and the shorter direct route. Rederived: disjointness of the core intervals for m≤N/2, the limit 1−1/ζ(2), the verification of the separation hypothesis from min(A/N+B)→∞, the divisor count behind the raw mean, and the passage from the gap to Pr(X=0) and Pr(X≥2). The statement was also checked against the exact scaled-grid example (raw mean 2b/N, safe length (1−1/ζ(2))²). Added: the arithmetic of the four-contacts card as a direct dependency and a sentence on the inherited order of limits. The election object it names is defined in the sprint10_windows package, so the two must be imported together.
Card fields corrected: conclusion.
Dependencies added: THM_S10_FOUR_CONTACTS.

## THM_S10_SIGNED_GAP_GRIDS
Passed after corrections (the deciding steps rebuilt, the others sampled).
The card was compared word by word with the extension section and with the real card and blueprint of THM_RETAINED_GRIDS. Checked that a side of a signed family meets that theorem's mask, uniqueness and bounded-fraction conditions, that its test events have exactly the form used (including translates U−iu, which are again shifted tests), and that the averaging over J translates and the departure argument give a bound depending only on liminf|U|. Corrected: the hypotheses now spell out the separation condition and the form of the tests instead of naming them, and the card records the inherited order of limits.
Card fields corrected: hypotheses, conclusion.

## THM_S10_CUT_MAJORITY
Passed after corrections (every step rebuilt).
Full audit: every step of the cut argument was rebuilt, namely the extraction of a subsequence where the majority fails, positive miss of the complement, the initial grid from a weighted cut with center uniqueness on one side only, the propagation along slowly growing rational enlargements with the divisor count, the verification of both hypotheses of the signed gap theorem when ∫Z(Z−1)→0, and the general case through THM_RETAINED_GRIDS with its real hypotheses. The reduced-sum criterion (disjoint interiors and the bound 4/N² per exceptional pair) was rederived. No gap was found; the statement is asymptotic with unspecified constants, so no finite case can test it beyond the ladder, which satisfies it. Corrected: the quantifier on c_ε, two direct dependencies, and one sentence of the blueprint on how the grid theorem is applied.
Card fields corrected: hypotheses.
Dependencies added: THM_RETAINED_GRIDS, THM_S10_FOUR_CONTACTS.
Proof corrected in blueprint.md: The event {Z=0} is not a fixed Boolean combination of grid tests, so the general case rests on the proof of Step 9 with an approximation, not on its statement; the bound stays uniform because J is fixed by liminf|U|.

## BARRIER_S10_ELECTION_NEEDED
Passed after corrections (every step rebuilt).
Both examples were rederived and recomputed with independent exact code. For (a) the cell occupancy, raw adjacency and even–odd cross mass at N=2,…,6 (1/12, 1/12, 1/10, 17/210, 299/3080 per unit s) agree with the package output, the means are at most s, and the cross mass stays near 0.097·s up to N=1000. For (b) the occupancy 38033/215441 at the primes 17, 19, 23, 29 and the identity M_X=Σf_p/p were confirmed. Corrected: the hypothesis text carried a radius-1/N convention that the examples do not use, and the conclusion now names which statement fails in (b).
Card fields corrected: hypotheses, conclusion.
