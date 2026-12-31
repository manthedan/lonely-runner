# Check before import: sprint5_traces

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_S5_LOCAL_RATE_GAP
Passed as written (the deciding steps rebuilt, the others sampled).
Recomputed the five window roles (all offsets, the sums plus smaller summand against the height 3n−3L/4, and the bands used), the reduction of a failure of the inequality to the scalar system of the constant-density proof (each rate enters only as a bound in the direction that proof needs), the 12/P and 24/P failure fractions at b=1/2 that the sprint review made explicit, and the measure alternative with its arc radius and spacing. The transferred Steps 8–15 of the constant-density proof were sampled, not redone, so this card stands or falls with THM_S5_HOMOGENEOUS_GRIDS. The package replay passes.

## THM_S5_P2_CONTACT
Passed as written (every step rebuilt).
Every step of the contact proof and of Step 2 of the lower-limit proof was reconstructed by hand: the choice of the omitted odd order with nearly all residues coprime, the disjoint four-element lists and the size count, the two-jump propagation with its count of intermediate integers against the excluded shifts, the two cutoffs adding to 2, and the seeding and filling steps with every image compared against the cap ⌊5n/2⌋. The passage from limit to lower limit (subdividing a gap into pieces between δ/3 and δ along the sequence of scales) is valid. The test lists were confirmed by exact enumeration for n=40, 53, 64 under both hit conventions, and the package replay passes. No correction was needed.

## THM_S5_ZERO_LOWER_TRACE
Passed as written (every step rebuilt).
Reconstructed the three cases for the even cutoff: between 1/2 and 1 (even orders just below n have neither multiple selected), equal to 1/2 (3y and 2k−3y fall in one list at k, with 2k−3y divisible by four because y≡2 mod 4), and at least 1 (the contact proof applies). Checked the order of limits, that only multiples can hit at orders below n, the ranges 5n/3<2y'<2n and 7n/4<2k−3y<2n, and the converse on both grids. The decoy [1,n/2] with the odd integers in (n/2,3n/2] was confirmed by exact enumeration to hit every fraction with n<q<2n at n=40 and 64 and to fail the lower even orders. No correction was needed.

## THM_S5_BOUNDARY_STABILITY
Passed after corrections (the deciding steps rebuilt, the others sampled).
Checked the B=0 case (A_e≤F(0)=0, A_o≤F(E), F(E)<E inside (0,1)), the two equality tuples, the choice L=⌊hn⌋ with h decreasing slowly, and both stability branches: for measure, the hypotheses of THM_TWO_SIDED_NEAR_UNIT_SAT and THM_CASE2_ALL_HEIGHT hold after raising the cap to max(9/4,C)<3 and the conclusion contradicts z=0; for finite tests at C≤5/2, z=0 and u=1 give the two hypotheses of THM_S5_P2_CONTACT. Step 1 uses the inequality F(E)<E from Step 5 of the constant-density proof directly, so THM_S5_HOMOGENEOUS_GRIDS was added to the dependencies.
Dependencies added: THM_S5_HOMOGENEOUS_GRIDS.
