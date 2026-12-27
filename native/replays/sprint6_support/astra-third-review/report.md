# Review of the eight remaining one-unit triples

**Verdict.** Reject Step 5 of the frozen proof. The 24 stated exclusions survive with the replacement below. The original program passes its own replay but its intermediate inequality loses a factor on proper subcylinders. Four numerical costs change. At 12/5 for 123 and 345, simply correcting the accounting would leave no contradiction. An additional linear row repairs both. No counterexample to the theorem was found.

Reviewed SHA256 of `third/manifest.sha256` is `443d2b6700a193dbd1c4bdfc4bf13b5ef20ec1cf9a4b32634c795476e39138ba` at base `fd415a457ea57c60f2c91c7027577ad0768629b2`. This report addresses that version only. The frozen hashes and sparse weights are saved as `reviewed.sha256` and `frozen-certificate.json`. This is an external review, with no change to graph assurance.

## 1. Scope and inputs

Let C be 9/4, 7/3 or 12/5, Vₙ a set of positive integer speeds through ⌊Cn⌋ of size at most n+o(n), with circle measure of simultaneous distances **strictly greater** than 1/n tending to zero. Use any subsequential weak profile f, density for length times Haar, in Case 1 as defined in the frozen Step 1. Write A=1+C/3, I=(1,A), W=(A,2), c=C−A, d=min(C/3,3−C). Integrals of class means Hᵣ and deficits Dᵣ=1−Hᵣ carry weight 1/6. The unit mass U on W is at least 5(2−A)/36 by native Wave 80E Step 4. Its extension of THM_UNIT_MEAN uses a=2−A in (0,1/3), so 3(2−a)/2>C, 4−5a>C and 2a<1−a. The verifier checks the final fortieth-power inequality at all three heights.

For S in 012,045,013,035,123,345,134,235 let E be mass on I outside S. Sections 2–5 first take E=0. Section 6 gives a direct uniform estimate E≥1/58968. This concerns actual profiles of arbitrary conductor, not either finite family, exact clearance or arbitrary C in an interval.

## 2. Frames and averaging

Native BARRIER_W58A_TRIPLES is stated only through 9/4. Its classification is unnecessary. Here is the construction at all three heights. THM_ALL_RAYS Steps 8–9 apply with denominator y and shear −s to columns (x,r),(y,−s), yr+xs=1. The sum of individual occupancies is ≥1, since a ray's fused activation is bounded by the sum on its multiples by the finite union bound and the measure change in §3. Strict cells suffice, including a fixed shear in a cell. Pure rows use denominator x<1 and shear zero. Only multiples of x through C occur, and at x>1/2 there are at most four. For projection to the x mark the primitive completion has positive conditional measure almost surely, since the expected sum of 1/p over primes dividing that mark is finite.

* In M of frozen Step 3, r₀=(1+x)/(y+2x), s₀=2r₀−1 have 2/3<r₀<1 and r₀+s₀>1 from x+2y<3. Increase r slightly, **recomputing s** to keep the determinant. In X the segment in the draft is entirely on 2r−s=1. After reaching determinant one, increase r and decrease s by y/x times that increment. This keeps r>3/4 and s>1/2. In either case opposite coefficients miss vertically, two x with at most one y miss vertically, 2y misses by height in M or vertically in X, and x+2y>C. Only x,y,x+y remain.
* In Q the vertical bound allows just first coefficients 0,±1. The horizontal exclusions q+x,2q−x,2q>C give exactly x,q,q−x. In D2, (1−x)/(y−x) lies strictly between 1/3 and 1/2. Taking r just below it gives 1/2<s<1 and r+s>1. Opposite coefficients miss vertically and x+y>C leaves only x,2x,y.
* For fixed primitive classes mod 6 the low-prime lifts are independent Haar in their classes. At p≥5 the three distinct kernel lines, each of probability 1/p, and the other p−2 lines with remaining mass shared equally give Haar marginals for x,y,y±x by scaling and Haar lifting. The exact local chi-square divergence simplifies to 1/((p−1)(p−2)). The density martingale is L² bounded, hence the product law is absolutely continuous. Thus the sum rows hold for class means. No independence of selection bits is needed. D2 retains the true conditional doubled value, which vanishes if 2r mod 6 is absent on I.
* The integrated line restrictions survive null sets. Contract a closed admissible segment toward a strict point, translate by arbitrarily small good offsets by Fubini, then use continuity in L¹ under affine changes with nonzero limiting slope for **each** label. This applies also to the extra rows in §§4,6. The verifier checks nonempty interiors and 377 distinct strict lattice witnesses by inverting the basis to bound all integer coefficients.

