# Wave 54B — All half starts on five speeds and all exceptional lifts at twelve

Step 1 [definitions]. Let V consist of k distinct positive integers, q=k+1 and L(V;α)=max_t min_i ||tV_i+α_i|| with ||·|| distance to the nearest integer.
Good means distance ≥1/q, including endpoints. Defect ≤r means that time translation leaves at most r nonzero starts.
Common dilation or division to integer speeds preserves L by surjectivity. Permutations and simultaneous negation of a speed and its phase are harmless.
Global phase reversal preserves L by time reversal. Independent speed signs therefore preserve each fixed half start (all phases 0 or 1/2).

## Exceptional lifts

Step 2 [uses Step 1, THM_W48A_EVEN_RESIDUE_TWO]. Suppose k=11 and residues are 1 through 11 modulo 12 after optional signs.
Allow two real starts, padding with zeros. Apply the cited grid theorem to positive representatives of the signed speeds, solely for times r/12.
Only E1–E4 can fail there. Each mover phase is within 1/12 of its center. The following rows give the two residues followed by twelve times the centers.
In E1 negate the quarter mover and the opposite stationary speed if needed. In E4 negate each negatively oriented mover and its opposite stationary speed.
This gives E4 centers ρ/3 and −ρ/6. Use global phase reversal for the common sign in E2–E4.

Step 3 [uses Step 2]. Keep speed residues mod D and closed phase cells [x,x+s]/D, with integer x and width s=0 for stationary starts, s=1 otherwise.
Start at D=12 with four boxes split at the two centers. To lift to E=pD enumerate each speed plus jD, 0≤j<p, and split scaled moving cells into p unit cells.
The first stationary residue is 1. Its lift is a unit since p divides D. Multiply all speeds modulo E by its inverse, which is 1 mod D.
Hence fix its lift at 1. A unit merely permutes grid times, leaving the phases fixed. Test every other lift independently.
At i/E a whole cell passes iff E/12 ≤ (iv+x) mod E ≤ E−E/12−s. Discard the box if the masks have a common bit.

Step 4 [uses Step 3]. After each lift, 'norm' tries inverses of all stationary units x, using −x instead for x=5 mod 6 in E4.
Center stationary speeds up to sign, sort, and take a lexicographically least resulting key. E1 centers both movers up to sign, reflecting a negated cell x to E−1−x.
E2,E3 sort the two movers and exchange their cells accordingly. E4 keeps them ordered with their signs. The first stationary entry is again 1.
All these operations extend to any finer grid since the same unit stays invertible. Merging takes the union of boxes, so no failure is lost.
Counts below are (speed keys,boxes) at D=36,72,144,288,576 until empty, certified by 'grids'.

- E1 (6,9,6,6) — (450,16200), (672,63936), (614,99216), (0,0).
- E2 (3,9,3,3) — (498,17604), (3156,86886), (390,11124), (4,36), (0,0).
- E3 (2,10,2,2) — (60,240), (454,4036), (101,968), (0,0).
- E4 (4,2,4,−2) — (468,5376), (135,3840), (0,0).

Step 5 [uses Steps 2–4]. Thus in the gauge of Step 2 some time i/576 succeeds, since every previous denominator divides 576.
This proves THM_W54B_LIFTS_12 with no height restriction.

## Parity sections of the relation lattice

Step 6 [uses Step 1]. Now k=5. Divide out the gcd. For a half start set y_i=1−2α_i. Seek x in y+[−2/3,2/3]^5 on RV modulo 2Z^5.
Indeed x=2tV modulo 2 gives the required distances. Equivalently m·x is even for each row of an integer basis of Λ=V^⊥∩Z^5.
To see sufficiency append a Bézout row n with n·V=1. This is a unimodular basis since subtracting (r·V)n puts any integer r in Λ.
Thus x−(n·x)V has even evaluations on a unimodular basis and belongs to 2Z^5.

Step 7 [uses Step 6]. Choose rows a,b,c,d in order, shortest nonzero after orthogonal projection off preceding rows (Korkine–Zolotarev reduction).
This is possible inductively. A shortest vector is primitive in the projected lattice, so extends to a basis by Euclidean operations.
Lifting that basis gives a basis including the preceding rows. The next projection is a lattice since the remaining projected basis is real independent.
Consequently each prefix has coprime maximal minors by unimodular completion. Reduce each new row by previous rows in reverse order to put all Gram–Schmidt coefficients in [−1/2,1/2].
For the successive squared orthogonal lengths B_i, shortestness gives B_{i+1}≥3B_i/4 by comparing the next reduced row after projection off rows before i.

