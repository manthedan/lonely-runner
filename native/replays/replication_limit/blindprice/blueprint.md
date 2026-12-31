# Phase 8/12 · blind reconstruction of THM_FRONTIER_REPLICATION_LIMIT

**Verdict.** Conditionally reconstructed for OPEN_REPLICATION_LIMIT. Independent AI argument on the stipulated statements in blindprice.txt only.
No review of the target proof or premise proofs, no human or formal verification, no status change.
Pinned base 0b4626126a12a1918d2c43e3ccc4c1673dc3a7e7. No other graph theorem is used.

**Step 1 [scope].** Take any sequence of integers N≥3, Q≥1, m→∞, m=o(N), log* N=o(m).
Use H for omitted indices q in [1,N−1], d=N−q for depth, and A for an actual insertion, with A/Q=a/b in lowest terms.
There are m distinct omissions and m distinct positive integer insertions outside Q[1,N−1]. Write P=N²p_N for strict safety.
Multipliers in the pairing test are positive integers, b divides Q, and calibration's upper construction is taken along arbitrary such N,m,Q.
All stability assertions concern sequences within o(1) of the infimum of P/m².

**Step 2 [OBJ_REPLICATION_DOUBLING_PRICE].** Write b₀=log 2−1/2. Uniformly in cutoff R,
E W⁻²=∏_{2<p≤R}(1+u_p/p)=O(1), where u_p=(1−1/p)⁻²−1≤6/p.
Hence 1≤M≤(51/50) E W⁻¹=O(1), so γ_R=b₀/(2M) gives Γ₂>0.
For R≥3 take h(x,r)=1_{0<x<z(r)}, z=9/7 when r₃=1 and 6/7 otherwise.
E z=1 and z_max<2z_min makes the interaction vanish. Under weighting by W the probability of r₃=1 is (2/9)/(8/9)=1/4.
Thus γ_R≤(b₀/2) E[W z²]=(27/28)(b₀/2) E W. The product E W=∏_{2<p≤R}(1−p⁻²) tends to 8/π² by unique factorization.
Indeed for 0<r<1 integrate Σ_{n≥1}rⁿ sin(nx)/n=−arg(1−r exp(ix)) on (0,π), then let r↑1.
The right side is bounded by π/2 and tends to (π−x)/2, giving 2Σ_{n odd}n⁻²=π²/4.
Consequently Γ₂≤27b₀/(7π²)<4b₀/π².

**Step 3 [THM_REPLICATION_UNPAIRED].** For the lower bound restrict to subsequences P≤A₀m² with fixed A₀.
If j≥δm unpaired sites exist for fixed δ>0, the stipulated inequality divided by m²/N² gives a contradiction:
the number k of insertions outside Qℤ satisfies k≤m, the depth terms are nonnegative, and log(eN/j) exp(−(log log log N)/j) diverges.
For j≤√N take its logarithm, at least log log N−log 2−log log log N. Otherwise the exponential factor tends to 1 and j≤m=o(N).
Thus only o(m) sites are unpaired. At each paired site choose the least integral t with Qtq inserted.
Then t≥2, td<N/2 and q>3N/4. If tq=t′q′ with q<q′, then (t−t′)q′=t(q′−q)<N/2, impossible.
These partners are distinct, whence k=o(m). Equality td=N/2 alone does not pair.

**Step 4 [OBJ_REPLICATION_CENTRAL, THM_REPLICATION_CENTERS].** For integer U≥2 put
w_U(q)=Σ_{A: b>1, q|a, a<Ubq} 1/b. Then Σ_{q∈H} w_U(q)≤Uk since a/q takes distinct positive integers below Ub for each A.
At a paired q there is no retained multiple. If t≥U, then Pr(D_q>1/U)≤w_U(q) by the union bound on divisibility of the shared Z.
Let c_q=N² C_q. We have Σ_H c_q≤(A₀+12)m². Fix 0<ε<1/20 and Λ=(A₀+12)/ε.
Discard unpaired sites, those with c_q>Λm, and those with w₂>1/2, at most εm+o(m) altogether.
Each remaining q has c_q≥(3/10) times the count of coprime F in [d,5d/4], since d/F≥4/5, 5d/4<N and 2N/q≥2.

