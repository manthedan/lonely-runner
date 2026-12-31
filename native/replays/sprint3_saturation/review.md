# Check before import: sprint3_saturation

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_SPRINT3_INTEGRAL_PROGRESSIONS
Passed as written (the deciding steps rebuilt, the others sampled).
Steps 1 and 3–8 were reconstructed by hand: the seven-label ordinary row, its clipping at height 3n, disjointness of the embedded blocks across starts, recovery of the index, and both numerical margins over 5/12. The two finite transversal numbers (13 and 8, or 9 without the upper labels) were replayed with the package verifier against the current repository and agree with the recorded output and with an independent solver from the sprint review. No correction was needed.

## THM_SPRINT3_SATURATION_DEFICIT
Passed after corrections (the deciding steps rebuilt, the others sampled).
Steps 9–13 were reconstructed by hand, including the chain count 3/4−2κ/3, the full-prefix contradiction with the block theorem, the T≥n/2 count for shorter prefixes, and the endpoint κ=3/8 with either P1 or third shifts. The last two sentences of the card were reworded so that the height ⌊9n/4⌋ and the o(n²) bound on third-shift misses are stated where they are used; the vacant-residue argument of Step 13 has no content at height 3n. One sentence of Step 12 was made exact about a boundary strip of o(n) labels.
Card fields corrected: conclusion.
Proof corrected in blueprint.md: q=v+x lies in the terminal range (2n−x,2n) only for v>2n−2x; the omitted strip is o(n) and is absorbed in the exceptions.
