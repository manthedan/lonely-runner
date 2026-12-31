# Check before import: sprint3_spacing

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_SPRINT3_VARIABLE_RESIDUES
Passed as written (the deciding steps rebuilt, the others sampled).
Steps 3-8 were checked at partial depth: the uniform quarter coefficient for small odd x, the eight-phase averaging and the step giving the 1000/999 packing were read against the card, and the package's exact replay (path masks, 1152 short joins, 56187 rows with changing residues) was rerun and matches. The proof uses the centers and the density argument of the stripes package directly, so that card is added as a dependency.
Dependencies added: THM_SPRINT3_STRIPES_PACKING.

## THM_SPRINT3_DIRECTIONAL_PAIRS
Passed as written (the deciding steps rebuilt, the others sampled).
Steps 9-11, which yield the conclusion, were reconstructed in full: the diagonal choice of constants, the block choice of the forbidden class with at most n/sqrt(i) uncovered doubles, the count of at most k+o(n) selected speeds outside the doubles, and the pigeonhole and disjoint-pair selection. Steps 1-8 were sampled. The vanishing-measure alternative rests on Step 5 of the second sprint's mixed proof, so that card is added as a dependency.
Dependencies added: THM_SPRINT2_BOTH_PARITIES.

## THM_SPRINT3_PROFILE_OVERLAP
Passed as written (every step rebuilt).
Full audit of Steps 12-13, which had no earlier review. The count was redone by hand: with d=m at most 2CmK pairs cross a bin boundary, the remaining pairs agree in every input and differ modulo four, and each y lies in at most two pairs, which gives cn/4 errors. For the limit statement the matching of size cn/3, the closeness of the two records on each edge and the preservation of domination under weak limits were checked. The boundary and matching counts were also tested on 20000 random integer cases.

## THM_SPRINT3_REPLACING_SPEEDS
Passed after corrections (every step rebuilt).
Full audit of Steps 14-15, which had no earlier review. The multiplicity bound was rederived: a row through v=2y has v=h+ix, any other label w gives x from w-v or w-2v, and three choices would force v≤n. An independent exact enumeration of all 11788 rows for 3≤n≤56 (not only the safe ones) found at most two x per pair (v,w) except w=2v, where up to 14 occur, as the proof says. The card now defines the height, the quantifiers of the constants and the threshold 1/n; the proof also uses the safety step of the incidence package and the row lists of the stripes package directly, so both cards are added as dependencies.
Card fields corrected: conclusion.
Dependencies added: THM_SPRINT3_RESTORING_DOUBLES, THM_SPRINT3_STRIPES_PACKING.
