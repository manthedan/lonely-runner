# Check before import: sprint9_first_modulus

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_S9_FIRST_BELOW_HALF
Passed after corrections (every step rebuilt).
The asymptotic reduction was rebuilt from the definitions without relying on the notes that the copied files point to: clearing of the grid on all lifts, the count of admissible bases, the O_D(k/(n·φ(d)/d)) bound for non-central hits with the order of choices (D, then c_D, then n), the passage from central hits to a pattern, and the matching race for L coprime to D. One case was missing and is now written out (an exception with a large multiplier on a row sharing a factor with its order has no central hit and is dropped). The finite part was redone with an independent program: forcing settles 9778 moduli, the price test 220 and the row-dependent prices the remaining six (4620, 5460, 7140, 7980, 9240, 9660), so 2B_D≥D for all D≤10004; the price table was checked by hand and the 10005 pattern recounted (996010144915274731984733 pairs for 10^24 rows). The remark that a larger constant fails at D=2 rests on a note outside the package and was removed from the card.
Card fields corrected: conclusion.
Proof corrected in blueprint.md: The replacement pair (d,h) is a legal pair only when gcd(d,h)=1; the other case was not treated.
Proof corrected in orders.md: gcd(d,h)=1 was asserted without reason; it holds exactly when a central hit at d is possible.
Proof corrected in blueprint.md: The D=2 obstruction rests on a sprint note that is not in the package, so it cannot be stated as proved.
