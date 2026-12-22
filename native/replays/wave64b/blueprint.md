# Wave 64B · Chains of interval contacts and the shifted floor

Step 1 [definitions and screening]. For distinct positive speeds let \(L=\sup_{t\ge0}\min_i\|v_it+\alpha_i\|\), with arbitrary phases and distance to the nearest integer. Use \(k\ge2\). Only integers have an automatic unit period.
Before the argument, exact sweeps for every \(3\le k\le30\) tested consecutive speeds, divisors of 1260, translated progressions, two scales and powers of two. The first four used zero starts and greedy pair-overlap minimization in both orders. All tested \(kL\) exceeded \(47/64\). These finite trials give no optimality inference.
Here width \(w\) means the test \(\|v_it+\alpha_i\|\le w/2\). Use width \(1/k\) through Step 12. Let \(X\) count hits at this width and \(z=\Pr(X=0)=E(X-1)_+\) since \(EX=1\). Widening to \(2L\) covers, so \(0\le z\le2kL-1\). We study even the weaker condition \(z\to0\).

Step 2 [time averages]. All probabilities use limiting uniform time and independent stated randomizations. Write speeds as integer linear forms in a rationally independent real basis after clearing denominators. The basis flow averages to uniform torus measure.
Indeed each nonconstant character has time average zero. Continuous functions are uniformly approximated by convolution with products of \(n^{-1}|\sum_{j=0}^{n-1}e^{2\pi ijx}|^2\), of integral one and vanishing mass off any neighborhood of zero by geometric summation.
This gives density and applies to interval tests by continuous sandwiches since each coordinate is uniform. For bounded windows the same holds for ordering finitely many event times, partitioning a fundamental box by affine comparisons and treating identities as ties. Counts per window are bounded for fixed data.
At fixed \(k\), \(2z=E|X-1|\ge\sin(\pi/k)/\pi\) by testing against the character of the least speed. Only that speed contributes, by integrating over successive periods and summing a geometric progression for each faster speed.

## THM_W64B_CONTACT_CHAINS

