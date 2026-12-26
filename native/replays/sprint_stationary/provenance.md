# How the two-band proof relates to the existing project

This note records a prior implication pointed out in the independent review of the period corollary. The elementary proof in this folder avoids the two existing profinite theorems below. No priority is claimed for the resulting exclusion.

**Step 1 [two-band implication].** Use the contradiction setup in elementary.md through Step 2, with odd occupancy u≤1/3 and occupancy t on multiples of four at most 7/9−u. Extract a weak profinite-real profile f of the selected speeds. At primitive pairs (h,q) in the upper rectangle restricted to odd h and 4|q, simultaneous absence of h,q,q−h occurs o(n²) times. Indeed for absent q the row has precisely these three labels, and inversion is injective.

**Step 2 [base results].** Apply THM_ALL_RAYS Step 1 to the absence indicators and the three forms h,q,q−h, which are primitive with pairwise determinant ±1. On almost every corresponding real and primitive profinite input, one limiting occupancy is one or their sum is at least two. Fix the real positions x=h/n, Q=q/n and 2-adic labels y,z respectively. All permitted 2-adic pairs are primitive there. On the odd factors the hypothesis of THM_ODD_TRIPLES Step 1 holds by Fubini.
Write A(x,y) for the mean over odd prime coordinates. Put E=A(Q,z), W=A(x,y)+A(Q−x,z−y). The resulting sum of three means plus their maximum is ≥2. Hence
    2≤E+W+max(E,W).

**Step 3 [averaging].** For almost every fixed Q,z, averaging W over x∈J and odd y gives at most 2u+1/160. The reflection preserves the odd conditional measure and adds a real strip of length at most 1/400. Approach the essential infimum of W in the last inequality. Since its right side is increasing and continuous in W,
    E≥min(1−u−1/320, 2−4u−1/80)>7/9−u.
The last comparison uses u≤1/3. Averaging over the upper rectangle gives t>7/9−u, impossible. The six-step elementary argument gives the same conclusion using only counts of shared prime factors.

**Step 4 [actual time].** The actual-time periodic statement also has a separate route via THM_W60A_PRODUCTS or its extension THM_W80E_EXTERIOR_12_5. After translation a repeated input with sublinear period and o(n) changes has a weak profile F independent of the real coordinate, by intersecting with each fixed residue class. The existing exterior sign applies for a unit mark s on even t at 2(C−2)<x<C/2. In this interval it gives
    F(t)F(s−t) − (1−F(t/2))(1−F(s−t/2)) ≥ 0.
Conditionally on even t, the first product has its unconditional mean by the involution t↦s−t swapping parities. Also t/2 is Haar. The mean difference is 2∫F−1≤2/C−1<0. This explains why the arbitrary-height exceptions and strict margin are applications rather than a claim of priority. The version in periods.md needs only the ordinary bands after translation.
