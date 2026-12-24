# Wave 68E — What strict failure forces near 2n

All four results are **AUDITED**. Neither parent bridge is fully resolved. Here n=k+1 is the target denominator and N is the smooth seed length.

## An individual missing order

Wave 9B permits o(n) exceptional orders, enough to include every prime in a fixed interval near 2n. **THM_W68E_THICK_ESCAPE** extracts a consequence of a single exception. Under strict failure, take a bounded normalized sublist U with small miss measure. If an integer q close to 2n with φ(q)/q close to one divides no member of U, then at least dn different unit fractions of denominator q have one-sided intervals of length d/(nq) clearing U. Here d>0 depends only on the height factor. The proof uses the Wave 10A correction for coinciding positive multiples. Strict failure enters when the grid alternative is excluded by quadratic isolation and replacement rigidity.

## Affine grids

**THM_W68E_STRICT_GRIDS** proves Ω(n/log n) for arbitrary positive real dilates of [n], [2n] and even [(2+δ/2)n] under the localization in Step 8. This includes all sets of fixed linear height after integer scaling, with a small positive fraction of unrestricted outliers. The cover itself can choose scales independently. With g=1 and a majority in [Cn] bounded away from half, nearly half the speeds can instead be arbitrarily high above n log⁸(2n). A variance estimate after averaging over lifts and short intervals bounds how many of the missing orders they can repair.

There is also a statement for **every** strictly failing V. For each scale supplying integer speeds, take its reduced numerator u. For every pair require max(u,u′)/gcd(u,u′) to be at most a fixed D or greater than n^(A+11), where A is the polynomial majority exponent. Even arbitrarily many such [2n] grids leave Ω(n/log n) speeds outside their union. Allowing boundedly many arbitrary extra points per grid therefore still requires Ω(n/log n) grids. Intermediate ratios without localization and unrestricted real translations remain open.

## Smooth cores

**THM_W68E_SEED_COST** excludes strict failure for all sufficiently large k with N≤(2+ε)n, even with simultaneous edits to every core and no local coverage condition. At height 20k a forced multiple of q>2n has multiplier at most nine. Thus every required q just above 2n, coprime to 210, must occur as a core itself. There are linearly many of them.

For larger seeds strict failure needs at least (4157/121275+ξ)n changed cores for some absolute ξ>0. This counts changes from the full seed G[N], including deleted cores. Wave 67E counts hole cores against G[k]. The coefficient 4157/121275 is sharp for the size and budget calculation at N=2n alone. No strict counterexample is claimed. When N≥20k the budgets permit every k-set in the height range.

**THM_W68E_DENSE_REPLAY** proves passage for 15≤k≤45, every N≥k and all four original seed steps when core 1 stays fixed. Every other core has arbitrary choices within its budget. Of 3060 parameter triples with at most k fixed speeds, 160 violate height, one has an immediate empty clause and the remaining 2899 are excluded by search.

Run `python3 -OB verify.py` and `sha256sum -c manifest.sha256` here. The verifier checks the finite theorem, exact arithmetic examples and constants. The asymptotic proofs are in the numbered blueprint.
