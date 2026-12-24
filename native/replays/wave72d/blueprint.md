# Wave 72D · Eight lights at unit tenths

Step 1 [definitions]. For nine distinct positive integer speeds define L(V;α) as the maximum over real times y of the minimum
of ‖vy+α_v‖, with ‖·‖ distance to the nearest integer. Passage means all nine distances are ≥1/10. A corner has starts h_v/2,
where all bits are zero or just one bit is one. Call the corresponding rows stationary and moving respectively.
We first prove a grid lemma for either corner. Suppose a stationary H is divisible by 125 and each other speed (a light)
is nonzero modulo 25, with at least five lights prime to five. Then some time j/(10H) gives passage.

## Two tests of the same slopes

Step 2 [1]. We may sign each speed independently since negating a half start preserves it modulo one. Choose a light u prime to five
as anchor, possibly moving. Write r for its inverse modulo 125. Sign the other lights so that w_i = rv_i modulo 25 lies in 1,…,12.
Number the anchor 0, so w_0=1. Write W_i = rv_i modulo 125 in 1,…,124, hence W_0=1 and W_i=w_i+25a_i, a_i in 0,…,4.
The choice of anchor and ordering in Step 7 depends only on the slopes modulo 25. Keep them fixed for the next argument.

Step 3 [2, OBJ_W72D_TRIPLING]. Write X_i(y)=v_i y+h_i/2 modulo one. Call y normalized if Hy is a unit tenth modulo one
(numerator prime to ten) and X_0(y) lies in [0,1/250]. For t=25 or 125, use times ny+ir/t for digits 0≤i<t
and positive n not divisible by ten. All belong to the grid in Step 1 and pass H. At light j the phase is
nX_j(y)+(1−n)h_j/2+iW_j/t modulo one. At t=25 we can replace W by w. Put M=max over j=1,…,7 of ‖2W_j/125‖, which is positive.

Step 4 [3, finite lemma proved in Steps 7–14]. For our chosen anchor and every normalized y, either one of the Step 3 tests
with n≤29 passes, or every nonanchor light satisfies ‖2X_j(y)‖ < M/4. The strict inequality concerns distance to the nearest
half-integer before doubling. In particular it does not distinguish which row moves.

Step 5 [2–3]. There is a normalized y with X_0(y)≥1/500. Start at y=j/(10H) for j prime to ten and write H=125b.
Then 125X_0(y) equals ju/(10b)+h_0/2 modulo one. The reduced denominator q of u/(10b) is divisible by five.
If q does not divide ten, j=1+10k gives an equally spaced grid of size q/gcd(q,10)≥2, meeting [1/4,3/4].
If q=5 or 10 the unit choices give all unit numerators modulo q before adding h_0/2, so some resulting distance is ≥3/10.
Translate by a multiple of r/125 and reverse time if necessary. These operations preserve the unit tenth condition and realize
X_0(y)=‖125X_0(y)‖/125 using the pretranslation value on the right.

Step 6 [3–5]. Now y′=3y−r/125 has a unit tenth on H and anchor phase 3X_0(y)−1/125 in [−1/250,1/250].
It is normalized after possible reversal, which preserves all doubled distances. If the grid fails, apply Step 4 twice.
Since X_j(y′)=3X_j(y)−W_j/125 modulo one, a maximizing j gives
M ≤ 3‖2X_j(y)‖+‖2X_j(y′)‖ < M. This proves the grid lemma subject to the finite lemma.

## Finite lemma and exact replay

Step 7 [2]. Normalize by any unit light modulo 25, center signs and sort. All possible renormalizations are obtained by
multiplying by the inverse of each unit entry, centering and sorting again, since the common scaling cancels up to sign.
‘gen’ tries sorted tuples starting with 1 through entry bound 12, with ≥5 units. Keep the least tuple in each orbit (7035).
For each orbit choose a representative with first 1 as anchor, then five sorted slopes and a sorted pair. Any entry tied at 1
can serve by scaling again modulo 125. This only changes the unrestricted lift digits of the other rows.

Step 8 [7]. ‘greedy’ groups orbits by the same five slopes, considering every renormalization and every final pair.
It maximizes the number of remaining orbits per prefix label assignment, breaking ties lexicographically.
A slope repeated m times contributes binomial(24+m,m) assignments. Only coverage matters. Recomputing the least tuple
from each selected split gives the original set exactly. There are 249 groups. Within the five and separately within the pair,
sort labels for equal slopes. We later try every mover placement, every subdivision and every lift independently in this order.

