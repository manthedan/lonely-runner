# Wave 69E — Prime rows across scales and holes in smooth cores

Step 1 [definitions]. Write [x]={1,…,floor(x)}, k=n−1, V a k-set of positive integers, L(V)=max_t min_v ||vt|| with distance to integers.
Strict failure means L(V)<1/n. Write p_n for the probability all speeds clear strictly above 1/n at uniform time modulo one.
For integer steps g,u write u/g=A/D reduced, H=H(u,g)=max(A,D). All asymptotic estimates below are uniform in the steps and masks.

## THM_W69E_PRIME_ROWS

Step 2 [1]. Fix real z and s>0. Take M⊆[2n]. Average the number of hits ||um t||≤1/n, m∈M, at
t=(i+y+x/n²)/g over i uniform in {0,…,g−1} and x uniform on [z−s,z+s]. Call this F(y), with mean μ=2|M|/n.
For n sufficiently large we prove
(log n)/n² · Σ_{2n<p<3n prime} Σ_{1≤ℓ<p} |F(ℓ/p)−μ| ≪_{s,z} H^(−1/100).
This is an L¹ estimate. For one m write d=(m,D), r=m/d, a=Ar, b=D/d. Its contribution, before averaging x, is
b⁻¹ Σ_{j∈Z} 1{|a(y+x/n²)−j|≤b/n}, since the i shifts give all b lifts equally. Integrate in y to get 2/n.
Step 3 [2]. Put B=H^(1/12). Drop m<n/B or d>B and centers with gcd(j,r)>B. Call the smoothed remainder F₀.
Lost mean is O((1+τ(D))/B), where τ counts divisors. Indeed d>B costs ≤2nτ(D)/B labels, and at fixed d the fraction of centers lost
for r is ≤Σ_{e|r,e>B}1/e. Sum over r≤2n/d, then over d|D. We use τ(v)≪_ε v^ε, by bounding each prime-power factor.
Step 4 [2–3]. In ∫F₀² the diagonal means zero separation after unfolding to ℝ. Nonzero integer translates belong to the mesh sum. Pairs at distinct centers contribute ≤μ². Extend to all labels and centers for those pairs.
After removing the common translation z, each center has an even nonincreasing profile on the positive half-line by convolution of two intervals.
The same holds for the overlap integral as a function of separation by layer integration. For a,a' the center differences modulo one form
the mesh 1/lcm(a,a') with multiplicity gcd(a,a'). Unfolding all integer translates and omitting zero costs at most the mesh density times the integral
by right endpoint sums, giving the product of the two unsieved means. This also works for profiles spanning several periods.
At a fixed center j/a, the reduced denominator of Aj/a determines r up to a factor ≤B. Thus at most Bτ(D) labels survive there.
Each profile has height ≪_s min(1/b,n/a) ≪ B²/H. Multiply this total height by the integrated first moment to bound the diagonal.
Consequently ∫(F₀−μ)²≪ H^(−1/12+o(1)) as H grows, expanding the square and using Step 3.
Step 5 [2–4]. If H≥(log n)^100, use the following nesting estimate for the truncated second moment.
On a subinterval of length 2εs/n² about each sample, F₀ at the sample is ≤(1+ε) times the truncated average there with width parameter (1+ε)s,
and ≥(1−ε) times that with parameter (1−ε)s, by nesting. Use ε=H^(−1/100), and the upper bound also for the discarded mean.
The intervals have bounded overlap by reduced fraction spacing. Cauchy and Steps 3–4 give total normalized error
≪ ε + ((log n)/ε)^(1/2) H^(−1/24+o(1)) + (log n)/ε · H^(−1/12+o(1)), proving Step 2 in this range.
Here and below the prime number theorem bounds the normalized total sample mass.
Step 6 [2–4]. Now H≤(log n)^100. For integers 2n<q<3n and (h,q)=1 take ℓ=h⁻¹ mod q. Put k'=aℓ−jq.
Let P(q,h) sum over the surviving m of Step 3 and nonzero integers k' with (k',r)≤B and a≡k'h mod q, with weights
b⁻¹ Pr_x{|k'/(q/n)+(a/n)x|≤b}. This defines P even for nonunits h. At units P≤F₀(ℓ/q) since (j,r) divides (k',r).
The weights vanish for |k'|≫ W=b+a/n and are ≪1/W. For a unit h and fixed k', the congruence in ℓ has at most f=(q,a) solutions and requires f|k'.
Step 7 [6]. Bound F₀−P summed over q and unit h in [q] with normalization n⁻². For surviving labels removing k'=0 costs ≪τ(A)τ(D)B²/H.
Indeed q|Ar then, with weight ≪B²/H per h. For fixed d and f'=(q,A), there are ≤3n/f' such q to consider and ≤f' multiples r of q/f' through 2n.
For nonzero k' the cost summed over ℓ per m,q is O(1) by counting multiples of f. For e|r,e>B with e|k' it is O((e,q)/e)
by counting multiples of lcm(e,f). The average of (e,q) over q is O(τ(e)), by summing divisors. Summing over m as in Step 3 gives total loss
≪ H^(−1/12+o(1)), for F₀−P. With prime q and the extra log n weight this same bound holds even including removed labels,
since q>2n≥r and q>A exclude zero and all nonzero terms together cost O(1) per m,q. Use the prime number theorem.
In particular the full prime count differs from P in normalized L¹ by this amount.
Step 8 [3–7]. In the unweighted unit sample of Step 7, P has squared deviation from μ of mean ≪H^(−1/18+o(1)).
Indeed its positive deviation is bounded by that of F₀. For F₀ use Step 5's box nesting with ε=H^(−1/36)/2, giving a squared bound O(ε²+H^(−1/12+o(1))/ε) by spacing.
For the negative deviation of P use that of F₀ plus min(μ,F₀−P), whose square is ≤μ(F₀−P), and Step 7.
Step 9 [6, classical prime estimates]. For any fixed K there is a weight w on 2n<q<3n with
sup_{I,α} |Σ_{q∈I} ((log q)1_{q prime}−w(q)) exp(2πiαq)| ≪ n H^(−K)
over subintervals and real frequencies, and mean |w|^j ≪_{j,K} (log(2H))^{O_j(1)} for each fixed positive integer j.
Use Z=H^(4K+4), w(q)=Σ_{d≤Z} μ_M(d)c_d(q)/φ(d), with Möbius μ_M and Ramanujan sum c_d over reduced additive frequencies.
Absolute values cost ≤∏_{p≤Z}(1+1/(p−1)) times 2 to the number of primes ≤Z dividing q. The product is polylogarithmic by Mertens.
Expand the j-th power of the latter bound over squarefree divisors and average using ≤3n/e multiples of e to get the moment claim.
Step 10 [9]. Take T=(log n)^C with C sufficiently large in terms of K, T≫Z³(log n)^(300K+30).
Approximate α by reduced a'/d with d≤n/T and error ≤2T/(nd) by Dirichlet (also ≤1/d² using floor(n/T)).
For d>T, Vaughan's exponential sum estimate ≪(n/√d+n^(4/5)+√(nd))log⁴ n suffices by subtraction, omitting prime powers.
All frequencies of w are then at distance ≫1/(dZ) from resonance, costing O(dZ²) by geometric summation.
For d≤T, Siegel–Walfisz in reduced classes and partial summation give the unweighted exponential sum at the error frequency
times μ_M(d)/φ(d), up to O(n log^(−C) n), using arbitrary log savings before partial summation.
This is exactly the resonant term for d≤Z. Otherwise its size is ≪n/√Z since φ(d)≫√d. The other terms again cost O(dZ²).
Classical inputs in Steps 9–10 include Vaughan, The Hardy–Littlewood Method, 2nd ed., Theorem 3.1, and Siegel–Walfisz (Montgomery–Vaughan, Multiplicative Number Theory I, Cor. 11.21).
Step 11 [6–10]. Weight h∈Z by ψ(h)=(1−|h|/(6n))₊. This costs bounded multiplicity per residue and gives at least 1/2 on [q].
On this support P≪H³ since k'=O(H), a=k'h+lq with l=O(H), and a determines m given d|D, with at most H choices.
With normalization n⁻² the sum of ψ(h)1_{(q,h)=1}(P−μ)² against |w(q)| is O(H^(−1/24+o(1))).
Indeed apply Hölder with exponent 1000 on w, interpolating Step 8 with the O(H⁶) supremum on the squared deviation.
Step 12 [9–11]. Replace w by the log prime weight in that sum (starting from signed w), with error O(H^(−1)).
First replace coprimality by Σ_{d|q,h, d≤H^30} μ_M(d). This is exact at prime q except h≡0 mod q, costing O(H⁶/n) there.
For w, charge each d>H^30 through 3n separately. For each d the q sum of |w| on multiples is ≪ n d^(−1/2) (log(2H))^{O(1)}, and h costs O(n/d).
Partition q/n into intervals of length ≤H^(−20) using O(H^20) cells. Freeze q/n in the probability of Step 6 only.
The change per term is ≪ H B² H^(−20) by a/n≥1/B² and uniform x. Hence change in P is O(H^(−15)), negligible after squaring
and summing since the absolute truncated divisor sum has at most polylogarithmic normalized mean in H against either weight by the same estimates.
Step 13 [12]. On each cell the frozen square expands into O(H⁶) products U(k'h+lq)V(k''h+l'q) with bounded unary functions on O_{s,z}(Hn) indices,
one choice per d,k',l in each factor. Constants can use k'=1,l=0 with the function one on the h range. Both h coefficients are nonzero.
Work modulo a prime larger than all arguments in absolute value times four and all coefficients, of order O_{s,z}(Hn) by Bertrand.
The divisibility indicators in Step 12 are averages of additive twists in q,h.
After Fourier expansion of U,V, the q sum of the weight difference costs O(n H^(−K)) by Step 9, uniformly in the twists.
For the h sum use the transform of ψ at k'α+k''β plus a twist, where α,β are the two frequencies in turns.
For any fixed twist the sum of absolute unnormalized transforms over the frequency grid is at most the modulus,
by Cauchy and Parseval on the two twisted interval factors of the triangle. At each grid value of k'α+k''β,
the absolute products of normalized Fourier coefficients of U,V sum to O(1) by Cauchy and invertibility of both coefficients.
Thus each normalized error is O(H^(1−K)). Take K=100, paying also for cells and truncation. Cauchy with Steps 7,11–12 proves Step 2.

