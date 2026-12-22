# Wave 54E — Choosing the reflected pair before sampling the denominator
AI-assisted proof for independent review. Base 9f09fe2eb1ee1ea8a359eddb580300e88c849beb.
LP/MILP search was exploratory. All stated numerical certificates are replayed with integers and fractions.

## THM_W54E_UNIFORM_CONTACT

Step 1 [setting]. Let V_n be sets of positive integers through Cn, 2<C≤9/4, size ≤n+o(n), p_n→0.
Work along a Case 1 weak limit f on position times profinite Haar, with total mass ≤1.
Write [v] for membership, ρ for the totient ratio or its profinite product, and f_j for the mean
at odd class j mod 4. All position statements ignore null sets. Set δ=1/64 and η=1/2048.
First force both classes on the shell δ<2−y<1/4 at 1−ρ<η, uniformly in C.

Step 2 [THM_UNIT_PRESSURE, THM_W38D_P2_NONCOPRIME, THM_W36B_MARGINAL_SATURATION].
Let t be the smaller of the two essential infima on this shell. It is positive by line 2 of
THM_UNIT_PRESSURE (1) since (3−C)/3≥1/4 and near-units have positive relative measure in either class.
Indeed avoid small odd primes, then bound the remaining expected reciprocal sum by its convergent tail.
The integral μ_j(y) from 2y−2 to 2 is ≥δt since the overlap in distances below 2 has length
min(2(2−y),1/4)−δ≥δ. Thus t≥G(ct), c=6δ/19, with G the odd Haar law of 1−ρ at strict sublevels.

Step 3 [2, THM_W36B_STRIP_KILL Step 5, exact sieve]. For least odd P≥1/u, G(u)≥1/(2√P) by Wave 36B Step 5
(avoid primes through P, telescope the squared product over all odd integers, use Markov beyond P).
Thus t>1/1000 since 4t(1/c+2t)<1 up to that point contradicts t≥1/(2√(1/(ct)+2)).
For B≥3 let U_k(B)=∏_{3≤p≤B}(1−k/p) over primes, T(B)=Σ_{p>B}1/(p(p−1)).
Avoiding primes and Markov give G(u)≥U_1(B)(1−T(B)/u). With B=10^6 then 20000, replay gives
G(c/1000)>1/16 and G(c/16)>1/10. Thus 6μ_j/19≥ct>η and the omitted-pair bound forces Step 1.
Consequently only o(n) integers in the shell at 1−ρ<η are missing. Indeed count omissions at
truncated loss <η by weak convergence on finite cylinders. Let the cutoff tend to infinity.
Even at limiting loss equal to η the strict slack ct>η forces fullness. Shell endpoints cost o(n).

Step 4 [THM_RIGHT_CONTACT Steps 2–7, THM_W28B_COPRIME_BUDGET, THM_W28B_NEXT_INTERVAL Step 3].
Put b=C−2. For every fixed P≥2048 and every unit word modulo the product of primes ≤P choose
odd q=2n+D>Cn in that word with q/n→C, ρ(q)→1 and J_q=o(n). Indeed in each fixed right interval
require units at finitely many further primes by CRT. The conditional mean tail loss tends to zero
as the cutoff grows (for each finite progression count multiples, with O(log n) total rounding error).
This leaves positive density at each precision. Use Σ J_q=o(n²) on free q and diagonalize.
All words at fixed P use the same lists. No detection assumption about omissions inside the height is made.

Step 5 [4, signed budget]. On 0<v<q/2 put z(v)=[v]+[q−v], a(v)=1_{z(v)=0}, B(v)=(z(v)−1)_+
and R(v)=B(v)−a(v/2), halving modulo q with reflection. Thus ΣR≤−D/2+o(n).
Outside o(n) exceptions a negative term has either v=2h with h≤D and a(h)=1,
or v odd ≤D with [v]=1. This is the outward-shift classification of Step 4's references:
nonunits and J_q cost o(n), and n−D≤h≤3n/4 costs o(n) even at b=1/4 approached from above
by the height-9/4 check in Wave 28B Phase 2 Step 3. Only this finite classification is needed.
Sum over even v≤2D, expanding B=z−1+a through D. Even subtractions cancel there,
and Σ_{odd h≤D}a(h) plus the remaining odd negative terms cost at most (D+1)/2+o(n)
since the former use absent h, the latter distinct present labels. Hence for any set W⊂(2D,q/2),
with all sums over positive indices and E counting selected evens,

    E(D) + Σ_{even D<v≤2D} B(v) + Σ_{w∈W} R(w) ≤ D/2 + o(n).             (A)

