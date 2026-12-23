# Wave 65D · The exact global constant for six offsets

Step 1 [definitions]. Offsets \(V=(V_1,\dots,V_k)\) are distinct vectors in \(\mathbb Z^r\). At time \(t\in\mathbb T^r\), where \(\mathbb T=\mathbb R/\mathbb Z\), point \(i\) sits at
\(\phi_i+\langle V_i,t\rangle\in\mathbb T\). Let \(w(V)\) be the minimum over phases \(\phi\) of the maximum over \(t\) of the largest gap between cyclic neighbours. Then
\(k\Gamma(V)=k\,w(V)/2\), \(a_k\) is its infimum over integer sets, and \(w_k=2a_k/k\). A largest gap of at least \(1-\ell\) means that all points *fit in an arc* \(\ell\) (closed, of length
\(\ell\)). Affine maps \(V\mapsto uV+c\), rotating frames and reflections keep \(w\). Adding a point does not raise \(w\). An integer set is *primitive* if its differences have gcd 1. For \(r=1\)
gaps are affine in \(t\) between meetings of two points, so the maximum occurs at a meeting.

Step 2 [uses THM_W54A_FIVE, THM_W52B_TRANSLATION_GAMMA]. \(w_2=1\), \(w_4=5/8\), \(w_5=1/2\). Five integers have \(w=1/2\) exactly when they form a progression, otherwise \(w\ge1/2+1/288\).
*Triples.* Let \(g\) be the gcd of the differences of three integers. Exactly one difference is an even multiple of \(g\). It belongs to the *even pair*, and the third integer is the *odd point*.
Adding \(1/(2g)\) to \(t\) keeps the distance of the even pair and moves the odd point to its antipode relative to them. So at some time the even pair coincides and the odd point is within
\(1/4\) of it: three points fit in an arc \(1/4\), and \(w_3=3/4\).

Step 3 [two tools]. (A) Arcs \(\alpha,\beta\) with centres at distance \(\delta\) lie in one arc \(\max(\alpha,\beta,(\alpha+\beta)/2+\delta)\). (B) Two open sets of measure below 1 and total
measure at most 1 do not cover \(\mathbb T\). Otherwise both are nonempty and, as \(\mathbb T\) is connected, they overlap in positive measure. Example: the distance of two given points exceeds
\(x\le1/2\) on an open set of times of measure \(1-2x\).

## THM_W65D_NONCOLLINEAR · Points off a line gain one point

Step 4 [1, coordinates]. Let \(3\le k\le6\) and let \(V\) be \(k\) distinct vectors in \(\mathbb Z^r\), not on one line. Claim: \(w(V)\ge w_{k-1}\). A generic integer linear map to
\(\mathbb Z^2\) keeps them distinct and not on a line, and it only restricts the times, so let \(r=2\). For a primitive direction \(\delta\) take integer coordinates \((W,U)\) with \(W\) constant
on lines parallel to \(\delta\), and positions \(\phi+sW+tU\). Points with equal \(W\) form a *class*. Time \(t\) moves the points of a class with distinct speeds \(U\). Time \(s\) moves the
classes rigidly with distinct integer speeds \(W\). The *type* of \(\delta\) lists the class sizes. *Merging* two points of a class means choosing \(t\) at which they meet. We use directions
joining two points of \(V\). The points have to fit in an arc \(0,1/4,3/8,1/2\) for \(k=3,4,5,6\).

Step 5 [2–4, small types]. \(k=3\), type (2,1): merge the pair, then all three. \(k=4\): (3,1): the triple fits in \(1/4\), bring the single point to its centre. (2,1,1): merge, then use Step 2
for the time \(s\). (2,2): by (B) both pairs have distance at most \(1/4\) at some \(t\), then align centres. \(k=5\): (4,1): as (3,1), with \(3/8\). (2,1,1,1): merge, then use \(w_4\). (3,1,1):
the triple fits in \(1/4\), its centre and the two other points fit in \(1/4\) at some \(s\), and the triple sticks out by at most \(1/8\) in total.

