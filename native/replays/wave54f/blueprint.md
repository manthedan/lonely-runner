# Wave 54F · Primitive translation and exceptional slopes
Base 9f09fe2eb1ee1ea8a359eddb580300e88c849beb. Proofs await audit. Only Step 21 takes a preprint input.

Step 1 [definitions]. On T=R/Z let L(V)=max_t min_v ||vt|| for k distinct positive integers, with || || distance to Z.
Use integers a>=0, W=V+a, x=min W, D=max W-x, g=gcd(W-x), h=gcd(x,g), q=g/h for k>=2.
The zero-phase rank-two maximum L2(V)=max_{s,t} min_v ||s+vt|| equals 1/2 at (1/2,0), including k=1.
Gamma additionally minimizes over independent initial phases. For k>=2 the infimum of L2 is 1/2>=1/k>1/(k+1).
A singleton always clears at 1/2. Below take k>=2.

Step 2 [1, THM_W45D_PHASE]. Write E=L2(V)-L(W), U=(q mod 2)D/[2q(2x+D)]. Then 0<=E<=U.
Indeed j/g produces every common phase on the q-grid. For odd q start at (q-1)/(2q) and add 1/[q(2x+D)] to time.
For even q use the grid midpoint. For odd q, W/h has mixed parity since the differences have odd gcd.
Any opposite-parity pair r,s forces deficit >=1/[2(r+s)] by eliminating time between its two errors from half-integers.
Thus E>=h/[2(2x+D)] for odd q by pairing x/h with an opposite parity speed after dilation removal.

Step 3 [2]. In fact E>=min(U,g/(2D)). At optimal t write (x+d)t=n_d+1/2+e_d for d in W-x with |e_d|<=E.
If 2DE<g then D(n_d-n_0)-d(n_D-n_0) vanishes, being divisible by g with magnitude <=DE+(D-d)E+dE.
Hence (n_D-n_0)/D=j/g for an integer j by Bezout. Extrapolating the endpoint errors gives
|xj/g-n_0-1/2|<=E(2x+D)/D, forcing E>=U for odd q. Thus qg(2x+D)>=D^2 suffices for equality E=U.
For odd D>=3 take x=D(D-1)/2-1 and W=x+{0,2,D}. Here q=g=1 and 2x+D=D^2-2.
At t=(D-1)/(2D) endpoint residues equal (D+1)/(2D), the other (D-1)/(2D), so E=1/(2D)<U.
This shows the leading coefficient in the sufficient test is sharp. Pairs always have E=U since g=D.

Step 4 [1–3]. This proves convergence with exact eventual error. For 0<c<1/2 set Delta=L2-c.
All a>=max(0,ceil(D/(4 Delta)-D/2)-min V) give L(W)>=c. For c=1/(k+1) this is max(0,ceil(D/(k-1))-min V).
This endpoint threshold recovers THM_W45D_WINDOW. Strict inequality in x>D/(k-1) gives strict success.

Step 5 [1, THM_VOLUME_ANCHOR]. For 0<c<1/k and 0<r<1/k-c take independent uniform t,s.
The set F where every ||s+vt||>c+r has probability >=P=(1-k(c+r))^2 by the audited volume lemma.
Indeed the rows (v,1) are pairwise nonparallel, width 2(c+r) and rho=k(c+r) meet every subspace test, boundaries null.
Each shift with L(W)<=c forbids F throughout ||s-at||<=r by Lipschitz continuity. This works even with arbitrary fixed
initial phases added to both tests and arbitrary integer slopes a, interpreting zero and negative speeds by the same maximum.

Step 6 [5]. For any N such distinct slopes, strip indicators have mean p=2r and are pairwise independent
(each pair of characters maps onto T^2). Their sum S vanishes on F. Thus (Np)^2<=(1-P)(Np(1-p)+(Np)^2)
by Cauchy, and N<=(1-P)(1-p)/(Pp). Taking r=(1/k-c)/3 gives N<=27k/[8(1-kc)^3].
At c=1/(k+1) this is O(k^4) for all lists. It controls the count, while Step 4 controls the last possible failure.