Step 6 [5, THM_UNIT_PRESSURE Step 5]. Apart from o(n) positive m<3n/8, [m]+[2m]≥1
(use the pure test at height 9/4). Pair m≤D/2 of odd 2-valuation with its double.
These pairs are disjoint, of count D/6+o(n) since odd valuations have density 1/3.
So the last sum of (A) is at most bn/3+o(n).

Step 7 [3,5,6, OBJ_W54E_ADAPTIVE_PAIR]. Replace Wave 33B’s three fixed reflections by two
chosen after seeing the low bits, before choosing q. Take 2(b+δ)<1/8. Use all v of even 2-valuation ≥2
with 2(b+δ)<v/n<1/8. Their density per n is H=(1/8−2(b+δ))/6 by the geometric series.
Choose w=v if selected, else w=2v. Discard o(n) pure failures. The w are distinct by valuation parity,
exceed 2D and are below q/2. Both q−w and q−w/2 are odd in the forced shell up to o(n) endpoints.
When both are selected, B(w)=1 and a(w/2)=0, so R(w)=1. Else R(w)≥0 off o(n) errors.
It suffices to count simultaneous small losses. The choice w(v) is independent of which q we now sample.

Step 8 [4,7, adaptive CRT]. Average uniformly over the chosen q at fixed P. For each v and odd
p≤2048 both reflections avoid p with probability 1 for p|v and 1−2/(p−1) otherwise:
the roots w,w/2 are distinct units in the latter case, for either choice of w. Multiply by CRT.
The product depends only on v's divisibilities. Averaging over v gives U_2(2048), since each local
mean is 1−2/p and fixed odd residues are uniform even after the valuation restriction
(truncate valuations first). At 2048<p≤P, conditional on success so far at primes ≤2048 when possible,
each reflected label has divisibility probability ≤1/(p−1). Thus for the two labels together
the expected reciprocal loss sum there is ≤2T(2048). Use Markov at η and 1−ρ≤Σ_{p|label}1/p.
Beyond P each reflection separately is injective for fixed q. Summed over v the tail is ≤3n/P
per reflection by counting multiples up to 3n. Thus the expected failure count among small-prime successes is
≤ (H U_2(2048)n+o(n))·2T(2048)/η + 6n/(Pη), charging the combined tail divided by η once.
Step 3's o(n) omissions cost o(n) by the same injectivity. First send n→∞, then P→∞. This proves

    b/3 ≥ H U_2(2048) (1−4096 T(2048)).                                  (B)

Step 9 [8, THM_CASE2_ALL_HEIGHT]. The product with the last factor exceeds 1087/100000.
Replay floors products at scale 10^16, ceilings the tail terms through 10^6 and adds 1/10^6
by telescoping. Already at b=1/2048 the RHS exceeds 1/6144, and smaller b only increases it.
Thus Case 1 is impossible for 2<C≤2+1/2048, with no conductor restriction. Case 2 gives distance
o(n) to m[1,n], m=1 or 2, along the limit. Subsequence compactness gives the minimum-distance
conclusion before extraction. The unspecified right width in THM_UNIT_PRESSURE is not used.

## BARRIER_W54E_O — exact full-line LP and a separate binary witness

Step 10 [THM_ALL_RAYS, THM_W45C_REPAIR, THM_W34B_MOD6_PRESSURE]. O means x,y>0,
z=x+y<2 and z+min(x,y)>9/4. At shear zero with inputs x,z the only hits up to sign
are x,y,z. On primitive marks one is full or their sum is ≥2, hence the sum is ≥1.
For Q=2,4,8,12 fix primitive residues a,b mod Q (gcd(a,b,Q)=1). Lift independently at
dividing primes. At every remaining odd p put probability 1/p on each of the three kernel
lines and share the remainder equally over unused lines, uniform on nonzero points, then lift.
Each output is Haar there. Local total variation from primitive Haar is 3/(p(p+1)), summable,
so the product is absolutely continuous by truncation. Thus conditional means sum to ≥1.

