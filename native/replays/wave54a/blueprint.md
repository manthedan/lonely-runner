# Wave 54A — Five offsets, cyclic gaps and two cover relaxations
Base 9f09fe2eb1ee1ea8a359eddb580300e88c849beb. All new proofs await independent audit.
Work on R/Z with Haar probability. V has k distinct integer offsets and phases alpha. Write x_i=v_i t+alpha_i.
Let w(alpha)=2 max_{s,t} min_i ||s+x_i||, Gamma=min_alpha w/2 and a_k=inf_V k Gamma.
For ordinary covers speeds are positive, s=0, closed bad arcs have width w, and c_k is inf kw/2 over covers.

## Four signs classify all five-sets
Step 1 [definitions]. At each t the best common shift centers the largest empty arc, so w(alpha) is the largest cyclic
gap over t. A maximum occurs at a pair collision for k>=2 since between collisions all gaps are affine with nonzero slopes.
Ties give zero gaps and the all-coincident gap is one. All extrema exist by continuity and compactness.
Translate V and divide by gcd(V-min V) without changing w, by absorbing translation in s and reparametrizing t.
Subtract any affine function of V from alpha by shifting s,t. Work in this primitive normalization.

Step 2 [Step 1]. Let f be +1 on [0,1/2), -1 elsewhere and T(x)=1-4||x||. For four points the s-average of
the product f(s+x_i) is the median of T(x_i+x_j-x_l-x_m) over the three pair partitions.
Indeed moving one point by 1/2 negates both sides. Put all four in [0,1/2) in increasing order with successive
differences a,b,c. The product has period 1/2 and is negative for length a+c per period, giving 1-4(a+c).
The three arguments up to sign are a+c, a-c and a+2b+c. Their distances have median a+c since
|a-c|<=a+c and a+c<=a+2b+c<=1-a-c. Coincident points are allowed.

Step 3 [Step 2]. For X=T(mt+p), Y=T(nt+q), m,n nonzero integers with |m| != |n|, the means of min and max
are -1/3 and 1/3. Indeed for B(x)={x}(1-{x}), min(||x||,||y||)=B(x)+B(y)-(B(x+y)+B(x-y))/2.
Take representatives in [-1/2,1/2], expand B(z)=|z|-z^2 for |z|<=1 and use |x+y|+|x-y|=2 max(|x|,|y|).
All four B terms have mean 1/6. Also |X-Y|=4 min(||x+y||,||x-y||) for x=mt+p,y=nt+q
by the same representatives, so Pr(|X-Y|<=h)<=h for 0<=h<=1 by a union bound.

Step 4 [Steps 2–3]. For offsets A<B<C<D, absolute frequencies are D+C-B-A, D+B-C-A and |D+A-B-C|,
strictly decreasing (the middle is (D-C)+(B-A)). Thus the double average of the four-sign product is >=-1/3.
If A+D=B+C, equality requires and suffices that the constant wave is -1. Indeed the median dominates the
minimum of the other two, which tie only finitely often.
If the constant exceeds -1, one wave drops strictly below it on an open interval, giving strictness off the ties.
Otherwise all three waves vary. Sort their values L<=M<=H. Then E(2L+M)=-1 by summing pair minima,
and Pr(M-L<=h)<=3h, so E(M-L)>=integral_0^{1/3}(1-3h)dh=1/6. Hence E M>=-2/9.

Step 5 [Steps 1–4]. For k=5 the probability P that all signs agree is (1+sum of five four-sign averages)/16
by expansion, since distinct pairs are independent under s,t. Also P=2 E_t (largest gap at t - 1/2)_+,
by sliding a semicircle (boundary events have zero s-measure). Odd offset sum kills a quartet by t -> t+1/2.
Both parities occur. With split 1+4 only one quartet remains. With split 2+3 exactly three remain, each with
the minority pair u<v and two majority points. Unless all three are parallelograms P>=1/144 by Step 4,
hence Gamma>=1/4+1/576 in this nonexceptional case.

Step 6 [Steps 4–5]. For a parallelogram the majority pair has sum u+v or distance v-u. At most one pair
has that sum, so two distances agree, forcing equal spacing v-u and the extreme pair to have sum u+v.
Thus the five points form an AP, normalized to 0,...,4. In the gauge (0,0,x,y,z), P=0 requires
y-x=z-x-y=z-y=1/2 mod one, hence x=z=0,y=1/2. Conversely these give P=0 and w<=1/2 by continuity.
The collision at t=0 gives w>=1/2 there. Every other phase has P>0, so Gamma=1/4 uniquely on APs,
a_5=5/4, and all minimizing phases are classified modulo the affine gauge.