Step 8 [uses Steps 6–7, OBJ_W54B_SECTION]. After fixing a prefix, take a correction δ making its evaluations on y+δ even.
If r rows remain, correct those in order to nearest even values along their orthogonalized vectors. This preserves earlier evaluations and costs squared norm ≤Σ 1/B_i over remaining rows.
The i-th coordinate of any such further correction is bounded by its norm times √P_ii, where P projects off the prefix, by Cauchy–Schwarz.
Thus with |δ_i|<2/3 throughout, failure requires the first remaining B to satisfy
B < C_r max_i P_ii/(2/3−|δ_i|)^2, with C_r=Σ_{j=0}^{r−1}(4/3)^j. Equality already suffices for success.

Step 9 [uses Steps 7–8]. One may take C_2=2. In the remaining orthogonalized two-space, divide projected rows by √B to get (1,0),(μ,√s), 0≤μ≤1/2 up to signs.
Here s≥1−μ² by shortestness. In these coordinates the allowed corrections form a translate of 2/√B times the lattice with basis u=(1,−μ/√s), w=(0,1/√s), by the even evaluations.
Split a fundamental parallelogram along the diagonal u+w. Each triangle is covered by disks about its vertices of circumradius R.
Indeed at a point inside, the barycentric mean of squared distances to vertices is R² minus squared distance to the circumcenter.
By the triangle area formula 4R²=(1+μ²/s)(1+(1−μ)²/s)≤2/((1+μ)(1−μ²))≤2 as μ+μ²≤1.
Thus the further correction has squared norm at most 2/B.

Step 10 [uses Steps 7–8]. Write A=a·a, B=b·b, h=a·b, D=AB−h². With empty prefix C_4=175/27, so failure gives A<175/12.
A≥3 since speeds are nonzero and distinct up to sign. Sort a nonnegative by signed permutations. Take h≥0 and sort b within ties of a, making b nonnegative on zeros of a.
With prefix a, use δ=0 or a/A according to parity. Since 3a_i<2A and P_ii=1−a_i²/A, C_3=37/9 gives
3A/4 ≤ B_2=D/A < T₂=max_i 37A(A−a_i²)/(2A−3a_i)². Thus B<T₂+A/4. 'pairs' enumerates these rows with 0≤2h≤A and B≥A.

Step 11 [uses Steps 8–10]. For prefix a,b put p_i=(a_i,b_i), G their 2 by 2 row Gram matrix.
P_ij=1_{i=j}−p_i G^−1 p_j^t. Reject zero projected coordinates or equal ones up to sign (P_ii=P_jj=|P_ij|), impossible for V.
For each parity pair e,f in {0,1} choose g=(e,±f)^t. We require Σ p_i^t δ_i=g. Try both signs and both following bounds.
First use δ_i=p_i G^−1 g if all magnitudes are below 2/3. Second, the least possible maximum magnitude is
r=max_{p_i≠0} |det(p_i,g)| / Σ_j |det(p_i,p_j)|, interpreting both vectors in the same orientation.
Indeed the image of the unit cube is the full-dimensional polygon Σ_j [−p_j,p_j]. Every edge is parallel to a generating segment by maximizing a linear functional.
Its supporting inequalities are therefore exactly the determinant bounds. Use r instead of each |δ_i| when r<2/3.
'bound' minimizes the Step 8 upper bound with C_2=2 over valid options (empty minimum raises an error). Take T the maximum over four parity pairs.

Step 12 [uses Steps 7,10–11]. Let C=c·c, g=a·c, l=b·c. Choose c's sign so 0≤2(Al−hg)≤D, with 2|g|≤A.
Then C≥A, AC−g²≥D by shortestness and
3D/(4A)≤B_3=(DC−Bg²+2hgl−Al²)/D<T. Thus C<T+A/4+D/(4A) by size reduction.
'ball' recursively enumerates integer points of squared norm at most the floored bound, retaining boundary candidates until the exact tests.
'triples' forms the skew matrix Q whose upper entries Q_ij are (−1)^(i+j+1) times the complementary three-column minors (indices from zero).
Its rows lie in the common kernel by determinant expansion with a repeated row, and span this plane since any nonzero entry gives two independent rows.
Drop zero or equal rows up to sign, since skew symmetry would force zero or equal absolute speeds throughout the plane.

Step 13 [uses Step 12]. 'basis' takes w an integer combination of rows with first entry the positive gcd of that column, and u the first row divided by this gcd.
These are integral independent vectors in the plane. Reduce by swaps and nearest multiples, decreasing the longer norm whenever a reduction is performed.
The replay checks all absolute 2 by 2 minors against |Q_ij|. Their gcd is one, so u,w span all integer points there.
Indeed Cramer's rule makes each coefficient integral after multiplication by any nonzero minor, hence integral by Bézout.
Merge only identical sorted lists of coordinate pairs (u_i,w_i) up to simultaneous sign per pair, since all half starts are tested.
The replay retains 953 pairs, 50,436 primitive triples and 20,283 plane keys.

