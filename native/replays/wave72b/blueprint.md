# Wave 72B · Predicting binary digits and lifting dyadic covers

## THM_W72B_DIGIT_PREDICTION

Step 1 [setup, THM_W70B_DIGITS Steps 1–3]. Let V have k distinct positive integer speeds, N=k+1 and L(V)=max over real x of min over v of ‖vx‖, distance to integers.
Remove the gcd. Write R=max ν₂(v), d=R−ν₂(v), v=2^(R−d)u with u odd. Suppose d≤2 has a strict majority.
For odd k take dyadic B≥16 with 2B<N≤4B. Write M=N/2=B+s, α=B/M, P=B/2=2^J and D=P/2.
There are m≤M−1 outsiders d>2, of dyadic parameter t=2^d/(2B)≥1/D. Test odd a at denominators 2^(R+1)l with dyadic 1≤l≤D.
At N=4B use the half-open hit interval [−1/N,1/N) for signed residues of vx. Shell one suffices by the cited result.
At a directed miss the only possible equality is +1/N. Since all speeds are positive and finite in number,
a sufficiently small positive time shift gives strict clearance for all of them.
Henceforth N<4B. Only outsiders hit (‖vx‖≤1/N), with no boundary equalities.
Suppose all tests covered. Write A_l=round(αlt)/t, and A'_l=A_l−(l/2)·1{l>1, lt=1}.
Then Σ A'_l≥Bl, while Σ A_l/(Bl) is the ordinary mean. Two ordinary means cannot both be one.
These are the nested entry charge and half-turn lemma of the cited steps. In particular shell one forces at least B speeds with t≥1.

Step 2 [1, growing lower edge]. A miss follows for s≥3 and s²<B+s. Choose dyadic q with 2q≤s−1<4q, so q<D.
Let c=1−α>(s−1)/B=y. For t≥1 the loss l−A_l=round(clt)/t is at least floor(2ylt)/t−floor(ylt)/t.
Summing over dyadic D/q≤l≤D telescopes to a lower bound y(2D−D/q)+({yDt/q}−{2yDt})/t, with braces denoting fractional part.
The difference is nonnegative since 2yDt is integral except possibly for t=1, when yD/q lies in [1/2,1).
Thus B such speeds exhaust the entire adjusted loss budget (m−B)(2D−D/q)≤(s−1)(2D−D/q).
All losses are nonnegative. Equality forces exactly B speeds with t≥1, and no t=1/D since its adjusted loss on D is positive.
So the ordinary means on shells one and D are both one, impossible. The cases s=1,2 follow from THM_W70B_DIGITS and THM_W71B_LINE.

Step 3 [1, tail test]. For any dyadic 2≤Q≤D, sum A'_l−αl over l≥Q, using round(z)=floor(2z)−floor(z).
Per speed this gives ({αQt}−{αPt}−1{Qt≤1}/2)/t. Its average over outsiders must be at least
α(P−Q)/m≥α²(1/2−Q/B). At Q=2 the expression is ≤2α−1 for every t, since floor(2αt)≥t for t≥1
and the entry term costs at least one otherwise. In particular 2α−1<α²(1/2−2/B) suffices for a miss.

Step 4 [1,3, uniform prefix test]. For B≥16384 take a binary prefix a=floor(d₀α) with d₀=2^h, 6≤h≤14.
For Q=2^j with j=h−b>0 and b in {3,4,5,6}, use one column per shell l<Q and one combined tail column.
In the first columns upper bound A'_l−αl by using the left limit at (a+1)/d₀ for the rounding and a/d₀ for the subtraction,
capped at 1/(2t). In the tail use min(1, (a+1)Qt/d₀−floor(aQt/d₀)−1{Qt≤1}/2)/t minus (a/d₀)²(1/2−Q/d₀).
Drop the negative final fractional part from Step 3. Every column must have nonnegative average.
Use rows for dyadic 1/Q≤t≤64. Smaller t have zero early hits and larger entry penalty, hence are dominated by 1/Q.
For t≥128 use 1/256 and 1/128 respectively before the tail subtraction. The replay scales rows to integers, rounding the
scaled tail subtraction down, and discards prefixes only with nonnegative weights giving a strictly negative dot product on every row.
Starting from all five-bit prefixes with leading one, only 72 length-14 prefixes survive. Each forces α>63/64 or distance <18/16384
from one of 3/5,9/14,2/3,7/10,5/7,5/6,11/12,13/14. Endpoints of binary cells cannot occur here.