Step 7 [1, LEM_RELATIVE_WIDTH]. Let R=1/(1-2c), 0<c<1/2. For a failure start with H=T^k containing the W-circle.
While all imposed integer relations have sum zero, H contains the diagonal, so L(H)=1/2. Relative width gives
an integral relation on W independent of the previous rows, of l1 distance <=A=(2^(k-1)-1)R to their real span.
Round the coefficients of the best combination, subtract those integer multiples, and cut H by the new row
(take the connected component containing zero). The i-th chosen row has norm <=A+half the previous norm sum
<=A(3/2)^(i-1). By dimension a nonzero sum occurs by i=k-1, since W is nonconstant.
That row determines a uniquely. Thus at most (1+2A(3/2)^(k-2))^k shifts fail.

Step 8 [7, EX_W54F_RADIX]. For integral R>=2k-1 set c=(1-1/R)/2, B=R^2+1, Q=lcm(1,...,R),
V=1+{0,Q,QB,...,QB^(k-2)}. For odd s>0 and nonnegative digits b_i, 0<=i<=k-2, with
0<sum b_i, s+2 sum b_i<=R and gcd(s,b_0,...,b_(k-2))=1 take x=Q sum b_i B^i / s, a=x-1>0.
The row (s+sum b_i,-b_0,...,-b_(k-2)) annihilates W. Odd sum forces E>=1/(2R) by the triangle inequality.
Cross multiplication has digits <B so gives distinct x by primitivity. Binary digits and s=1 give >=2^(k-1)-1 failures.
Alternatively take all digits and s in [1,N], N=floor(R/(2k-1)), s odd, gcd(s,b_0)=1.
At least N^2/2-N^2 sum_{j>=3}1/j^2 >=N^2/18 pairs survive (use 1/9+1/3). This gives >=N^k/18.
By monotonicity and rounding R down, worst count is Theta_k(R^k) as c tends to half, even for m=4R in THM_W45D_ALL
(along integers R, smoothing margin 1/m). For fixed m>=3 its box method also hits an exponential obstruction:
on offsets 0,1,m,...,m^(k-2) the required Bohr mass is exactly (2/m)^(k-1) by independent base-m digits.

Step 9 [1–3]. Let ell_j be the infimum clearance for size j, and r_k the infimum L(W)/L(V) with gcd W=1.
The conclusions below also hold when gcd V=1 is added, or when a=0 is excluded. For k=2 the pair formula
in Step 3 gives r_2=1 (mixed target has larger sum than the source when a>0, all-odd target gives half, e.g. {1,3}+2).
For k>=3 a=0 gives ratio 1. For a>0 all-odd targets give ratio >=1. Otherwise write m for the smallest mixed pair sum in W.
Then 2L(V)<=1-1/(m-2a)<1-1/m by Step 2. Thus kL(W)>=1-1/m implies ratio strictly above 2/k.

Step 10 [9]. Define F_k(A,B) by taking the first k forms A,B,A+B,2A+B,3A+B,3A+2B for k=3,4,6.
For primitive distinct absolute values of minimum >=2 these root lists can be taken with A,B positive coprime.
For k=3 take the two summands of the largest, for k=4 the smaller of |A|,|A+B| and their absolute difference.
For k=6 the maps (-A,3A+B),(A+B,-B) preserve the absolute list. Maximize 5A+3B on this finite orbit.
A negative entry would increase the functional by the corresponding map. Now m=A+B for mixed A,B,
otherwise m=A+B+min(A,B), so m>=5.

Step 11 [10, check_chambers]. For each (a,b) mod k with gcd(a,b,k)=1 find i,j mod k, |u|,|v|<=6 and 0<=l<k.
For each form f require z=f(i,j) mod k nonzero and 4<=5z+f(u,v)<=5(k-1)+1.
Require bi-aj+l=0 mod k, min(u,-v)>=l and also max(u,-v)>=2l if k=3 or ab odd.
Exhaustive replay finds witnesses for all 8,12,24 classes respectively. Use (a,b)=(A,B) mod k.
At (X,Y)=(i+lambda u,j+lambda v)/k, 0<=lambda<=1/5, every form clears (1-lambda)/k by endpoint interpolation.
Since Bu-Av>=lm, some lambda in [0,1/m] gives BX-AY integral (take zero for l=0).
Bezout now gives (X,Y)=(At,Bt) mod one. Thus kL(W)>=1-1/m, and L(W)>1/(k+1) if m>k+1.
For m<=k+1 use the replay on 2<=A,B<=8, exhaustive since A+B<=m.

