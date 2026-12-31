# Check before import: sprint5_sparse_evens

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_S5_ORDINARY_SPARSE_EVENS
Passed after corrections (the deciding steps rebuilt, the others sampled).
The reciprocal-moment bound was checked in full: 1/λ(v) is the sum of 1/φ(d) over odd squarefree d|v, so the mean over v≤M is at most ∏(1+1/(p(p−1))) over odd primes, and the tail beyond 500 is at most exp(1/500)≤500/499 (this reason was added to the text). It is the bound the later steps need: the mean of the limit law is that product, so the tail means 312/301 after primes 3, 5, 7 and (13/10)/E r after primes through 19 follow by independence, and the unweighted sum bound gives the linear subsets with λ bounded below. The row table, the budget for missing even orders, the case g=0 and the hit conventions were re-derived; the two scalar inequalities rest on the package replay, which passes.
Proof corrected in blueprint.md: The tail factor 500/499 was asserted without reason, and the link from the sum bound to the mean of X (which Steps 5 and 7 use) was left implicit.

## THM_S5_COPRIME_MIDPOINT_DESCENT
Passed after corrections (the deciding steps rebuilt, the others sampled).
Re-derived the charge (the row at the inverse of y modulo y+s is {y,s,y+s}, with y+s>3n/2 for every n), the descent on the 2-adic valuation of y−s with its finite inequality, the two intersection bounds (five disjoint boxes; two independent complements), the passage to |D|≤n/24, the propagation at equality and the example that attains n/24. The reciprocal-moment bound is used here only as a bounded mean, which the corrected Step 2 gives directly. The finite inequality fails at n=1 (the pair (1,1) is coprime), so the card now says n≥2.
Card fields corrected: conclusion.
