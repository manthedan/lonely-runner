# Wave 77C · Primitive lifts and digit series for all primes

Step 1 [setup]. Let V be k≥3 distinct positive integers of gcd one, N=k+1, L(V)=max over real t of min over v∈V of ‖vt‖, distance to integers.
For any q≥2 put A={v/q : q divides v}, assumed nonempty, and let U be the m outsiders. Strict majority means 2m≤N−2.
A hit is a signed residue in [−1/N,1/N). Missing every hit gives L(V)>1/N by a small positive shift. A strictly good base s has ‖as‖>1/N for all a∈A.

Step 2 [finite screen]. For k=1,…,8 and speeds in [1,40], screen() branches on an unhit test a/b, 1≤a≤b/2, 2≤b≤80.
Its row consists of speeds with ‖va/b‖≤1/(k+1). Drop supersets of other rows. Branch on the first available chosen speed of that row,
excluding earlier choices there. Every set with L≤1/(k+1) meets every row. No leaf covering the rows uses fewer than k speeds.
There are 40,20,13,15,12,6,11,5 covering leaves. The primitive ones are [1,k] and the four additional sets
{1,3,4,7}, {1,3,4,5,9}, {1,2,3,4,5,7,12}, {1,4,5,6,7,11,13}. All give equality by oracle.exact_L. None has strict majority for q=2,…,10.
On {1,2,3,4,6,9}, starting 2,3,4,6 at half gives 3/22 versus 1/5 unshifted. A peak has opposite active slopes or a single half-turn,
so testing multiples of 1/(2(u+v)) including u=v suffices for those starts.

## THM_W77C_PRIMITIVE · Exact threshold for blocking one fiber

Step 3 [1]. For d>1 let c(d)=ceil(2d/N), b(d)=ceil(d/c(d)), b=min over primes p dividing q of b(p), and τ=min(b(q),b+1).
An outsider v has order d=q/gcd(v,q) on the lifts (s+j)/q. It hits at most c(d) out of d classes by equal spacing.
For p dividing d, c(d)≤(d/p)c(p), so b(d)≥b whenever d divides q. Thus m<b cannot block all lifts of any s.

Step 4 [3]. Suppose m=b and two orders differ. Choose the smallest order d and first choose j modulo d avoiding all outsiders of this order,
possible by Step 3 since fewer than b are used. On the remaining lifts each other order e becomes e/gcd(e,d)>1.
Again fewer than b outsiders remain, so some lift misses all. If all orders coincide they equal q by primitivity, and blocking requires m≥b(q).
Thus m<τ implies L(V)>1/N iff L(A)>1/N. Necessity follows by projection. This works at every strictly good base.

Step 5 [3–4, sharpness]. For any given A with a strictly good base, and any m≥τ with k=|A|+m, one can block every lift on an open interval of good bases.
Fix an irrational good s. For d=q or a minimizing prime p, speeds v=q/d+nq sample phases s/d+ns with step 1/d in j.
Any prescribed c(d) consecutive classes modulo d can be hit strictly, since (c(d)−1)/d<2/N and positive n give dense phases.
Indeed any irrational rotation has arbitrarily small nonzero steps modulo one by pigeonholing, and multiples of such a step form arbitrarily fine nets.
Take b(d) distinct such speeds covering all d classes by consecutive blocks. At d=q require n multiples of gcd(A), retaining density and primitivity.
At d=p<q add the outsider 1. Use the cheaper construction, fill any surplus with distinct nonmultiples and use continuity.
Thus τ is sharp for a fixed-base guarantee, even for composite q. For N≥2q it is q for primes and the least prime factor plus one for composites.
In particular for every fixed q, adjoining 1 to qA gives strict clearance exactly when L(A)>1/(|A|+2).
An unrestricted majority theorem even for this q would imply lim inf n·inf_{|A|=n} L(A)≥1 for arbitrary positive integer speed sets.

## THM_W77C_WINDOW · Recovering a free common shift

Step 6 [1, THM_W58D_UNIFORM_SEPARATION]. Suppose m≥3, and after independent sign choices the outsiders have form
u+q(Db_i+e_i), gcd(u,q)=1, Db_i+e_i∈ℤ for every i (each signed outsider ≡u mod q), D>0 real, b_i distinct integers, E=max e_i−min e_i. Assume [s₀−1/(2D),s₀+1/(2D)] is strictly good.
Write s=s₀+x/D, |x|≤1/2. At (s+j)/q their phases are α_i+b_i x plus a common shift and errors bounded by E/(4D),
where α_i is the signed speed times s₀/q. Absorb the midpoint of the e_i into the common shift. Varying j gives a translated q-grid.
By definition of a_m, some x and continuous common shift give clearance ≥a_m/m for these phases, since integer b_i allow a full period.
Rounding this shift costs ≤1/(2q). Hence L(V)>1/N if a_m/m>1/N+1/(2q)+E/(4D).
One may use a_m≥1+ε for absolute ε>0 by the cited card. Paper 2 Theorem 1.1 gives ε=10^(−600)/2. No numerical value is needed here.