Step 14 [uses Steps 6,13, OBJ_W54B_PLANE]. Write V=su+tw, gcd(s,t)=1 and s≥0 up to sign. Reset A=u·u, B=w·w, D=AB−(u·w)².
For each of 32 starts 'centers' finds a point (iu+jw)/m of clearance ≥b/m>1/6 after the start, by intersecting masks of all m² pairs.
It tries (m,b) in order (12,4),(24,7),(60,16),(60,15),(120,27),(120,25),(120,24),(120,23),(120,22),(120,21).
The parallel lines RV+Zu+Zw are spaced √D/|V| in the plane by area and Bézout. Moving to the nearest costs at most √D/(2|V|) in each coordinate.
Thus any failure requires |V|²<DR², R=max over starts of 1/(2(b/m−1/6)). In particular s²≤BR² and t²≤AR² by completing squares.
The replay checks DR²≤360² for these disks. This bound applies only after descent.

Step 15 [uses Step 14]. 'slopes' checks all primitive pairs in each open disk. Move an odd entry first and take absolute values.
Translation by 1/2 toggles odd speeds, so 16 starts fixing the first at zero suffice. By reflection test times i/240, 0≤i≤120.
Pack one 122-bit block per start with a zero high guard. Intersect the five masks, set each guard and subtract one in each block.
No borrow crosses blocks. A cleared guard identifies an empty intersection. Ignore zero or repeated speeds and check missing starts on grids 840 and 6v for each speed v until a bit survives.
All 7,780,787 counted directions pass, with 2,692 requiring the extra test (counts include multiplicities). This proves THM_W54B_HALF_FIVE for all half starts.

Step 16 [uses Step 15, THM_W39B_ONE_DEFECT_FOLD]. For any half start β and arbitrary real a the fold bounds L(V;β+a e_j) below by min(1/4,L(V;β),L(V;β+e_j/2))≥1/6.
Thus THM_W54B_FOLD_FIVE includes every single real defect and every two-defect start with one defect a half in the chosen gauge.
The universal floor is sharp since among 0,t,...,5t two are within 1/6, also checked by oracle.exact_L on [5].

## Targeted unrestricted two-defect search

Step 17 [uses Step 1]. For k=5 through 11 use seeds [1,k], [2,k+1] and, for k≥6, {1,2,3,4,6,9}∪[10,k+3] (empty appended interval allowed).
Replace one speed by a positive integer ≤96 at five or ≤48 otherwise, allowing identity and requiring distinctness. Test every mover pair u<v.
Sample the first 24 stationary-good times (or all if fewer) from i times 37/(60q), using 53 instead of 37 at q=8.
A failure covers their (ut,vt) images by one open strip of width 2/q in each coordinate. On nonempty input slide the first arc to start at its first capture, including the left end only.
This preserves all captures and can be perturbed back by finiteness. One may capture at least one point. Remaining second coordinates must be empty or have a circular gap >1−2/q.

Step 18 [uses Step 17, THM_W44D_CONTACT]. On inconclusive samples (including empty) and also when the first two speeds are 1,2 with movers 1 and 24=max V, test both contact orders.
For R=lcm(V), M=16R², use closed radius z=(1−1/M)/q. To see the gap, take a minimum closed covering radius over the two phases, attained by compactness.
A cover gives a positive-winding cycle of lifted arcs by following extending right endpoints until a label repeats modulo one.
Consecutive centers of speeds x,y require center difference ≤radius times (1/x+1/y). These inequalities suffice even for backward links, since a point in a gap cannot be crossed forwards.
Minimize the radius for that cycle over the two free time offsets. Winding forces positive radius. By linear programming duality the weights balance offset coefficients, with weighted sum of radius coefficients one.
They are flows on three vertices (stationary and two movers), including loops. Subtracting minimum cycle weights decomposes into simple cycles, so some normalized simple cycle maximizes the dual.
After multiplying by R the optimum is n/S with integer n and S the sum of at most six terms R/x≤R, since the cycle has at most three links and unshifted centers are multiples of 1/R.
Thus a strict failure has gap ≥1/(6qR)≥1/(qM). The cited contact theorem places a u-center at i/a+z/a+z/u modulo 1/u for a stationary speed a, 0≤i<a, possibly swapping movers.
At scale RqM sort stationary and u arcs including neighboring translates. Map closed gap closures by v. A cover requires no gaps or a left endpoint b with ((l−b) mod 1)+r−l≤2z on every image [l,r] in unscaled units.
This tests containment in a closed arc starting at the first covered point. Neither order gives a cover.

Step 19 [uses Steps 17–18]. Counts (sets,pairs,contact pairs) in order are (816,8160,54), (662,9930,58), (812,17052,211), (915,25620,67), (1008,36288,55), (1095,49275,27), (1176,64680,70).
THM_W54B_MUTATIONS follows, including common dilates. General two-real-defect survival, single half defects at six speeds without divisibility restrictions and larger exceptional moduli remain open.
