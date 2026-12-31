# Check before import: sprint5_descent

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_S5_HEIGHT_DESCENT
Passed after corrections (every step rebuilt).
All ten steps were reconstructed by hand, including the reused steps of the two trace proofs on the core interval (C−2,4−C): for every row used (the order k near 2n, the jump rows k−s, the seed rows, the even and 2 mod 4 orders below n, the three-indicator row q=k−(x−y), and the terminal even rows) every further speed congruent to 0 or ±h modulo the order was compared with the cap ⌊Cn⌋. The limit 8/3 enters exactly three times, each as 3(C−2)<2: the seed interval (1+a/2,2−a) is nonempty, 2y and 4y fall on the right sides of 2−a and C for y near 2n/3, and q/2>an with 2q>Cn in the terminal rows. The strip claim (averaging over linearly many missing rows before one is chosen) and the descent with the fixed supremum T are correct as written. One wording point was fixed: b must also be small against the margins that Steps 4–5 name. The package replay passes.
Proof corrected in blueprint.md: Step 4 later says 'for small b' (2q−x>Cn, q±x inside the empty region), so b is not determined by a alone. Order of choices made explicit; no change to the argument.