Step 9 [3,8]. Use the entire anchor interval throughout. For every other X start with the 25 closed cells centered at z/25
of width 1/25 for z=0,…,24, allowing negative left endpoints. At each n mark a digit if the phase formula at the left endpoint,
reduced into [0,1), lies in [1/10,9/10−n times the cell width]. A common marked digit gives passage throughout the box.
For odd n the masks are independent of the bits. A missing mark need not prove failure. We retain every box without a certificate.

Step 10 [9]. At t=25 enumerate rows by ID 25(w−1)+z. For n=1,3,5 the anchor marks precisely digits 3,…,22.
For each sorted pair of IDs index it in P by every subset of these 20 digits not jointly marked at 1.
‘solve’ looks up the common marks at 1 of the anchor and five prefix rows. This retrieves every possible miss.
The low 40 bits of the record hold the pair's common marks at 3 and 5 in two fields. Reject an intersection with the prefix
at either multiplier. Check pair slope membership in this group and test 7,9. ‘test’ tries no mover and each of eight movers,
testing 2,4,6,8. Bisect all seven nonanchor cells independently and test 2 through 9 at t=25.

Step 11 [10]. For each coarse box with a surviving half choice, ‘lift’ uses the original coarse cells at n=1, t=125,
on the 100 digits not divisible by five. This work is shared across halves and mover choices. Try the first four lift digits a_j
independently. Pack the last three as bit a_5+5a_6+25a_7. For every digit passing the anchor and first four, intersect the
remaining codes with the union of the three masks of codes failing to mark that digit. Thus all discarded lifts give passage.
An empty list disposes of every remaining choice for this coarse box. Test every retained lift and surviving half choice
at all 125 digits with n=1,…,9. In units of 1/250 the half cells start at 10z−5 or 10z and have width 5.

Step 12 [11]. ‘split’ bisects to hundredths, using all 125 digits at n=1,…,29 except 10 and 20.
At denominator D=100,200,400 write the nonanchor intervals as [x_j,x_j+1]/D. Let r_j be x_j modulo D/2.
Then m=max over j of min(D/2−r_j,r_j+1) bounds each ‖2X_j‖ by 2m/D, by using either adjacent half-integer.
‘deep’ accepts concentration only when 8·125m < D·125M. Otherwise bisect independently and repeat the same passage tests.
At D=400 any remaining miss without concentration aborts the replay.

Step 13 [10–12]. The checked counters in order are

    613866285   prefixes
    408326187   completions after 1,3,5 and slope membership
    293537045   after all odd tests through 9
     55223720   marked-start choices missing all coarse tests
     11160395   half choices visited past the 25 tests (empty lift lists stop a box early)
      1800879   coarse boxes sent to lift
       477623   coarse boxes with retained lifts
     28097620   retained lifts summed once per coarse box
      1976054   lifted half boxes sent to split
         5844   hundredth boxes sent to deep
         5746   strict concentration certificates over all depths
           98   boxes split at D=100
            1   box split at D=200

Step 14 [7–13]. No unresolved box remains. The enumeration covers all phase vectors including endpoints, proving Step 4.
All phase tests use integer residues with positive offsets. In the deepest test D≤200 before doubling, −4≤x_j<200,
n≤29 and W_j≤112, so even the unreduced numerator is below 10^7 and nonnegative. Other phase products are below 10^6.
Signed 32-bit arithmetic suffices there. Greedy comparisons use signed 64 bits with products ≤7035·25^5.
Unsigned masks use at most 25,58,125 bits in 32,64,128 bits respectively. Counts per stage are bounded by
613866285·45150·9·128·5^7·128^3 < 2^128. Workers write separate counters and all jobs are joined.

## Unrestricted conclusion

Step 15 [1–14, THM_W71D_NINE_REDUCTION]. Divide the speeds by their gcd by surjectivity on time. Apply the audited reduction
separately to all zero starts and to any chosen single half start. In either case failure requires exactly one multiple H of 25,
stationary and divisible by 125, and at least five units modulo five. These are precisely sufficient for Step 1, a contradiction.
Thus both corners pass for every nine-speed set. No height or other prime conditions are used in the grid lemma.

Step 16 [15, THM_W39B_ONE_DEFECT_FOLD]. For arbitrary α on row j let a=‖α‖. At a zero-corner witness, use the better of
the two opposite times. If the raw distance on j is d, the better distance is max(‖d+a‖,‖d−a‖)≥min(d,1/2−a)
since d+a≥d and 1−d−a≥1/2−a. Thus a≤2/5 suffices. At the half-corner witness apply the same argument
to the phase including the half start with offset α−1/2 of distance 1/2−a. This suffices for a≥1/10.
All other rows keep their distances under reversal. Hence L(V;α e_j)≥1/10 without restrictions.
