# The minimum clear measure after sparse changes to a grid, and when it depends on the arithmetic of n

Sprint 5, 26 December 2026. Full proofs: minimum.md (§§1–6) and transition.md (§§1–10) in this folder, with strips.md, the strip proof whose displays (1)–(5) and Steps 4–7 they cite (cards THM_S5_STRIP_CORRECTION, THM_S5_JOINT_TOTIENT). Each step states the exact claim and where it is proved. Steps 2, 4 and 7 carry corrections that the independent reviews required; a correction wins over the proof text.

**Conventions.** n≥3 counts the stationary runner; g≥1 is an integer that may depend on n. V is a finite set of distinct positive integers, p the measure of {t∈ℝ/ℤ : ‖vt‖>1/n for all v∈V}. D={1≤q<n : gq∉V} (holes), r=|D|, W=V∖g[1,n−1] (outsiders), s=|W|, so |V|=n−1−r+s. d=n−q, ℓ(q)=φ(q)/q, T=log(en/u) (u=r in Parts B–C), L=log(e+log n). A hole q is *paired* if kgq∈W for an integer k≥2 with kd<n/2; u is the number of unpaired holes. E_q is OBJ_S5_STRIP_PRICE. For 3n/4<q<n,

    R_q = (2n/q) Σ_{d≤F<n, gcd(F,q)=1} d/F.

M(n,g,m;u) is OBJ_S5_PRIME_ALLOCATION: the minimum of Σγ_qR_q over u distinct q∈(3n/4,n) and sets P_q of primes dividing g but not q with Σ|P_q|≤m, γ_q=∏_{p∈P_q}(1−1/p). M(n,g,u)=M(n,g,u;u). All o(·), ≪ are as n→∞, uniform in the other parameters unless a dependence is shown.

## A. Variable g (minimum.md §§1–5)

**Step 1 [THM_S5_ALLOCATION_MINIMUM]:** Let r=o(n), |V|≤n−1 (so s≤r), u≥1. Then, uniformly in g, r, u, s and with no height restriction,

    (1−o(1))·M(n,g,u) − 12us ≤ n²p.

For every n,g,r,u with 4r<n there is V with these parameters, **s=r**, |V|=n−1, max V<2gn and n²p≤M(n,g,u)+3r². Further u²T/L^{1/u} ≪ M ≤ 3u²T, and the minimum of n²p over lists with given (n,g,r,u) and |V|=n−1 is ≍M+r²; it is (1+o(1))M when r²=o(M), in particular when r=u.

**Step 2 [review §3.1, correction]: outsider count.** The infimum is over lists with fixed n,g,r,u; "with those parameters" in minimum.md §1 means s=r. For prescribed s<r (then |V|=n−1−r+s<n−1) the number of outsiders with nonintegral ratio to g is ≤m=s−r+u, and both bounds of Step 1 hold with M(n,g,m;u) in place of M(n,g,u) and fillers up to s. Reason: each paired hole reserves its own integral outsider, since (k−1/2)n<kq<kn determines k and then q.

**Step 3 [uses THM_S5_STRIP_CORRECTION, THM_S5_JOINT_TOTIENT; minimum.md §§2–5]: proof.** (a) Realization (§2): delete the u chosen gq and r−u further gq with d≤r, insert 2gq for the latter, gq/p for each assigned (q,p), fillers g(n+j); then E_q=γ_qR_q at chosen holes, the paired holes cost ≤(4/3)Σ_{d≤r}d, and (1) of strips.md gives +2r(r−1), in total <3r². (b) Lower bound (§§3–5): for w/g=a/b reduced, b>1, a zero hit at hole q needs a=lq, b|U, x≤b/l; j=⌊ld/n⌋ is distinct at different incident holes of one w; j=0 assigns one prime of b to P_q (≤u assignments); then

    E_q ≥ γ_qR_q − 4dℓ(q) − (2n/q)·B_q·min(d, dℓ(q)+2^{ω(q)}),   ΣB_q≤2u.            (*)

