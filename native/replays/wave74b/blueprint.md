# Wave 74B · Periodic endpoint phases close the odd tail

## THM_W74B_THREE_LEVELS

Step 1 [THM_W73B_SIX_SHELLS, THM_W73B_ODD_TREE, THM_W72B_DIGIT_PREDICTION].
For k≥16 distinct positive integer speeds V let L(V)=max over real x of min over v of ‖vx‖, distance to integers.
Divide out the gcd and set R=max ν₂(V), depth dᵥ=R−ν₂(v). Assume a strict majority have dᵥ≤2.
Suppose L(V)≤1/N with N=k+1. The cited results leave odd k, N=2M, dyadic B≥2^32, B<M<2B,
(M−B)²≥M. Write α=B/M. At depth 32 either both endpoints of the binary cell of α are within 20/2^32
of a center in Step 5, or α>1−2^(−15). Here α is non-dyadic since M cannot divide a power of two.

Step 2 [1, THM_W70B_DIGITS Steps 1–3]. Test odd numerators at denominators 2^(R+1)l, dyadic 1≤l<B/2.
Only m≤M−1 outsiders dᵥ>2 hit at radius 1/N. Put t=2^r=2^dᵥ/(2B)≥4/B per outsider.
Write A'_l=(round(αlt)−I_l/2)/t with I_l indicating l>1 and lt=1. There are no ties.
Coverage requires Σ A'_l≥Bl at each l, and two shells without adjustments cannot both have equality.
Use columns E_l=t(A'_l−αl). With row weights 1/t each column sum is ≥(B−mα)l≥αl.
We can subtract tα²l/B since m≤B/α. For a block of shells [L,H) its uncorrected column is
{αLt}−{αHt}−Σ I_l/2 by telescoping round(x)=floor(2x)−floor(x). Braces mean fractional part.

Step 3 [2, finite test]. At a prefix scale D≤B use selected individual and block columns before Q=D/2^f,
then a single tail [Q,B/2). Drop its final fractional part and subtract tα²(1/2−2^(−f)).
We need only t≥1/Q since smaller rows after division by t have identical zero hits before Q
and tail αQ−1/(2t) before subtraction, dominated by t=1/Q. At a terminal D=B take f=1,
no tail and subtract the Step 2 correction on indicated columns only. Any lower bound on α suffices in corrections.
For t≥128 a single upper row uses 1/2 per individual, 1 per block or tail, with corrections at 128.
If shell one is multiplied by U as below, divide this whole large row family by t/128 first and use 128
for that column since U E₁≤U(1−α)t≤t. Positive row rescaling preserves the separation test.

Step 4 [3, interval arithmetic]. For phase in [v,w) modulo a common integer translation, bound the rounding error
by min(1/2,ceil(w+1/2)−1−v) and its fractional part between max(0,v−ceil(w)+1) and min(1,w−floor(v)).
For closed upper endpoints use floor(w+1/2) and floor(w) in place of the two ceilings minus one.
Charge entries separately. The replay rounds upper rows up in units 2^(−48). Integer dictionary pivots propose
nonnegative column weights, checked for strictly negative dot product on every upper row. This contradicts Step 2
also for any dominated convex combination. Failure to find a separator only retains a cell.

Step 5 [1–4, rational states]. Use centers ρ=a/b with periods p respectively
(3/5,4), (9/14,3), (2/3,2), (7/10,4), (5/7,3), (5/6,2), (11/12,2), (13/14,3).
For g=ν₂(b), the phases ρ2^i repeat modulo one with period p for i≥g.
Write D=2^H, H≥32, n=32+((H−32) mod p), η=D(α−ρ). Record (n,v) where v=b floor(Dα)−aD,
so v/b<η<v/b+1. Enumerate all Step 1 cells at H=32. Children replace v by 2v or 2v+b and advance n cyclically.
For any bounds x≤η≤y enclose α between ρ+min(0,x)2^(−n) and ρ+max(0,y)2^(−n).
Use open upper limits on prefix tests, closed ones for terminals.

Step 6 [5, rational_rows]. Use individual shells before 512, one block [512,D/4096), then individual shells
to Q exclusive. Try f=4,5,3,6. At terminals correct the last individuals and the block, using 512/D≤512/2^n.
For −9≤r≤6 evaluate early phases directly. At l=D/2^i use ρ2^(n+r−i)+ηt/2^i modulo one, valid by Step 5.
For r<−9 put s=H+r. Enumerate s from f (terminal 2) through 12+max(1,g)+p−1, repeating thereafter
since the entry has then moved into the block and all late phases are periodic. Use s in place of n+r.
For each s take t=0 and 2^(−10) as interpolation endpoints. Early hits vanish and the block starts below one.
Late phases with s≥i stay within 1/(2b) of their unperturbed values (checked), which are at least this far
from integers and half-integers. For s<i they remain strictly between zero and half since ρ/2≤1/2−1/(2b)
and the perturbation relative to ρ2^(s−i) is bounded by max(|x|,|y|)2^(−10−s)/ρ. Thus the upper expressions
are affine between endpoints, with the entry fixed by s. This covers every gap length.

Step 7 [5–6]. Testing until no new states occur leaves respectively 8,6,10,7,10,20,7,9 states.
Every finite path ending at D=B must pass a terminal test there. Let e=aM−bB. Then bη=−eα,
so |e|≤2(|v|+b) and e mod a is among −b2^(n+pj) mod a for 0≤j<a by finite iteration.
Use x=−ea/b² and y=−ea2^n/(b(b2^n+e)), enclosing η=−eaB/(b(bB+e)) by monotonicity.
Keep intervals meeting the open cell. The counts are 21,30,23,42,78,58,42,42.
All separate except the cases reserved for Steps 8–9. For ρ=2/3 and e=2 use THM_W69B_FIRST_HITS
Step 9 directly since N=3B+2.

Step 8 [2,7, ρ=5/6 and e=9]. Here M=(6B+9)/5 forces B≡1 mod 5 and H divisible by four.
Use shells (1,4,B/32,B/16,B/4) with weights Y=(B+320,B−64,(6B+384)/5,(B+704)/5,B+320).
Then W=Σ lY_l=(3B+2)(B+320)/10 and C=BW/(M−1)=(5W−B−320)/6.
We give the slack C−Σ Y_l A'_l. For t≥16 this is positive since C−αW=5B(B+320)/(4(6B+9))>B/5
and Σ Y_l<5B. For t=1/4,1/2,1,2,4,8 the slacks are 2B+640,0,0,0,(B+320)/4,3B/20+288/5.
These follow by rounding 5lt/6 minus 5lt/(4B+6) and charging entries. On the last three shells
the fractional parts before subtraction are 1/3 or 2/3 according to the parity of log₂(lt).

Step 9 [8]. For Bt=4,8,16,32 the slacks by the same formula are B(B+320)/8,0,B(9B+2496)/160,0.
For Bt≥64 and t≤1/8 the first two hits vanish and the last three errors relative to 5lt/6 are
alternately ±(1,−1,−1)/3 since the subtraction is <1/6. The slack is 4B±128/t>0.
Thus only Bt=8,32 or t=1/2,1,2 can be tight. Coverage requires equality on every weighted shell
and only tight rows. Neither shell 1 nor 4 then has an adjustment, contradicting Step 2.

Step 10 [1–4, near one]. Write α=1−z/U with U=2^u, u≥15 and 1/2<z<1. Now B=U2^H,
H≥u since (M−B)²≥M gives B≥αU²/z²>U²−U. Test z at depths h≤H, D=U2^h.
Write s=u+r and A=1−2^(−15)<α. Use shells 1,2,4 and the block [8,U/8).
At l=U2^i the phase is E(i)−zt2^i modulo one with E(i)=min(1,2^(s+i)).
The first block charges 1/2 if 8t≤1 and s>3. Use A and 1 as early phase bounds for α.

Step 11 [10, top]. Start with the leading one of z. Through h=14 test both children of each survivor
with individuals from U/8 up to Q exclusive, f=4,5,3 when f≤h+1. For −11≤r≤6 take s=15+r
since E(i)=1 throughout i≥−3 with no entry. For r<−11 take s=f−h,…,4 (larger s identical)
and interpolate at t=0 and 2^(−12). Indeed t2^(h−f)≤1/2 and t<2^s at the positive endpoint,
so phases stay below E(i), rounding to one if E(i)=1 and zero otherwise. Use right limits at zero.
The survivors are 10921 through 10925 and 16381 through 16383.

Step 12 [11, twin]. From h=15 retain two families with η=2^h(z−ρ). For ρ=1 retain −24<η<0.
For ρ=2/3 retain indices i=floor(2^h z)−floor(2^hρ) from −6 through 6. These contain all Step 11 children.
Use h₀=15 for ρ=1 and the matching parity in {15,16} otherwise. For x<η<y bound z as in Step 5
with h₀ replacing n. Multiply shell one by U, giving upper bound zt for t≥1 and −A2^s otherwise.
After the first block use individuals to U2^J exclusive, a second block [U2^J,D/2^d), then individuals
to Q exclusive. Use (J,d)=(5,8) or (4,10), correcting only the final individuals at terminals.

Step 13 [12]. For −10≤r≤6 use s=15+r in the first part as before (also weakening the shell-one penalty).
At l=D/2^i the phase is −ρ2^(q−i)−ηt/2^i modulo one for q=h+r since h+s>d.
Enumerate q from h₀+r in steps one or two respectively until both parity possibilities needed from q≥d
are represented. Thereafter periodicity applies. No entry occurs in the second block or later.

Step 14 [12, tiny rows]. For r<−10 let T=min(2^(−11),2^(s−15))≥t. Bound shells 2,4 by zero,
the first block by 8T−E(−3)+T/8 less its charge, and each following U2^i before the second block by
T2^i−E(i)+1{E(i)=1} less its charge, since T2^J<1/2. Credit E(J) at the second block start.
Use s=−J−1,…,4 and the limit s→−∞. Above four only the shell-one penalty can strengthen.
Below −J−1 these front bounds interpolate linearly in 2^s.

Step 15 [14]. Put m₀=h+s. If m₀≤d enumerate from f (terminal 2) through d. Then s≤−J−1.
There is no second block charge. Late phases are F(i)−z2^(m₀−i)/U modulo one with F(i)=min(1,2^(m₀−i)).
Subtract at least F(d)−2^(m₀−d−15) at the block end. Use the Step 14 individual bound with
F(i) replacing E(i) and 2^(m₀−i−15) replacing T2^i. Credit F(f) at tail start, charging if m₀≤f.
If m₀>d charge the second block when s≤−J. Combine all front bounds with Step 13 late phases,
allowing q=1,…,d+1 by periodicity and replacing ηt by the interval from min(x,0)2^(−11) to max(y,0)2^(−11).
For q≤0 use phases in (−2^(−i),0). Drop all tiny-row corrections. At terminals with H−u≥c
one may omit q<d representatives smaller than s+c since q=H−u+s, using zero to represent q≤0
and applying this filter only for s≥−J with s capped at four.

Step 16 [12–15]. The replay separates every child outside the two retained families, trying f=3,4,5,2,6.
For ρ=1 split cells with floor(η)=−44,−46,−47 into quarters, using (4,10) only at −44.
All split points in z are dyadic and impossible. The 50 terminal states (24 plus 13 per parity) separate
except for the following qualifications. For ρ=1 write δ=−η. Split δ in (0,1) and (2,3) into quarters.
Use c=0 except in (0,1/4) and (2,9/4), where c=1 and 2 respectively suffice.

Step 17 [16, THM_W70B_DIGITS Step 7]. At H=u write S=M−B. Then S²≥M and z<1 force
U+1≤S<U²/(U−1), so S=U+1. The cited two-power result applies with auxiliary size B+4(U/4)
since m≤B+U. At H=u+1 we have δ=α(2U−S+S/U), at most two for S≥2U and at least
A(3−1/U)>9/4 otherwise. This fills both qualifications. Steps 5–9 and 10–17 exhaust Step 1.
Thus L(V)>1/(k+1) for every k≥16 under the stated majority hypothesis.
