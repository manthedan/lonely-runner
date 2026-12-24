# Wave 75B · Four levels by binary prediction and elimination on a cycle

## THM_W75B_PREDICTION

Step 1 [THM_W70B_DIGITS Steps 1–3]. For k≥16 distinct positive integer speeds put N=k+1, L=max over x of min over v of ‖vx‖ (distance to integers).
After removing the gcd set R=max ν₂(v), d=R−ν₂(v). Take dyadic 2B<N≤4B, H=2^w≤B, w≥2, P=2B/H=2^J, D=P/2, α=2B/N.
Let m count outsiders d>w, g=N/2−m>0. Test odd numerators at denominators 2^(R+1)l for dyadic 1≤l<P, just to the right.
Only outsiders hit the interval [−1/N,1/N) modulo one. A miss gives L>1/N. At N=4B shell one suffices by the cited count.
Otherwise there are no endpoints. For t=2^d/(2B)=2^r≥1/D put A_l=round(αlt)/t, A'_l=A_l−(l/2)1{l>1,lt=1}.
Coverage requires Σ A'_l≥Bl, ordinary mean Σ A_l/(Bl), and no two ordinary means can equal one.
Indeed on odd classes modulo 4B the l-scaled conditional counts persist on doubling and each entering row costs half its mass in overlap.
Exact later coverage pairs deepest inverses by the half turn, duplicating an earlier hit. In particular m>B when J≥2 since A_l≤l.
Step 2 [1, extending THM_W72B_DIGIT_PREDICTION Steps 5–6]. Let z_r count rows at r divided by Bt, X_i=Σ z_r {2^(i+r)α}, with braces for fractional part.
Then X₀≤1 and D_i=X_(i−1)−X_i=Σ A_(2^(i−1))/B−α2^(i−1)m/B≥α2^(i−1)g/B plus z_(1−i)/2 for i>1.
Thus Σ z_r≤4 since negative indices cost half and Σ 2^r z_r≤2. Subtract all entry charges from X₀.
Negative indices contribute nonpositively, so S₀≥(P−1)αg/B≥1/(4H), where S_j=Σ_{r≥j} z_r.
For K=32H, δ=2^(−2K), some 0≤p<K satisfies z_p−S_(p+1)≥δ. Otherwise S_j≥2^(−j)S₀−δ for j≤K,
contradicting S₀+Σ_{j=1..K} 2^(j−1)S_j≤2.
Step 3 [2]. For binary digits b_j of α, zero at j≤0, Σ z_r b_(i+r)=X_(i−1)+D_i. Set ε=δ/16.
Record p, the first p bits, z_p rounded down to ε and the nonincreasing X_(i−1) rounded down likewise for 1≤i≤J.
Record positions with D_i>ε and their target bits b_(i+p). For r<p sample shifts with probabilities z_r/4, using dummy zero for residual mass.
Some list of ceil(16 log(4J)/ε²) samples approximates every past sum Σ_{r<p} z_r b_(i+r) to ε by four times its sample mean.
Indeed a centered Bernoulli has log moment generating function ≤s²/8 by tilted variance ≤1/4, giving total failure ≤2J exp(−nε²/8).
Store this list once. At ordinary steps subtract estimated past from rounded X. The result is within 3ε of Σ_{r≥p} z_r b_(i+r).
Comparison with rounded z_p minus δ/2 recovers the next bit. Only previously known bits enter the estimate.
For K≤J this costs O(2^(4K) log²(J+1)) bits including the ≤1/ε drops and exceptional positions, since shifts start at 1−J.
Distinct α are separated by ≥1/(8B), so ≤4H+1 choices share the prefix. Thus at fixed w only exp(O_w(log² log B)) sizes can admit coverage.
Even uniformly for H≤log₂(J)/256 the count is B^o(1). This includes strict majority at w=3 and the even-k tie.

## THM_W75B_FOUR

Step 4 [1]. Now w=3, B≥16. We first exclude g≥5/2 and N≥2B+9 except N=41,42,73. Put C=B/2 so P=C/2.
At B≥64 set s=N/2−B, a=m−B≥1. If s²≤3(B+s)/2 take y=max(4,2ceil(a/2))≤B(1−α)
since a≤s−5/2 and 4B≤s(B−4). Choose dyadic q with 4q≤y<8q, necessarily q<D.
On shells D/q through D the loss l−A'_l for t≥1 is at least round(ylt/B)/t with ties rounded up.
By telescoping round(x)=floor(2x)−floor(x), their sum is ≥y(2D−D/q)/B since {yt/(8q)}≥{yt/4}.
Here the right side of the fractional comparison vanishes unless t=1. At least B such rows are needed on shell one.
Thus all loss budget a(2D−D/q) is spent, forcing exactly B such rows and no t=1/D by its entry loss on D.
Both ordinary means at one and D must be one, impossible.

