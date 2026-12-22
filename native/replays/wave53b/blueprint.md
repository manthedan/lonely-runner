# Wave 53B · Companion audit of [Wave 52B](../wave52b/blueprint.md)

Offline Claude Opus 5.6 (`xhigh`) and offline Claude Sonnet 5.6 (`xhigh`) independently audited Wave 52B.
Both identified the Step 12 repair `q | 4v`, with zero false alarms. Opus returned `MINOR_REVISION`.
Sonnet also checked 435,082 residue classes, ran C++ full-circle sweeps through two recursions
up to N = 38,880 and checked 4,296 four-sets through diameter 40. These are offline checks.
The four proved cards are now `DOUBLE_AUDITED`.
The following amendments govern the audited cards. The replay pins the original manifest and checks every file digest.

1. **Steps 1–6 and 17.** Sonnet flagged two scope issues. `THM_W52B_TRANSLATION_GAMMA` includes
   k = 1 separately (both values are 1/2). Only k >= 2 uses the gcd bound. For pairs the two free
   parameters can place both points at 1/2, giving `a_2 = 1`. For triples let W = 2D/g, the primitive
   relation's absolute coefficient sum. Since D >= 2g, Wave 31A gives `Gamma = 1/2 - 1/(2W) >= 3/8`,
   with equality on progressions, so `a_3 = 9/8`. For four offsets the minimum is 5/16, unique up to
   affine equivalence at {0,1,3,4}, so `a_4 = 5/4`. The consecutive-set claim stays falsified.
   `OPEN_W52B_RANK_TWO` asks whether any k >= 5 gives a_k < 1.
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
   The asymptotic argument uses the corrected rule above.
7. **Step 16 completion (Sonnet).** Monotonicity of G alone cannot transfer `G(k+h) >= h` to
   smaller h because the argument of G also decreases. Instead the replay checks `G(112h) >= h`
   for every integer 0 <= h < 2400. Each progression of period mt contributes at least
   `floor(112 * 2400 / (m t))` new terms when h increases by 2400. Summing over all progressions
   gives 2458 >= 2400, so induction proves `G(112h) >= h` for all integers h >= 0.
   For h = floor(k/111), k >= 111h, hence `G(k+h) >= G(112h) >= h`.
