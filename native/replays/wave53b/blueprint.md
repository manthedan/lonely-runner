# Wave 53B · Companion audit of [Wave 52B](../wave52b/blueprint.md)

The independent offline Claude Opus 5.6 (`xhigh`) review returned `MINOR_REVISION`.
The following amendments govern the audited cards. The replay pins the original manifest and checks every file digest.

1. **Steps 1–6.** The rank-two minimum for four offsets is 5/16, unique up to affine equivalence at
   {0,1,3,4}. The consecutive-set claim stays falsified. For triples the Wave 31A formula gives
   `a_3 = 9/8` since the diameter is at least twice the common difference gcd, with equality on progressions.
   `OPEN_W52B_RANK_TWO` remains open for k at least five.
2. **Step 7.** Checked `THM_W27A_GCD_SUM_ELEMENTARY` part (b) in `native/claims.jsonl` against
   [Wave 27A phase 2, Steps 41–48](../wave27a_fable/blueprint_phase2.md).
   The bound is on G itself. For distinct positive distances F at a pivot, each distance has multiplicity
   at most two and max dominates the geometric mean. Thus J is bounded by four times the largest G(F).
   Taking n of order sqrt(log r/loglog r) in (b) gives `J <= r^(1+o(1))`, also trivial for a singleton.
   In the dense cluster application `w >= 1/k` and `D <= m/k`, so `u >= 1/(2k)`.
   Step 7 alone proves the cluster card. Steps 8–11 give the sharp second-speed PSD ceiling of 1/2.
3. **Step 12 correction.** The implication from `4vj+aq == 0 mod 4q` to `q | 4v` fails for j=3 when 3 divides q.
   In `EX_W53B_STEP12_GAP`, N=6, d=1/7, delete q=12 and install v=1,3 at a=3,h=0.
   The old rows accept 3 for j=1 and 1 for j=3. The latter fails at numerator 7 despite 7 being 3 modulo 4.
   The open interval (4/7,41/70) containing 7/12 is uncovered.
4. **Replacement rule.** Require the installed speeds with `q | 4v` and `(4v/q)j + a == 0 mod 4`
   to cover [-1,1] by `|vz/q + h/4| <= 1`. The certificates also restrict to v <= 4q.
   For the least covering even speed cq, write cqt=l+dz. A common divisor of l and q/2 would
   give a smaller covering even speed. Thus l is odd. For j congruent to l modulo four,
   `v(l-j)/q` is now integral, so the installed phase at cv gives the required hit.
   Of 2,188 old rows, 738 admitted some invalid speed. All rows still cover after removing them.
5. **Independent circle check.** In the variable 2t, adjacent Farey fractions of order N with denominators b,e
   are 1/(be) apart and b+e >= N+1. Their radii d/b,d/e therefore cover the gap, including equality.
   Over both turns on the t circle this requires the arcs centered at l/Q, Q=2b, gcd(l,b)=1, with radius d/Q.
   Unchanged speeds cover their own arcs. For every changed Q sweep every primitive center, using integer
   endpoints in the local coordinate (Qt-l)/d. Aligned contributions are independent of N, so a sweep for
   a fixed scaled packet can be reused for every seed containing it. The replay checks disjoint assembly
   and total savings for every N through 8,000, including the recursive factor five at 7,776.
6. **Steps 13–16.** The corrected menu retains all 18 packets. The progression slope and finite
   exceptions are unchanged. The replay checks the induction increment and both integer divisors.
   Four proved cards are audited. The asymptotic argument uses the corrected rule above.
