# Wave 66B results

**The sharp rank of inclusion-minimal blockers is 3C−2.** The proposed 2C−1 bound fails for every C once N≥8C. At C=3, N=13 the time 3/104 gives the minimal edge {1,2,33,34,35,36,37}. The full clutter has 195 edges, including 19 larger than five. Steps 3–7 give the lattice bound, a family attaining it and the disjoint windows forced when the first C−1 speeds are omitted.

| C | N checked | Cap used for the integral lower bound | Full and capped τ |
|---|---|---|---|
| 3 | 2–30 | 5 | N |
| 4 | 2–17 | 7 | N |

At C=3, N=13 both LP optima are **10469/1019**, below 12. The verifier checks matching rational cover and packing certificates. The classification of edges of size at most C also gives a linear deficit in the fractional bound for every fixed C.

**Stability remains open.** Count missed threshold occurrences of size at most 3C−2, with multiplicities. Zero misses characterize exact transversals. For fixed C, o(N²) misses characterize vanishing miss measure. The latter equivalence gives a discrete version of the stability question required for the small-doubling reduction. Neither the progression conclusion nor the universal integral bound follows from the finite checks.

The proof and barrier are audited. Run `python3 -OB verify.py` with Python 3.10+ from this directory. It uses only the standard library. Check the five payloads with `sha256sum -c manifest.sha256`.
