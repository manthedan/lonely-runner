# Positive middle mass on class 3 alone

**1. Statement.** External draft on fd415a457ea57c60f2c91c7027577ad0768629b2.
Take sets of distinct positive integer speeds \(V_n\subset[1,\lfloor9n/4\rfloor]\), \(|V_n|\le n+o(n)\), such that the circle measure with every \(\|vt\|>1/n\) tends to zero. Let f be any subsequential weak density of \(n^{-1}\sum_{v\in V_n}\delta_{(v/n,v)}\) against length times profinite Haar probability, extended by zero. Thus \(0\le f\le1\), \(\int f\le1\). Case 1 means no profinite unit s makes
\[
 \sum_{j\in\mathbb Z}(f(x+2j,r+js)+f(-x-2j,-r-js))=1
\]
almost everywhere. Then in Case 1 there exists an absolute \(\delta>0\) with
\[
 \int_{1<x<7/4,\ r\equiv3\bmod6} f(x,r)\,dx\,dr\ge\delta .
\]
This excludes all supports inside 01245, including both four-class supports in the companion mixed argument at this height. No hypothesis on the even classes or on the conductor is needed.

**2. Reduction and variables.** Assume class 3 vanishes in \(I=(1,7/4)\). THM_W80E_UNIT_MEAN_EXT, wave80e Step 4, gives mean at least \(5/12\) for each class 1,5 at almost every real position in \((7/4,2)\) in Case 1. Only these lower bounds on the four corresponding bins are used below. The rest of the argument requires actual vanishing clear measure but does not require Case 1.

Use 18 equal bins \((i,i+1)/8\), with seven conditional occupancy means each. The indices 1 through 5 specify classes modulo 6. Indices 0 and 6 specify the two classes modulo 12 above class 0 modulo 6. Write \(F_{ir}\) for class means modulo 6, so \(F_{i0}=(Z_i+B_i)/2\) with \(Z_i,B_i\) the two refined variables in that order. The objective in rows.py is \(96\int f\), giving weight one to each refined variable and two to each other variable. The upper bound is 96. The distinction between \(Z_i,B_i\) is essential to the transport argument. They are reached by doubling *different* classes, yet every three-label test using class 0 holds with either lift separately.

**3. Frames [THM_ALL_RAYS Steps 8–9].** Use the labels with positive horizontal coordinate at most \(C=9/4\) and vertical coordinate of absolute value at most one. Each label takes the corresponding integer linear combination of the generating marks. At almost every strict input with primitive marks (no common prime), a ray is certain or total activation is at least two. Activation on a ray is at most the sum of its eligible label occupancies by the finite union bound and passage to weak limits. Multiplication of position and mark together by k preserves measure onto its image since real length expands by k and the subgroup has measure \(1/k\). Thus the sum of label occupancies is at least one. In a triple of single-label rays with one zero occupancy at least one other occupancy must equal one.

Use each of the following regions with strict inequalities in their interiors. All give exactly \(x,y,x+y\).

* T has \(x,y>0,\ 1<x+y<2,\ 2x+y>C,\ x+2y>C\). Use denominator \(x+y\) at zero shear with companion x. Only coefficients 0 and \(\pm1\) of x occur. The listed inequalities exclude the next lifts.
* M and X have \(0<x<1<y,\ x+y<C\). Use columns \((x,R),(y,-S)\) with \(yR+xS=1\), the cited shear with denominator y and parameter \(-S\). For M assume \(y>C/2,\ x+2y<3\). Take R just above \((1+x)/(y+2x)\), giving \(1/2<R<1,0<S<1,R+S>1,2R-S>1\). For X assume \(x+2y>C,\ 2x+3y<4\). When \(y>C/2\) this gives M since \(x+2y<(4+y)/2<3\). Otherwise interpolate from \((3/4+\epsilon,1/2+\epsilon)\) for small positive \(\epsilon\) towards \((1,1)\) until \(yR+xS=1\), giving the same inequalities and \(S>1/2\). In both cases opposite signs fail vertically, two y's alone exceed height or vertical range, \(x+2y>C\), and at least two x's with at most one y fail vertically.

All changes of basis in these triples are unimodular. The following two constructions handle radial rows.

* Pure \(x,\ldots,kx\) occurs for \(kx<C,\ C+kx<k+1\) by taking denominator \(\max(k,C+kx)<q<k+1\) at zero shear. Only coefficients through k of x occur and any nonzero coefficient of q is excluded. Alternatively denominator \(x<1\) at zero shear gives all positive multiples through C. Hence on \((0,3/8)\cup(3/4,1)\) use the pure pair. On \((3/8,3/4)\) use the pure triple, by the first construction below \(7/12\) and the second above \(7/12\). A mark almost surely has positive measure of primitive completions since \(\sum_{p\mid r}1/p\) is finite in expectation, so pure inequalities project to almost every mark.
* D2 gives exactly \(x,2x,y\) for \(1/2<x<3/4,\ C-x<y<3-2x\). In the M coordinates take R just below \((1-x)/(y-x)\). Then \(1/3<R<1/2,1/2<S<1,R+S>1\), and \(x+y>C\). Use its limiting segment \(y=C-x\) as justified in Step 5.

**4. Mark couplings [3].** These adapt Sprint 5 exterior/middle Steps 4–5. Fix residues \(r,s\) of x,y modulo six with \(\gcd(r,s,6)=1\). For a triple take independent uniform lifts of these residues at 2 and 3. If a label has residue 0 we may instead fix its lift to 0 or 6 modulo 12, sampling a second label independently in its mod-6 class. The basis is unimodular. The remaining label has uniform lifts in its mod-6 class, since the second label retains all higher digits. Only one label can have class 0.