With δ=(u/n)^{1/4}, K=√(log T): discard holes with |P_q|+B_q+H_q>K (≤5u/K of them); for d<δn, E_q≥(1−o(1))γ_qR_q; holes with d≥δn are replaced in the allocation by unused d≤u at cost ≤3uT each, paid by E_q unless E_q<3uT, which happens for O(e^{4K}u²T²/(δ²n)) holes by Σ_{q<n}ℓ(q)^{−2}≪n. Total loss o(M). Then (1) on the u unpaired holes.

**Step 4 [uses THM_QUADRATIC_ISOLATION; review §3.2, correction]: order M+r².** The mixed lower bound alone has u²T/L^{1/u}, which can be below M. Use: if r≥2log* n, THM_QUADRATIC_ISOLATION gives n²p≫r²; if r<2log* n then M≫log(en)/L≫r². With 12us≤12r² and Step 1 this gives n²p≫M+r²; Step 3(a) gives the matching upper bound.

## B. The doubled grid at height ⌊9n/4⌋ (minimum.md §6)

**Step 5 [THM_S5_DOUBLED_MINIMUM]:** Let g=2, V⊆[1,⌊9n/4⌋], 1≤r=o(n). Every hole is unpaired (a partner would exceed 3n), so u=r. Let M₂=M₂(n,r) be the sum of the r smallest γ(q)R_q over 3n/4<q<n, γ(q)=1/2 for odd q and 1 for even q (sort after multiplying). Then

    M₂ − (12+o(1))r² ≤ n²·inf p ≤ M₂ + 2r(r−1),

the infimum over |V|≤n−1 with exactly r holes; it is unchanged if |V|=n−1, i.e. **exactly r outsiders**, is imposed (add unused odd speeds below 2n; p can only decrease). For every n≥3 and every such V with s outsiders, n²p≥S_r−12rs, where S_r is the sum of the r smallest e_q over 1≤q<n,

    e_q = γ(q)·(2n/q)·Σ_{d≤F<n, gcd(F,q)=1} (d/F − z_q)₊,    z_q=1/2 if 4q≤⌊9n/4⌋, else 0.

**Step 6 [uses THM_S5_STRIP_CORRECTION; minimum.md §6, review §1]: proof.** e_q is E_q when every speed through the height except 2q is selected (on the even lift, present only for odd q, v=q clears everything; on odd lifts the least zero multiple is 4q), so E_q≥e_q by monotonicity. For 3n/4<q<n, e_q=γ(q)R_q, and deleting the r cheapest 2q while inserting the odd q attains all r prices at once: upper bound by (1). For q≤3n/4, e_q≫nℓ(q); with C=max_{d≤r}R_{n−d}≤3rT, 0≤M₂−S_r≤Σ_{q≤3n/4}(C−e_q)₊=O(r³T³/n)=o(r²). The finite price optimum is not n²·min p in general: n=8, r=1, V={1,2,4,6,8,10,14} has n²p=32/35<M₂=14/5 (verify.py).

## C. Dependence on n (transition.md)

**Step 7 [THM_S5_MINIMUM_TRANSITION]:** Let r→∞, r=o(n). m₁: minimum of p over V=[1,n−1] minus exactly r indices (no outsiders). m₂: minimum of p over V⊆[1,⌊9n/4⌋], |V|=n−1, exactly r holes in 2[1,n−1] (exactly r outsiders). C₁=∏_p(1+1/(p(p−1))), C₂=(4/3)C₁, X_i=C_in²m_i/(r²T), β_n=(log L)/r. If β_n→β∈[0,∞], let a∈(0,1] solve −log a−1+a=β (a=0 if β=∞). Then

    2a−a² ≤ liminf X_i ≤ limsup X_i ≤ 1,