## A uniform constant and obstructions to crossing one
Step 7 [Step 1]. For any r>=2 distinct offsets pick uniform t and one of the r cyclic gaps uniformly, calling it G.
Then E G=1/r and its law is dominated by (r-1) times Lebesgue measure. Indeed outside finitely many ties,
the r gaps are among r(r-1) ordered differences mod one, each uniform in time. Write b=1/r+1/(2(r-1)),
a=2/r-b>=0. Among distributions with this mean and density cap, the uniform distribution on [a,b]
minimizes every convex expectation. Subtract the secant line through a,b. The remainder is nonpositive
inside, where this law fills the cap, and nonnegative outside, where the uniform law has zero mass.
Taking (b'-G)_+ or (G-b')_+ gives in particular max G>=b. Thus a_k>=3/4+1/(4(k-1)) for all k>=2.

Step 8 [Step 7]. In an ordinary k-cover with r speeds in [m-D/2,m+D/2], m>0, put u=w-D/(2m)>0.
Sample uniform t and independent y uniform on [-1/(2m),1/(2m)]. Hits among these r at t with common shift
my and width u persist at t+y since the error is <=D/(4m). The expected total excess kw-1 therefore dominates
the expected positive excess in this subsystem. For fixed t that subsystem covers length sum min(gap,u),
so kw-1>=r E(u-G)_+ >= r(r-1)((u-a)_+^2-(u-b)_+^2)/2. No claim when u<=0.

Step 9 [Steps 1,7]. Suppose r>=2 offsets lie in one residue class A mod p, p>=2, with b>=2/k.
Take a maximizing t,s for this class. Under t -> t+j/p, s -> s-Aj/p the class is fixed.
A remaining offset v sees d=p/gcd(p,v-A) equally spaced shifts. The open forbidden arc of length 2/k
excludes at most ceil(2d/k) of them. If sum_outside ceil(2d/k)/d < 1, some j clears all, so k Gamma>=1.
For example p=2k, k>=6, r=floor(2k/3) in A, all others in A+1 works since r>k/2 and 3/(2r)>=2/k.
Also any fixed phase vector within epsilon of a translated affine grid (affine function of V plus multiples
of 1/M) has w>=1/M-2 epsilon by Step 1 at the canceling time. In particular quarter labels (a+h/(N+1))/4
with |h|<=8 give w>=1/4-4/(N+1). This obstructs direct phase lifts, not minimization over fresh phases.

## Endpoint prices for all quarter-phase local replacements
Step 10 [definitions]. Start with even speeds through 2N, d=1/(N+1). Standard mode changes only multiples
of four, broad mode allows all even changes. Eligible rows q are respectively multiples of four or two through 2N.
Eligible columns v are those same speeds and arbitrary positive odd speeds, used at most once, label (a+h d)/4,
a integral mod four, h real. Other seed speeds are fixed. Require each eligible row, even unchanged ones,
to cover [-1,1] for j=1,3 if 4|q and j=0,1 otherwise, by |m z+h|<=4 with integer m=4v/q and mj+a=0 mod 4.
Unchanged rows cover themselves. All even columns must be seed speeds. A fixed twice-odd seed column with a=h=0 cannot help a multiple-of-four
row because this would require q|v. These conditions suffice since two neighbors among 0,2t,...,2Nt give a seed hit.
For the least hitting q write qt=l+dz. Then gcd(l,q/2)=1 by division to a smaller even speed. If q is fixed it already hits.
For an eligible q divisible by four, l is odd, so take j=l mod 4.
Otherwise m is even by integrality and q=2 times odd, so j=l mod 2 suffices. Substitution gives the hit.
Indeed m(l-j) is divisible by four. The rule is imposed on final rows with no prime restrictions or ratio cutoff.
Disjoint standard packets scaled by odd c satisfy it since 4(cv)/(cq)=4v/q.

Step 11 [Step 10]. Count each (q,j,z=±1) with weight 1/4. Write H(v) for the maximum number of such
endpoints one label can serve, and B_N=sum_v (H(v)-4)_+/4. Saving is <=floor(B_N), even if only the aggregate
number of incidences is required, counting repeats. For fixed endpoint weights these are the least nonnegative
column surcharges making each label's weight <=1+surcharge. Indeed if R rows require coverage and K eligible
columns are used, R<=K+B_N and R-K is the saving. The next steps compute the surcharges exactly.