## 3. Failure and replacement of the charging argument

For a class r and interval J, the image of dx du on J × (r+6Ẑ) under (x,u)↦(mx,mu) is **exactly** dy dv restricted to mJ × (mr+6mẐ). Real expansion m cancels the subgroup index. The frozen Step 5 instead charges (1/m) times the integral on the whole class mr mod 6. For m=2, r=2, f(y,v)=1[v≡4 mod 12] on 2J, the ray average is 1 and H₄=1/2. This disproves that change of variables even for a bit. It is a local counterexample, not a candidate actual Case 1 profile.

For x<c take M with y just above C/2, possible since c+C≤3 and c+C/2≤A. For c<x<C/3 take Q with max(1+x,C−x)<q<A, valid since 2+x>C. For c<x<d also use D2 with C−x<y<min(A,3−2x), where 2x∈I. This last interval is empty at 12/5. If some primitive partner puts both other labels outside S in I, the deficit vanishes. Enumerating b mod 6 with gcd(r,b,6)=1 gives the following survivors. Reflect all classes for the other four S.

| S | M or Q alone | Q and D2 |
|---|---|---|
|012|3|3|
|013|2,4|none|
|123|2,3,4|4|
|134|2,4|2|

Reserve all surviving deficits below 1/2 for the dual. At 12/5 also reserve 2,4 on (1/2,2/3) for 013 and on (3/5,2/3) for 123. Let L be reserved deficit mass and F the mass on I in the odd classes of S. Charge all other surviving deficits below 1 by their pure images with m≥2, except for the replacement in §4. Count **one** on each eligible image, plus one on each region reserved for F or U. Integrate the positive excess over one as loss, using f≤1. Ignore images outside S in I for now. The exact partition uses output marks modulo lcm(12,18,24)=72, with m|v and source class (v/m) mod 6, and every transformed interval endpoint. No mark homogeneity is assumed. Including any box cost in loss, mass ≤1 now yields L−F≥U−loss.

For 123/345 at 7/3 the actual pure-image excess is 1/36. It consists of 1/108 against F, 1/81 on W, and an omitted collision of 1/162 on (2,20/9). The fourth image of class 3 has v≡12 mod 24, meeting the third images of 2,4 at v≡6 or 12 mod 18, combined density 1/36. At 12/5 the same collision on (2,12/5) costs 1/90. The third image of class 3 against F costs 1/60, the source length 1/10 times 1/6. Thus the unmodified image excess is 1/36 there too, equal to the unit floor. These are excesses for the specified charge lists, not lower bounds on the best possible losses. All other 20 frozen totals are recovered with the correct subcylinders.

## 4. A replacement at 12/5 for 123 and 345

Remove **all** pure charges for r=3 on (1/2,3/5). Use b=2 for 123 or b=4 for 345. The pair is primitive and 3+b is outside S. The closed M line y=(3−x)/2 has y∈(6/5,5/4) and x+y∈(7/4,9/5). Use half the integrated row D₃(x)≤H_b(y) and half the box D₃≤1. The slope −1/2 spends precisely the full class b on (6/5,5/4). Only doubles could already reach it. Their sources in (3/5,5/8) are either reserved (2,4) or full (1,5). The box costs 1/120. No excess remains, verified on the same output partition. This gives threshold 7 against upper bound 4.

