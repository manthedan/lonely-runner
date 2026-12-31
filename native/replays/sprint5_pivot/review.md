# Check before import: sprint5_pivot

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_SPRINT5_STRICT_PIVOT
Passed as written (the deciding steps rebuilt, the others sampled).
Reconstructed Steps 2 to 6 and 7a by hand: the size premise |V|<=n-1 forces at least one hole and |W|<=m-1; with no hole below n the list is exactly 2[1,n-1], where the maximum is 1/n; otherwise both branches give a strict test with n<q<=2n-2, and the two rank examples attain 3|W|+1 and |W|+1. The second-moment constant 12 and the threshold 2^22 were verified. The linear-time claim rests on the sieve description and the replayed finder, which were read but not analysed line by line. The package's exact replay was rerun against the pinned commit and passed. Bears on OPEN_W66B_STABILITY (strict clearance near the doubled grid); no question is answered as worded.

## THM_SPRINT5_DOUBLED_DELETION_ORDERS
Passed as written (every step rebuilt).
Rederived the classification in all three ranges of h and the two endpoint families, and confirmed every clause by exhaustive exact search over all reduced b/q with q<3n for 3<=n<=40 and all y, including n=32 for the modulo 30 clause. The endpoint 2n-2 is attained for every odd n with y=n-1. Bears on OPEN_W66B_STABILITY only as a sharpness statement; no question is answered as worded.