Step 6 [2–5, the other types for \(k=5\)]. (3,2): the even pair of the triple has distance \(\sigma\le1/4\) on a set of \(t\) of measure \(1/2\), invariant under \(t\mapsto t+1/(2g)\). There the
triple fits in \(3/8\) if the odd point lies in a certain closed arc of length \(3/4-\sigma\ge1/2\), which happens at \(t\) or at \(t+1/(2g)\). So the triple fits in \(3/8\) on a closed set of
measure at least \(1/4\). By (B), applied to its complement, this set does not lie in the open set of measure \(1/4\) where the pair has distance above \(3/8\). Align centres. If no direction has
a type treated so far, all have type (2,2,1). Then the ten pairs of points form five directions of two disjoint pairs. The replay lists all six such splittings of \(K_5\). Up to names, \(ij\)
belongs to \(i+j\) mod 5. Put \(p_0=(0,0)\), \(p_1=(1,0)\), \(p_4=(0,1)\) by an affine map over \(\mathbb Q\). Then 01∥24 and 04∥13 give \(p_2=(x,1)\), \(p_3=(1,y)\), 14∥23 gives \(y=x\), and
02∥34 gives \(x^2=x+1\). This is the regular pentagon, impossible over \(\mathbb Q\).

Step 7 [2–4, \(k=6\)]. The directions share 15 pairs of points, so one of them has an odd number. Its type is (4,2), (3,1,1,1), (2,2,2) or (2,1,1,1,1). (4,2): the four fit in \(3/8\), the pair
always in \(1/2\), align centres. (3,1,1,1): the triple fits in \(1/4\), its centre and the three other points in \(3/8\), and \(3/8+1/8=1/2\). (2,1,1,1,1): merge, then use \(w_5\). (2,2,2):
apply Step 2 to the three speeds \(W\) and merge the pair of the odd class. At some \(s\) the midpoints of the other two pairs coincide and the merged point is within \(1/4\) of them, so all
points lie in a closed semicircle.

Step 8 [4–7, sharpness and accumulation]. A minimizer for \(k-1\) points together with one point off its line gives equality. So do \(\{0,1\}^2\), \(\{0,1\}\times\{0,1,2\}\) and
\(\{a,b\ge0,\ a+b\le2\}\) with phases \(ab/2\). Hence the least \(k\Gamma\) off a line is \(k\,a_{k-1}/(k-1)=3/2,\ 3/2,\ 25/16,\ 3/2\). This is also the least accumulation value of \(k\Gamma\) on
affine classes of integer \(k\)-sets. If \(F\) is a minimizer for \(k-1\), no set \(F\cup\{n\}\) exceeds it. Conversely let \(V_n\) be inequivalent and primitive with first entry 0. Their orbits
\(H_n\subset\mathbb T^{k-1}\) converge along a subsequence, in Hausdorff distance, to a closed connected subgroup \(H\), and \(w(V_n)\to w(H)\). All coordinates and their differences still map
\(H\) onto \(\mathbb T\), so \(\dim H\ge1\). If \(\dim H=1\), the image of \(H_n\) in \(\mathbb T^{k-1}/H\) becomes small, hence trivial, so \(H_n=H\) for large \(n\). But \(H_n\) determines
\(V_n\) up to sign, a contradiction. So \(H\) is the orbit of distinct vectors not on a line, and \(w(H)\ge w_{k-1}\).

## THM_W65D_SIX_EXACT · \(a_6=48/35\)

Step 9 [statement]. Six distinct real numbers or integer vectors have \(6\Gamma\ge48/35\), with equality exactly for arithmetic progressions. For integers, \(6\Gamma<24/17\) holds exactly for the
affine images of \(\{0,1,2,3,4,5\}\) (\(48/35\)), \(\{0,1,2,4,5,6\}\) (\(18/13\)), \(\{0,1,2,3,4,6\}\) and \(\{0,1,2,3,4,7\}\) (\(7/5\) each). The set \(\{0,1,2,5,6,7\}\) attains \(24/17\). Up to
Step 16, \(V\) is a primitive integer 6-set and \(Q=2T+1\in\{13,17\}\). We find all \(V\) with \(w(V)<T/Q\).

