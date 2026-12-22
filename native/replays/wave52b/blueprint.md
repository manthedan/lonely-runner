# Wave 52B — Local coverage profiles, the translation limit and Fourier bands
Base `64ce7340b39e733541ac392256f9ee201a2206c7`. All new proofs await audit. The liminf question remains open.
Use the unit circle, distinct integer speeds, arbitrary real phases and closed bad arcs of width w=2d in [0,1].
Write L for max_t min_i ||v_i t+alpha_i||, L_shift for its minimum over phases, c_k=k inf_V L_shift(V) on positive k-sets.
Gamma minimizes the same maximum with a free common phase s as well as t. Compactness and continuity give extrema.

## Translation and the rank-two oracle

Step 1 [THM_W31A_RANK_TWO_CEILING]. For nonempty integer offsets V write A=min V, Z=max V, D=Z-A.
Gamma is invariant under integer translations and nonzero integer dilation by reparametrizing s,t. Common dilation preserves L_shift too.
For k=1 both values are 1/2 at positive speed. Otherwise set g=gcd(V-A), h=gcd(M+A,g), M integral with M+A>0.
For fixed phases take maximizing s,t in rank two. Sample the translated orbit at t+j/g+u.
Relative to the target the errors modulo one are Mt-s+(M+A)j/g+(M+(A+Z)/2)u+(v-(A+Z)/2)u.
Choose j to leave the first three terms within h/(2g) of an integer, then u to cancel that residual.
Thus even before minimizing phases the loss is between zero and Dh/[2g(2M+A+Z)] by circle Lipschitz continuity and inclusion.
This tends to zero, implies the requested Z/(2M) bound for A>=0,M>0 and is sharp for pairs by the pair formula
(THM_W15C_SHIFTED_GAP_WITNESSES applied after common dilation is removed).
For signed offsets Z/(2M) alone can fail, e.g. {-1,0}, M>=2.

Step 2 [Step 1]. Normalize V to start at zero with gcd one. For k>=3 put w(alpha)=twice the rank-two maximum.
This is the maximum cyclic gap among v_i t+alpha_i over t by centering an empty arc. At a maximizing gap let L,R be its endpoint sets.
The right time derivative of this gap is min R-max L and the left is max R-min L (sets identified with speeds).
For gap one use the two copies of the same endpoint. Hence their speed intervals intersect and some endpoint speed
lies strictly between two on the other side, allowing either side when all coincide. In particular a collision time suffices.
For each i<j<l let b be the primitive vector proportional to (v_l-v_j,v_i-v_l,v_j-v_i) there, positive outside the middle, H=-b_j.
Consequently b.alpha=±H w(alpha) mod one for some triple. Gap one also satisfies this. Always w>=1/(k-1) by a collision.

Step 3 [Step 2]. Set the first two phases to zero using s,t. The remaining k-2 phases range over a torus.
At a minimum there are k-1 independent active rows (b_3,...,b_k,±H) at some minimizer.
Indeed the graph is a continuous selection of the affine sheets of Step 2, locally finite on the lift.
Choose a minimizer with maximal active rank. A nonzero common tangent if rank deficient must have zero last coordinate,
since along its projection continuity forces the graph to follow the active sheets locally, and a decrease is impossible.
Continue along the line until a new sheet hits. Such a hit occurs at finite distance since the triples with indices 1,2,l
and both signs span the row space of dimension k-1. The new sheet increases rank, a contradiction.

Step 4 [Steps 2-3]. For each nonsingular row matrix M enumerate the kernel modulo one by the columns of adj(M) modulo
|det M|, divided by |det M| (inverse times all integer vectors, with irrelevant common sign).
Evaluate actual gaps at the resulting phases at every pair collision. Start with gap one, so w=1 reducing to zero is harmless.
At k=2 Gamma=1/2 by collision. Replay gives Gamma=1/4 and 13/45 on (0,1,2,3,4) and (0,1,2,3,5).
All 52 normalized four-sets of diameter <=8 give Gamma>5/16 except (0,1,3,4) at equality.
Consecutive four give 1/3. Phases (0,0,0,1/2) attain both displayed four-set optima.

Step 5 [Step 1]. For normalized four-sets of diameter n take a shortest nonzero integral relation b annihilating 1,V in l1,
of even length W>=4 by distinctness. It is primitive, so extend to a basis b,c of the saturated relation lattice.
Let U=min_r ||c-rb||_1. Rounding r gives U>=W/2. The six minors of b,c are up to signs the complementary differences of V:
the exterior products are dual up to scale by orthogonality, both primitive by saturation (basis extension) and gcd one respectively.
Thus n<=WU/4. Indeed each zero-sum row b,c-rb is a nonnegative sum of coordinate differences of total weight half its l1 norm
(pair positive and negative mass), and any two coordinate differences have two-column minors of magnitude <=1.

