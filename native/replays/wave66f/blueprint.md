# Wave 66F — Unit averages and unshifted smooth replacements

Step 1 [definitions]. Write S for the positive 2,3,5,7-smooth integers, S(X) for their count through X, and G={2,4,6,12}.
A core c is positive and coprime to 210. The core of v is what remains after removing these four prime factors.
Write P_N=g[1,N], L(V)=max_t min_{v in V} ||vt|| with distance to the nearest integer. All starts are zero.
**Single-core theorem.** For any g in G, N>=k>=15, V a k-set of positive integers through 20k,
and V symmetric-difference P_N contained in cS for one core c, L(V)>=1/(k+1).
The theorem concerns actual times. Steps 13–15 give separate statements for many cores and full local tests.

Step 2 [unit averaging]. Sampling a Haar unit of the profinite integers modulo M gives each unit mass 1/phi(M).
Indeed reduction between unit groups at nested moduli is onto by prime-power lifting and CRT, with equal fibers.
For h=gcd(v,M), the congruence va=-e mod M requires h|e and has at most h unit solutions.
For t=(a+x/n)/M a strict hit ||vt||<1/n requires such an e with |vx-ne|<M. Closed hits allow equality.
This counts arbitrary near misses of alignment, even when the reduced denominator grows with n.

Step 3 [uses 1,2]. Set n=k+1. Call q a hole when 1<=q<n and gq is absent. There are r holes and r insertions outside P_k.
Put M=gq, d=n-q. Take a unit a mod M and x=d/n if q>n/2, or any 1/2<=x<=d/n otherwise.
All retained gi clear at t from Step 2. Indeed for q not dividing i the initial distance is >=1/q
and the displacement is ix/(qn)<=d/(qn). For i=bq, b>=2, necessarily q<n/2 and 1<=bx<=n-1.
For an insertion, e=0 requires v=bM with b>=2 and bx<1, hence bd<n. Call such a multiple with bd<n a partner.
Since (b-1)n<bq<bn, the quotient v/g specifies b and then q uniquely. Height forces b<=10.
If all holes have partners, they exhaust the insertions. At t=1/(gn) all speeds clear, since no bq is divisible by n.
Thus L<1/n requires an unpartnered hole. Each partner of a hole in cS belongs to cS since b<=10.

Step 4 [uses 2,3]. More generally, with no smoothness assumption, L<1/n forces some hole with 14rM>=n phi(M).
For q>=2n/5 fix x=min(1/2,d/n). Counting nonzero multiples of h separately on each side of zero gives
at most max(2M,M+vx)/(nh) choices (sum the positive parts of M+vx and M-vx, then divide by nh).
Since M>=4n/5 and vx<=10n, Step 2 bounds the hit probability by 14M/(n phi(M)).
For q<2n/5 use uniform x in [1/2,3/5]. The possible nonzero multiples number at most (2M+3v/5)/(nh).
Each consumes at most min(1,20M/v) of this interval. Their product is <=14M/(nh).
Apply the union bound to the unpartnered hole. This obstruction also applies to insertions shared across cores.

Step 5 [uses 4]. For X>=32768 one has 62 S(X)<X. Check the left endpoint and every jump through 2^25
by enumerating the four exponents. For 2^j<=X<2^(j+1), j>=25, use 62(j+1)^4<2^j by induction.
For c=1, r<=S(k) and phi(M)/M>=8/35. Thus 14rM<n phi(M) when n>=32768, since 14*35/8<62.

