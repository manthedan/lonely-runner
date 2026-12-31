# Check before import: sprint3_joint

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## PROP_S3_P2_XY_AND_EDGE_PACKINGS
Passed after corrections (every step rebuilt).
Full audit. Every row law, both chain caps, Lemmas 1-5, the terminal-row bounds with the 2/5 threshold and the half-weight bound were rederived by hand. Independent exact code confirmed the P2 and S1 row lists for all pairs through n=40, both caps against a direct maximum for n<300, and the two guaranteed labels on 119035 residual rows of random omission sets; the package replay was rerun and matches. The card now states that Lemmas 2 and 3 need the omission and hit P2 rows, and the sentence about killing two profiles of an earlier draft was removed because those profiles are defined in no archived text.
Card fields corrected: hypotheses, conclusion, source.

## PROP_S3_LP_CERTS_AND_ABLATIONS
Passed after corrections (every step rebuilt).
Full audit of the method and an independent recomputation of the headline values. The verifier builds all rows by direct enumeration and checks each certificate as an exact primal-dual pair; it was rerun and matches. A separate enumeration with a floating-point solver reproduced 59/8, 15/2, 75/11 and 7 at n=17, 103/4 and 53 for F2, 55 and 80/3 for F4, 45, 45 and 43 for the three seed pairs, and 40/32 and 56/46 for the bare multiples of 3 and of 3 or 5; the budget transfer to at least 6, 6 and 4 upper odd omissions was rederived. The 482 pair ablations and the family ablations were replayed only. The clauses on scalar profiles of an earlier, unarchived draft and the n=1200 list were removed from the card: they were replayed but not reconstructed, and their tests are not defined in the package.
Card fields corrected: hypotheses, conclusion, source.
Dependencies added: PROP_S3_P2_XY_AND_EDGE_PACKINGS.

## FALSE_S3_PRIME_HALF_LP_FLOOR
Passed after corrections (every step rebuilt).
Full audit. The withdrawn conjecture's text was compared with the card, and both refutations were rederived: the half-weight bound gives (11/24+o(1))n below 7n/15 on F2, and weight 1/2 on the labels coprime to 15 covers every residual row of the odd multiples of 15 at cost 4n/15+O(1). Independent solves gave 103/4 at n=60 and 53 at n=120 for F2, 29.5 for the multiples of 15, and free costs 32 and 46 against floors 40 and 56. The card now says that only the prime floor is false, since the other half of that conjecture has been proved, and lists the two cards it uses.
Card fields corrected: conclusion, source.
Dependencies added: PROP_S3_P2_XY_AND_EDGE_PACKINGS, PROP_S3_LP_CERTS_AND_ABLATIONS.

## OPEN_S3_LINEAR_EXCESS_FREE_G
Passed after corrections (every step rebuilt).
The question is well posed and its definitions agree with those of the two packages. It was compared term by term with the fractional theorem of the fourth sprint: the free labels, the forced labels, the height and the residual rows coincide, and that theorem's test family is a subset of the question's. A fractional cover therefore has no deficient index and must cost more than |A|+delta n, so the question is answered yes in full and the card is marked superseded. The two same-sprint cards were removed from its dependencies because the question does not use them.
Card fields corrected: conclusion, source, lifecycle, superseded_by.
Dependencies removed: PROP_S3_P2_XY_AND_EDGE_PACKINGS, PROP_S3_LP_CERTS_AND_ABLATIONS.
