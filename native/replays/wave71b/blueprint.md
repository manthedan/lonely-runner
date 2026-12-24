# Wave 71B · A common grid and two translations

## THM_W71B_LINE

Step 1 [THM_W69B_FIRST_HITS]. Let B≥16 be a power of two, N=2B+4, V a set of k=N−1 positive integers.
After gcd removal write R=max ν₂(V), v=2^(R−d)u with u odd. Suppose depths d≤2 have a strict majority.
We prove L(V)=max over real x of min over v of ‖vx‖ >1/N, with distance to integers.
There are at most B+1 outsiders d≥3. Write P=B/2, D=B/4, M=B², α=B/(B+2), t=2^d/(2B).
For dyadic l=1,2,…,D sample odd a at denominator 2^(R+1)l. A hit has |au| modulo 4Blt below 2αlt.
There is no equality since N has an odd factor >1. Only outsiders can hit. Assume coverage throughout.
Each outsider contributes round(αlt)/t ≤ l to the mean multiplied by Bl, by counting signed odd residues.
We use the half-turn lemma of THM_W69B_FIRST_HITS Step 5. Two shells cannot both have mean one.
Indeed exact later coverage forces deepest units to pair up to sign modulo half their later denominator,
giving coincidences on the earlier shell. Thus there are exactly B+1 outsiders.
At most one t<1 occurs by shell one. Among t=1 inverse units modulo 4B up to sign at most one copy is redundant,
since each repetition costs a unit of excess and the budget is one.
Step 2 [1, common grid]. Equivalently sample a at denominator 2^R P with P not dividing a. Count up to sign,
scaling the total by M/(2^R P) so the grid has B(P−1) points. One may repeat to any common period.
A t-speed hits for centered au modulo tM of magnitude below t(P−α), excluding multiples of P.
Its mass for t≥1 is P−1−(ceil(tα)−ceil(tα/P))/t. For t<1 the mass is P−1/t since Pt is integral.
Thus relative to P−1 the losses for t=1,2,4 are 0,1/2,3/4 and for t≥8 at least α(1−1/P)−1/t>1/2.
With a₁ speeds at t=1 the total excess E therefore satisfies E≤a₁/2−3/2, saving a further 1/4 per t=4.
Step 3 [2, collisions]. Project to signed classes modulo M up to simultaneous negation. Each t=1 covers
its inverse unit times h=1,…,P−1. Let E₁ be their multiplicity excess above their union.
A t≥4 speed has projected weight at most 1/t+1/B per point, by counting integers in an interval of length <tB
in one class modulo M and dividing by t. At t=4 the bound is 1/4 since the interval is shorter than M.
For a given t=1 speed let r be its inverse unit times the deeper odd unit modulo M.
Their intersection mass counts pairs 1≤h<P, |j|≤t(P−1), j≡rh mod M, each worth 1/t, as a lower bound.
Indeed P cannot divide j, and each j fixes a distinct lift for that h.
At t≥8 this mass is ≥1/8. Among P(t(P−1)+1) pairs of integers in [0,P−1] times [0,t(P−1)]
some class of j−rh modulo M occurs at least t/8+1 times by the strict average bound.
If t(P−1)<M all first coordinates there are distinct, so subtract the pair of smallest first coordinate.
Otherwise for each h the centered interval supplies at least floor(2t(P−1)/M)≥t(P−1)/M lifts,
giving at least (P−1)²/M≥1/8 in mass.

Step 4 [3]. At t=4 at most three r up to sign fail the collision test.
Bracket r/M by consecutive reduced fractions u/a,v/b of denominators <P. They satisfy av−bu=1 and a+b≥P
by mediant insertion starting at 0/1,1/1 (between determinant-one neighbors every interior fraction is a positive
integer combination of their vectors, hence has denominator at least their sum). No endpoint equals r/M.
If g=ar−uM and f=vM−br both exceed 4(P−1), then bg+af=M forces a+b=P since (P+1)(4P−3)>M.
Now a,b and g,f are odd. Reversing by sign if needed, g=4P−d with d=1 or 3, and a divides d since a,b are coprime.
The three possible (a,d) determine r modulo M. By Step 1 at most four t=1 speeds can be exceptions for one t=4.

Step 5 [2–4]. E dominates E₁ plus each selected deeper speed's mass on the t=1 union, summed over those speeds.
For t=4 that mass is at least (a₁−4−E₁)/4. For t≥8 it is at least a₁/8−3E₁/16 by Step 3.
Two t=4 would give E≥a₁/2−2+E₁/2, impossible by Step 2 (if E₁=0 and a repeated inverse
modulo 4B occurs, it already overlaps at h=P/2 since 4B·P/2=M, so only three exceptions are possible).
Four t≥8, or one t=4 and three t≥8, also contradict Step 2. Thus at most three t≥4 occur.
Project shell one onto odd units modulo 8B up to sign. Each t=1,2 covers whole classes.
Each t≥4 contributes at most 2/t on a class for t=4,8 and ≤2/t+1/B thereafter, by counting residues in length 4αt.
Thus two such speeds cannot fill a hole. With three, filling one requires one t=4 and two t=8
(for t≥16 the bound is ≤3/16). But then E≥(a₁−4)/4+a₁/4 contradicts Step 2.
Consequently t=1,2 alone cover shell one. If any t≥4 occurs it is unique, with B others of t=1,2.
It cannot fill a hole on shell two projected modulo 16B either, by the same count in length 8αt.
The B others alone then cover both shells exactly, impossible by Step 1.