**Step 5 [LEM_SHELL_TOWER, LEM_PREFIX_SIEVE].** Put E=exp((log m)^4), Y=(log m)^8 and β(q)=∏_{p≤Y,p|q}(1−1/p)⁻¹.
By Step 4 the open shells also have O_{ε,A₀}(m) coprime points. Sort the remaining depths >E and apply the tower with i=m,n=N to successive pairs.
Discard these O(1+log* N)=o(m) sites. Pad the rest to m distinct positive integers q in [N−E,N) if necessary, possible since m=o(N), E/m→∞.
Use the prefix sieve with i=m and fixed integer K≥max(2,1/(8ε)), dropping its o_K(m) exceptions.
For d≥m apply it on [d,5d/4] of length d/4 with upper endpoint five times the length, to obtain c_q≥3d/(80β(q)).

**Step 6 [Steps 4–5].** On every interval of length D≥m the sum of β(q)² over positive integers there is O(D) uniformly in location.
Expand ∏_{p≤Y}(1+u_p 1_{p|q}) and count multiples of each squarefree divisor v by D/v+1.
The bound is D∏_{p≤Y}(1+u_p/p)+∏_{p≤Y}(1+u_p)=O(D)+O(Y²) by Step 2 and telescoping over all integers 2 through floor(Y). Here Y²=o(m).
For D≤d<2D, D≥m, the surviving sites satisfy β(q)≥3D/(80Λm), giving O(Λ²m²/D) sites.
Sum over D=2ʲCm, j≥0. Choose a fixed integer C large enough to discard depths >Cm at cost ≤εm.
Discard d<εm at cost ≤εm. By the same second moment on d≤Cm discard β(q)>B at cost ≤εm for fixed sufficiently large B.

**Step 7 [Steps 4–6, LEM_PREFIX_SIEVE].** Choose integer J>16ΛB/ε, T=2^(J+1). Discard w_T>ε at cost ≤Tk/ε=o(m).
If t>T, then Pr(D_q≤1/T)≥1−ε. For 0≤j<J use [2ʲd,2^(j+1)d] of length ≥εm and upper endpoint twice the length.
For large m these lie inside [1,min(N−1,KE)] since C,J are fixed. Each contains ≥2ʲd/(2β(q)) coprime F.
On the indicated event d/F−D_q≥d/(2F)≥2^(−j−2). With 2N/q≥2 and endpoint multiplicity ≤2,
c_q≥Jd/(16β(q))>Λm, impossible. Thus the surviving set S has size s≥(1−5ε)m eventually, d≤Cm and 2≤t≤T throughout.

**Step 8 [Steps 3,7].** Restore H outside S, keeping only the s chosen partners as insertions. Call this race the core and write P₀=N²p_N(core).
Every core-safe time τ has base x=Qτ modulo 1 with some q∈S satisfying ||qx||≤1/N, since among 0,x,…,(N−1)x two are within 1/N on the circle.
Choose one such q by base alone and let h be the nearest integer to qx. If gcd(h,q)>1, dividing by it gives a retained index ≤q/2 with a hit.
Thus h is a unit modulo q. All Q lifts (x+z)/Q, z integral with 0≤z<Q, are core-safe together.
The corresponding center is (h+qz)/(Qq). An insertion A has an arc centered there exactly when a(h+qz)/(bq) is integral.
By reduction and coprimality of h,q this requires q|a and b|(h+qz).
Its hit arc there is already forbidden by the chosen partner if A≥Qtq. For smaller A, b=1 is impossible by minimality of t.
For b>1, q|a implies gcd(b,q)=1, so exactly 1/b of lifts have this coincidence, and a<btq≤bTq.
Hence at each safe base at most w_T(q)≤ε of its lifts can be lost this way. No independence or single-hit assumption is needed.

