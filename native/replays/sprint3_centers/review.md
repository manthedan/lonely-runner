# Check before import: sprint3_centers

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_SPRINT3_CENTER_PACKING
Passed as written (the deciding steps rebuilt, the others sampled).
Checked the card against Step 2, the terminal rows and the bound e≥(1−s)·99/200, the three center row lists in both families, the pairing bound |A|+|C|≤n/3+o(n), and the logic of the final contradiction between the iterated capacity bound and Step 4. The interval certificate of Steps 12–13 was not re-derived by hand; the replay reproduces its recorded output and the earlier review recomputed it independently.

## THM_SPRINT3_CENTER_CLEARANCE
Passed as written (the deciding steps rebuilt, the others sampled).
Re-derived Steps 14–15: |V∖F|≤|A|+o(n), the dichotomy between candidates with δn/3 clear terminal trials and linearly many rich low labels (with the subsequence argument made explicit), the bounded multiplicity of indices, and both measure branches with b=6n and b=|Y|.