Step 6 [5]. Let d₂ count t=2. On shell D a t=2 loses 1/2 relative to D since D(1−α)=α/2.
Thus d₂≤B/2, with equality forcing exact coverage and d₂/2 deepest pairs by Step 1.
Their coincidences on shell one cost at least d₂/2 units of excess (each pair has identical hit sets), impossible.
A lone t<1 must equal 1/2, else B others cover the first two shells exactly.
Index odd units up to sign modulo 8B by exponents of three in the cyclic group of order 2B as in Step 1's lemma.
Let x,y be the logs of 5,7, and e=x−y, odd by reduction modulo eight. Use subscripts for translation, so U_j(z)=U(z−j).
Let S be the inverse exponents of t=1, T those of t=2, with multiplicities. Choose S' with one per occupied class
modulo B. Let H on the B-cycle indicate missing classes, h=|H|, A=1−H and a=|A|≥B−d₂>B/2.
Write C for the redundant t=1 count function modulo B, of total ≤1.

Step 7 [6, projected coverage]. On the 2B-cycle the first two conditional means F,G are
F=A+C+T+T₁ and G=S+S₁+(T+T₁+T_x+T_y)/2+U, with B-periodic terms repeated.
Here U is the possible t=1/2 entry on one class modulo B. These formulas count the odds below 2αlt.
Both means dominate one with total excess ≤2 each. Let c count transitions from A to H on the B-cycle,
p=|S'∩S'₁|, r=|S'∩S'_e|. Each transition forces ≥1/2 excess in G on the lift reached by S'₁,
since T+T₁≥1 there. Each double contributes one separately, so c+2p≤4.
On shell four (l=4) at the same projection, half the preceding mean persists by nesting of signed hit intervals.
The new t=1 terms include (S'_x+S'_y)/2 since 7<8α. Each double costs ≥1/2 excess, so r≤4.

Step 8 [7, displacement of holes]. Write d=T(z)+T(z+B) on the B-cycle, L=(d+d₁)/2, Z=(d_x+d_y)/2.
Averaging F and summing G over antipodes gives L=H+I−C and Z=H₁+J−C₁−I−2U,
where I,J are nonnegative excesses of totals ≤1,2 respectively. Since L_x+L_y=Z+Z₁,
the positive part of H_x+H_y−H₁−H₂ has mass at most 4+2|C|, where |C| denotes total multiplicity.
The first sum equals two at least h−c−4−2|C| times (the second equals two h−c times, and the sums have equal mass).
Thus q=|H_x outside H_y|≤c+4+2|C|.

Step 9 [7, antipodal differences]. Write ΔW(z)=W(z)−W(z+B), with norms summed over B consecutive indices.
Put K=Δ(S'+S'₁), so ‖K‖₁=2c+2p. If C is present, F is exact, so ΔT+(ΔT)₁=0,
forcing ΔT=0 by antiperiodicity and B even. Then ‖Δ(S+S₁)‖₁≤2 by G, hence c+p≤2 after deletion.
In all cases q≤8. We next prove c+p≤2 also without C for B=16,64,128.
Write W=ΔT. By F,G we have ‖W+W₁‖₁≤2 and ‖2K+W_x+W_y‖₁≤6.
The antiperiodic integer sequence (−1)^z W(z) therefore vanishes or is constant ±1 on one interval
of length o≤d₂ per B positions and zero elsewhere, with opposite sign on the antipodal interval.
Indeed its variation on a half period is ≤2, bounding its magnitude by one. It has zeros since d₂<B,
so only one rise and fall are possible starting at a zero.

Step 10 [9]. The least absolute e modulo 2B has magnitude m=3,35,93 respectively (replay).
We have o≤B−m. Otherwise at B=64,128 the union of the two intervals shifted by x,y modulo B
has size o+B−m>h+4, impossible since Z≥1/2 there and Z≤H₁+J. At B=16 use o<B/2.
Thus the two shifted alternating intervals cancel on overlap since e is odd, leaving two intervals of length min(o,m)
with alternating signs, viewed modulo B with antiperiodic extension. Hence 2c+3p≤6 by Step 9.
The only remaining violation has c=3,p=0 and equality. The shifted sum must then be supported exactly at the six
transitions and oppose K there. Each interval of length three contains two successive transitions bordering a singleton A.
On those two positions K has the same sign from that single S' lift, contradicting alternation.

