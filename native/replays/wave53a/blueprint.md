# Wave 53A · Companion audit of [Wave 52A](../wave52a/blueprint.md)

The independent offline Claude Opus 5.6 (`xhigh`) review returned `MINOR_REVISION`.
The following amendments govern the audited cards. The replay pins the original manifest and checks every file digest.

1. **Step 5, radius gap.** Write m* for the least closed covering radius over both comb offsets.
   For a fixed cyclic contact pattern choose a chain of lifted arcs that covers one turn, closing with the first arc translated by one.
   Closed covering is an LP in the radius rho and the two free offsets. Each link requires
   `rho(1/x + 1/y) >= centre difference` for consecutive speeds x,y.
   No extra ordering constraints are needed. Even if a link goes backwards the inequalities prevent any uncovered point during the forward traversal.
   Conversely a cover admits such a chain by following extending right endpoints cyclically (or passing to a periodic chain over several turns).
   One may equivalently use a directed cycle of positive integer winding, which suffices by the same traversal.
2. **Dual certificate.** Offset coefficients belong to `0, ±e_1, ±e_2, ±(e_1-e_2)`.
   The dual balances these coefficients with nonnegative weights and normalizes the weighted radius coefficients to one.
   These are directed edges on three vertices (stationary and two movers). A balanced flow decomposes into simple cycles
   by subtracting the least weight on each cycle. An extremal solution thus uses at most three constraints with equal weights.
   For an optimal covering pattern, LP duality gives `m* = n/S` after multiplying numerator and denominator by
   `R=lcm(A,u,v)`. The center constants are multiples of 1/R and the integer S sums at most six terms R/x.
   Thus `S <= 6R` and `m* < 1/q` implies `1/q - m* >= 1/(6qR) >= 1/(16qR^2)`.
   Compactness gives an optimal pattern. The positive winding forces a positive optimum.
3. **Step 7.** The only distinct exact directions have stationary triples (2,3,4), (3,4,5), (1,3,4)
   with respective mover pairs (1,5), (1,10), (5,10). Both orders are tested for each radius.
   Closed coverage first occurs at 1/6 in each case. Steps 2–7 give all four exceptional families without a height cutoff.
4. **Steps 8–10.** The single half case uses the modular test directly. The sole external dependency of
   `THM_W52A_HALF_GRID` is `THM_W39B_ONE_DEFECT_FOLD` for the arbitrary shift corollary.
5. **Steps 11–15.** On A=(1,3,18) at q=6 the odd candidates 1,3 both fit, but their half-sum 2 fails.
   Omitting the combined frequencies would leave this case undecided. The four primitive core counts sum to 4,673.
6. **Steps 16–18.** The signed endpoints give distances 3/32 and 7/64 on opposite sides of the same integer
   for each sign, so the whole window fails. The successful time 1/5 limits the obstruction to those windows.
   All five theorem and barrier cards are audited.