Step 6 [Steps 4-5]. Every target in T^4 is within sup distance 1/(2W)+1/(2U) of the orbit span of 1,V.
First correct b to an integer with a signed coordinate displacement of sup norm <=1/(2W).
Then correct c within ker b at cost <=1/(2U) since its norm restricted to the sup unit ball there is U by duality
(choose signs of c-rb at a minimizer, filling zero signs in [-1,1] to annihilate b by the one-sided derivatives).
The corrected target lies on the orbit since b,c extend to an integral basis. Apply to target 1/2-alpha.
For n>8, 1/W+1/U<3/8 by U>=4n/W for W=4,6,8 and U>=W/2 for W>=10.
Hence Gamma>5/16 there, proving the global minimum and uniqueness up to translation and scaling.

Step 7 [THM_W27A_GCD_SUM_ELEMENTARY]. For r>=2 offsets let J be the maximum over pivots i of the sum over j,l distinct
and different from i of gcd(d_j,d_l)/max(d_j,d_l), d_j=|v_j-v_i|. Then J<=r^(1+o(1)) uniformly by part (b)
with n growing like sqrt(log r/loglog r), since multiplicities are <=2 and max dominates geometric mean (singleton trivial).
For r strips in T^2 of common width u in (0,1], let S count hits. Pair independence gives F2=int S(S-1)=r(r-1)u^2.
Given the pivot coordinate, t is uniform. Condition also on the coordinate with larger d of the other two.
The third is uniform on a translated regular polygon of size max(d_j,d_l)/gcd(d_j,d_l), giving hit probability <=u+gcd/max.
Thus F3=int S(S-1)(S-2)<=r u^2((r-1)(r-2)u+J). Cauchy gives
int (S-1)_+ >= F2^2/(F3+2F2) >= R(r,u):=r(r-1)^2 u^2/((r-1)(r-2)u+J+2(r-1)).
In a rank-two cover use r=k,u=w>=1/k. Thus 2k Gamma-1>=R(k,1/k)>=k^(-o(1)) by monotonicity.
In any ordinary k-cover containing r speeds in [m-D/2,m+D/2], m>0, use u=w-D/(2m)>0.
Sample time t+y with t uniform and y independent uniform on [-1/(2m),1/(2m)]. The r hits at t with common phase my
and width u persist since the extra error is <=D/(4m). Hence kw-1>=R(r,u) even with unrestricted other speeds.
In particular r>=eta k,D<=m/k with fixed eta>0 excludes excess O(k^(-a)) for every fixed a>0.

## Sharp Fourier cutoff for ordinary covers

Step 8 [THM_W31A_FOURIER_ISOLATION]. Let a<b be the first speeds, 0<w<=1/100, x=pi w, p=sin(x)/x, q=p cos x.
For E=sum hits-1 the Fourier matrix on 0,...,b divided by w is PSD in a cover. Its diagonal C=k-1/w is now treated as free.
Set first phase zero. At 1<=j<=b the coefficients are sinc(mx) if j=ma, zero otherwise, plus p times a unit phase at b.
Let T be the positive root T(T-p+q)=2p^2. Then sqrt(2)<T<71/50 and Tq>p^2.
Indeed x<=1/25, p>=1-x²/6, q>=1-4x²/6, x²/2-x⁴/24<=1-cos x<=x²/2.
At sqrt(2), 2p²+sqrt(2)(p-q)>2 by these bounds. At 71/50 use p<=1 and p-q<=x²/2.

Step 9 [Step 8]. If b=2a use indices 0,a,b. At C=T the determinant with corner z=q+p exp(i theta)
is T³-T(2p²+|z|²)+2p² Re z, maximized at theta=pi by Tq>p², with maximum zero.
Smaller C cannot work since increasing a PSD diagonal strictly gives positive definiteness.
Equality works for a=1,b=2,theta=pi by the principal minors, with all further speeds arbitrary above 2.
This is sharp for the whole indicated matrix, with no claim that these combs cover.

Step 10 [Step 8]. For a<b<2a the indices a,0,b,b-a form a path of three edges of magnitude p, other entries zero off diagonal.
Alternating unit signs after diagonal rephasing give C>=3p/2>T. For b>2a use the inner product with weight E/w.
Pair frequency b against 1-(exp(2 pi i at)+exp(4 pi i at))/2. Squared norms are C and 3C/2-p/2-q.
Inner product magnitude is >=p-3x/4. Only for b=ma is there contamination, bounded by averaging the first and second
step differences of sinc(mx), <=x/2 and x respectively by integrating cos(mx t) on [0,1].
At C=71/50 the product is strictly below (p-3x/4)^2 by Step 8 bounds (rational replay), excluding C<=T.

