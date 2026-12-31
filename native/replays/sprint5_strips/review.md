# Check before import: sprint5_strips

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_S5_STRIP_CORRECTION
Passed as written (the deciding steps rebuilt, the others sampled).
Read the strip decomposition, the disjointness argument, the outsider loss of 12 per hole and the exact pair correction. Tested independently in exact rational arithmetic: the equality for pure deletions on 1,728 cases (all subsets for n≤8, random ones to n=11, dilations 1, 2, 3, 6) and both inequalities on 1,113 cases with one to three inserted speeds. The package replay passes. No correction was needed.

## THM_S5_JOINT_TOTIENT
Passed as written (the deciding steps rebuilt, the others sampled).
Checked the individual price for an unpaired hole in both ranges of d (including the count of dyadic blocks and the bound Z≤2d/n from non-pairing), the bound ΣH_q≤2s_f, the single loss of L across the product, the arithmetic-geometric mean step that yields the conclusion, and the balanced construction for sharpness. The odd/even case for doubled-grid lifts was rechecked: an odd q in V blocks exactly the even lift, so half the lifts, and an even q blocks none.

## THM_S5_MIXED_GRID_MINIMUM
Passed after corrections (the deciding steps rebuilt, the others sampled).
Checked both cases of the lower bound: for r≤u√T the loss 12us is absorbed, and otherwise u=o(r), r−log* n→∞ and |V|≤n+o(r), so the hypotheses of THM_QUADRATIC_ISOLATION hold. Checked that the first u holes of the sharpness example are unpaired, its size n−1 and height below 2n. The sharpness bound uses the upper inequality of THM_S5_STRIP_CORRECTION directly, so that card was added to the dependencies.
Dependencies added: THM_S5_STRIP_CORRECTION.

## THM_S5_SPARSE_DELETION_MAX
Passed as written (the deciding steps rebuilt, the others sampled).
Checked the per-label bounds (at most 2φ(q)/q, at most 1 when the double is kept, at most 2 log 2+4/n in the upper half), the grouping of a lower-half odd label with its deleted double and quadruple (averages 4/3, 5/4 and (6 log(4/3)+1)/2, all below 2 log 2), the necessity and sufficiency of the three conditions, and the construction near n/2. With r inserted speeds and no height bound the statement is a supremum, as the card says.