Step 5 [1, mass and order]. Let z_r count t=2^r divided by Bt, Z=Σ z_r and X_i=Σ z_r {2^(i+r)α} for 0≤i≤J.
Then D_i=X_(i−1)−X_i=Σ A_l/B−αlm/B≥αl/B with l=2^(i−1). Also D_i≥z_(1−i)/2 for i>1 by the adjustment.
Since X₀≤αm/B≤1, negative indices carry mass ≤2. Nonnegative indices have Σ 2^r z_r≤2. Thus Z≤4.
Subtracting all entry charges gives X₀−Σ_{r<0} z_r/2≥(P−1)α/B. The negative-index terms on the left are nonpositive.
Hence S₀≥(P−1)α/B>1/5 where S_j=Σ_{r≥j} z_r. Some 0≤p<22 has z_p−S_(p+1)≥δ=2^(−26).
Otherwise S_j≥2^(−j)S₀−δ by iteration, so S₀+Σ_{j=1..22} 2^(j−1)S_j>2, impossible by the first moment.

Step 6 [5, one-sided prediction]. Let b_j be the binary digits of α after the point, zero at j≤0. Then
Σ z_r b_(i+r)=2X_(i−1)−X_i=X_(i−1)+D_i. Put ε=δ/16. Record p and the first p digits.
Record floor(X_(i−1)/ε) for i=1,…,J as a nonincreasing sequence with O(1) changes. Also record positions with D_i>ε
and their target bits b_(i+p), at most 1/ε exceptions. To encode the past contribution C_i=Σ_{r<p} z_r b_(i+r),
sample n=ceil(16 log(4J)/ε²) shifts independently with probabilities z_r/4 for r<p, assigning residual probability to a dummy zero.
Four times the sample mean of the corresponding bits approximates C_i within ε simultaneously for all i for some sample.
Indeed a centered Bernoulli has log moment generating function ≤s²/8 since its second derivative is a tilted variance ≤1/4.
Exponential Markov bounds give total failure probability ≤2J exp(−nε²/8)<1. Record this one list of shifts and floor(z_p/ε).
At ordinary steps subtract the estimated past from X_(i−1) rounded down to the grid. The result differs from
z_p b_(i+p)+Σ_{r>p} z_r b_(i+r) by at most 3ε. Compare with z_p rounded down minus δ/2 to recover the bit.
All sample bits are already known. Thus the J-bit prefix has a description of O(log²(J+1)) bits, since shifts start at 1−J.
Distinct M give α separated by ≥1/(4B), so at most nine M share a prefix. The exceptional count is exp(O(log² log B))=B^o(1).
This argument bounds possible covers and does not certify a miss on every surviving word.

## THM_W72B_DYADIC_LIFTS

Step 7 [THM_W70B_BANDS, THM_W71B_FOUR]. Now k=19 or 20, N=k+1, with nine outsiders and the majority as in Step 1.
A failure L≤1/N forces R=4. Index inverse odd parts up to sign by powers of three, modulo q/4 for unit modulus q a power of two ≥8.
Up to common translation the odd exponents modulo 16 are S=(0,1,3,5,7,8,10,12,14) or S without 8 plus a valuation-one outsider
of inverse odd-part exponent 9 modulo 8. Call these orbits 0,1. Let b,c,d count valuations 2,3,4.
Coverage through denominator 256 forces b+c≥7, b≥5 or 6 respectively. We prove b+c≥8 through denominator 1024.

Step 8 [7, exact lift rule]. At denominator q, a valuation-j speed of inverse exponent i covers translates by i of the logs of
positive odd integers ≤q/(2^j N) modulo q/(4·2^j), repeated on the whole q/4 cycle. This follows by cancelling 2^j.
At each doubling lift i to either copy. Fix the first odd exponent at zero throughout by common translation.
The first two shells 32,64 are covered by the orbits. Assume b+c=7. At 128,256 project holes after the outsiders to periods 8,16.
Enumerate the other odd exponents modulo 64. In orbit 1 the even outsider exponent 1 modulo 16 leaves all eight classes
needed at 128, so use 9 modulo 16 with either lift modulo 32. Each b entry fills i modulo 8 then i,i+1 modulo 16.
Each c entry fills only one class modulo 8 on the second test. No repetition of b exponents modulo 16 is possible by minimality of seven.
Enumerate b-subsets, require the first mask covered, and project remaining second holes modulo 8 to determine all c entries.

Step 9 [8, sharp fifth shell]. At 512 lift all these exponents. On the 32-cycle a b entry gives a translate of {0,1,11}
and a c entry gives {0,1} repeated with period 16. Credit outsiders only on classes covered on all four copies.
Project the remaining holes modulo 8. Each costs exactly one top speed. The minima in increasing b through 7 are
(5,3,3) and (3,2) at N=20, and (5,4,3) and (3,3) at N=21 for orbits 0 and 1 respectively.
These are minima for the sampling problem with N fixed, even when the required list would exceed k. Every mask choice
is realizable by distinct positive representatives. The first odd speed can be one. Top speeds automatically cover powers through 16.