Step 11 [10, OBJ_W54E_LINES]. Write u(i,a) for the conditional mean on bin i of width 1/112.
Use every nonnegative i,j with i+j+min(i,j)≥252 and i+j+2≤224. Integrate at
112x=i+t, 112y=j+t, 0<t<1, by trimming endpoints, translating to good lines and using L¹ continuity.
The row is u(i,a)+u(j,b)+(u(i+j,a+b)+u(i+j+1,a+b))/2≥1. Impose box and total mass ≤1.
Projection to parity follows by Step 10's lifts (use that law at three for Q=12).
Conversely parity solutions lift unchanged. The reference is NEW from EX_W45C_BITS.
For parity enumerate lexicographic (i,j,a), b=1, keeping i≤j only when a=1, and index cells by 2i+a.
Among 6779 rows, 397 vanish (386 with i≤j), another 218 have value 1/2.

Step 12 [11]. Delete occupied columns and reduce each demand by their load, keeping the 615 positive
demands. Their zero-based indices DUAL in verify.py with multiplier one have load ≤1, value 63/2
by oracle.verify_lp_dual_exact. Thus all actual profiles add ≥9/64 outside NEW and remove ≥(63/2−1)/224
inside it, giving L¹≥31/112. PRIMAL divided by two attains both bounds with mass one.
It also passes the 1420 numerical triangle rows, common pure sums of Step 14 and odd fullness
in bins 186–224. Sharpness is for the line LP, excluding additional integrated prices and nonlinear
disjunctions. Triangle and pure checks here apply only to the step witness.

Step 13 [10, EX_W54E_BITS]. Use MASK in verify.py on width 1/224 bins, even first.
Both parities are full in bins 164 through 169 and 340 through 447. If 224z<340,
then 164<224min(x,y)<170. Otherwise z is full. Thus every strict O passes pointwise off boundaries,
including every residue refinement. Mass 446/448 gives T empty by integrating a putative tiling.

Step 14 [13, BARRIER_W45C_PURE]. At heights 9/4, 11/5, 17/8, 19/9, 21/10, 41/20
the support fits. Check pairs x,2x
for both input parities below one except [1/2,75/112), where x,2x,3x suffice, using sixth-bins.
This gives the W45C pure tests. Exact reflected overlap checks all 182 numerical Q/D/L rows
and the 49 integrated O/M rows, P follows from pairs. Below two h=k=D equal the bit in Wave 34B
Step 13, so check 1526S≥1500 and 1539S≥1539. Both heavy floors pass. Odd fullness around [5/3,2]
gives the near-unit tests with small constants and makes left pressure vacuous. The strip hypotheses
of THM_W38D_ODD_EVEN_PRICE fail. The pointwise O region stays fixed at 9/4 throughout.

For the maximum total mass under these tests and the unit cap, fill even bins 449 and 450 too.
This attains one by monotonicity (no change below two), with T still empty since even bin zero and
odd bin 448 overlap under every translation by (2,s) with s a unit.

Step 15 [14, EX_W54E_SWITCH]. Starting again from MASK, fill odd bin 149 and replace odd bin 448 by the unit mask mod 15
if the product over p>5 dividing the mark exceeds 1−η, else by that mask translated by one.
Mass is (446+8/15)/448 by independence. The lower mask with that last bin empty passes the numerical
and pure tests. Near-units still pass. Even conditioning on avoidance of any odd primes of positive
unit product leaves positive omissions in bin 448. Take mark 1 mod 15 and force enough other primes
outside the avoided set to divide it (their reciprocal sum diverges). Thus local detection fails there.

Step 16 [5,13–15]. Both masks fail the strict mixed M test of Wave 34B Step 12 on even, odd
inputs in bins 2,252 with sum bin 254 (Y>9/8, X+2Y<3). Also at C=9/4 the first two terms of
(A) cost at least (26+48)n/448+o(n)>n/8 by even counts and odd fullness on (7/4,2).
Neither is realizable. Both named bridges remain open at 9/4. Replay with bash reproduce.sh.