## 5. Independent dual reconstruction

No draft code is imported. Generate the deficit bins of width 1/N from the reserve rule, and the odd S occupancy bins of width 1/(2N) fully in I. With t∈(0,1) take x=(i+t)/N. For an occupancy bin w use partner (w+1−t)/(2N) in M/X and (w+t)/(2N) in Q. Test both endpoints against the same closed region, then enumerate all primitive b. Keep each surviving occupancy at its actual bin, including that of the sum or difference. Dropping the nonnegative occupancy tail gives 2ΣD−ΣH≥12N(U−loss).

Both reconstructions pass the native exact dual checker. First, summing the supplied 654 weighted rows rebuilt from 7,840 rows and paying coefficient shortfalls by unit boxes recovers every frozen **upper bound**. Second, independently keep only rows D≤H, and match two copies of each D to distinct H bins by augmenting paths. Each unmatched copy costs one. This gives the same bounds with 640 unit weights, without any two-occupancy row. The table gives N, corrected loss, and upper bound versus required lower bound using the unit floor. Each entry covers both signs.

|S|9/4|7/3|12/5|
|---|---|---|---|
|012,045|8, 0, 0 < 10/3|12, 0, 0 < 40/9|10, 0, 0 < 10/3|
|013,035|8, 0, 0 < 10/3|12, 1/81, 0 < 8/3|15, 0, 4 < 5|
|123,345|8, 1/72, 0 < 2|12, 1/36, 0 < 4/9|30, 1/120, 4 < 7|
|134,235|8, 1/72, 0 < 2|12, 1/81, 0 < 8/3|10, 1/45, 0 < 2/3|

## 6. Uniformity and overlap with earlier results

Native THM_HIDDEN_HOLES Step 2 gives the needed compactness through 5/2. A diagonal at fixed C keeps the height and grid separation, and interval-cylinder masses are continuous. There is also a direct quantitative check. Allow E>0 and repeat exactly the same choices of rows.

1. Each formerly killed class costs at most (4+8+2)E. On (0,c) take M with y=(3−x)/2. On (c,C/3) take Q with q=(A+max(1+x,C−x))/2, split at (C−1)/2. Every discarded middle projection has absolute slope ≥1/2, so each term costs ≤2E on each piece by change of variable. For kills using D2 on (c,d) take y=C−x. The partner costs ≤E, as does the doubled subcylinder by §3. Total over six classes ≤84E.
2. Ignored pure images cost ≤3E by injectivity separately for each multiplier. The ignored sum in the extra half-row of §4 costs ≤E by its slope 1/2 and coefficient 1/2.
3. Each singleton matching edge now has one additional term from outside S. In mass units it is the mean of a full discarded bin divided by 12N, at most E. There are at most 94 edges per case.

Consequently U−loss−upper/(12N)≤(84+3+1+94)E. The smallest left side using the unit floor is 1/324. This proves the stated bound without relying on closure of the Case 1 condition.

There are **12** one-unit triples. Wave 80E Steps 5–6 exclude 014,025,124,245 and the unit-free 023,034. The eight reviewed here are the remaining one-unit triples. Native middle-mass floors and Sprint 5 exterior/middle's pair theorem alone do not exclude them. Sprint 5 differences Step 1 at fixed P=3 excludes 024,234 only at 9/4 in this comparison, since its odd test set uses both unit classes and lies inside I. Its filter condition at 3 requires all units. Therefore “only four remain” from the cited inputs is restricted to 9/4 and conditional on that draft. At the two higher heights those inputs alone leave six. The parallel Sprint 6 units statement would subsume all eight at 9/4, and mixed would cover 012,045 also at 7/3. Neither is an input here. This review gives no general mixed-support or stability theorem.

## Reproduction

Run `sh native/replays/sprint6_support/reproduce.sh` from the repository root to check the corrected certificate.
