# Five compulsory residue classes in the middle interval

External synthesis. This argument uses the corrected ordinary certificate. The original 1,906-leaf tree has no role in the implication.

## 1. Setting and conclusion

Let n tend to infinity, H=⌊9n/4⌋, V⊆{1,…,H}, |V|≤n+o(n). Assume o(n²) misses among the reduced b/q for 1≤q<n, n<q<2n, or H<q<3n. A hit means ‖vb/q‖≤1/n for some v∈V. Alternatively assume the circle measure of t with every ‖vt‖>1/n tends to zero. Define

    d_g = |V Δ g[1,n]|/n,   d = min(d_1,d_2),
    m_r = |{v∈V : n<v<7n/4, v≡r mod 6}|/n.

There is an absolute c>0 such that on every subsequence along which liminf d>0 we have liminf min_{1≤r≤5} m_r ≥ c. This is simultaneous for the same sets. Equivalently d→0 if and only if min_{1≤r≤5} m_r→0. In fact any individual odd residue can serve in that equivalence. For r=2 or 4 the equivalence for m_r→0 alone is with d_1→0. No conclusion about m_0 is used.

## 2. From measure to the finite hypothesis

For 0<η<1/2 remove denominators within ηn of n, 2n, 3n at cost O(ηn²+n). At each remaining miss the distance for every v is at least 1/n+η/(3n) by the integer mesh. Arcs of radius η/(20n²) about those reduced fractions are disjoint by spacing 1/(9n²), and remain strictly clear since v≤9n/4. First n→∞, then η↓0 proves the finite hypothesis. No first or third shifts enter this deduction.

## 3. The four bounds above the middle interval

On any extraction with liminf d>0 use [the finite unit estimate](../../blueprints/sprint6_floor.md) §§1–5, first family, C=9/4, a=1/4. Extract weak limits of the empirical measures of mass 1/n at each (v/n,v) on the real interval times the profinite integers. These limits are dominated by length times Haar probability. On each of the two intervals (14/8,15/8) and (15/8,16/8), in each class 1 and 5 modulo six, the **conditional** mean occupancy is at least 5/12. This follows by integrating first on the 2-adic and 3-adic unit classes and then in the real coordinate. Interval endpoints are null. In particular the union carries mass at least 4·(5/12)/48=5/144. Neither grid contains any of these labels, so liminf d≥5/144 by compactness on a subsequence minimizing d.

## 4. The corrected class-3 implication

Use [the replacement proof](astra-ordinarythree-review/report.md) §§1–7 with precisely the four bounds from §3. The step in its §2 that obtains those bounds for actual Case 1 is bypassed. Everything else takes only the reduced orders of §1. The two refinements 0 and 6 modulo 12 carry half the weight of an ordinary bin. In particular a pure test on x in the two affected eighths includes 4x and 5x whenever eligible. For a coprime pair with n≤y, 0<x, H<x+2y<3n the trial at order x+2y with inverse y costs only {x,y,x+y,2y} intersected with [1,H]. Use the linear coupling and one-sided boundary limits of §§3–5 there, followed by the graph bound of §6.

At zero middle class-3 mass the [1,559-leaf certificate](astra-ordinarythree-review/results.txt) gives at least 1152041666465/12000000000 for the objective 96 times total mass. This strictly exceeds 96. The compactness argument for a positive absolute bound needs only the four bounds, which are closed conditions on these weak limits. An explicit small positive bound is discussed separately in §7 of that review. No quantitative stability estimate is needed here.

## 5. Combining the five constraints

Under liminf d>0, [the unit-class argument](../../blueprints/sprint6_units.md) gives positive lower limits separately for r=1,5. [The even-class argument](../../blueprints/sprint6_asymmetric.md) requires only liminf d_1>0 and gives the same conclusion for 2,4. Use §4 for r=3. These lower bounds can all be made absolute. Otherwise pick one residue and for each j a sequence with that lower limit below 1/j. By §3 choose a term with n≥j, d≥5/288, m_r≤2/j, size excess ≤n/j and at most n²/j misses. This contradicts the corresponding positive lower limit on the diagonal. In particular the five conclusions need no simultaneous choices of optimizing pivots or auxiliary profiles.

If d fails to tend to zero, take a separated subsequence. If d tends to zero, on each n every odd m_r is at most d since both grids have zero upper odd mass. For r=2,4 use the stronger hypothesis of the even-class argument and m_r≤d_1. This proves all equivalences, also for sequences alternating between grids. The witness [1,n] is enough to rule out an unqualified positive lower bound.

## 6. Actual Case 1 and a separate three-height result

The definition of actual Case 1 is given in [the class-3 proof](../../blueprints/sprint6_mixed_third.md) §1. For such a limiting profile, native THM_W80E_UNIT_MEAN_EXT supplies the same unit bound in §3, hence separation along its defining extraction. An independent route uses [that proof](../../blueprints/sprint6_mixed_third.md) §§2 onward in place of §4. The only possible supports left by the five constraints are 12345 and 012345. Here a support means classes of positive mass inside (1,7/4). Neither mask is asserted realizable.

Separately, for C=9/4,7/3,12/5 in actual Case 1, [the corrected one-unit matching proof](astra-third-review/report.md) §§1–6 gives outside mass ≥1/58968 in (1,1+C/3) for each of the eight masks 012,045,013,035,123,345,134,235. It uses the actual (real position, residue) image of each multiplier and a replacement row for 123 and 345 at 12/5. The bound follows from 1/324 divided by 84+3+1+94. No finite-family conclusion at the other two heights is inferred from that calculation.