## THM_W69E_INTERMEDIATE

Step 14 [1–2]. Let A₀≥200 be an exponent in THM_POLYNOMIAL_HEIGHT_MAJORITY at tolerance 1/2. Fix integer J≥1.
Consider arbitrary real dilates of [2n], ignoring empty integer intersections and merging equal reduced numerators u by enlarging to u[2n].
Suppose each u has at most J such numerators (including itself) at height H(u,u')≤n^(A₀+3).
Under strict failure Ω_J(n/log n) speeds lie outside these grids. Moreover for some c_J>0, if ≤c_J n speeds lie outside,
even covering just those exceptions requires Ω_J(n/log n) arbitrary [2n] dilates. The first family may have any J scales without ratio restrictions.
Step 15 [14, THM_POLYNOMIAL_HEIGHT_MAJORITY, THM_ADELIC_ATLAS, THM_W32A_FIRST]. Otherwise by diagonalization there are exceptions E of size o(n)
covered by o(n/log n) arbitrary further grids (singletons suffice if the first assertion fails).
Assign each other speed to one grid, dropping unused grids. More than .51n speeds have pairwise ratio heights ≤n^A₀ by polynomial majority.
Outside E their assigned steps lie among J neighbors of any one such step by cancellation costing ≤(2n)². Hence the cardinality atlas has raw chart mass >1/2:
its remainder meets each fixed-length grid in o(n) uniformly. By the cited first moment theorem a chart has zero miss, so its tight list almost covers.
That list has >.51n speeds eventually by polynomial majority applied again. It meets the J grids in positive limiting proportion after extraction.
For each ε>0 tightness puts all but εn chart speeds in a fixed aperture for large n. Choose ε smaller than half the overlap proportion.
Thus one of their steps u₀ has bounded ratio height to the chart step, since a fixed aperture lies on a bounded rational rescaling of a linear grid,
and two linear grids of fixed length factors at ratio height R intersect in O(n/R) speeds.
Step 16 [15]. Extract among the ≤J neighbors of u₀ the fixed-ratio steps, passing to subsequences so each other neighbor escapes in height.
All assigned speeds on the fixed steps lie on g[Cn] with g their gcd and C fixed. They contain all but o(n) of the covering chart:
for each fixed aperture the escaping neighbors cost o(n) and the ≤n nonneighbors together cost O(n²/n^(A₀+3)) by Step 15.
Thus at most εn+o_ε(n) chart speeds lie outside the fixed steps, including the o(n) exceptions. First let n grow, then send ε to zero.
Write the assigned speeds on fixed steps as gU. Each omitted chart speed costs ≤2/n by a union bound, so p_n(U)→0 and |U|>.505n eventually.
For all remaining grids together, Step 2 makes their total smoothed lift count equal to 2 times their size divided by n up to o(1) in normalized prime L¹.
Indeed g/u₀ is fixed, the escaping neighbors are bounded in number, and n·n^(−(A₀+3)/100)=o(1).
Step 17 [16, THM_W68E_THICK_ESCAPE]. Take d from thick escape at C. For every prime 2n<p<(2+d²/2)n no label of U is divisible by p,
since it is a bounded integer times a label ≤2n. At ≥dn units ℓ some sign gives clearance throughout y=ℓ/p±[d,2d]/(np).
Use Step 2 with z=±7d/10, s=d/20, fitting inside the respective windows. On the chosen sign every lift must hit a remaining speed or E,
but the remaining mean is <.99. By the prime number theorem these units have positive normalized mass, even after deleting one prime per further grid.
Indeed for v∈E reduce v/g=a/b. Delete p|a if a<n². On a further grid of step u with u/g=A/D reduced,
a=A m/(m,D) for m≤2n. Thus a deletion forces p|A and A<n², allowing at most one deleted prime per grid.
At surviving primes the Step 6 count of nonzero k' costs O_d(1) summed over ℓ,
valid for arbitrary a,b by the same weight and support estimates. If p|a and a≥n² the zero term adds O_d(p n/a)=O_d(1).
Thus E has o(1) normalized cost, contradicting Step 16. The same sequence contradiction holds if instead ≤J grids carry ≥(.5+κ)n assigned speeds for fixed κ>0,
each of those J steps has at most J neighbors through R_n→∞ and the sum of H^(−1/100) beyond R_n from each tends to zero.
In that case the majority itself gives raw chart mass >1/2 and overlaps the covering list by ≥κn eventually. Choose u₀ among those majority steps.
For each fixed aperture the far steps cost O_aperture(n Σ H^(−1))=o(n). Exhaust as in Step 16, using the assumed summability also for Step 2.

## THM_W69E_CORE_IDEALS

Step 18 [1, THM_W67E_LINEAR_EDITS]. Let max V≤20k, G∈{2,4,6,12}, k≤N≤4n. Strip primes 2,3,5,7 to leave a core c. Call their products smooth,
and list the smooth numbers S as S₁=1,S₂,… . Require |V∩cS|≤#{i:cS_i≤N}. Let r count holes q≤k with Gq absent, equivalently insertions outside G[k].
Assume at most r/1000 speeds outside G multiples. If {t∈S:Gct∈V} is divisor closed except on ≤ηn cores for some sufficiently small absolute η>0,
then L≥1/n for large n. Otherwise take strict failure with o(n) exceptional cores and r/n→ρ≥2^(−60) by linear edits and extraction.
Step 19 [18]. The marks δ(c)=φ(c)/c on c/n in bounded intervals converge jointly to length times their limiting law, also restricting to (c,210)=1
with density 8/35 and the corresponding conditional law. Indeed truncate to finitely many primes and use periodicity, then bound the average tail
of 1−∏(1−1/p) by O(Σ_{p>P}1/p²) over dividing primes p>P. The reciprocal mark has limiting expectation ∏(1+1/(p(p−1))) by independent
prime divisibility and monotone convergence, omitting primes ≤7 in the conditional law. This is <3 unconditionally and ≤11/10 conditionally
(by summing over all integers ≥11 for the latter product via log, omitting at least 12).
Indeed Σ_{p≥11}1/(p(p−1))≤1/10−1/132<1/11+1/250<log(11/10), using log(1+x)≥x−x²/2.
Step 20 [18–19]. Take a hole q=cs, s smooth. For every smooth t divisible by s with ct≤n require a multiple of Gct in V.
If this fails for some t, test units a at a/(Gct). Only nonmultiples of G can hit since the radius is strict. For v with f=(v,Gct),
nonzero residues of absolute value <G divisible by f give at most 2f floor((G−1)/f) unit hits. Thus φ(G)φ(q)≤φ(Gct)≤2(G−1)r/1000.
So φ(q)≤6r/1000. By Step 19 this loses at most (18ρ/1000+o(1))n holes, integrating q/n≤6ρ/(1000δ(q)) with null boundary.
Step 21 [18,20]. Fix ε>0 and keep c≥εn, losing at most nΣ_{s∈S} min(ε,1/s)=o_{ε→0}(n) indices. Ignore c for which any core c times
an integer ≤20/ε is exceptional, losing o(n) indices. Now Gct is absent by closure. From any multiple Gctd in V remove the smooth part of d
by closure in core c·core(d). Thus d can be taken coprime to 210 and ≥11. For G≥4 this is impossible at a dyadic multiple ct>n/2.
For G=2 all these t therefore satisfy y=n/c≥11t/10 and y≥11S_{τ(t)}/4, since core cd must hold at least τ(t) divisors' speeds.
Step 22 [21]. For each such t test a unit a mod 2ct at (a+1/(11n))/(2ct). A hit needs e≡−av mod 2ct with |e−v/(11n)|<2ct/n≤20/11.
Zero is impossible since any multiple has multiplier ≥11. For even speeds only e=2 remains, impossible for retained speeds ≤2k.
Each even insertion hits at most two units. An odd insertion permits at most two odd e, and if its gcd with 2ct is ≥3 only e=3 can occur,
costing at most three units. Thus φ(c)φ(2t)/2≤(1+1/2000)r. In the gcd≥3 case e=3 forces gcd three, and −3 is excluded.
Step 23 [19–22, verify.py]. For s smooth take x=1/y>0, y≥s, satisfying both Step 21 inequalities for every t=s u≤y, u smooth.
Write M=max_t φ(2t)/2. The sum over s of lengths in x with Mx≤z is ≤(39/10)z for every z>0.
Indeed y<40s since consecutive smooth numbers from 40 to 80 have ratios ≤11/10, and doubling these blocks covers all larger ratios.
For s≤10000 partition y/s by consecutive smooth u,u' through 40. Raise the lower endpoint su to the maximum required by Step 21 through u.
On each surviving reciprocal interval [l,h] add (min(h,z/M)−l)₊. The ratio to z is monotone on each piece between breakpoints Ml,Mh.
The exact sweep of 5050 intervals gives ≤19/5. For larger s use M≥8s/35 by t=s and Σ_{s>10000}1/s=35/8−Σ_{s≤10000}1/s<1/60 over smooth s.
Step 24 [18–23]. Apply Step 19 for fixed ε with finitely many s and null interval boundaries, then let ε decrease to zero.
Using z=(2001/2000)ρ/δ(c) gives ρ≤ρ(18/1000+(8/35)(11/10)(39/10)(2001/2000))<ρ. This proves Step 18.
Step 25 [open]. Unbounded clusters at intermediate heights remain open, as do unrestricted smooth edits for long seeds.
