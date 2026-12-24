# Wave 68A results

**At N = 13, unrestricted rank one cannot force 13 hits.** The point in Step 4 has mass 12.
It survives every first-round Chvátal–Gomory cut, including cuts with repeated coefficients.
The audited integral optimum is 13, so the objective requires at least two rounds.

The proof removes the exceptional pair by joining rows through opposite ends. On the resulting
system a weight deficit bounds both the right-hand side and the total weight of speeds outside
a union of cheap rows. For k = 2, 3, 4, 5 the search visits 785, 77056, 3371442 and 6256928
capacity nodes respectively. At k = 5, 19 leaves require explicit fractional covers.
The exact first-closure minimum at 13 remains open.

At N = 2, 3, 4 the first closure has minimum N. At N = 5, 6, 7 the lower certificates give
25/6, 361/72 and 517/86 respectively, each strictly above N−1.

**Asymptotically the first closure forces at least (12008071/16000000)N − o(N).**
A single packing uses 326 ordinary templates and 16 five-cycle templates. Rounding each
five-cycle from 5/2 to 3 takes this packing across 3N/4. That benchmark is not assumed to be
a fractional ceiling. This lower bound does not reach 79N/84, the prior pitch-two upper bound.

A separate comparison shows that the five-cycle cuts give a **linear advantage over all
pitch-two cuts** when minimizing mass on a specified subset of speeds. The advantage is
at least N/172800 − o(N). The comparison for total mass remains open.

Both results are AUDITED. Run `python3 -OB verify.py` and `sha256sum -c manifest.sha256`
in this directory. The replay uses only the Python standard library.