**Step 9 [Step 8].** For u=Qq and a discarded insertion A let g=gcd(u,A).
The u and A centers have pairwise differences modulo 1 running over multiples of g/(uA) with multiplicity g by the finite group difference map.
For different centers the distance must be ≤(u+A)/(NuA) for overlap, giving at most 2g floor((u+A)/(gN)) pairs, each of length of overlap ≤2/(N max(u,A)).
This costs ≤8/N² per (q,A), at any height. The original retained speeds are a subset of the core retained speeds.
Integrating Step 8 and summing different-center losses gives P≥(1−ε)P₀−8s(m−s).

**Step 10 [THM_REPLICATION_CALIBRATION, Steps 7–9].** Apply calibration with size s, depth cap 2Cs, multiplier cap T, since s→∞ and s=o(N).
Thus liminf P/m²≥(1−ε)(1−5ε)²Γ₂−40ε. Let ε↓0. The bounded upper construction with T=2 gives limsup of the infimum ≤Γ₂+η for every η>0.
Arbitrary Q sequences and arbitrarily close approximations to each infimum give uniform convergence, without assuming finite attainment.

**Step 11 [THM_REPLICATION_CALIBRATION, Steps 2,9–10].** For two near minimizers take common A₀,ε,C,T as above.
Each has limsup P₀/s²≤(Γ₂+40ε)/((1−ε)(1−5ε)²)=Γ₂+O(ε) with an absolute constant.
Choose a common fixed cutoff R sufficiently large after C,T so the O_{2C,T}(1/R) loss is ≤ε.
Use depths I={N−q:q∈S}, flags of N−i, a_i(u)=iM/(uρ(r_i)), and B_u={1≤i<N:a_i(u)<1}.
Since γ_R≥Γ₂ and M=O(1), the sum of Σ_{i∈I,t_i>2} W(r_i) and Σ_{i∈B_s outside I}(1−a_i(s)) is O(εs)+o(s).
Here t_i denotes the chosen multiplier at q=N−i. Constants in O(εs) are independent of C,T,R.

**Step 12 [OBJ_REPLICATION_DOUBLING_PRICE, Steps 2,11].** For fixed R the flags have exactly the stipulated law over a primorial period by CRT.
For u=s,m, the thresholds uρ/M are o(N). Counting each flag below its threshold gives |B_u|=u+O_R(1).
The band 1−√ε≤a_i(s)<1 has size √ε s+O_R(1), including any lower ties. Outside this band each missing site in B_s costs at least √ε.
Thus |I △ B_s|=O(√ε m)+o(m). Also Σ_{i∈B_s} W(r_i)⁻¹=s E[ρ/W]/M+O_R(1)=O(s)+O_R(1) by Step 2.
Cauchy–Schwarz and Step 11 bound the count with t_i>2 inside I∩B_s by O(√ε m)+o(m), uniformly in the leading constant.
Since B_s⊆B_m, each full omission set in depths differs from the same B_m by O(√ε m)+o(m), with O(√ε m)+o(m) exceptions to doubling.
First take the large-size limit, then ε↓0. The omission sets agree up to o(m). Doubling is injective, so the insertion sets do as well.
No converse from a count of exceptions is used or established.

**Step 13 [exact stress controls and limits].** In the actual race N=151, Q=2, H={127,150}, insert 762 and 127.
With S={127} the discarded 127 has zero different-center overlap but coincides on half the lifts. The oracle gives 8101≤1000(P₀−P)<8102.
Thus omitting the equal-center term from Step 9 without trimming fails even with one lost insertion. This is the strongest objection to a shortcut.
For N=7, Q=1, H={5,6}, insert 12 and 84h for every integer h≥1. Before 84h the oracle gives P=7 and every safe endpoint is a multiple of 1/84.
Each period of 84h retains 5/7 of its length, hence P=5 for all h. The replay directly checks h=1,101.
Other finite controls are recorded in results.txt. They do not certify any asymptotic premise or the fixed point. No target counterexample found.
