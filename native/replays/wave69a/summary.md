# Wave 69A results

**At N=13, the second closure forces mass at least 913/76 = 12 + 1/76.**
Every integral cover therefore costs at least 13, and speeds 1 through 13 give equality.
The audited first-closure point of mass 12 from BARRIER_W68A_RANK_ONE makes two rounds necessary for this threshold.

| N | First round r forcing mass > N−1 | Certified lower bound at r | Previous round has a point of mass ≤ |
|---|---|---|---|
| 8 | 1 | 411/58 | 7 |
| 9 | 1 | 6539/817 | 8 |
| 10 | 2 | 28/3 | 9 |
| 11 | 2 | 31/3 | 10 |
| 12 | 2 | 8620/781 | 11 |
| 13 | 2 | 913/76 | 12 |

The lower certificates combine capacity exchanges along paths, then round once more after the changes cancel.
At N=13 the 199 first-round aggregations feed 27 second-round cuts, each requiring 11 hits on a subset.
Their weights sum to 166 and each speed carries load 152. Summing gives 152 times the total mass ≥ 1826,
two units above 152 times 12.
For the upper bounds at 10–12, subtracting a common integral capacity from each tight row gives a signed packing.
Covers tight on those rows certify the remaining cases. The search includes repeated coefficients and arbitrary integral normals.

**The asymptotic lower bound for total mass is 45972137/60000000**, already for the fractional cover.
The same lower bound on the limiting inferior holds for the first closure and for integral covers, after division by N.
Two other packings use pitch-four cuts. One crosses 3/4 by rounding seven-row groups from 7/2 to 4,
reaching 30290157/40000000. The other gives 68815913/90000000. The raw comparison holds for the same multipliers.

**On a specified subset of speeds, rank one gains at least N/25920−o(N) over all nonnegative cuts of pitch at most three.**
Here a seven-cycle of marked labels ensures that a half-integral assignment meets every such cut.
The size of any analogous gain for total mass remains open, as do the exact first-closure value at 13 and the sharp asymptotic ratio.

Both new theorems are AUDITED.
The only imported results are the audited first-closure barrier at 13 and THM_W67B_FAREY_SUPPORTS for the row classification.
Run `python3 -OB verify.py` from this directory. The standalone replay checks the new certificates in exact arithmetic
and uses four worker processes for independent branches. The columns following each face identifier are cheap unions,
capacity nodes and fractional cover trials. Run `sha256sum -c manifest.sha256` to verify the five payload files.
