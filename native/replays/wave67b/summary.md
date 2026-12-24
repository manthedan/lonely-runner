# Wave 67B results

At **C = 3, N = 13**, all valid nonnegative covering inequalities of pitch at most two give exactly **532767/49952**. The original LP gives 10469/1019. Both bounds round up to 11. The verifier checks all 70,192 distinct union/intersection pairs from intersection-irredundant families of at least three rows, with a matching dual on nine rows and 28 triples.

A **six-row obstruction** shows why higher pitch matters. On speeds {4,8,11,12,15,19,23,30,34,35,38} the fractional optimum is 11/5. One Chvátal–Gomory rounding forces three hits. Deleting any one row permits two. Every pitch-two optimum violates this cut, so unrestricted rank one is strictly stronger. Whether its value exceeds 12 remains open.

**The smallest support of a single valid inequality x(A) ≥ 13 has 34 speeds.** Exactly three supports work at that size. Their complements are {15,30,32,35}, {15,30,35,38} and {15,32,33,35}. On the first support an explicit family of 72 rows of size at most five forces 13 hits. Removing any one permits 12. This support threshold concerns one inequality. Combinations of smaller cuts might suffice.

For **all N at C = 3**, the proof classifies minimal blockers by four rays and 21 two-generator shapes. A finite partition of the real parameter domain proves exhaustiveness. A separate endpoint replay through N = 17 witnesses every type. The 25 Farey types form an exhaustive, potentially overlapping generator. At N=2, {1,2,3,5} admits both `20 30` at 1/8 and `11 12` at 3/8. The classification restricts short pitch-two obstructions to a single six-speed pattern outside the special pair for N ≥ 5. The resulting pitch-two relaxation costs at most 79N/84 + O(1). This is an upper bound on that method. The Wave 66B fractional estimate at C = 3 gives 43N/48 + O(1), so the argument assumes no 3N/4 ceiling.

Both results are AI-audited. The uniform integral bound and the almost-cover stability problem remain open. From this directory run `python3 -OB verify.py` and `sha256sum -c manifest.sha256`. The replay uses Python 3.10+ and only the standard library.