Step 3 [statement]. Let \(k\to\infty\). One may omit \(o(k)\) labels in the hypotheses and graph below. Normalize remaining speeds to \(u_i=v_i/M\) for any common \(M>0\), possibly varying. Put \(H_{ij}=H(u_i,u_j)\) equal to the larger term of their reduced ratio, infinite for irrational ratios, and \(E(A)=k^{-1}\sum_{i,j\in A}1/H_{ij}\) including the diagonal.
Suppose some \(B\subset\{1\le u_i\le S_0\}\) has \(b=|B|/k\ge b_0>0\), \(E(B)\le C\), for fixed constants. Using only the remaining (non-omitted) normalized speeds, write \(p_S=\#\{u_i>S\}/k\), \(m_S=k^{-1}\sum_{u_i\le S}u_i\). Require
\[
 \liminf_{S\to\infty}\limsup_{k\to\infty}p_S(1+m_S)^2=0.
\]
If \(z\to0\), for every \(\epsilon>0\) there are fixed \(R,h,\eta>0\), independent of \(k\) and the edge-deletion set, such that eventually the graph \(H_{ij}\le Rk\), even after deleting any edges of total \(\sum 1/H_{ij}\le\eta k\), has a radius-\(h\) ball containing at least \((1-\epsilon)k\) labels.

Step 4 [2–3, two grids]. Use the time coordinate \(x=kMt\). Each label has intervals of length \(1/u_i\) and period \(k/u_i\). Relative to a typical specified endpoint of \(i\), the specified endpoints of \(j\) have mean counting measure of density \(u_j/k\) for irrational ratios, by rotation averaging as in Step 2 (replace each character integral by a finite geometric sum divided by its length).
Otherwise their measure is \((u_j/k)d\) times counting measure on a translated grid of spacing \(d=k/(H_{ij}\min(u_i,u_j))\). Indeed the residues of successive \(i\)-events visit each point of a translated subgroup equally often. For \(u_i/u_j=a/b\) reduced the subgroup has order \(a\) and spacing \(k/(a u_j)\). Use \(d=0\) in the irrational case.
Thus ordered end-start pairs per unit time with signed separation in any interval of length \(l\) have rate at most \(u_i u_j(l+d)/k^2\).

Step 5 [4, averaging]. From a uniform time origin take two independent uniform offsets in \([0,T]\). The probability of label \(i\) hitting the first point and \(j\) the second is at most \((1+d/T)/k^2\), including \(i=j\).
Indeed condition on the first hit and its position inside its interval. The second displacement has the law of a difference of uniforms, independent of the translated first snapshot. The grid measure after averaging just one uniform has density at most \((u_j/k)(1+d/T)\), and further averaging preserves the bound. Integrate over the second interval length.
Hence the window average of the hit count for \(A\subset\{u_i\ge a\}\) has mean \(|A|/k\) and variance at most \(E(A)/(aT)\).

Step 6 [3–4, consecutive contacts]. Retain the prefix \(u_i\le S\) for fixed \(S\ge S_0\). Its uncovered density is at most \(p_S+z+o(1)\) including omissions, and its excess at most \(z\).
In start order retain only intervals setting a strict record for right endpoint, taking the longest at tied starts and breaking remaining ties by index. Records suffice for the union. At a covered point call its latest started record the owner.
Between successive records sum positive gaps and absolute overlaps per unit time. Gaps count holes exactly and overlaps cost at most the excess, by adding intervals in order. Boundary errors vanish on long windows. Thus the rate of transitions with absolute separation of previous end and next start above \(\delta>0\) is at most \((p_S+2z+o(1))/\delta\).

Step 7 [4,6]. Two owners sampled as in Step 5 lie within graph distance \(n\), except on an event of probability at most
\[
 Q=T\left((p_S+2z+o(1))/\delta+2\delta m_S^2+S/R+2S\eta\right)+Tm_S/n .
\]
This assertion concerns samples both owned. Indeed all intervening record starts lie in the window. More than \(n\) starts costs the last term by their rate. For short transitions outside the graph apply Step 4 with \(l=2\delta\). The grid errors cost at most \(S/(kH_{ij})\) each, summed over heights above \(Rk\) and both orientations of deleted edges. Same-label transitions need no edge.
For fixed \(T\) make \(Q\) arbitrarily small eventually. Choose small \(\gamma>0\), then fixed \(S\) with \(\limsup p_S(1+m_S)^2<\gamma^2\). Take \(\delta=\gamma/(1+m_S)^2\) per instance, bounded below for fixed \(S\). Then increase \(R,n\) and decrease \(\eta\).

Step 8 [5,7]. The probability of two owners in \(B\) is at least \((b-z)^2\) for large \(k\) by conditional independence given the window, since losing hits to ownership costs at most the excess. If \(r k^2\) ordered pairs in \(B^2\) are within distance \(n\), Step 5 gives \((b-z)^2\le Q+r+C/T\).
Some radius-\(n\) ball therefore misses at most \(k(2z+(Q+C/T)/b)\) members of \(B\). Call its captured members \(G\).
Let \(U\) be prefix labels outside the concentric radius-\(2n\) ball. The probability of owners in \(U,G\) respectively is at most \(Q\). It is at least
\[
 (|U|/k-z)|G|/k-\sqrt{C/T}-z
\]
by replacing the second owner test with the hit count of \(G\), then applying Step 5 and Cauchy–Schwarz to window averages. Choose \(T\) large, then make \(Q,p_S\) small. This proves Step 3.

Step 9 [8, necessary intermediate heights]. In particular some fixed \(\theta>0,R<\infty\) force \(\sum_{k^\theta\le H_{ij}\le Rk}1/H_{ij}\gg k\) even after the allowed omissions. Otherwise use Step 3 with \(\epsilon=1/4\), deleting this strip for \(\theta=1/(4h)\) whenever its mass is small.
Height is submultiplicative along paths, so any resulting ball has at most \(k^{2h\theta}\) members by counting possible reduced ratios to its center. This contradicts Step 3.

Step 10 [5, automatic scale condition]. Normalize by the median remaining speed. For upper bands \(A_j=\{2^j\le u_i<2^{j+1}\}\), \(j\ge0\), let \(q_j=|A_j|/k\). Suppose \(\sum_j E(A_j)^2/q_j\le C_1\) uniformly, ignoring empty bands. Then along any sequence with \(z\to0\), pass to a subsequence with each \(q_j,E(A_j)\) convergent, using the same letters for limits.
In windows of length \(1/2\) the probability of lying entirely in one slow interval of speed at most one is at least \(1/4-z-o(1)\). Count possible initial positions by shortening each such interval by half a unit and subtract excess.
For \(j\ge1\), write \(Y_j\) for the window-average band count and \(F\) for the slow-window event. Then \(E[1_F Y_j]\le z\) since every band hit is excess on \(F\), so \(q_j\Pr(F)\le z+\sqrt{\operatorname{Var}Y_j}\). Thus Step 5 gives \(q_j^2\ll 2^{-j} E(A_j)\) in the limit by Cauchy–Schwarz, with a uniform prelimit error tending to zero.
The same argument for the entire tail starting at \(J\ge1\) bounds its limiting upper mass by \(O_{C_1}(2^{-J/2})\), summing standard deviations since \(E(A_j)\le\sqrt{C_1}\). Hence no mass escapes.
Now \(\sum_j 2^{2j}q_j^3<\infty\) by the hypothesis on finite partial sums. Thus \(q_j=o(2^{-2j/3})\). Some fixed band has positive limiting mass, furnishing \(B\). At \(S=2^J\), the tail is bounded by the sum from \(J\) and the truncated first moment by \(1+\sum_{j\le J}2^{j+1}q_j\). These are respectively \(o(2^{-2J/3})\) and \(o(2^{J/3})\), proving Step 3's hypotheses on this subsequence.

Step 11 [3,8, obstruction from one band]. Suppose the anchor \(B\) also satisfies
\[
 \lim_{D\to\infty}\sup_{k,x>0}\sum_{i\in B:H(x,u_i)>D}1/H(x,u_i)=0.
\]
This alone gives bounded \(E(B)\) by counting low ratios. Under the scale condition of Step 3 it rules out \(z\to0\).
Indeed take \(\epsilon<b_0/2\) and the resulting \(h,\eta,R\). Start at \(D_0=B\). Inductively let \(D_{j+1}\) consist of labels at height at most \(L_j\) from some member of \(D_j\), including itself. For fixed previous cutoffs, \(D_j\) is contained in finitely many fixed rational dilates of \(B\), each satisfying the same tail test by changing \(x\).
Choose \(L_j\) so the sum of reciprocal heights above it from any one label into \(D_j\) is below \(\eta/(2h)\). Delete all such edges for \(0\le j<2h\), within budget. Every path of length at most \(2h\) from a given member of \(B\) now reaches only boundedly many labels by multiplying ratios. Yet the large ball contains a positive fraction of all labels in \(B\), a contradiction.

Step 12 [10–11, concrete regimes]. A sufficient tail test in Step 11 is that, after one rescaling, the band consists of integers in \([N,2N]\) with gcd of any \(r\) distinct entries at most \(D_0'\), for fixed \(r\ge2,D_0'\ge1\).
Its size is \(o(N)\) uniformly. For each prime above \(D_0'\) at most \(r-1\) entries are divisible by it. Sieve any fixed finite collection by periodicity, then grow the collection. The remaining proportion tends to zero since the reciprocal Euler products dominate harmonic sums up to the last prime, apart from fixed factors.
For a rational probe \(a/b\) in lowest terms and entry \(v\), reciprocal height is \(g/\max(a,bv)\), \(g=\gcd(a,v)\). Irrational probes give zero. The terms with \(g\le D_0'\) sum to \(o(1)\) as \(N\to\infty\), and for bounded \(N\) their high tail vanishes uniformly.
Each larger divisor occurs at most \(r-1\) times. At most \(r-1\) entries have \(g>a(D_0'/a)^{1/r}\), since the gcd of any \(r\) such divisors is at least \(a/\prod(a/g)>D_0'\). Other large-divisor terms total at most \((r-1)\tau(a)(D_0'/a)^{1/r}=o(1)\) as \(a\to\infty\). Indeed \(\tau(a)\ll_r a^{1/(2r)}\) by bounding each prime-power factor \(e+1\le p^{e/(2r)}\) up to constants at finitely many small primes. Bounded \(a\) gives boundedly many large-divisor terms. This proves the uniform tail.
Consequently there is a uniform positive gain above \(kL=1/2\) for each fixed regime below, by contradiction and Step 2.
* At least a fixed fraction of all labels belong to the top band \([\max V/2,\max V]\) and satisfy this gcd test together, with arbitrary others. Use \(M=\max V/2\).
* In every dyadic band at or above the median the test holds, allowing a separate rescaling in each band. The uniform row bound gives \(E(A_j)\ll q_j\), so Steps 10–11 apply. This includes bounded gcd of every \(r\)-tuple globally, with no speed spread bound.

## BARRIER_W64B_TIME_DOMAIN

Step 13 [2, full time]. For each fixed phase vector the infima over distinct positive reals and integers coincide. In Step 2 write \(v=A\beta\) with integer rows. Round \(n\beta\) to an integer vector \(w\) for large \(n\), so \(Aw\) is positive and distinct. Its entire orbit lies in the closure of the real orbit, hence \(L(Aw;\alpha)\le L(v;\alpha)\) simultaneously for every phase vector. Reverse inclusion of speed classes gives equality of infima.

Step 14 [finite window]. On \([0,1]\) unrestricted positive reals give infimum zero by taking tiny speeds. Even normalized by \(\min v_i=1\) the sharp universal infimum of \(kL_{[0,1]}\) is \(\sqrt2-1\). Put \(s=1/\sqrt2\), \(f(t)=\min(1,2s-1+2\min(t,1-t))\).
For any \(v\ge1\) each fiber of \(vt+\alpha\) modulo one in this window has total weight at most \(v\). For at most one point this is immediate. For \(n\ge2\) points put \(x,y\) equal to the two outer margins and \(d=x+y=1-(n-1)/v\).
Their two outer weights sum to at most \(4s-2+2d\le1/(1-d)\) by tangency at \(1-s\). Therefore total weight is at most \(n-2+1/(1-d)\le v\). Integrating fibers, a width-\(w\) comb captures weight at most \(w\). Since \(\int f=1-2(1-s)^2=2(\sqrt2-1)\), covering proves the bound.

Step 15 [14, sharpness]. For \(k=2m\), set \(w=(\sqrt2-1)/m\). Use \(m\) speeds one with consecutive width-\(w\) time intervals filling \([1-s,s]\), and \(m\) speeds \(1/s\) with consecutive width-\(sw\) intervals filling \([0,1-s]\) and repeating on \([s,1]\). Choose each phase as minus speed times its first center. Distinct perturbations keeping minimum one change clearance by at most the largest speed perturbation. Thus every even size has this infimum, and adding one label gives the same limiting value for odd sizes.

Step 16 [scope]. The replay checks finite arithmetic only. At each greedy step try centers \(j/(2k)\) and minimize total overlap with previous hits. The two-comb intersection follows by summing interval intersections on the grid of Step 4.
Integer endpoint sweeps bracket \(kL\) to width \(1/64\). For powers of two, iterate doubling on the surviving intervals after each strict avoidance test. Endpoints alone cannot witness strict avoidance, an open condition. The first ten powers also admit a direct cross-check. The unrestricted full-time liminf remains open. Step 3 permits dense height graphs such as consecutive integers, and Step 14 is not a full-time construction.