Step 6 [uses 1–3,5]. Suppose c>1, hence c>=11. Write q=cm with m smooth, B=gm, M=cB.
At x=min(1/2,d/n) each smooth-part insertion v=cw (w in S) has e=cj with |j|<(M+vx)/n<=16/c,
using gq/n+20 min(1/2,1-q/n)<=16. Thus only c=11,13 can have j nonzero, then j=±1.
Such a hit fixes one unit mod B, requires gcd(w,B)=1 and |wx-nj|<B. It needs n<cB/(c-10), and j=-1 needs n<B.
There are at most S((n-1)/c) insertions in cS because r is at most this count. Their unit cost in classes
is at most (1+1_{n<B}) S((n-1)/c)<=2 S(B), less than phi(B) for B>=32768 by Step 5.
For smaller B enumerate c,g,m and max(16,q+1)<=n<=floor(cB/(c-10)). Where the first cost does not suffice,
even counting all eligible (w,j) with cw<=20(n-1) gives fewer than phi(B) classes (verify.py bounds).
Consequently one may fix a unit mod B avoiding these hits for c=11,13.

Step 7 [uses 6]. The remaining insertions are gi with n<=i<=N. Since N-k<=floor(N/c), D=N-k<=k/(c-1).
A nonzero hit requires |ix-nj|<q, j=-ia mod q. Only j=1 is possible since ix<=11n/20 and q<n.
It requires q>9n/20. For c=11,13, lift the chosen unit modulo B by the c-1 nonzero choices modulo c.
Bad indices i are fixed modulo m and each rules out at most one lift, hence at most ceil(D/m)<=3 lifts are lost.
For c>=17 we can choose -1/a modulo q outside the D consecutive indices, then lift a to a unit modulo M.
Indeed D<q/4 and two units separated circularly by >=q/4 are 1 and floor(q/2) for odd q,
or 1 and q/2 minus 1 or 2 for even q (subtract 1 when 4|q, else 2), as q>=17.
This clears an unpartnered hole and proves the theorem for every c>1.

Step 8 [uses 3]. For c=1 and 73<=n<=32767 verify intervals [A,B] of n together. For a given q in S trim A to max(A,q+1).
A bound T on N initially comes from N-S(N)<=B-1. Starting at B-1 iterate t -> B-1+S(t) to the first fixed point.
Include the following run of smooth indices to get the last t with t-S(t)<=B-1.
For each q seek one unit a avoiding nonzero hits by all insertions. Put s=x/n and enclose s in [l/D,u/D].
Use x=d/n, so s=(n-q)/n^2 has endpoint minima and maximum at an endpoint or at n=2q.
Alternatively when 2q<=A use s=b/(96A), 48<=b<96, b B^2<=96 A(B-q). This gives 1/2<=x<=d/n
since (n-q)/n^2 decreases there. The unit can depend on the hole and interval.

Step 9 [uses 8]. For each smooth v<=20(B-1) outside P_(A-1), reject a if any nonzero e=-av mod M
lies strictly between vl/D-M/A and vu/D+M/A. Test the first possible congruent integer, skipping zero.
For nonsmooth gi (meaning i outside S) necessarily A<=i<=T. Test each nonzero j in
(Al/D-q/A,Tu/D+q/A) for any such i=-j/a mod q. Reject on existence. Passing suffices by Step 2.
If f possible q fail this test, at most f insertions can be nonsmooth by the injective pairing of all other actual holes.
Thus at most f nonsmooth indices occur in [B,N]. Shrink T accordingly and retry the failed rows.
Bisect stalled intervals, restarting the bounds. Replay ends with no failed rows in any band.

Step 10 [uses 1]. For c=1, 16<=n<=72, take all smooth speeds through 20k and the ordered list of remaining possible
speeds gi through 20k, i outside S. The latter must be a prefix containing every such i<=k.
For each prefix length p<=k we may use k-p smooth speeds. At rational a/b a strict hit is exactly
(av+z) mod b <=2z for z=floor((b-1)/n). Sieve the first hitting prefix index by solving av=r mod b for |r|<=z:
divide by gcd(v,b) when it divides r, invert and lift. Every prefix missing that hit and all earlier hits
requires one of the hitting smooth speeds. Collect this clause as a bit mask. An empty clause refutes the prefix.