Step 10 [2, 3, two residues mod \(Q\)]. In this case \(w(V)\ge T/Q\). Times \(m/Q\) turn one residue class rigidly against the other through all multiples of \(1/Q\), so centres can be aligned up
to \(1/(2Q)\). (5,1) and (4,2): arcs \(1/2,0\) or \(3/8,1/2\) lie in \(1/2\) by (A). (3,3): a triple lies in no closed semicircle only if the antipode of its odd point is strictly inside the
short arc of the even pair. This cannot hold at both \(t\) and \(t+1/(2g)\), so it is an open event of measure at most \(1/2\). By (B) both triples fit in \(1/2\) at some time, and together they
fit in \(1/2+1/(2Q)=1-T/Q\).

Step 11 [1, collision test]. Let \(M=QH\), \(H=2^h\), and \(V\equiv ux+c\) mod \(M\) with \(uu'\equiv1\). Points \(i\ne j\) of \(V\) meet at some time. At \(nu'/M\) after it the points are at
\(\phi_l+x_ln/M\) up to a rotation, with \(\phi_i=\phi_j\). Suppose that for one pair \(ij\) no phases with \(\phi_i=\phi_j\) keep all gaps below \(T/Q\) at the times \(n=r+Hm\), \(0\le m<Q\),
\(r\) in a list \(R\). Then \(w(V)\ge T/Q\) for all such \(V\), and we call \(x\) *dead*. Phases that do keep them form an open set, so only generic ones matter: \(\phi_l=(a_l+\epsilon_l)/Q\)
with an integer cell \(a_l\) and \(0<\epsilon_l<1\). "Every point has another one strictly ahead by less than \(T/Q\)" compares differences of the \(\epsilon_l\) with multiples of \(1/H\). The
replay runs through all cells with bit masks and decides these systems of strict difference inequalities exactly: one is solvable if and only if no cycle has weight \(\le0\).