At each prime \(p\ge5\) give each of the three distinct projective kernels probability \(1/p\), sharing the remainder equally among the other lines. Choose a uniform nonzero vector on that line and independent Haar lifts. Each label is Haar by scaling and the prescribed kernel mass. This proves the linear inequality on the three conditional means after averaging. For D2 use a two-label coupling on x,y, taking independent lifts at 2 and 3 and, at \(p\ge5\), divisibility bits \(10,01,00\) with probabilities \(1/p,1/p,1-2/p\) followed by independent conditional Haar draws. Both product laws are primitive almost surely and absolutely continuous relative to Haar in the fixed classes. Indeed local total variations away from 2 and 3 are \(O(p^{-2})\) by comparing line or bit probabilities. Truncating to finitely many changed factors gives absolute continuity in the total variation limit.

When a triple loses class 3 inside I, apply the two-label coupling to the other two labels as basis. The killed label remains zero by absolute continuity. On centered functions the conditional expectation operator has norm at most \(1/4\). At 2 and 3 centered correlation is zero, while at each larger prime only the centered divisibility indicator contributes, with correlation \(-1/(p-1)\). Orthogonal tensor expansion gives the bound on finite products and density gives it on the full product. The two deficits have product zero by Step 3. With X,Y the occupancy means, their variances are at most the Bernoulli variances, giving
\[
 (1-X)(1-Y)\le\tfrac14\sqrt{X(1-X)Y(1-Y)},\qquad
 Y\ge\frac{16(1-X)}{1+15(1-X)}.
\]
The second inequality includes endpoints. On a full product of the surviving real bins the essential infimum of Y therefore satisfies the bound at the essential infimum of X. Consequently it holds on their bin means as well. This use of an entire rectangle avoids applying a nonlinear inequality to averages without justification.

**5. Linear rows [2–4].** In rows.py use coordinates scaled by 8. For line_rows take integer endpoints \((i,j),(i+h,j+k)\), with \((h,k)=(1,1),(2,-1),(-1,2)\). Both endpoints must satisfy the closed inequalities of the same T, M or X region. Integrate the three conditional means along the line with either refinement at residue 0. Multiplying by two gives coefficient two for a single traversed bin and one each for two traversed bins. Any segment in the closure may first be contracted towards a strict interior point and then translated slightly to good parallel segments by Fubini. All projected slopes are nonzero, so translation and dilation continuity in \(L^1\) gives the limit. This also justifies the D2 segment.

For radial_rows fix the root bin i below one and residue r mod 6. Average the pure inequality, multiplying it by two. Start with \(2F_{ir}\) and include the following terms.

1. At r=0 or 3 take the two bins \(2i,2i+1\) of Z or B respectively with coefficient one each. Indeed doubling maps the root class uniformly onto its specified lift. At any other r add twice the class mean at \(2r\bmod6\) in each of those two bins. This upper bounds the required contribution because the image is half the mod-6 class.
2. For \(i=3,4,5\) also add twice the class mean at \(3r\bmod6\) in each of the three bins starting at \(3i\). The image is a third of the class. Each resulting sum is at least two.
3. For \(i=4,5\) and r=0 or 3 replace the third term by \(2F_{17-i,b}\) using D2. Choose b in \(\{1,5\}\) for r=0 or \(\{1,2,4,5\}\) for r=3. For r in \(\{1,2,4,5\}\) use b=3 in D2. Then y is in I with zero occupancy, so the pair inequality holds there as well. Thus for every \(i\ne3\) below one and \(r=1,2\), combining the two root classes gives
\[
 F_{ir}+F_{i,r+3}+F_{2i,2r}+F_{2i+1,2r}\ge2.
\]
Here the two root classes together map uniformly onto the full doubled class.

**6. Graph rows [4].** For each choice of two surviving labels among \(x,y,x+y\), test the four corners of a product of their bins. Require a common closed region as in Step 5 and the third label throughout the closure of I with residue 3. The independent coordinates give strict inequalities in the interior. Join the two bin variables by an edge. Both surviving classes are prime to three. Step 4 gives \(X+Y\ge1\) and at least one endpoint has occupancy at least \(4/5\). Call such vertices high. If X is high then every neighbor Y satisfies \(4X+Y\ge4\) by the same formula. On any complete bipartite subgraph all vertices on one side must be high, since otherwise two non-high endpoints would be adjacent.

**7. Exact contradiction [5–6].** The verifier orders the rows of system() lexicographically, each with a key permitting unconditional use or requiring a specific high vertex. At each internal node certificate.json gives two nonempty vertex sets and two children. The verifier checks all cross edges and enables each side in the respective child, so both possibilities of Step 6 are covered. Each leaf is a flat sequence of row index and positive integer weight pairs. Sum those rows and minimize the residual objective coefficients over the variable intervals of Step 2. With objective scale \(10^9\) the minimum certified lower bound across 438 leaves is \(96001480443/10^9>96\), impossible. Floating search supplied the tree and weights only. Replay is exact and uses no optimizer. The finite oracle examples are controls only.

**8. Uniformity [2–7].** If the class mass could tend to zero, take a weak limit of profiles and a diagonal of their realizing lists using a countable determining family of tests. The lists keep the height, vanishing clear measure and asymptotic size bound. Null interval boundaries and clopen residue classes preserve all bin masses, including the four unit lower bounds. The resulting actual profile contradicts Steps 2–7, which need no further Case 1 assumption. The separation is existential. The certificate concerns actual limits, not either finite test family or height 7/3.
