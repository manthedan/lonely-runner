# Check before import: sprint10_two_radius

Done on 31 December 2026 by several AI readers (Claude Fable) that had not written the proof. They compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_NEAR_DILATES
Passed after corrections (every step rebuilt).
Reader 1: Not audited in this batch; another reader audits the preprint in full. Checked here only that THM_S10_CLOSED_TIME and THM_S10_PAIR_TEST use it exactly as this card states it (exactly N−1 speeds, the same g in hypothesis and conclusion, the matched form with 2k(N−q)<N). Reader 2: Full audit: every step of the preprint's Statement and §§1–7 was rebuilt (retained speeds strictly clear on the inverse-residue tests, the 6qC/N bound for nonzero residues, the 2s bound and positive association for zero residues, the totient second moment, the sparse range, the dyadic counts and the final sieve), and the proof is correct as a compactness argument, so α exists for all N≥2 but is not computed. The all-N lemmas were confirmed with exact rational arithmetic, and exact sweeps of about 5.4 million replaced lists (one to three replaced speeds, dilations g up to 6, outsiders up to 30gN) found no list below 1/N and no unmatched equality list above N=8. The card was renamed and its conclusion made explicit about divisibility by g, the meaning of the lonely time and the vacuous range N<1/α; the statement also follows from THM_REPLACEMENT_RIGIDITY together with THM_QUADRATIC_ISOLATION.
Card fields corrected: id, status, hypotheses, conclusion, source, evidence_paths.

## THM_S10_RATIONAL_FAMILY
Passed as written (the deciding steps rebuilt, the others sampled).
Rebuilt the argument from the two product tests to the conclusion: non-sparsity on some grid, the lower bound for the mean of the grid piece (taken in time dt), the choice of j_N, M_c(W)→0 and the bound for the union. Checked that hypotheses (2) and (3) of THM_RETAINED_PAIRS and the radius hypothesis of INPUT_DISTINCT_UI hold where they are applied. The passage from the discrepancy bound of THM_RETAINED_PAIRS to the two product identities was taken from the sprint review and not re-derived.

## THM_S10_HEIGHT_CAP
Passed after corrections (the deciding steps rebuilt, the others sampled).
Rebuilt the clearing of denominators in full (order of choices, the inequalities for k/l and i/k, divisibility by d′, the caps 6720 and 48, the count of discarded speeds) and the pair exclusion, which is elementary. In the order lemma, checked the sampling, the central case, the coprime row and the coprimality of r to M; the tail rows corrected by the sprint reviews were sampled, not rebuilt. Correction: the pair exclusion does not use INPUT_DISTINCT_UI, so that card is no longer listed as a direct dependency.
Card fields corrected: source.
Dependencies removed: INPUT_DISTINCT_UI.
Proof corrected in blueprint.md: The proof of Step 6 bounds the total overlap by O(D_c) through bounded multiplicity and never uses the uniform integrability of Step 3.

## THM_S10_TWO_RADIUS
Passed after corrections (every step rebuilt).
Both directions rebuilt. Backward: p_N=0 and D_{1/2}=0 for g{1,…,N−1} and the cost 2/N per edit. Forward: the divided sublist lies in [1,6720N], has at most N speeds and vanishing strict safe length, which are the real hypotheses of THM_CASE2_ALL_HEIGHT and THM_TWO_SIDED_NEAR_UNIT_SAT (Wave 9B statement read); Case 1 was excluded by recounting the coprime pairs of orders above 2N against the pair exclusion at c=1/4. The statement is for at most N speeds and for strict safe length tending to zero, as the card says. EX_S10_OVERFULL, EX_S10_ISOLATED_SWITCH and EX_S10_SPLIT were recomputed exactly with independent code and agree. Correction: INPUT_DISTINCT_UI is not used directly. The proof rests on THM_S10_HEIGHT_CAP, whose order lemma was only sampled.
Card fields corrected: source.
Dependencies removed: INPUT_DISTINCT_UI.

## THM_S10_HALF_RADIUS
Passed after corrections (every step rebuilt).
Rebuilt Step 10: the two branches k=l and k=2l at c=1/2, and the lower bound for the safe length of a progression with a linear number of holes. The blueprint's reason for the disjointness of the test intervals was insufficient (their offsets can exceed the spacing 1/N²); a correct reason is supplied and the claim stands. The counterexamples EX_S10_OVERFULL (N up to 39), EX_S10_ISOLATED_SWITCH (N=212, 422) and EX_S10_SPLIT (N=20, 40, 60) were recomputed exactly with independent code and agree with the stated values. INPUT_DISTINCT_UI is not used directly.
Card fields corrected: source.
Dependencies removed: INPUT_DISTINCT_UI.
Proof corrected in blueprint.md: Intervals of length below 1/N² placed at offsets up to 1/(2κN²) from points that are 1/N² apart are not disjoint for that reason alone; the determinant argument gives disjointness.

## THM_S10_CLOSED_TIME
Passed after corrections (every step rebuilt).
Rebuilt the endpoint argument (both signs of contact, no hole coprime to N, the three cases for a pair of opposite contacts) and the contradiction argument including the padding for fewer than N−1 speeds. The finite statement was confirmed on all 8,551 matched lists with at most three holes for 4≤N≤30 (30 of them with zero strict safe length, no violation). THM_NEAR_DILATES is used only as its card states it; another reader audited that theorem in full. Correction: the last consequence follows from the theorem but is not equivalent to it.
Card fields corrected: conclusion.

## THM_S10_PAIR_TEST
Passed as written (the deciding steps rebuilt, the others sampled).
The quantifiers are as stated: absolute δ and N_1 exist such that the count of violating pairs alone gives the conclusion of THM_S10_CLOSED_TIME, with no hypothesis on p_N. Rebuilt the overlap formula at radius 1/(4N), the bound 1/(4N²) per pair, the example (1,4N) and the split by θ. The count O(θ^{2/5}N²) of pairs with small ratio follows from the dyadic bound ρ^{5/2}ml≪B with unit weights and k=0; that bound has the shape of the Green–Walker gcd theorem, and its proof in arithmetic.md §§5–9 was sampled, not rebuilt.
