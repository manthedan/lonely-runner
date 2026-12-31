# Check before import: sprint3_half

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_SPRINT3_HALF_PACKING
Passed as written (the deciding steps rebuilt, the others sampled).
Checked the row rules, the replacement of one reference row by two, the residue separation of all labels above 2n, the gain formula (1) and the root count leading to inequality (2); the same geometry was tested independently by brute force in the other-half audit. The chord bound and the maximum −8/1755 were taken from the replay and the earlier review. The card asks for S free of pairs although the proof only needs A free of them, and states 10⁻⁵n where the proof gives n/10000; both are weaker than what is proved.
Contained in the audited THM_SPRINT3_OTHER_HALF_PACKING, so the card is marked superseded.

## THM_SPRINT3_HALF_CLEAR
Passed as written (the deciding steps rebuilt, the others sampled).
Re-derived the budget |V∖forbidden|≤|A|+o(n), the surplus arithmetic after the two deletions, the dichotomy between rich candidates and rich odd labels, the recovery of the low label from each index, and the measure bound M²/(40kn³).
Contained in the audited THM_SPRINT3_OTHER_HALF_CLEAR, so the card is marked superseded.

## THM_SPRINT3_DOUBLE_SELECTION
Passed after corrections (every step rebuilt).
Full audit of Step 11 including the relaxed case added after the sprint review. Reconstructed the budget: selected speeds above n outside the multiples of eight number at most |A|+#{b∈B: b≡2 mod 4}+o(n), and this is at most C(n)+o(n) by the pairs {4^j w, 2·4^j w}; that is the only input the near-quarter proof needs, so its Steps 3–9 apply although its own exceptional count d need not be o(n). The deficit from n/3 then follows from the linearly many pairs {u,2u} with both members selected. The card's undefined term 'failed pairs' was replaced by the condition the proof uses, and the near-quarter window theorem was added as a dependency because its proof steps are rerun with the new budget.
Card fields corrected: hypotheses.
Dependencies added: THM_SPRINT3_EIGHT_WINDOW.
Proof corrected in blueprint.md: 'Failed pair' was never defined; this is the meaning the budget argument uses.