Step 12 [9–11, LEM_RELATIVE_WIDTH, THM_PROFILE_HEIGHT, THM_ROOT_EQUALITY]. For k>=3 and rational 0<alpha<=1/k, den alpha=q,
each primitive W with L(W)<=alpha generates a circle contained in a connected torus H of L(H)<=alpha and annihilator minor sum
<=M(q)=(2^k q)^(2^(k-1)-1). Indeed descend from the full torus while L(H)>alpha. By Profile Height Steps 3–4,
den L(H)<=2J at minor sum J, so the gap is >=1/(2qJ) and the next sum <=2^k q J^2. Start at J=1.
If H is a circle, J=sum W by primitive cofactors. Otherwise Root Equality Step 15 forces a root list at equality 1/k
or a parallel sublist of size j<k with clearance <=alpha. Its restriction to the W-circle has the same clearance
by surjectivity of a nonzero character. The root case restricts to the forms in Step 10 up to signs. In Root Equality
use (x,y)=(A,-B),(A,A+B),(A+B,2A+B) for the three lists respectively, each change unimodular.

Step 13 [12]. Compute ell_j inductively from ell_1=1/2. Given an optimizer at size k-1, append a new speed
divisible by denominators of every maximizing time (finite rational by nonzero piecewise linear slopes).
This strictly decreases the maximum by compactness. Take alpha the lesser of this clearance and 1/(k+1),
also attained as a candidate by [k] via pigeonhole. Thus alpha<ell_(k-1) and Step 12 forces the circle case.
Enumerate primitive sets through M(den alpha) to get ell_k and all primitive optimizers. For k=2 the same result
follows directly from Step 3, bypassing Root Equality. This is effective without LRC.

Step 14 [9,13]. For k>=3 and a primitive optimizer U at k-1 take V=(2U-1) union {2M}, a=1, with arbitrarily large M
coprime to gcd(2U-1). Both sets are primitive. At time 1/2-1/(4M) source clearance tends to half,
while L(W)<=ell_(k-1)=e. Hence r_k<=2e. For any W, ratio >=2 ell_k, strictly for k>=3 by Step 9.

Step 15 [9–14]. Only finitely many primitive targets give ratio <2e, effectively. They have L(W)<e<=1/k.
Apply Step 12 at e. Root lists are excluded by Step 11. The parallel case must have j=k-1 by strict decrease,
giving W=dU union {z}, gcd(d,z)=1, U primitive optimal. If d>=2, lift an optimal time of U through multiplication by d.
The farthest of d equally spaced z-phases clears >=(d-1)/(2d)>=1/4>=e when k>=4. At k=3, U={1,2}, d>=3 works too, and d=2 uses t=1/3 if 3 does not divide z,
else t=1/6. For d=1 put u=max U. Since e<1/2, U is mixed and 2L(V)<=1-1/(2u).
Moving an optimal time <=1/(2z) to hit half for z gives L(W)>=e-u/(2z), excluding z>=u^2/e.
Thus enumerate the circle bound and these finite extensions, checking every 0<a<min W.

Step 16 [13–15]. Therefore 2 ell_k<r_k<=2 ell_(k-1) for k>=3 and r_k is computable rational.
Under size-k LRC this strictly separates r_k from 2/(k+1). The liminf and limsup of k r_k equal the respective
ones of 2k ell_k by index shift. Also sum_{k=3}^n log(r_k/(2 ell_k))<=log(ell_2/ell_n)<=log(2n/3)
by telescoping and the union bound. Thus r_k/(2 ell_k) tends to one in natural density.