Step 7 [6, THM_GAIN55]. For K=|A|≥2, 400K≤211N, a strictly good window exists whenever max A/(2D)≤211/(400K)−1/N,
by centering at a time clearing 211/(400K) strictly. Even without a margin, if L(A)>1/N a component has length ≥1/(N(max A)²)
by its endpoints (integers ±1/N) divided by speeds, so D>N(max A)² suffices.
For every m≥3 take q=m, N=2m+2, A=[1,m+1], s₀=1/(m+2), D=(m+2)(m+1)². Use u=1 and any distinct integer b_i,
with integer errors 0≤e_i≤m+1 giving positive speeds. The window is good since 1/(m+2)−(m+1)/(2D)>1/N.
Step 6 applies since (m+1)/(4D)<1/m−1/(2m)−1/N. Yet for i=0,…,m−1 one can choose e_i to hit j=i at s₀
by rounding on the (m+2)-grid, costing ≤1/(2m+4). Thus the center itself can be blocked. Take b_i=i for positive speeds.

## THM_W77C_SERIES · Uniform prime bands with few exceptional sizes

Step 8 [1]. For prime p put R=max ν_p(v), depth d=R−ν_p(v), v=p^(R−d)u_v. Fix 0≤w≤R and now count m speeds with d>w.
Assume g=N/2−m≥1/2. Write B=p^s<N≤pB, H=p^w, J=s−w≥1, α=B/N. For fixed p,s,w the number of N admitting
coverage of all shells below is at most exp(p^O(√(w+1)) log²(J+2)), with absolute constants. Otherwise L(V)>1/N.
For any q in Step 1 and any prime p dividing q take w=R−ν_p(q). Its m is at most the number of q-outsiders.
Thus up to X, outside X^o(1) sizes, strict majority suffices simultaneously whenever some such p has
√(w+1) log p≤f(X) for any fixed function f(X)=o(log log X). Indeed only X^o(1) triples occur, and J<1 gives N≤pH=X^o(1).
This includes any fixed p and w. No bound is imposed on R itself.

Step 9 [8, counts]. For l=p^i, 0≤i<J, sample unit numerators modulo p^(R+1)l. A speed tests the unit product modulo Q=plp^d.
Depths ≤w have Q≤B and miss. At N=pB shell one suffices. For p^d below, equal to or above B the hit probabilities are
0, 1/((p−1)B), 2/N respectively, by counting −1 at equality and whole periods modulo p above it. Their sum is <1.
For N<pB there are no endpoints. Put r=d−s, z_r=(number of outsiders at r)/(B p^r), r≥1−J, and X_i=Σ z_r {αp^(i+r)},
where braces denote fractional part. Each outsider hits with probability 2(floor(Q/N)−floor(Q/(pN)))/((p−1)lp^d).
Multiply the mean excess above one by (p−1)l/2. Subtracting floors gives X_i−X_(i+1)−(p−1)lg/N.

Step 10 [9, entry charge]. Assume coverage. Condition on a fixed unit numerator class modulo pB, extending the numerator modulus if necessary.
For Q≥pB each speed contributes to l times the conditional mean exactly p^(−r) per integer h with |h|<Q/N in the prescribed product class modulo pB.
This follows by uniform lifting, and for Q<pB there are no hits. These contributions persist when l multiplies by p.
At i≥1 an outsider with r=−i enters at Q=pB, adding l on exactly 2a classes, a=floor(pα). With n≥1 entries in a class,
the scaled excess there is ≥nl+l/p−l≥nl/p by preceding coverage. Other classes have nonnegative excess. Average over (p−1)B classes.
Thus X_i−X_(i+1)≥(p−1)lg/N plus (a/p)z_(−i) for i≥1, with only the first term for i=0.

Step 11 [10, normalization]. Put S=Σ_{r≥0} z_r. Summing gives S≥(p^J−1)g/N+Σ_{r<0}(a/p−αp^r)z_r≥1/(4pH).
For J≥2 we have Σ z_r≤5pS. Indeed r≤−2 costs ≥1/(2p), and r=−1 costs ≥1/(4p) unless a=1 and α>3/4.
Then p=2 and X₂≥(2α−1)z_(−1), while X₂≤X₀−z_(−1)/2≤S+2pS/p²≤2S. For J=1 there are no negative indices.
Set Z_r=z_r/S, M=5p. We have Σ p^r Z_r=m/(BS)≤2p²H. For the base-p digits b_i of α, zero at nonpositive indices,
Y_i=Σ Z_r b_(i+r)=(pX_(i−1)−X_i)/S for 1≤i≤J by digit extraction. The X_i/S decrease in [0,M].