Step 11 [7–10, paths]. Label each A position by (−1)^z ΔS'(z), a sign reversing under translation by B.
A step of length 1 between occupied positions preserves it except for p starts modulo B. A step of length e does likewise
except for r starts, since e is odd. Reverse steps have the same counts. Leaving A costs c or q possible starts respectively.
If i+je≡B modulo 2B with j>0, take |i| signed unit steps then j steps by e. Every occupied start must fail
preservation or leave A. The last step cannot leave A since the endpoint is occupied. Hence
a≤(c+p)|i|+4j+q(j−1). At B=32,64,128 take j=1,2,4 and |i|=3,6,12 respectively.
This contradicts a>B/2 by Steps 7–10. For B=256 through 8192 the replay finds 4|i|+12j≤B/2.
For B≥16384 some 1≤s≤16 gives distance u of se to 2B multiples at most 2B/17 by circular gaps.
Also u≥1211 by reduction modulo 32768 (replay). Take j=s times the nearest integer to B/u,
so |i|≤u/2. Then 4|i|+12j≤4B/17+192(B/1211+1/2)<B/2.

Step 12 [6–10, B=16]. Rotate a missing run to start at zero if H is nonempty. Enumerate H with h≤8 and c≤2,
then one S' lift for each occupied class with c+p≤2. Enumerate T dominoes covering both copies of H
by branching at the first uncovered point. Their number is h+1 or h. For h allow one additional S copy over A
or any U. The verifier bounds the shallow contribution from above on both projected shells. In the shell-two check G≥1 it credits 2 on each antipodal class where the exact contribution is 1. At l=4 project modulo 8B. Four times the mean is bounded above by twice S translated
by logs of 1,3,5,7 plus T translated by logs of odds through 13 plus 4(U+U₁), allowing both inverse lifts of
the shallow speed instead of one. Excluding coverage with these upper bounds suffices, and every case fails. This proves the claim at all heights.

## THM_W71B_FOUR

Step 13 [THM_W70B_BANDS]. At k=19,20 with N=k+1 and nine outsiders, failure requires R=4 and one of two
lists of odd inverse exponents modulo 16 (units modulo 64 up to sign), after common translation.
Use S=(0,1,3,5,7,8,10,12,14) or delete 8 and add twice an odd speed with inverse exponent 9 modulo 8.
Let b,c count speeds of valuation two and three. For coverage at denominators 32,64,128,256 the exact conditions
on counts for existence of lifts are b+c≥7 and b≥5 in the first orbit or b≥6 in the second, with b+c≤k−10.

Step 14 [13]. The first two denominators already have coverage. For each odd outsider choose any lift of its exponent
modulo 64. At 128 it hits its translates by (0,1,11) modulo 32, and at 256 by (0,1,11,46,2,39) modulo 64,
the logs of odds through 5 and 11 respectively. For the even outsider use either lift modulo 32 and the lists
(0,1) modulo 16 and (0,1,11) modulo 32, repeated periodically. Project the uncovered sets to residues modulo 8
and 16 respectively. There are 967 and 600 distinct pairs of masks respectively by orbit.
A valuation-two speed with inverse odd-part exponent j modulo 16 covers j modulo 8 and j,j+1 modulo 16.
For each b≤7 the replay forms all unions of b such pairs. Require the first mask covered. Remaining holes of the second
projected modulo 8 cost one valuation-three speed per class. The minima are infeasible below the stated b bounds
and 7−b thereafter. Extend by arbitrary speeds for larger counts, using distinct positive lifts and a top speed 16.

Step 15 [14, finite rational barrier]. Even adding any finite set of rational times whose reduced denominators have
dyadic part ≤256 cannot exclude either orbit. Use b=7,c=0 and two or more top speeds including 16.
Multiply every speed except 16 by a common odd multiple of the odd parts of all those denominators, chosen large.
The scaled speeds alone cover dyadic times through 256 (a remaining top speed handles denominators ≤16).
The new list has gcd one and the same orbit. This barrier includes the modulo-96 condition.

Step 16 [13, continuous test]. Seven odd speeds v in either orbit uniquely hit at a/64 with av≡3 modulo 64
by counting successors not otherwise covered. If L≤1/N then some other speed u must hit at the right endpoint
a/64+(64−3N)/(64Nv) by continuity and finiteness, since v misses immediately afterwards.
As |au| modulo 64 is at least four, u/v≥(4N−64)/(64−3N), namely 4 or 20 respectively.
For odd u replace four by five. Even the endpoint tests can pass in Step 15. Choose a scaled top speed divisible
by every outsider Nv (possible since ν₂(Nv)≤3), so it hits every outsider boundary (j±1/N)/v at zero.
Continuous exclusion for unrestricted lifts and the remaining odd cases is open.
