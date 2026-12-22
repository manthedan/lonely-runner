# Wave 56C · Mean clearance from moving gaps, rational arcs and peak heights

Step 1 [notation]. Take distinct positive integers V, k=|V|≥2, f(t)=min_v ||vt|| on the probability circle, M(V)=k∫f.
For k distinct integer offsets U put B(U)=k∫∫min_u ||s+ut|| ds dt. Write τ=1071/4000. Results await audit.
The ordinary global infimum and the exact rank-two global infimum remain open.

## THM_W56C_TRANSLATES

Step 2 [1]. At fixed t integrate distance from −s to the points ut over the cyclic gaps g. Each contributes g²/4.
Thus 4B=E X² for X=k times a uniformly selected gap at random t, E X=1. Ignore the null collision times.
For every interval I in [0,k], counting all k(k−1) directed differences gives P(X in I)≤(k−1)|I|/k.
The minimum variance under this density cap is k²/(12(k−1)²), by filling the centered interval first
(compare squared distance with its value at the two boundaries). Hence B≥1/4+k²/(48(k−1)²)>13/48>τ.

Step 3 [2]. In fact inf B>13/48. Otherwise k→∞ and X converges in law to uniform on [1/2,3/2]
by tightness, the limiting density cap one, lower semicontinuity of variance about 1 and uniqueness in Step 2.
Take a uniform starting point among the k points. Extract joint limits of the next five scaled gaps, each with this law.
The laws of the first j-gap sums T_j, 1≤j≤5, together have density ≤1 by the very same directed difference count.
Inductively T_j≥j/2≥1/2 and earlier sums fill [1/2,j−1/2], so T_j≥j−1/2 a.s.
Its mean j forces uniformity on [j−1/2,j+1/2] by filling from the left. This applies to every consecutive j-gap sum by rotation.
Set T_0=0. Then E|Σ_{j=0}^5 exp(3πi(T_j−j))|²=6(1−10/(3π))<0, impossible.
Here the off-diagonal cosine mean is sin(3π/2)/(3π/2)=−2/(3π). This gives a self-contained version of the six-point argument in Wave 33A Step 12.

Step 4 [1]. For V=m+U, min U=0, max U=D and m>0, average f(t+y) over |y|≤1/(2m+D).
Replacing each (m+u)y by (m+D/2)y changes the average by ≤D/(4(2m+D)) by Lipschitz continuity.
The replacement supplies an independent uniform phase. Thus |M−B|≤kD/(4(2m+D)), including fixed-U convergence.

Step 5 [2]. For U={0,...,D}, k=D+1, dissect by consecutive reduced Farey fractions of order D.
Denominator pairs q,r run once over 1≤q,r≤D, q+r>D, gcd(q,r)=1, with width 1/(qr).
Indeed determinant one and the sum condition give neighbors by the mediant denominator bound, and induction on D
inserts exactly the mediants of sum D. Each denominator pair determines the numerators by determinant one.
No collisions inside. The k gaps interpolate linearly, with q positive left values 1/q and r positive right values 1/r.
None vanish at both ends, so q+r−k survive both. Integrating squares yields
B=k/12 Σ (2q+2r−k)/(q²r²). Separately B({0,1,3,4})=5/12 by Step 20's general algorithm.

Step 6 [1]. For V={m,...,m+D}, integers D≥2,m≥1, c=m/D, use the disjoint interiors
t=a/q ± x/(qD), 0≤x≤1, reduced a/q mod 1 with 1≤q≤D/2. Disjointness follows from q+r≤D.
Here q f(t) lies between H_c(x)=dist([cx,(c+1)x],Z) and H_c(x)+q/D.
Indeed qvt has integral first term va, and for a closest integer to the displacement interval choose v with the
required residue va modulo q to cancel it, within q of the optimal real speed and still in the block.
H_c is made of tents on [n/c,(n+1)/(c+1)] for 0≤n<c of heights (c−n)/(2c+1).
Hence I(c)=∫H_c=Σ_{0≤n<c}(c−n)²/[2c(c+1)(2c+1)]
=1/12−z(z−1)(2z−1)/[12c(c+1)(2c+1)], z={c}, by summing squares.

Step 7 [6]. For c≥1/2, I≥2/25. Up to c=1 use c/[2(c+1)(2c+1)] and check both ends
(the sole interior turning point is a maximum). Above 1 use |z(z−1)(2z−1)|≤1/5 by differentiation.
Writing S(Q)=Σ_{q≤Q} φ(q)/q² gives M≥2(k/D) I S(D/2)>1/3 for D≥22 since 4 S(11)/25>1/3.
For 2≤D<22 start at m=floor(D/2)+1. Stop as soon as the increasing lower bound from Steps 4–5 exceeds 1/3.
For earlier m use the same cone sum, then exact integration on the remaining 588 blocks (check_blocks, Step 20).