Step 11 [uses 10]. Use reduced 1<=a<=b/2 with b=gn or 2<=b<=Hk, enlarging H only for surviving prefixes.
More than k-p pairwise disjoint clauses suffice. Otherwise branch on each member of a shortest unsatisfied clause,
removing the clauses it hits and decrementing the budget. Greedily packing disjoint surviving clauses prunes the same way.
Deferring a branch search to a larger H never refutes a case. All 228 pairs (k,g) are excluded by H<=9 plus gn.
Steps 5–11 prove Step 1. These finite exclusions use integer inequalities throughout, including at equality.

Step 12 [uses 1]. Sharpness holds even with a change. Replace 36 by 72 in 2[1,19]. At 1/40 clearance is 1/20.
At radius 1/20 extend closed intervals from 0 to 1/2 by taking the farthest right endpoint (20j+1)/(20v)
among intervals containing the frontier, then reflect. Replay certifies coverage, so L=1/20.

Step 13 [uses 2]. Independently fix any integer M>=2, n>=3 and positive integer v different from M.
Sample a unit mod M and x uniformly in (1/2,1). The probability of a closed hit is at most 4M/(n phi(M)).
Indeed e=0 is impossible. Put A=nh/M, T=v/(2M). After multiplying probability by n phi(M)/M, an upper bound is
A/T times the sum of overlap lengths of [T,2T] with [jA-1,jA+1], j nonzero integral.
For A<=2 the pointwise multiplicity is at most 1+2/A. For 2<A<=4 use disjointness.
For A>4 only positive j contribute. If J>=2 intervals overlap in positive length, the first index i satisfies
T<iA+1 and 2T>(i+J-1)A-1, hence i>=J-1. Thus T>(J-1)A-1/2.
For J>=3 this gives T>=JA/2, sufficient since length is at most 2J. For J=2 and T<A the last interval contributes
at most 1, hence total <=3 and 3A/T<4. For J=2 and T>=A use total <=4.
For J=1 use length <=2 if T>=A/2, else length <=1 and T>(A-1)/2. Zero overlaps are trivial.
For M=2, odd n>=7 and v=n+2 the probability is 8/(n+2), proving sharpness of the coefficient 4.

Step 14 [uses 13]. Thus replacing a deleted row M on all unit lifts through its outer half at radius 1/n
requires at least ceil(n phi(M)/(4M)) other speeds, with no height assumption. Missing mass is at least
1-4KM/(n phi(M)) for K columns. For M=cB and columns cw project to units mod B and use B in place of M.
In particular a smooth B costs >=2n/35 columns. In a shifted test a phase can cancel a nonzero residue:
for M=4, v=1, phase -1/4 hits the entire a=1 half-row at every n. The unshifted price tends to zero.

Step 15 [uses 1,12]. For disjoint core edits of P_N with 15<=k<=N, final height <=20k, assume each deleted gq
is covered by its own core's installed speeds at all (a+x/(N+1))/(gq), gcd(a,q)=1, |x|<=1, radius 1/(N+1).
Suppose k<N and choose a core saving at least one speed. Perform just this edit and restore deleted speeds to reach N-1.
Its height is <=max(gN,20k)<=20(N-1). The seed covers by two neighbors among 0,gt,...,Ngt.
The least hitting index q has gcd(a,q)=1 by division. Thus the test gives L<=1/(N+1), contradicting Step 1 at N-1.
In particular the maximum total saving is zero, attained by doing nothing. Cross-core assistance remains open.

Step 16 [finite optimization]. For k=15,...,200 generate the four families in verify.py candidates and deduplicate.
Apart from [1,k], 34,848 sets each have a rational a/b checked by k min(av mod b,-av mod b)>=b for every v.
This is exact pruning at 1/k. The set 2[1,199] union {3969} attains 1/200 by t=1/400 and the neighbor bound.
Thus the sampled minimum kL is 1 and the sampled minimum (k+1)L is 201/200, excluding the consecutive baseline
and the separate Step 12 control. No classification of all equality cases or unrestricted LRC proof is asserted.
