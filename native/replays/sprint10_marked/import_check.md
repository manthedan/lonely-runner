# Check before import: sprint10_marked

Done on 31 December 2026 by several AI readers (Claude Fable) that had not written the proof. They compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_S10_PRIMITIVE_SAMPLING
Passed after corrections (every step rebuilt).
Reader 1: Compared the card with the stated theorem, which agree, and recomputed the necessity example at bounded D/N+β exactly; left the proof of (P) to the second reader. Reader 2: Full audit. Every step of the three proof files was rebuilt by hand: the cube-norm bound for the inverse phase with a real polynomial and the count of exceptional moduli, the Weyl-differencing inverse statement along a sieved progression and the removal of its subpower losses, the many-small-values lemma in one and two variables, the Fourier argument for large H, the reduction to two primitive pairs with its kernel and Jacobian identity, the forced rational coefficients, the fixed residue tests and mesh limit, and the passage to box events with moving, collapsing and atomic mark intervals; no gap was found, and the limit is joint in N→∞ and D/N+β→∞ with the complexity fixed beforehand. Own exact code confirmed the local cube factor and its factorization over primes, the coordinate identities and the uniqueness of the completion, the residue count M∏(1−1/p) with its symmetry, and the one forbidden parameter class per prime of D; an exact evaluation of both sides at N=48 for four selections agreed to within 0.01–0.05 at D/N+β between 9 and 626 and failed, as it should, at 1.25. Corrected: one local constant in the cube estimate (immaterial to the bound), and the card now says what the comparison is for general box events.
Card fields corrected: conclusion.
Proof corrected in polynomial.md: With Z zero-sum tuples among the A tuples with all vertices nonzero, the factor equals (Zp−A)/((p−1)p^{s+1}) ≤ Zp/((p−1)p^{s+1}) ≤ (2^s−1)/(p−1). The stated (2^s−1)/p follows from the text only for p≥2^{s+1}−1 (it held in every exact case computed, s=2 for p≤23 and s=3 for p≤11). The constant does not matter for (1).

## THM_S10_MARKED_HIT
Passed after corrections (every step rebuilt).
The counting step was reconstructed in full from THM_S10_PRIMITIVE_SAMPLING, which is taken as an input: the class-by-class reduction to primitive samples with D=A/d and β=B/d, the exact description for d>(C+1)S, the divisor-band bound, and the stability under (η+o(1))N edits. The formula was also compared with exact finite computations (N=24, A up to 30030, B=1 and 4): the large-d branch is exact and the totals agree within the weight of the band. Edit: the hypotheses now say that C is fixed and that the intervals may be empty. Neither card nor blueprint claims a positive safe length.
Card fields corrected: hypotheses.

## BARRIER_S10_PRIMITIVE_SELECTION
Passed after corrections (every step rebuilt).
Example (d) was recomputed exactly for N=7, 12, 30, 64, 101: for every unit j exactly half the offsets are blocked. Examples (a)–(c) are asymptotic families and were re-derived by hand (prime divisibility of a small difference, the shift by one residue, and k_d=∞ when p divides A/d). Corrected: (c) does not drop a hypothesis; it satisfies all hypotheses of THM_S10_MARKED_HIT and shows that the d>S term is needed, so the card and the example's description now say so.
Card fields corrected: hypotheses.
Proof corrected in delta_objects.yaml: Variant (c) drops no hypothesis: it shows the second term of the formula cannot be omitted.

## THM_S10_ADJACENT_COUNTS
Passed after corrections (every step rebuilt).
All steps were rebuilt. First reader: the counting step from THM_RETAINED_SIZE (parent masks, mean ≤2A), the pigeonhole, the whole-circle case, the first-moment identity, the fast case and the corollary. Second reader: the decoupling lemma of the slow case in full, namely the decorated lattice space and its limit law, the time shift u/(gN²) as the lower shear of entry u, ergodicity of SL₂(ℝ) on that space (transitivity on primitive residue pairs, infinite character orbits on the torus fibres), the matrix-coefficient step from invariance under all real lower shears to invariance under SL₂(ℝ), and the transfer to F through domination by the invariant limit; no mixing rate enters. The algebraic steps were confirmed symbolically or by enumeration (moduli up to 40, degrees up to 6), and at N=12 an exact computation shows the selected count and a grid event at g=389 nearly independent, against full dependence in the doubled-core example. The lemma uses three uniform-time estimates from inside the proof of THM_S10_PRIMITIVE_SAMPLING (frames.md §§5, 7, 8 with polynomial.md §§2–3), in the form stated there and no stronger; they were not re-proved here, but the reader of that theorem rebuilt frames.md §§1–8 and polynomial.md §§1–3 in full. THM_S10_MARKED_HIT enters only through the reduction to primitive samples in its proof, not through its formula. Corrected: the event F is now stated with its fixed bounded rectangle, the conclusion says which hypotheses each part needs and that no safe-length bound is proved, and the translated event in the first-moment identity is derived from the statement of the sampling theorem.
Card fields corrected: conclusion, hypotheses, source.
Proof corrected in adjacent.md: The translated event is a sheared box test, which the statement of THM_S10_PRIMITIVE_SAMPLING (box events) does not cover; the original sentence appealed to the inside of its proof. The replacement derives the sheared case from the statement.
Proof corrected in shear.md: The fixed bounded rectangle is used in §7 (finitely many integer combinations of a frame on a compact chart) and is necessary.
Proof corrected in shear.md: Spells out the three points the argument turns on: invariance of the limit, why invariance under all real shears is available and needed, and how domination transfers the boundary approximations.
Proof corrected in adjacent.md: Makes the negation of the fast case and the choice of test functions explicit.

## BARRIER_S10_SEPARATION_NEEDED
Passed after corrections (every step rebuilt).
Recomputed independently in exact arithmetic at N=32: Pr(F)=8843/11440, the joint probability of F and a selected hit is 0, and it is 3871/57200 after replacing each 2q by 10q. The general argument (every selected hit lies inside a core hit, Pr(F)≥3/4−2/N, hypothesis (iv) fails because S_v≤2) was re-derived, and the individual-numerator example was checked at N=6 and 8. Edit: the conclusion now names the two statements that fail and the example behind the last sentence.
Card fields corrected: conclusion.