Step 12 [Steps 10–11]. By symmetry take h>=0. Each m fixes q. It serves both ends per aligned j if m<=4-h,
one if |m-h|<=4 but m>4-h, none otherwise. Odd m requires 4|q, odd a, and serves one j.
For odd m to exceed four incidences one needs 1,3,5 available (take h=1) or five consecutive odds
x,...,x+8 with x>=3 (take h=x+4). Indeed for h<=1 only 1,3 can double, for 1<h<=3 only 1 can double,
and for h>3 none can. The upper cutoffs 4+h are respectively <=5, <=7, or only a window of length eight
is available. A five-term window starting at 1 already contains 1,3,5. Maximum is five. For odd v even m can only be 2 mod 4 with q twice odd,
serving one j and at most three incidences. Odd and even m cannot share a label by parity. Hence odd v gives surcharge 1/4 exactly for
15|v and 2v<=N, or L_x=lcm(x,x+2,...,x+8) dividing v and 2v<=Nx for some odd x>=3.
Indeed for odd m, q=4v/m is eligible exactly if m|v and 2v<=Nm.

Step 13 [Steps 10–12]. For even v, even m serves both j with a=-m mod 4 (if q twice odd then 4|m).
Within one residue mod four more than four incidences requires 2,6 with h=2, or three consecutive
m,m+4,m+8 with h=m+4, giving six. Indeed only 2 can double alongside another term.
The pair 2,6 works exactly when 6|v and v<=N on eligible columns (q=2v,2v/3). Triples starting at a multiple of four require
24|v in standard mode, 12|v in broad mode since three consecutive integers must divide v/4 or v/2,
respectively, so their lcm is divisible by six. Conversely 4,8,12 then work. For m=2x, odd x>=3, the condition is exactly
P_x=x(x+2)(x+4) dividing v by pairwise coprimality and v<=2N (q=2v/x<=2N).
Odd m overloads on even v are subsumed by 2,6 (15|v and 2v<=N) or P_x (P_x divides L_x). Thus these even cases give precisely surcharge 1/2.

Step 14 [Steps 11–13]. B_N/N has a limit. Truncating x gives finite unions of progressions on scaled intervals.
Even v<=N contribute density 1/24 in standard mode since only multiples of 12 contribute, each 1/2. Above N multiples of 24 contribute 1/48.
Remaining P_x multiples have v/P_x=4 mod 8 since 3|P_x, giving at most sum 1/(16 P_x)=1/960.
Broad mode doubles these bounds (above N the remaining quotients are 2 mod 4). Odd v contribute at most
1/240+sum x/(8 L_x)<=1/240+1/5040 since L_x>=x(x+2)...(x+8)/3 (only a distance-six pair can share 3).
Both sums telescope by differencing successive reciprocal products of two and three factors, respectively.
Indeed the differences have numerators 4 and 6 over the extended products starting at x and x+2.
Pass to limits by summable bounds 2/P_x and x/(2 L_x) on normalized counts, ignoring parity for domination.
Hence limsup saving/N <=1369/20160 standard, <=265/2016 broad. The aggregate relaxation attains floor(B_N)
for all large N. Use every overloaded column at maximum (finitely many since x^5<=3Nx/2 on the odd tail),
otherwise retain the seed. Delete floor(B_N) plus the number of overloaded odd columns from nonoverloaded
eligible evens, each losing four incidences. Enough exist since overloaded evens plus overloaded odds plus
floor(B_N) <=5 B_N, smaller than the eligible count in both modes asymptotically. No sharpness for actual covers.

## Fourier completion and scope
Step 15 [definitions]. For any 1<=r<k use w=1/(k-r). Through every frequency strictly below the (r+1)st speed
in sorted order (including zero and negative reflections), E=sum hits-1 agrees in Fourier data with the sum
of the first r hit indicators. Later combs have period reciprocal speed, hence no such nonzero harmonics,
and their means sum to one. This nonnegative integer-valued completion passes every PSD test on that band
(indices whose differences stay there), including through the third speed for r=3. For r=o(k), kw/2 tends to
1/2, the mean bound. This does not enforce pointwise positivity of the original full E.

Step 16 [Steps 1–15]. The replay also screens normalized five-sets to diameter 16 on quarter grids, three
families per k=6,7,8 on seventh grids (first two phases zero), shifted lifts, tensor squares and the 18 packet
records in EX_W52B_LOCAL_PACKETS. These finite screens supplement the proofs and check AP attainment.
Values for k>=6, crossing below one, the true optimal packet saving and liminf c_k remain open.