Step 8 [6, THM_W22B_PAR_GE_2, THM_W22B_PAIR_MEAN]. For c≤1/2 put n=m+D. The full block [1,n] has f≤1/(n+1)
by pigeonholing gaps of 0,t,...,nt and mean ≥1/(4E_n), E_n=Σ_{j≤n}φ(j)/j by primitive centers.
Add the excess over 1/(n+1) of the q=1 tent on both sides. Thus
M≥k/(4E_n)+km/[n(2m+D)] (1−(2m+D)/(m(n+1)))_+².
This exceeds 1/3 for D<62 by check_blocks. For D≥62, E_n≤2n/3+1 by retaining only primes 2,3
in φ(j)/j (period six of sum four, prefix error ≤1). Using (1−x)_+²≥1−2x for x≥0,
the first term is ≥3/[8(1+c)]−9/(16D), the second ≥c/[2(1+c)]−2/D.
Thus M≥3/8−41/(16D)>1/3. For D=1 every pair attains 1/3 by THM_W22B_PAIR_MEAN.

Step 9 [4,6]. As D→∞ uniformly in m, M=2(k/D) I(c) S(D/2)+O(1). The local errors sum to O(1)
after normalization. Elsewhere Dirichlet gives |t−a/q|≤1/(qD) with reduced D/2<q≤D, so the same upper
estimate gives f≤2/D. Möbius inversion gives S(Q)=(6/π²)log Q+O(1), by summing μ(d)/d² times
the harmonic sum to Q/d. Taking m→∞ first yields B({0,...,D})=(log D)/π²+O(1).

Step 10 [6,9, THM_W22B_FAREY_MEAN]. For m=o(D), off the arcs q<m, the full [1,n] minimum agrees with
the block minimum, since a missing winner v<m would give |t−a/q|≤1/(v(n+1)) for a reduced q≤v.
Those arcs have total length O(m/D), so Step 6 and the full upper bound give
M=(k/n) M([1,n])+2(k/D) I(c) S(m−1)+O(m/D), with S(0)=0.
Consequently if (m/D) log D→λ in [0,∞), M→(6/π²)(log 2+λ), since c log c→0 and 2I(c)~c.
If (m/D)log D→∞ then M→∞ by Steps 6–7. This locates the transition without exchanging two unbounded limits.

Step 11 [6–7,9]. More generally let V lie in m+b{0,...,D}, m,b positive coprime, D=O(k).
If b=1 and m≥δD for fixed δ>0, M→∞ by the block lower bound and monotonicity of the unnormalized mean.
If b≥2 the same divergence holds for every m. Use y=bt, t=(y+j)/b with j uniform modulo b.
On the positive half arcs of Step 6 for y, q f≥dist(β+[cx,(c+1)x],Z), c=m/(bD), β=m(a+qj)/b mod 1.
Averaging over reduced a and j gives uniform residues modulo b coprime to gcd(q,b), by CRT on a+qj modulo bq.
The mean cosine at 2πβ is ≤1/2. Its prime-power factors vanish unless b is squarefree with all primes dividing q,
in which case they are −1/(p−1). Hence E||β||≥1/(4π) by Lipschitz continuity.
For c≤4 integrate (||β||−5x)_+ to get mean ≥1/(160π²) by Jensen.
For c≥4 integrate over 0≤x≤1/2, bounding below by dist(β+cx+[0,1/2],Z). At least floor(c/2)
whole cycles each contribute 1/(16c). Summing over q proves divergence by Step 9.

## THM_W56C_PEAK_WINDOW

Step 12 [1]. Use s=2k f, U(x)=P(s≤x), w=U', w₀=1_[0,1]. For a nonempty sublist retain the original k.
Off critical levels w is a sum of exposed inverse slopes, at most 1. For 0<h≤1/2 set ψ(x)=(h²−(x−1)²)_+.
The excess ∫₀^{1+h} (min(x,1)−U(x)) dx dominates ∫_{1−h}^{1+h}(x−1)(w−w₀) dx
by integration by parts and the union bound at both endpoints. The latter equals (h²+∫ψ dw)/2.
For the full list this gives 4M≥1+h²+∫ψ dw by the layer formula.

Step 13 [12]. Between consecutive zeros s is a minimum of affine functions, hence concave.
On rising or falling pieces a bend only increases the inverse-slope density as x increases.
A peak drops it by (1/u+1/v)/(2k) for rising u and falling v. Equal labels give height k outside the test.
For g=gcd(u,v) the two bracketing zeros of those labels differ by jg/(uv), j≥1, with g realizations per period
for fixed j by Bézout, counting lifts. The peak height is jz, z=2kg/(u+v). Thus −∫ψ dw≤P_h, where
P_h=Σ_{ordered u≠v} A_uv z Σ_{j≥1} ψ(jz), A_uv=(u+v)²/(4k²uv). This holds for sublists too. At a tied peak select the labels active just to its left and right.
A fixed pair of facing rays intersects only once, so multiplicities in this sum suffice.