Step 12 [2, 11, normalization]. Let \(R=-R\) and \(e=\gcd(x_i-x_j,M)\). Points \(i,j\) meet again after each \(1/e\), and \(n\) such steps move \(l\) by \(n(x_l-x_i)/e\) relative to them, up to a
unit. If this fraction has order \(q\) mod 1, the steps and a reflection put \(l\) into \([0,1/(2q)]\) counted from \(i\). Multiples of \(q\) steps remain and put a next point into \([0,1/q']\),
and so on. If exactly three offsets agree mod \(M\), two of them being \(i,j\), permuting their labels preserves the residue pattern and every sampled displacement modulo 1.
Thus in each integer realization we assign the actual even pair of Step 2 to the tested slots \(i,j\), carrying their phases with them. Then the third is within \(1/4\) at some meeting, and steps do
not move it. If four agree mod \(Q\) and \(H=1\), take a time at which their own largest gap is maximal. They fit in \(3/8\), and two of them meet at an end of that arc, or a small change of time
would widen the gap. Reflect so that the arc starts there, and use steps of \(1/Q\) to put another point into \([0,1/Q]\).

Step 13 [10–12, patterns]. A *pattern* mod \(M\) is a multiset of six residues up to \(x\mapsto ux+c\). Over \(x\) lie the patterns \(x+Mz\) mod \(2M\), \(z\in\mathbb F_2^6\), not of constant
parity since \(V\) is primitive. Adding \((1,\dots,1)\) to \(z\) changes nothing, nor does adding \(x\) if \(M\) is even (unit \(1+M\)). For even \(M\) the lifts with \(z\in\langle1,x\rangle\)
are *trivial*. Start with all patterns mod \(Q\) with three or more residues, drop the dead ones, lift the others, and repeat.

Step 14 [13, exact computation]. Patterns met→left mod \(Q2^h\), \(h=0,1,\dots\). Threshold \(6/13\): 126→13, 243→5, 56→4, 40→3. Threshold \(8/17\): 282→22, 558→9, 110→7, 84→7, 84→6. The last
ones are the residues of the *limits* \(P=012345,\,000112,\,011223\), written as digits, and for \(8/17\) also \(012346,\,012347,\,012456\). Residues of limits are kept without a test.

Step 15 [11–14, all higher levels]. Let \(P\) be a limit and \(x=P+Mz/2\) a nontrivial lift, \(M=Q2^h\). At the times \((r+Hm)/M\) with \(r=0,\pm1\) its points move by \(mP_l/Q+rz_l/2+rP_l/M\).
There are five nodes, \(i=j\) and four free points. So every simple cycle has weight \(A+B/M\) with \(A\in\frac1{2Q}\mathbb Z\) and \(|B|\le5\operatorname{diam}P\), and its sign does not depend
on \(H\) once \(H>10\operatorname{diam}P\). Fix the colliding pair and point order used at the certified anchor. Put \(o_l=e/\gcd(e,x_l-x_i)\), the order of the relative shift in Step 12.
After processing a set \(S\) of points the remaining shifts are exactly the multiples of \(L=\operatorname{lcm}_{l\in S}o_l\) steps (initially \(L=1\)).
The next point has order \(q=o_l/\gcd(o_l,L)\). The odd parts are fixed. Write \(b_l=\min(h,v_2(x_l-x_i))\), including \(b_i=h\).
Then \(v_2(q)=\max(0,\min_{a\in S\cup\{j\}}b_a-b_l)\). Above the cutoff each \(b_a\) is fixed or grows by one per level, with fixed values below growing ones.
Thus no \(q\) decreases and the phase boxes cannot expand. The anchor order remains admissible even if the greedy order changes. Hence a lift that is dead for one such \(H\) with \(R=\{0,\pm1\}\) is dead for all larger \(H\). The
replay kills all nontrivial lifts at every \(H\) up to the first one above \(10\operatorname{diam}P\). So \(w(V)<T/Q\) forces \(V\equiv u_hP+c_h\) mod \(2^h\) for all \(h\), with one \(P\) and
one order of \(V\). Then \((V_i-V_j)(P_a-P_b)=(V_a-V_b)(P_i-P_j)\) mod \(2^h\) for all \(h\), hence in \(\mathbb Z\). So \(P\) has distinct entries and \(V\) is an affine image of it. Threshold
\(6/13>16/35\) leaves only progressions, which already gives \(a_6\) by Step 16. Threshold \(8/17\) leaves the four sets of Step 9.

Step 16 [11, 12, single sets]. The phases below, evaluated at all meetings, bound \(w\) from above. The collision test for the set itself (\(x=V\), all times \(n/(QH)\), \(e=V_j-V_i\)) gives the
same number \(T/Q\) from below.

| \(V\) | \(6\Gamma\) | phases | \(T/Q\) | \(H\) | meeting offsets |
|---|---|---|---|---|---|
| 0,1,2,3,4,5 | 48/35 | (0,2,5,19,9,0)/35 | 16/35 | 1 | 0, 1 |
| 0,1,2,4,5,6 | 18/13 | (0,4,6,20,9,0)/26 | 6/13 | 2 | 0, 2 |
| 0,1,2,3,4,6 | 7/5 | (0,2,3,13,7,0)/15 | 7/15 | 2 | 0, 6 |
| 0,1,2,3,4,7 | 7/5 | (0,14,25,24,23,0)/30 | 7/15 | 12 | 3, 7 |
| 0,1,2,5,6,7 | 24/17 | (0,4,9,9,4,0)/17 | 8/17 | 2 | 0, 1 |
| 0,1,3,4,6,7 | 258/175 | (0,114,93,143,14,0)/175 | 86/175 | 3 | 0, 7 |

Step 17 [uses THM_W65D_NONCOLLINEAR, THM_W56E_NO_CROSSING]. Real offsets with commensurable differences, and vectors on a line, reduce to integers. For other real offsets write the differences in
a \(\mathbb Z\)-basis of the group they generate. By Kronecker's theorem the orbit is dense in the orbit of distinct integer vectors not on a line. So \(6\Gamma\ge3/2\) in all remaining cases,
and Step 9 is proved. Consequently six distinct positive integer speeds of diameter \(D\) and midrange \(m\) with any phases have \(\max_t\min_i\|\alpha_i+v_it\|\ge8/35-D/(4m)\).

## THM_W65D_COLOUR_TYPES · Class sizes modulo 3

Step 18 [2, 3, 8, 9, 16]. Sort a primitive 6-set by residues mod 3. The minimum of \(6\Gamma\) for each list of class sizes is as follows.

| Type | Minimum | Attained |
|---|---|---|
| (2,2,2) | 48/35 | only by progressions |
| (3,2,1) | 7/5 | only by \(\{0,1,2,3,4,6\}\) and \(\{0,1,2,3,4,7\}\) |
| (3,3) | 258/175 | only by \(\{0,1,3,4,6,7\}\), all others have \(6\Gamma\ge3/2\) |
| (5,1) | 3/2 | exactly if the five form a progression, otherwise \(6\Gamma\ge3/2+1/96\) |
| (4,2) | in \([3/2,45/29]\) | upper value: \(\{0,1,3,4,6,9\}\), phases (0,10,222,67,135,0)/261 |
| (4,1,1) | in \([3/2,157/101]\) | upper value: \(\{0,1,2,3,6,9\}\), phases (0,34,370,9,462,0)/909 |

For attainment, take an infimizing sequence of primitive sets of the given type. As in Step 8, translate the first entry to zero and pass to a Hausdorff limit
\(H\) of the orbits \(H_n\) in \(\mathbb T^5\). Uniform continuity of the largest gap gives convergence of the maxima uniformly in the phases, hence of their minima to \(w(H)\).
The quotient torus \(\mathbb T^5/H\) has an identity neighbourhood containing no nontrivial subgroup (take each coordinate in \((-1/4,1/4)\)).
The images of \(H_n\) eventually lie there, so \(H_n\subseteq H\). Consequently \(w(H_n)\le w(H)\), the infimum, and these original sets attain it without changing type.

The first two rows follow from Steps 9 and 16. For (5,1) let the five points \(F\) fit in an arc \(\ell\le1/2\). Times \(m/3\) keep \(F\) and bring the sixth point within \(1/6\) of its centre,
so \(\min(w(F),7/12)\le w(V)\le w(F)\) by (A). Now use Step 2. Steps 19 and 20 prove the other lower bounds.

Step 19 [2, 3, rigid groups]. Two cases have \(w\ge1/2\). (a) A class \(F\) of four is constant mod 12. At some time \(F\) fits in \(3/8\). Times \(n/12\) keep \(F\) and move the others \(p,q\)
by \(n(p-F)/12\), \(n(q-F)/12\). (b) \(V\) consists of three pairs of equal residues \(a,b,c\) mod 24. By (B) any two of the pairs have distance at most \(1/4\) at a common time, the third at
most \(1/2\). Times \(n/24\) keep these distances and move the midpoints by \(na/24\), \(nb/24\), \(nc/24\). For every pattern met, and in (b) for one choice of the third pair, the replay covers
the torus of relative positions: some \(n\) puts the arc \(3/8\) with \(p,q\), or the arcs \(1/2,1/4,1/4\), into a closed semicircle. This closed condition changes only across lines
\(y,z,y-z\in\frac1{48}\mathbb Z\) for the positions \(y,z\) relative to the first arc, so one test point per triangle suffices.

Step 20 [11–15, 19]. Repeat Steps 11–15 with \(Q=6\), \(T=3\), \(M=3\cdot2^{h+1}\) for the types (3,3), (4,2), (4,1,1) and nonconstant parity, dropping also the patterns of Step 19. Units and
translations act independently mod 3 and mod \(2^{h+1}\). Met→left for \(h=0,\dots,3\): 19→17, 111→42, 310→29, 219→18. Left are 17 limits, given by the 2-adic patterns \(P\) of the classes mod 3
(LIMITS6 in the replay), and \(E=(-1,-1,H-1\mid0,0,H)\) over \(P=(-1,-1,-1\mid0,0,0)\). Later levels use the times \(m/6+j/4+r/(2H)\) with \(j=0,1\) and \(r=0,\pm1\). There
\(A\in\frac1{12}\mathbb Z\), and signs are constant for \(H>30\operatorname{diam}P\). At every level all nontrivial lifts die except \(E\). All lifts of \(E\) to \(2M\) die at the times
\(m/6+j/4+r/(4H)\), \(|r|\le2\). Write a descendant offset as \(p+4Hd+3Hz+6Hz'\), where \(p\) is its entry in \(P\),
\(z\) selects the exceptional pair of entries shifted by \(H\) modulo \(2H\), \(z'\) selects the next lift and \(d\) enforces the colour modulo 3.
The \(m/6\) displacement is fixed by colour and parity. In the shifts relative to that time, \(4Hd\) contributes only integers, \(d(Hj+r)\).
The lift terms contribute multiples of \(1/4\), as does \(pj/4\). Thus the cycle constant lies in \(\frac1{12}\mathbb Z\), with perturbation from the
\(pr/(4H)\) terms bounded by \(10\operatorname{diam}(P)/(4H)\) over at most five edges. For \(H>30\operatorname{diam}(P)\) this is below \(1/12\),
and when the constant vanishes the sign is fixed by the numerator. Step 15 therefore transfers this separate descendant test, so \(V\) never has pattern \(E\).

Of the 17 limits only \((-4,-1,2\mid-3,0,3)\) has distinct entries. It is \(\{0,1,3,4,6,7\}\),
with value \(258/175\) by Step 16. For the other sets of type (3,3) the bound \(3/2\) is optimal, since \(w(\{0,3n,6n\}+\{0,1\})\to1/2\) by Step 8.

## Open questions, ceilings, replay

Step 21 [OPEN_W65D_COLOUR_MINIMA]. Are the minima for (4,2) and (4,1,1) equal to \(45/29\) and \(157/101\)? An unreplayed numerical observation from a floating-point search through diameter 34 found no smaller value. Thresholds above \(1/2\) need a version of Step 19 beyond semicircles.

Step 22 [OPEN_W65D_NONCOLLINEAR_SEVEN]. Is \(w_{k-1}\) the least \(w\) off a line for every \(k\ge7\)? As in Step 8 it is an upper bound. For \(k=7\) the question is whether \(7\Gamma\ge8/5\).

Step 23 [informal motivation, independent of the theorem cards]. *Colour averages.* The Fourier ceiling below assumes the colour-averaging setup. At threshold \(1/3+\varepsilon\) the count behind the known bound \(101/100\) gives for type (2,2,2) only
\(\mathbb E|Z-1|\le24\varepsilon-18\varepsilon^2\), where \(Z\) is the number of classes whose two points lie in the same third of the circle. For generic sets \(\mathbb E|Z-1|\to16/27\). So from
\(\varepsilon=1/39\) on, that is for \(6\Gamma\ge14/13\), no Fourier coefficient of \(Z\) gives a contradiction.

*Fixed times.* The fixed-grid obstruction follows directly. The set \(\{0,M,2M,3M,4M,1\}\) with phases \(l/5\) on the first
five has all gaps at most \(1/5\) at all times in \(\frac1M\mathbb Z\). So a finite list of rational times fixed in advance for all \(V\) proves at most \(6\Gamma\ge3/5\). Hence times are counted
from a collision.

Step 24 [replay]. `python3 -OB verify.py` runs all computations in exact integer and `Fraction` arithmetic in about 30 seconds. It also compares the collision test with exhaustive search, turns
60 survivors into rational phases, and tests all 32 sets of diameter at most 8 directly.
