# Check before import: sprint9_six_term

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## OPEN_S9_SIX_TERM_DELETION
Passed after corrections (every step rebuilt).
The question is stated precisely (n counts the observer, all n≥2, non-strict 1/n, rows of at most min(6,n) components) and the implication to the non-strict conjecture was re-derived. An exact solver written for the audit found no race with every deletion passing among all speed sets with n=3,…,7 and maximum speed 14, 12, 11, 10, 9 respectively, and confirmed the quoted facts at n=7 and n=13. The closing sentence was corrected: nothing in the package settles n=3,4,5 either, and the n=13 fact now names all four passing deletions.
Card fields corrected: conclusion.

## THM_S9_SIX_TERM_ROUNDING
Passed as written (every step rebuilt).
All three parts were re-derived from the definitions: the rounding argument (nearest integers are constant on components and solve every row of at most h terms), the transfer of a certificate from a subset made of intervals, and the unique-solution test. Part (c) was also confirmed numerically on the 60-runner example, where the exact least radius 47/246 agrees with QE=1/2≥1/6. No change.

## THM_S9_SIX_TERM_FAMILY
Passed as written (every step rebuilt).
Recomputed with independent exact code: all 50 speeds of the union other than 2 stay at distance ≥1/36 on the four intervals, each of the five interval sums contains exactly the stated integer, and the weighted equations give 0=1. The certificate covers all 65,536 races, not a sample, because every race minus speed 2 is a subset of those 50 speeds; the audit also enumerated all 65,536 lists and checked the inclusion for each. No change.

## THM_S9_SIX_TERM_63
Passed after corrections (every step rebuilt).
The list of 63 clearing speeds was recomputed exactly over all integers below 2000 (the proof's bound is 145) and matches. The lifting argument of part (b) was re-derived: the count of excluded residues is at most 11⌈P/18⌉+⌈P/3⌉≤17P/18+12<P exactly when P>216, and primality is what makes u invertible when P does not divide u. The card uses the intervals and the certificate of the family theorem, so that card was added as a dependency.
Dependencies added: THM_S9_SIX_TERM_FAMILY.

## THM_S9_SIX_TERM_SIXTY
Passed as written (every step rebuilt).
Every number was recomputed with independent exact code that enumerates all rows of up to six components directly: deletion 20 passes with a solution of full rank 36, the seven-term row has label sum 599/600, the least mask radius of the full safe set of W is 154/885, and deletions 22, 44, 61 pass. The rejection at deletion 1 (Step 11) and the new covering argument for deletion 23 (Step 13) were checked line by line, and the covering S+S+K₂₃=circle was recomputed (it fails for the three passing deletions, as it must). No change.

## FALSE_S9_SIX_TERM_CONVERSE
Passed as written (every step rebuilt).
The counterexample was recomputed exactly: K₂₀ has 36 components (16 points); all 22,039 rows of up to six components hold for the nearest multiples of 1/1200 and have rank 36 modulo 1009, so the solution is unique; Q=1200, E=1/2400; the least mask radius is 47/246 at centre 0 (u=850) and 65/342 at centre 1/2 (u=800), found by exhausting u up to the bound set by the longest component. No change.