Step 14 [13, INPUT_MARKED_PAIRS]. Let k→∞. Suppose all but o(k) speeds lie in [B,2B] for varying B.
Their omission costs o(1) in U uniformly on bounded levels. On a sublist W of the band meeting each g[Ck]
in o_C(k) speeds uniformly in g, one may delete speeds costing o(1) more in U so that for each fixed J,
only o_J(k²) pairs incident to remaining W have max(u,v)/gcd(u,v)≤Jk, even against the entire band.
Here we use the bipartite proof of Scale Mass §§1–2 (archive/legacy/scale-mass/README.md, (4)).
Indeed take A in remaining W, right side the band. Positive edge density gives T≤J²k² on these edges.
That proof gives ≫k left labels of form z_A r/s with s|z_A, s comparable to D', r≪k/D'.
Bounded D' violates sparsity by fixing s. For D'→∞ their own center mass is o(1) by the divisor-interval
estimate in §2 there (numerators over z_A r must have such a divisor s). Delete and repeat at most O_J,ε(1)
times for edge threshold εk², then diagonalize in J,ε. This uses the left-side extraction, not a claim of independence.

Step 15 [12–14]. For z→0 the mesh sum zΣψ(jz) tends uniformly to I=4h³/3 and always is ≤(1+h)h².
Over the whole band Σ A_uv≤17/16 by (mean v)(mean 1/v)≤9/8 (average v+2B²/v≤3B and use AM–GM).
Each A_uv≤9/(8k²). If |W|≥(8/9−o(1))k, only (1/81+o(1))k² ordered pairs avoid W.
Apply Step 12 to the retained list and transfer the truncated integral back before extending it to infinity.
Taking J→∞, h=8/17 gives liminf M≥(1+h²−17 I/16−((3/2)h²−I)/72)/4=142087/530604>τ.
For a wholly sparse band replace 17/16 by any limiting upper bound C≥1 on (1+(mean v)(mean 1/v))/2
and omit the last correction. Taking h=1/(2C) gives 1/4+1/(48C²), in particular 13/48 for ratio 1+o(1)
(which forces sparsity by counting multiples in the band).

Step 16 [1, THM_ADELIC_ATLAS]. On any sequence extract the atlas, with raw proportions p_i of the independent
positive charts and p₀ of the centered-grid sparse remainder. They sum to 1. The limiting void at level x is ≥Π_i(1−p_i x)_+,
including i=0. Indeed each chart has expected raw hits p_i x, and given all charts the remainder's expected
distinct-center count is constant ≤p₀ x by atlas Steps 7–8. Use conditional union bound and then chart independence.
If all p_i≤8/9, group into two sums m,1−m in [1/9,8/9] (take one or accumulate small parts), m≥1/2.
By Fatou and multiplying union bounds, liminf M≥(1/2)∫₀^{1/m}(1−mx)(1−(1−m)x)dx
=1/(4m)−(1−m)/(12m²)≥69/256>τ. Thus an asymptotic failure in a factor-two band requires a single
positive chart of mass >8/9 by Step 15. More precisely apply extraction along a subsequence realizing liminf.

## BARRIER_W56C_PAIR_LAWS and replay

Step 17 [THM_W22B_PAIR_MEAN]. For actual speeds the integral from 0 to 1/2 of a pair's bad intersection
equals 1/2−E max(||ut||,||vt||)=1/6, since the mean minimum is 1/6.
Step 18 [1]. Relax to pairwise independent uniforms Y_i on [0,1], replacing ||vt|| by Y_i/2.
Put p=1/(k−1). With probability p² mark all indices, otherwise mark exactly one uniformly.
Each mark has probability p and each pair p². Independently given marks sample uniformly on [0,p] for marks
and [p,1] otherwise. Thus even the full two-coordinate laws are product. This includes k=2 (all marked).
Step 19 [18]. The minimum survival at y∈[0,p] is p²(1−y/p)^k+(1−p²)(1−y/p), zero later.
This convex survival satisfies the star bound (concave union). The normalized mean is
(kp/2)(p²/(k+1)+(1−p²)/2)→1/4, sharp by union bound. This is a relaxation, not a speed family.
Step 20 [1–2]. verify.py integrates on [0,1/2] by symmetry, with knots at integer multiples of 1/(2v)
or 1/|u±v|, or merges affine envelopes recursively at exact crossings. Rank two uses knots at 1/|u−v|
and integrates squared affine gaps. The box search covers every U containing zero in [0,12].
At k=4,5 the minima are 85/216 and 3467/8640. For every k=5..60 the seven ordinary sweeps
(block, shifted block, primes, coprime to 30, divisors of 27720, Sidon, greedy deletions from [136])
stay above Wave 51. The verifier also checks all single replacements of the Wave 51 witness by speeds ≤60.
No such swap improves it. These finite screens certify no global optimizer.