Step 12 [analytic separation]. Put u=ceil(√(w+1)), h=1/(8u), n=ceil(2 log(24p)/h), η=64^(−n), logs natural.
Any series F(z)=Σ_{j≥0} d_j z^j with |d_j|≤p, |d₀|≥1 has |F(x)|>η somewhere on [1−2h,1−h].
Indeed f(z)=(1−z)²F(z) is bounded by 6p in the disk |4z−1|<3 since |1−z|²≤3(1−|z|²).
Take n equally spaced nodes x_i including both endpoints. Write y=(4z−1)/3, y_i=(4x_i−1)/3 and B_i(z)=(y−y_i)/(1−y_i y).
Then |B_i|≤1, |B_i(0)|≤1−h/2 and |B_j(x_i)|≥|i−j|/(4(n−1)) for j≠i, since 1−y_i y_j≤16h/3.
If all node values of F have modulus ≤η, interpolate f by G=Σ_i f(x_i) ∏_{j≠i} B_j(z)/B_j(x_i).
For t=n−1, |G|≤η(8t)^t/t!≤η·24^t≤1/64 by summing reciprocal factorials and t!≥(t/e)^t.
Divide f−G by ∏ B_i and apply maximum modulus on disks |y|<ρ as ρ increases to one, where the boundary product tends uniformly to modulus one.
Then |f(0)|≤1/64+(6p+1/64)exp(−nh/2)<1, impossible.

Step 13 [11–12, encoding]. Choose least integers L,T≥1 with 2p³H p^(−L)≤ε=ηh(1−2h)^L/64 and pM(1−h)^T≤ηh/64 respectively.
Then L=O(w+1), T=O((w+1)log p), ε^(−1)=p^O(u) since p(1−2h)≥√p and −log(1−2h)≤4h.
Record the first L digits and all X_i/S rounded down in units ε/(p+1), using run lengths for this monotone list.
Sample shifts r≤L with probabilities Z_r/M and a dummy zero contribution for leftover probability. Record a single list of
ceil(2(Mp/ε)² log(4J+4)) independent samples whose empirical weights W_r (frequencies times M, dummy discarded)
have Σ_{r≥0} W_r≥1/2 and approximate all truncated Y_i to ε. Such a list exists by the union bound over J digit sums and the mass.
Indeed a variable in [0,Mp] has centered log moment generating function ≤t²(Mp)²/8 by integrating the tilted variance bound twice,
so each two-sided error probability is ≤2 exp(−2 times sample size times (ε/(Mp))²). The omitted tail costs ≤2p³H p^(−L)≤ε.

Step 14 [13, uniqueness]. Two words with this record have sampled sums differing by at most 6ε at i=1,…,J by Step 11.
Suppose their first different digit is at b>L with b≤J−T. Let F have coefficients the digit differences starting at b.
In F(x)Σ W_r x^(−r), the coefficient of x^(i−b) is precisely the sampled difference at i, zero for i<b−L and bounded by pM throughout.
For x in Step 12's interval the product therefore has modulus ≤6ε(1−2h)^(−L)/h+pM(1−h)^T/h<η/2.
But the second factor is ≥1/2, contradicting Step 12. This replaces individual dominant-digit requirements by positivity on a real interval.

Step 15 [8,13–14]. The record uses p^O(u) log²(J+2) bits. Each sample index lies between 1−J and L or is dummy, and the monotone list
has ≤1+M(p+1)/ε runs. Distinct α differ by at least 1/(p²B), so a prefix of max(0,J−T) digits leaves ≤1+p^(w+T+2) choices.
This proves Step 8. The estimate concerns sizes for which at least one cover exists, uniformly over all speeds.

## BARRIER_W77C_SHELL · A sharp obstruction when J=1

Step 16 [8–9]. Let s≥1, w=s−1 and (p−1)B+2≤N<pB. The exact minimum m covering shell one is (p−1)B/2.
Indeed d<s misses. At d≥s set r=p^d/B. Then b=floor(pBr/N)≤floor(pr/(p−1)), hence b−floor(b/p)≤r by monotonicity.
Each probability is ≤2/((p−1)B). For equality use as outsiders all units modulo pB up to sign represented in [1,pB/2].
Take the remaining N−1−m speeds B(1+i p(N−1)) for consecutive integers i starting at zero. Now R=s and the outsiders have depth s.
Each unit numerator pairs with one inverse up to sign and hits. There is a strict majority of multiples of p, yet this whole test is blocked.
Every speed clears strictly at 1/(N−1), since the outsiders lie below N−1 and B<N−1. This includes the highest valuation case s=1 for every odd prime.

Step 17 [OPEN_W77C_SUBLATTICE]. Decide unrestricted strict majority. Every composite case follows from any prime divisor.
Step 5 already requires a near-LRC bound for arbitrary A. Even given such a bound, at m≥τ one must find a good base with an unblocked lift.