Step 10 [8–9, sixth shell]. Keep projected demands of size ≤d=N−17. The replay groups outsiders with identical demands
at 128,256 and identical fully covered classes at 512, retaining every lift. Their union is used only for a lower bound on holes.
There are 143 and 2998 surviving choices before top assignments at N=20,21 respectively. At 1024 lift b,c once more.
For each required top class use either lift modulo 16, allowing every exponent for spare entries. Repeat their translates on period 64.
For each compatible outsider choice enumerate both lifts of each unfixed exponent and again require all four copies on residual holes.
No case passes. Thus strict clearance follows for b+c≤7, and a failure has d≤k−17.

Step 11 [10, odd primes]. For any odd prime p let u count speeds not divisible by p. If u ceil(2p/N)<p, failure persists
after deleting those u speeds. Indeed among the p shifts by j/p of any time each deleted speed hits at most ceil(2p/N)
times, while all others are unchanged. This deletion works successively for any such primes, since u only decreases.
The survivors must still include a top speed by denominator 16 and all nine outsiders by the two-shell lower bound
(THM_W70B_DIGITS Step 3 with B=8). At least eight valuation-two or three speeds remain by Steps 7–10, padding
with top speeds back to k if necessary. Thus the entire union of deletions has size ≤k−18 and consists of protected speeds.

Step 11a [7–11, continuous ratios]. Delete any u speeds F, 1≤u<N/2. If this loses all top speeds, any outsider, or leaves
fewer than eight valuation-two or three speeds, the rest miss some a/1024 by the same argument. Write Y=max(V outside F).
Their clearance there exceeds 1/N by at least 1/(1024N), hence they miss on the open interval of length 2/(1024NY) about it.
On any interval of length l a speed v hits for length at most 2(l+1/v)/N by counting whole periods and a remainder.
Thus failure requires 1024Y Σ_{v in F} 1/v ≥1−2u/N. In particular the ratio across the cut below the u fastest
is at most 1024Nu/(N−2u) whenever k−17≤u<N/2, since fewer than 18 survivors always force such a deletion.

Step 12 [LEM_RELATIVE_WIDTH, THM_PROFILE_HEIGHT Steps 1–4, explicit finite criterion]. Fix any coordinate residues of either orbit modulo 2^h, h≥6,
including the protected coordinates, allowing common odd scaling and independent signs. Set C=2^k N, H=C^(2^k−1),
S=h+(k+5)(2^k−1). A continuous failure exists in this class iff some compatible residue vector V modulo 2^S covers
all times a/2^S at radius 1/N. In that event one exists with maximum speed ≤2^h(H+2k) after gcd removal.
Necessity is immediate. For sufficiency start with the full connected torus T and x=V/2^S. Throughout, the cyclic subgroup
generated by x lies in T and has clearance ≤1/N. Let A be the absolute maximal minor sum of a basis of the integral annihilator of T.

Step 13 [12, torsion descent]. If L(T)>1/N, its gap is ≥1/(2NA) by the cited denominator bound. In E=Lie T take the cube
section as unit ball and the lattice of lifts of the cyclic subgroup, namely E∩Z^k extended by any lift of x in E.
A maximizing point is at least the gap from this lattice by Lipschitz continuity. Relative flatness in dimension dim T
therefore gives a nonzero lattice dual form of norm ≤(2^k−1)NA. Extend it to an integral character by primitivity of E∩Z^k.
Write its restriction there as g times a primitive form. Pass to the connected kernel of the primitive form and replace x by
2^ν₂(g) x, which lies there since x has dyadic order and the original character kills x. By the minor expansion of the cited Step 3,
g A_new≤C A² (extend the primitive restriction integrally, and minimize the real extension norm modulo the old rows).
Consequently after j cuts A times the product of the g's is ≤C^(2^j−1) by induction. At most S−h bits are lost.
Dimension drops, and T always contains V/2^h, so we end with L(T)≤1/N and A≤H.

Step 14 [13, small representative]. Lift V/2^h into E and multiply by 2^h to obtain an integral vector congruent to V.
For an annihilator basis choose a nonsingular pivot block of determinant modulus a. Make each free coordinate in turn a,
the others zero, and solve for the pivot entries. These integral vectors span E by Cramer's rule and each row of their column
matrix has absolute sum ≤A by the distinct replacement minors. This includes the full space with the identity basis.
Reduce the lift's coefficients modulo 2^h in this basis to get absolute entries ≤2^(h−1)A. No entry vanishes by the residues.
The entire line fails since it lies in T. Keep one copy of each absolute speed and replace duplicates with distinct positive
representatives of their prescribed classes ≤2^h(2k), possible by counting. Coverage persists. The gcd is odd and its removal
preserves the allowed class and L. The bound is an existence reduction, with no claim of computational practicality.

Step 15 [OPEN_W72B_REMAINDER]. Decide the surviving odd blocks and the existence of covers in Step 12 at b+c≥8.
