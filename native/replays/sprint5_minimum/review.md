# Check before import: sprint5_minimum

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_S5_ALLOCATION_MINIMUM
Passed after corrections (the deciding steps rebuilt, the others sampled).
Checked the outsider counts: each paired hole reserves its own integral outsider, so with |V|≤n−1 at most u outsiders (s−r+u if s is prescribed) have a nonintegral ratio to g, and the lower bound holds for every s≤r while the construction has exactly r outsiders and size n−1. Checked the construction's cost below 3r², the two-case argument for the order M+r² (hypotheses of THM_QUADRATIC_ISOLATION hold when r≥2 log* n), and the error terms of the comparison. THM_S5_MIXED_GRID_MINIMUM is not used by the corrected argument and was removed from the dependencies; 'minimum' was changed to 'infimum' because heights are unbounded. The topic was moved to the question on sparse changes to a grid.
Card fields corrected: conclusion.
Dependencies removed: THM_S5_MIXED_GRID_MINIMUM.
Proof corrected in blueprint.md: The step states that the mixed bound alone is not enough and then argues from THM_QUADRATIC_ISOLATION and the lower bound for M only.

## THM_S5_DOUBLED_MINIMUM
Passed as written (the deciding steps rebuilt, the others sampled).
Checked that the lower bound S_r−12rs holds for every s and the asymptotic bounds for |V|≤n−1, and that imposing exactly r outsiders (|V|=n−1) changes neither side: unused odd speeds below 2n can be added without changing the holes and the measure can only drop. The pair correction is at most r(r−1), inside the stated 2r(r−1). The example n=8, V={1,2,4,6,8,10,14} was recomputed exactly: n²p=32/35, the least value over all lists with one hole and one outsider through height 18, against M₂=14/5. The price formula e_q rests on the package replay. Topic moved to the question on sparse changes to a grid.

## THM_S5_MINIMUM_TRANSITION
Passed as written (the deciding steps rebuilt, the others sampled).
Checked the reduction of both minima to sums of r smallest prices (pure deletions for i=1; exactly r outsiders for i=2), the order of limits in the distribution statement (r, then the prime cutoff, then the range, then the tolerance), the bound on the total logarithmic weight of large primes, the convexity inequality and the integral that give 2a−a², and the AM–GM step for the case of unbounded ratio. The two CRT constructions were read but not rebuilt. Topic moved to the question on sparse changes to a grid.

## THM_S5_FIXED_R_ENVELOPE
Passed after corrections (every step rebuilt).
The pruning bound was proved in full: a minimizer contains 1, each repeated prime can be charged to class members larger than it, so the objective is at least the product of W(d)=d∏_{p<d}(1−1/p) over the set, and W(d)≥i√d/2 for every d by a telescoping product over odd integers. The search therefore excludes only non-minimizers. Separate exact code, with its own bound on the largest member, reproduced all twelve values B_i(r), r≤6, and their unique minimizers. The lower bound (AM–GM with repeated primes charged to residue classes) was checked; the greedy CRT attainment was read. The card's caveat was replaced by the reason, and the topic moved to the question on sparse changes to a grid.
Card fields corrected: conclusion.
Proof corrected in blueprint.md: The pruning bound is now proved and the values recomputed, so the caveat is replaced by the argument.