and both ends are attained along sequences for each β and each i. If β_n→∞ then liminf X_iL^{1/r}≥2/e, attained. So the leading constant is universal exactly when log L=o(r).

**Step 8 [uses THM_S5_DOUBLED_MINIMUM, THM_S5_ALLOCATION_MINIMUM, THM_S5_JOINT_TOTIENT; transition.md §§2–7]: proof.** n²m_i=(1+o(1))M_i, M_i the sum of the r smallest γ_i(q)R_q (Step 5 for i=2; Steps 1, 3 with g=1, u=r for i=1). Write 1/(γ_iℓ(q))=h_d e^{t_d} (primes ≤d and >d), z_d=C_iγ_iR_qe^{t_d}/(2rT). (A): #{d<n/4: z_d≤x}/r→x for each fixed x>0, by periodicity of the residues of n−d modulo primes ≤P and a fourth-moment shell bound; order of limits r→∞, then P, then M, then η↓0. So the r smallest z_d equidistribute on [0,1]: limsup≤1. No prime >d divides two of the q, so Σt_d≤log(L+log r)+O(1)≤βr+o(r); ze^{−t}+at≥f_a(z) gives liminf≥2∫₀¹min(y,a)dy=2a−a². Attainment: n=∏_{p≤X}p (upper end); CRT with n≡0 mod p≤r², n≡d mod p for primes r²<p≤X assigned greedily to targets log⁺(z′_d/a) (lower end). §7: AM–GM with mean log z=−1+o(1) (uniform integrability from #{z_d≤x}≪rx).

**Step 9 [THM_S5_FIXED_R_ENVELOPE]:** Fix r≥1, i∈{1,2}, S=all primes (i=1) or odd primes (i=2), P_i(n)=∏_{p∈S,p≤log n}p/(p−1). For r distinct positive integers d_j let m_p be the largest number of them in one class modulo p, and B_i(r)=min (∏d_j)∏_{p∈S}(1−1/p)^{m_p−1}. Then

    liminf_{n→∞} i·n²m_i·P_i(n)^{1/r}/(2r log n) = B_i(r)^{1/r},

B₁(2)=3/2 at {1,3}, B₂(2)=2 at {1,2}. Proof: transition.md §§8–10 (lower bound by AM–GM and charging repeated primes to residue classes; attainment by a greedy CRT assignment). The search bound d_j≤(2^r r!)² makes B_i(r) a finite computation. fixed_r.py gives B₁(r)=1, 3/2, 8/3, 5, 14, 112/3 and B₂(r)=1, 2, 16/3, 16, 896/15, 2048/7 for r=1,…,6; the proof text covers r≤2, and the values for 3≤r≤6 rest on this pruning argument, checked in the import audit. A minimizer contains 1, since translating towards 1 keeps every m_p and lowers the product. Charge each repeated prime p to the members of a largest class other than its least member; a charged member exceeds p, so the objective is ≥∏W(d_j) with W(d)=d∏_{p∈S, p<d}(1−1/p). W(d)≥i√d/2 for every d, because ∏_{odd 3≤m<d}(1−1/m)≥1/√d (each factor (m−1)/m is ≥√((m−2)/m)). Hence a set with a member above 2048, or with ∏W above the best value found, is not a minimizer, and the search over the rest is complete. Separate exact code gives the same twelve values and minimizers.

**Scope.** All statements are local, near one prescribed grid with r=o(n). The fully paired case u=0 and the implication from small p to closeness to a grid are untouched. A uniform additive error o(r²) in Step 5 is not claimed. An asymptotic equivalence is not an exact finite minimum (n=5, r=1: scaled minima 5/2 and 1/2, both M_i=10/3).

**Checks.** verify.py: e_q on 740 full-height lists, all 3,094 lists for n=3..6, 92 doubled-grid price optima, 351 allocation realizations including the s<r variant, incidence counts; fixed_r.py: B_i(r), r≤6. Nothing asymptotic is computed.
