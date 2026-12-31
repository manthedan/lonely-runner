# Check before import: sprint3_other_half

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_SPRINT3_OTHER_HALF_PACKING
Passed as written (every step rebuilt).
Full audit. Reconstructed every row list in both conventions, the range and residue separation in the cases 4|y and y≡2 mod 4, the joint coprimality count, formula (1), the chain capacity 5/24, inequality (2) and the contradiction. An independent brute-force program built the packings for 3,797 triples (n,y,x) with n between 16 and 305, compared every row with the definition in both conventions and checked disjointness; it also confirmed the collision at n=16 when the mod-8 exception is dropped. The bound E(X−1)<2/25 and the maximum −47/10500 at u=5/24 were recomputed exactly. No correction was needed.

## THM_SPRINT3_OTHER_HALF_CLEAR
Passed as written (every step rebuilt).
Full audit of Steps 11–12. Re-derived the budget of selected high labels outside the multiples of four (at most |A|+o(n)), the count n/20000 of clear rows after removing up to n/50000 labels, the dichotomy that gives k≫r rich labels, the recovery of the low label from an index in each convention, and the arc argument with margin j/(3n²), radius j/(20n³) and at most 2k fractions per j. No correction was needed.
