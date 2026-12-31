# Check before import: sprint5_exterior

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_SPRINT5_TWO_PRIME_DEFICITS
Passed as written (the deciding steps rebuilt, the others sampled).
The exact replay was rerun against the present repository and reproduces the recorded results. The step corrected after review was checked in full: for the excluded prime 5, 7 and 11 the single-reflection probability is (1-1/p0) times a separately computed sieve value (0.5153, 0.5283, 0.5396), and from 13 on it is at least (12/13)*0.561440>0.515, which uses only that deleting a prime can only help; there is no monotonicity in p0 left in the argument. All entries of the table of alpha, theta, tau, eta were recomputed from the sieve values, as were the second-order bound Q-1<=eta, the three left-strip thresholds (1/16, 7/128, 3/64), the four breakpoints of the right-side inequality and the final exterior budget (needs only alpha>1/2). Two margins are thin but strict (0.002521 against 0.00251 at d=0, and 0.0025228 against 0.00251). The sieve values themselves are taken from the exact replay.
