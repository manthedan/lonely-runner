# Check before import: sprint10_one_speed

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_S10_ONE_SPEED
Passed after corrections (the deciding steps rebuilt, the others sampled).
The card was compared word by word with the original argument and its review. Checked in full: the reduction to a uniform numerator, the three consequences (the bound P≤p+o(1), the vanishing gcd factor in the prime-product example, the union bound), and the use of THM_W72E_LIFT_UNIONS, of which only the unconditional density fact D([B,2B)∩ℤ)→0 (its Step 5) is needed and whose speed hypotheses play no role. The Fourier and mesh steps were read with the review and sampled. The outside GitHub repository is cited by plain name and link with no @ sign; the blueprint and the card source now say that only the Kloosterman bound comes from it.
Card fields corrected: source.
Proof corrected in blueprint.md: methods.md and review.md cite the outside repository, but the blueprint, which is the public statement of the proof, did not say which step comes from it and which steps are new.

## BARRIER_S10_SCALED_GRID_PAIRS
Passed after corrections (every step rebuilt).
Full audit, since no sprint reviewer covered it: the three identities and the spacing argument were rederived, and the counts recomputed with independent code. For N=6, 8, 10, 12 an exact sweep over all interval endpoints of the actual race confirms the single-speed rate 2/N, the pair formula and the product formula for the safe length (also against the project oracle at N=6, 8). For N up to 2·10⁶ the pair count minus (2/ζ(2))·log N stays near −1.962, while the safe length stays near 0.153: both halves of the claim hold. Corrected: the card wrote the exact identities also for L=N⁴, where they hold only up to a factor 1+O(N^{−2}) (checked exactly at N=6, 8, 10).
Card fields corrected: conclusion.
