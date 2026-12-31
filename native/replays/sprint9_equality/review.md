# Check before import: sprint9_equality

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_S9_MATCHED_EQUALITY_SET
Passed as written (every step rebuilt).
The finite proof (blueprint Steps 2 to 5) was reconstructed step by step and no gap was found. It was recomputed with independent exact rational code that finds the closed safe set from its breakpoints: 2024 matched lists with n up to 22 and up to four replacements (steps 2 and 3 as well for n up to 11) and 408 lists with n up to 17 and up to six replacements, with no failure of (a) to (d), and the three named examples reproduce. Inserted speeds of a matched list cannot collide and each insertion determines its hole and multiplier, because l(n-d) lies in (ln-n/2, ln), so the cases of colliding insertions or several candidate partners do not arise.

## THM_S9_ZERO_LENGTH_MATCHED
Passed after corrections (every step rebuilt).
The matching proof was read in full under the imported hypothesis of zero strict length in place of 'no closed safe point': each inequality only needs the tested intervals to be covered by strict hits up to a null set, which zero length gives. The compactness step is sound: a failure for every alpha gives a sequence with k=o(n), and the proof treats k at most n^(2/3) and larger k separately; one sentence that named only one of the two alternatives was corrected. The card now lists the equality-set theorem it uses for its last sentence, and its source and the blueprint now say that the conclusion already follows from THM_QUADRATIC_ISOLATION with the equality clause of THM_REPLACEMENT_RIGIDITY, with a stronger bound on k.
Card fields corrected: conclusion, source.
Dependencies added: THM_S9_MATCHED_EQUALITY_SET.
Proof corrected in blueprint.md: The negation of Step 6 has two alternatives. matching.md handles both (§5 for k≤n^(2/3), §§6–7 for larger k), but the sentence named only one.
Proof corrected in blueprint.md: The novelty claim was wrong; both conclusions of Step 6 follow from two repository cards.

## THM_S9_PREFIX_EQUALITY
Passed as written (every step rebuilt).
The three parts fit: the recovery theorem is applied with epsilon equal to the alpha of the matching theorem, exactly n-1 speeds satisfy its size bound, zero strict length equals zero closed length and so forces fewer than alpha n missing indices, the matching theorem then applies with the same step G, and part (d) of the equality-set theorem gives nonunit deficits and the exact safe set. All three cards used are listed as dependencies and none is unused.