Step 5 [1, prefix test as in THM_W73B_ODD_TREE Steps 11–13]. Write E_l=t(A'_l−αl). Under coverage each column
E_l−(5/4)α²tl/C has nonnegative sum with row weights 1/t since m≤B/α. Corrections may be omitted.
For dyadic scale Z=2^h≤C and Q=Z/2^f≥2 use individuals l<Q without correction and one tail [Q,P).
Summed E over any block [L,U) is {αLt}−{αUt} less half for entry l>1 there. Drop the last fraction in the tail,
retain its charge 1{Qt≤1}/2 and subtract (5/4)α²t(1/2−2^(−f)). Smaller t than 1/Q are dominated after division by t
since early hits vanish and the tail before correction is αQ−1/(2t). At C=Z terminals use f=1 and no tail.

Step 6 [5]. For a phase in [v,w) bound rounding error by min(1/2,ceil(w+1/2)−1−v), fractional part between
max(0,v−ceil(w)+1) and min(1,w−floor(v)). At closed upper endpoints replace ceilings minus one by floors.
Use lower α in corrections. At t≥128 bound errors by 1/2 and block or tail by one, correcting at 128.
Replay uses positive row scalings, rounding upper bounds up when needed, and rejects only by checked nonnegative weights
with negative dot product on every upper row. For h=6,…,16 test binary cells of α from all five-bit prefixes with leading one,
then children of survivors. Try f=5,4,6,3 with f<h through h=14, then 4,5. The 27 survivors have indices
43688–43690, 54609–54613 or ≥65512. For h=3,…,16 test C=Z on survivors (all cells before h=6).
For all 1691 applicable N, replay verifies nonnegative weights Y and c>0 with Σ Y_l A'_l≤c for all t and B Σ lY_l≥floor((N−5)/2)c.
Use A'_l≤αl+1/256 at t≥128. At equality two positive shells lack entry on all tight rows, invoking Step 1.

Step 7 [5–6, THM_W74B_THREE_LEVELS Steps 5–7 method]. For the first two groups use ρ=u/v=2/3,5/6 respectively.
Keep n=16+(h mod 2), j=v floor(Zα)−uZ, so j/v<η=Z(α−ρ)<j/v+1. Children toggle n and replace j by 2j or 2j+v.
For bounds x≤η≤y enclose α by ρ+min(x,0)2^(−n), ρ+max(y,0)2^(−n). Use individuals below 128,
one block [128,Z/256), then individuals below Q. Try f=4,5,3,6. At terminals correct the block and later individuals using 128/Z≤128/2^n.
At l=Z/2^i late phases are ρ2^(h+r−i)+ηt/2^i. For −7≤r≤6 substitute n for h modulo integer phase translation by period two.
For r<−7 use h+r from f (terminal 2) through 10, then repeat by parity as entry lies in the block.
Interpolate t between 0 and 1/256. Early hits vanish, block start stays below one and late perturbations are <1/(2v) by replay.
For nonnegative exponents the unperturbed distance from integers and half-integers is ≥1/(2v), and for negative ones
the phase stays between zero and half since |η|t/2^(h+r)≤21/512. Hence endpoint bounds suffice by affinity with entry fixed.

Step 8 [7]. Closing under children leaves 6 and 10 states. At Z=C let e=uN−4vC so vη=−eα/4, |e|≤8(|j|+v).
Enumerate residues −4v2^(n+2i) mod u for 0≤i<u by finite iteration. Enclose η by −eu/(4v²) and −eu2^n/(v(4v2^n+e)).
Of 54 and 115 tests meeting their open cells all separate except ρ=2/3 and e=10,12. Then N=3B+5 or 3B+6 and m≤3B/2.
Apply THM_W70B_DIGITS Step 7 with auxiliary size B+8(D/2)=3B/2.

Step 9 [4–6, THM_W74B_THREE_LEVELS Steps 10–11 method]. In the last group write α=1−z/U, U=2^u, 1/2<z<1, u≥9.
By Step 4, C>3αU²/(4z²)>64U. Test z at binary depths h=2,…,6 with Z=U2^h and f=4,5,3,6 when f≤h+1.
Use individuals 1,2,4 and block [8,U/8) with 1−2^(−9)≤α<1, then individuals to Q exclusive.
For l=U2^i use phase min(1,2^(b+i))−zt2^i modulo one with b=u+r. Block entry requires 8t≤1 and b>3.
For −5≤r≤6 take b=9+r since b+i>0. For smaller r use b=f−h,…,4 (larger identical) and interpolate t=0 to 1/64.
Indeed t2^(h−f)<1/2 and t<2^b, so phases approach the displayed minimum from below and round to one exactly when it is one.
Starting with the leading one, survivor counts are 2,4,6,2,0. This completes Step 4's exclusion.

Step 10 [1, remaining edge]. Suppose 5≤N−2B≤8, strict majority so 1≤a=m−B≤s−1. Take B≥2^27, or B≥2048 if a=1 and s≥7/2.
As in Step 4 put s=N/2−B. Let S,T count t=1,2 respectively, d* count t≥8. At most a have t<1. For t≥2 losses l−A_l on D and D/2 together
when 2s=5,6, or on D alone when 2s=7,8, are at least 3/8,49/100,3/8,46/100 respectively.
Check t=2,4,8 then use rounding error ≤1/(2t), as in grid(). Thus S≥B/7 by the loss budget, and S≥2B/3 in the smaller-height case.
On the common grid of denominator 2^R P omit numerators divisible by P. Count up to sign scaled to modulus M=2BP=8P².
A t≥1 row hits |h|<t(P−y) modulo tM after multiplication by its odd part, y=sα/4<1, excluding multiples of P.
At t<1 loss is ≥1 since mass is P−1/t. At t≥1 mass loss from P−1 is (ceil(ty)−ceil(ty/P))/t, zero at one, ≥1/2 at t≥2 and ≥3/4 at t≥4 for s=4.
For s≥7/2 at t≥8 loss is ≥5/8. Check small t then use y(1−1/P)−1/t. Hence total excess E≤3S/4+T/4≤23S/10
by subtracting losses from a(P−1), using a≤2 unless s=4. Write E₁,E₂ for excess over their own unions within S,T, so E₁+E₂≤E.

Step 11 [10, extending THM_W71B_LINE Steps 3–5]. Against a row of type i=1,2 a deep t≥8 intersects in mass ≥1/t
if 1≤h≤i(P−1), P∤h and j≡rh mod iM, |j|≤t(P−1), with r the deep odd unit divided by the other.
Each pair fixes one lift, and i(P−1)<i(P−y). For t=8 or 16 at B≥2^27 at most B/90 rows in total per deep row can fail this test.
For (i,t)=(1,16) pigeonhole h=0,…,P−1 and j=0,…,16(P−1) by j−rh. Otherwise take L=2P−1 at (2,8) and L=P elsewhere.
Bracket r/(iM) by consecutive reduced fractions of denominators A,C<L as in the cited Farey argument.
The positive gaps g,f after cross multiplication satisfy Cg+Af=iM, A+C≥L, gcd(A,C)=1.
If both exceed t(P−1), then n=A+C is P for L=P and 2P−1,2P or 2P+1 otherwise. Orient by sign so b=tP−g≥c=tP−f.
Then Cb+Ac=ntP−iM. At zero RHS, b>0 by parity since r and at least one denominator are odd, and A divides b<t.
At n=2P±1 we have −4≤b≤7 by weighted average, and A divides bn∓8P, nonzero of magnitude ≤22P.
Each A,C,b fixes r up to sign since neighbor numerators are fixed by determinant one. For L=2P−1 also exclude h=P
giving r≡±1,±3,±5,±7 mod 16P. Each fixed inverse class modulo 4Bi up to sign costs one row plus duplicates,
with ≤a duplicates in each list by shell one. Thus ≤500+48√(22P)<B/90 exceptions by divisor pairing.
For i=1,t=8 even at smaller heights there are only seven possible ratios since A,C odd and b=1,3,5,7.

Step 12 [10–11]. A deep row projects with weight ≤i/t+1/B over a point of the i-grid by interval length, just i/t at t=8,16.
Thus its mass on the combined union at t=8,16 is ≥2(S+T/2−B/90−E)/(3t)≥E/120, by weighting the two
individual union bounds 2/3,1/3 and debiting iE_i/t for repeats. This lower bound is strictly positive.
For t≥32 each S row gives mass ≥3/32. If t(P−1)<M the Step 11 pigeonhole box with j≤t(P−1)
gives ≥t/8 points in one class with distinct h, so subtract the least h. Otherwise count ≥floor(2t(P−1)/M) lifts per h=1,…,P−1.
Hence the S union gives ≥3S/32−(1/32+1/B)E₁>E/120. These masses add against E, proving d*≤120.

Step 13 [10–12, smaller heights]. When a=1,s≥7/2 we have E≤S/4−5/4−3d*/8. Each t≥8 gives ≥S/16−E₁/8
on the S union by Steps 11–12 including ≤8 exceptions at eight. Since E also pays E₁, four are impossible.
Two eights give ≥(S−8)/4+3E₁/4 including E₁, impossible since at E₁=0 there are ≤7 exceptions
(a duplicate mod 4B intersects at h=P/2). One eight and two sixteens likewise give ≥S/4−1.
On shell one modulo 16B, rows t≤4 cover whole classes. A deeper row contributes ≤4/t at eight or sixteen
and ≤4/t+1/B otherwise. The remaining possibilities cannot fill a hole. Thus d*≤1, and a lone deep row
also cannot fill a hole on shell two modulo 32B by the same count with 2/B. The B others would cover both shells exactly.
Therefore d*=0 in this case.

Step 14 [10–13, elimination]. Project the first three ordinary means to odd classes modulo 8B up to sign, indexed by powers of three
on the 2B-cycle as in THM_W70B_DIGITS Step 3. Keep one S inverse exponent per occupied class modulo B.
For its indicator take antipodal difference times (−1)^z at index z, calling the result W. It is antiperiodic under shift B.
Use ℓ¹ over B indices. With X unit translation, ‖(1−X)W‖₁≤8a. Indeed for c exits from occupied classes and p adjacent
kept pairs modulo 2B (count exits modulo B), c/2+p≤2a. At each exit the successor hit on shell two
overlaps at least half the preceding deeper mean, and each adjacent pair costs one separately. Variation is 2c+2p.

Step 15 [14]. Write C_j for sums of translations by logs of the first j positive odds, each signed by parity of its log.
Let A=C₂=1−X, D'=C₄−A, F=C₈−C₄, G=C₁₆−C₈. Take the same signed differences for inverse lists t=2,4 divided by 2,4 respectively.
Together with W these form a column. Apply signed differences to projected means scaled by 1/2,1,2 then difference successive rows.
The coefficient matrix has rows (0,A,C₄), (A,D',F), (D',F,G). Indeed each projected hit contributes 2/(lt) for lt≥2
with exactly lt odd choices since 16(1−α)<1/2. The first S contribution is antipodally invariant.
Residual norms are ≤M',3M',6M' for M'=2a+d* since ordinary surplus totals ≤2a per unscaled shell and omitted rows
(t<1, duplicate S, deep) number ≤a+d* by shell one. Each omitted row contributes total ≤2.

Step 16 [15]. First-row adjugate coefficient norms are ≤32,32,16. The determinant is −D'³+A(−AG+FD'+C₄F−D'²).
Thus ‖D'³W‖₁≤224M'+44·8a. As the logs of 5,7 have opposite parity, D' is up to signed translation Δ=1−X^e for e=log(5/7).
By integrality and summation by parts ‖ΔW‖₁≤‖ΔW‖₂²≤‖Δ²W‖₁≤‖Δ²W‖₂²≤2‖Δ³W‖₁, using |W|≤1.
This yields bounds K=1600 in Step 13 and 120000 generally. For i+je≡B mod 2B we need 2(S−a)≤8a|i|+K|j| by translation.
Replay violates this for 11≤log₂ B<27 in Step 13 and 27 through 36 generally. Above that some 1≤r≤256 has distance u
of re to 2B multiples ≤2B/257 by circular gaps and ≥763611043 by reduction modulo 2^38. Take j=r round(B/u), |i|≤u/2.
The cost is <B/4, impossible. This closes all Step 10 cases.

Step 17 [1,4–16]. Thus ceil(k/2)+2 protected suffice for every k≥2056, and from k≥32 except possibly N=41,42,73
or N=2B+7,2B+8 with B≤1024. Strict majority suffices at offsets 5 through 8 for B≥2^27.
At B=16,…,2048 dyadic, Step 6 certificates for strict majority leave only 10,15,12,18,16,18,12,18 sizes respectively (lists in replay).
At N=63 the exact directed minimum m is 32 by the certificate at 31 and all 32 inverse classes modulo 128 up to sign at t=1.
At N=42 the minimum is 17 by THM_W70B_BANDS Step 10. Both examples use top speed 32 and odd multiples to fill.
Step 18 [OPEN_W75B_FOUR]. Decide strict majority for the residual sizes. Passing necessary tests does not imply a cover.