Step 11 [Steps 8-10]. Thus c_k>k/(2k-2 sqrt(2)) for k>=102. Indeed w>=1/100 is already strictly sufficient,
and for fixed k the compact interval [1/k,1/100] has min T>sqrt(2). This band alone has asymptotic ceiling 1/2
by Step 9 at w=1/(k-71/50) for large k. The ceiling concerns PSD alone, excluding other cover constraints.

## Local replacement profiles

Step 12. Following [Fang, Lemma 1](https://hexagonmath.org/pdf/2611.01188v1) and [Poliakova](https://arxiv.org/abs/2609.23952),
start at speeds 2,...,2N even, zero phases, d=1/(N+1). Two circular neighbors among 0,2t,...,2Nt certify coverage.
A packet deletes even speeds and installs phases (a+h d)/4 at distinct remaining even or new odd speeds v.
Require all affected even speeds q divisible by four. For each q and j=1,3 require the aligned installed speeds
4vj+aq=0 mod 4q to cover [-1,1] by |vz/q+h/4|<=1. This suffices after any odd dilation c fitting the seed:
if the smallest covering even speed is cq, write cqt=l+dz, |z|<=1. Then gcd(l,q/2)=1 by minimality.
Thus l odd, and alignment forces q|4v, so j=l mod 4 suffices. Substitution proves coverage. Disjoint supports compose.

Step 13 [Step 12]. Use EX_W52B_LOCAL_PACKETS. Each record gives threshold max q/2, saving (#affected even minus #installed),
deletions and phase groups. All 2188 signed interval unions pass using only v<=4q. Supports are 2,3,5-smooth.
Direct time sweeps also certify the 95,118,213 runner configurations at widths 2/97,2/121,2/217.
These are direct certificates found by Boolean search over speeds and quarter labels with interval coverage clauses,
independently checked without a solver. The search gives no optimality over all local rules.
The first 17 thresholds in H followed by B (omit the last B entry) have savings 1,...,17. The final packet saves nine
at 7776 with no factor five in its support. Here H=(96,120,216,432,480,720,864,1080,1536),
B=(2160,2400,3000,3240,3840,4320,5400,6912,7776).

Step 14 [Step 13]. For each core c coprime to 30, relative budget x=N/c, choose nothing, one fitting terminal packet,
or (x>=7776) the last packet and recursively a choice at x/5 dilated by five, all finally scaled by c.
Removing 2,3,5 factors recovers c. Within a core the recursive split separates by divisibility by five.
The exact maximum saving g(x) in this grammar counts H once and B times every nonnegative power of five up to x.
Below 7776 this follows directly. Above or at 7776 the count equals 9+g(x/5) by induction since 5 max H<=7776<5 min B.
It is at least 18 and beats every terminal choice. This proves both attainability and the ceiling in this grammar.

Step 15 [Step 14]. Write C_m(y) for the number of positive integers <=y coprime to m. The total saving is exactly
G(N)=sum_{t in H} C_30(N/t)+sum_{t in B} C_6(N/t), by unique extraction of powers of five.
Each term counts progressions starting at rt of period mt for 1<=r<m coprime to m. Thus G(N)=sN+O(1),
s=sum_H 4/(15t)+sum_B 1/(3t)=27209/2916000. For any 0<s'<s take N=floor(k/(1-s')) and pad to k.
Hence limsup c_k<=2888791/2916000 < 69406489/69984000. This independently improves the reported asymptotic
bound of Fang Theorem 2. No reliance on the preprint's tables or claim of auditing those tables.

Step 16 [Step 15]. If G(k+h)>=h then padding gives c_k<=k/(k+1+h). For h=floor(k/107) test G(108h).
For h=0,...,2399 only h=6,25,132 fall short, each by one. Advancing h by 2400 adds at least 2410
by summing floor(108*2400/(mt)) over progressions. Hence no further exceptions.
The same h works except possibly for k in [642,665],[2675,2734],[14124,14147], by direct progression counts.
There h-1 works. Thus floor(k/111) works universally. This integer divisor is best for the test G(k+h)>=h
with h=floor(k/b) since every positive integer b<=110 fails at k=6b giving h=6 and G(k+h)<=G(666)=5.

Step 17 [Steps 6,7,11,15]. Open for k>=5 is the general infimum of k Gamma, in particular whether it crosses below one.
The translated ceiling does not make the local constructions rank-two covers. Whether liminf c_k=1/2 remains unresolved.