Step 17 [1, LEM_RELATIVE_WIDTH]. Independently classify primitive W of minimum >=2, k=3,4 and L(W)<1/k.
Choose a shortest integral relation b in l1, then successively shortest independent relations modulo the preceding real span
in quotient l1. These extend to a lattice basis since shortest classes are primitive. Consecutive lengths drop by at most
a factor two by rounding the last coefficient. Relative width from the full torus gives B=|b|_1<9,14 respectively.
By signed permutations b is sorted nonnegative, B>=3. Its kernel clears (1-(B mod 2)/B)/2 by adjusting half equally.
For k=4 relative width there gives second length C<6B/(B-2(B mod 2)). For k=3 put C=B.

Step 18 [17, second_rows]. For k=4 enumerate second rows c by breakpoints of min_t |c-tb|_1.
Some minimizing t=c_i/b_i with b_i>0, normalize 0<=c_i<b_i by adding b multiples. Enumerate all coordinates in
the Step 17 cost bound there. Normalize the last coordinate similarly before deduplicating by permutations preserving b
and signs at b_j=0. Require |c|_1,|c-b|_1>=B, gcd of minors one and C>=B/2 recomputed at all breakpoints.
These k-2 rows (b alone for k=3) cut out a plane. Let P be their skew complementary minors, primitive by saturation.
It equals wz^T-zw^T up to sign for signed speeds w and a completing integral plane basis vector z, by orthogonality
and primitivity of both wedges. Drop zero rows and equal rows up to sign, impossible by distinct absolute speeds.

Step 19 [17–18, defect, directions]. Compute twice the plane deficit delta, capped at 1/2. For k=3 use Step 17.
For k=4 minimize the gauge of sum_i [-p_i,p_i], p_i=(b_i,c_i), on integer points congruent to sum p_i mod 2
by lifting the half-vector. Test points y within half the coordinate bounds up to global sign, using the maximum
of |det(p_i,y)|/sum_j |det(p_i,p_j)| over nonzero columns (all edge normals). Put G=1-2/k-delta.
When G>0 the cap is inactive. The last quotient length T satisfies C/2<=T<1/G by Step 17 and relative width. A last relation r has
r.z=±1 by basis extension, so Pr=±w and |w_i|<=T max_j |P_ij|. Choose any P_ij nonzero and enumerate w_i>0,w_j
of either relative sign within these bounds. Recover P_ij w_l=P_lj w_i+P_il w_j. Primitivity implies gcd(w_i,w_j)|P_ij.

Step 20 [9–11,15,17–19, check_planes]. With G<=0 every plane has signed rows of P containing r,2r,...,(k-1)r
or independent r,s and r+s (also r-s for k=4). These row identities transfer to w by Pr=±w.
The first gives the lifted consecutive core of Step 15 with d>=2,
the second the root list. For G>0 replay skips 9,13452 planes by CG>=2 and searches 13,3892 respectively.
Of 683,201916 distinct primitive candidate sets, times of denominator <=29 clear 681,201851 at 1/k.
Another 2,26 are root lists and exact_L clears all remaining 0,39. Thus all near-tight W here are root lists.
This excludes equality at 1/(k+1) and gives r_3=2/3, r_4=1/2 by Steps 9,11,14, unattained.
Indeed if L(W)>=1/k then mixed parity gives strict ratio >2/k directly, and e<=1/k supplies the upper bound.

Step 21 [9–11,14, external classification]. Assume the relevant classification in [Yi et al., Thms 14.10–11](https://arxiv.org/pdf/2610.40694v3#page=71)
or [Thm 15.9 and Table C1](https://arxiv.org/pdf/2610.40694v3#page=162). For k=5,6,7 primitive targets of minimum >=2
with L<1/k reduce to the six-form family at k=6 and respectively 4,3,3 exceptions in classified_exceptions.
The replay checks kL>=1-1/m and L>1/(k+1) for every exception. Thus r_k=2/k unattained and equality targets are excluded
at these sizes, conditional on preprint completeness. The unrestricted equality question and numerical asymptotic remain open.
