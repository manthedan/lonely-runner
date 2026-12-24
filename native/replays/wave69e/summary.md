# Wave 69E results

Three theorems are **AUDITED**. Both unrestricted questions remain open.

## Intermediate scales

**THM_W69E_PRIME_ROWS** estimates the hit count of any subset of a second grid after averaging over lifts and a box of width proportional to 1/n² in the first grid's coordinate. At prime fractions with denominator between 2n and 3n the normalized mean absolute deviation is O(H^(−1/100)), where H is the larger reduced ratio component. This tends to zero for arbitrarily slow divergence of H.

The proof removes centers with high multiplicity before bounding a second moment. Direct spacing loses a logarithm on primes. At smaller H the inverse numerator turns the truncated square into products of two functions of linear forms. A truncated Ramanujan sum transfers this test to ordinary denominators. The classical estimates in Step 10 are [Vaughan’s prime sum bound](https://tigerweb.towson.edu/akumchev/a23.pdf#page=4) and [Siegel–Walfisz](https://warwick.ac.uk/fac/sci/maths/people/staff/harper/elementarymethodsnotes2.pdf#page=11).

**THM_W69E_INTERMEDIATE** applies to any fixed number J of arbitrary [2n] dilates, including [n] dilates by enlargement. It also allows arbitrarily many grids if each reduced step numerator has at most J neighbors within ratio height n^(A₀+3), including itself. Here A₀≥200 is a fixed polynomial majority exponent. Strict failure forces Ω_J(n/log n) speeds outside this family. If only a sufficiently small fraction lie outside, covering those exceptions alone requires Ω_J(n/log n) more grids with unrestricted scales.

The initial family needs no specified majority grid or scale gap between its J neighbors. Step 17 gives a further version with a majority on boundedly many grids and summable contributions from distant scales. The proof does not control an unbounded collection of nearby scales in general.

## Long seeds

**THM_W69E_CORE_IDEALS** gives passage for all sufficiently large k=n−1 through height 20k with seed length k≤N≤4n and G in {2,4,6,12}. Keep the seed's upper bound on the number of speeds in each core after removing primes 2,3,5,7. Two further conditions apply.

- In all but at most ηn cores for a sufficiently small absolute η>0, whenever Gct occurs, so does Gcd for each divisor d of the smooth index t. This permits edits in every core and incomparable indices in the same core.
- Of the insertions outside G[k], at most one in a thousand may be outside the multiples of G. This is automatic for replacements staying in G multiples.

An absent index rules out all its smooth multiples in a divisor-closed core. Covering their zero residues from another such core requires a multiplier at least eleven and enough slots for the smooth divisors there. A displacement of 1/(11n) in the numerator then gives a simultaneous unit count at G=2. Speeds outside G multiples can also cover an order with no exact multiple, so Step 20 charges those orders separately. The proof allows all cooperating speeds in the unit counts. It leaves arbitrary edits and unrestricted longer seeds unresolved.

## Replay

Run `python3 -OB verify.py` and `sha256sum -c manifest.sha256` in this directory. The exact sweep prices 5,050 intervals, with a final bound of 874179/875000 on the proportion of holes that can be paid for under strict failure. The other tests check finite instances of projected centers, box averages and unit counts. The asymptotic proofs are in the blueprint. Shared oracle controls run when oracle.py is available in the repository or on PYTHONPATH.
