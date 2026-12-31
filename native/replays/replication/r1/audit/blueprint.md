# Hostile audit of *The cost of covering divisibility tests*

**1. Vote.** Keep the mathematics of all four pages as written, with editorial revisions in §§7–8 and §17 below. Reject the stronger readings in §§6, 9 and 10. This is a paper audit of the [packet](../../references/previous/Copies.typ) with SHA-256 starting `c47e2b187b35` and the [corrected Atlas12 H3](../../references/earlier-divisors.md) with original hash starting `5b5d06dabd6d`. No result here settles isolated equality points or unrestricted Lonely Runner. Sections 11–15 give a sharp limitation on H3. Section 16 relates the extremum to hypergraphs. Neither extension is an input to the old proofs.

**2. Page 1 §1 — KEEP.** Let X be uniform mod odd Q, B a finite family of divisors b>1, P the probability no b divides X, and K the minimum sum of 1/h over nontrivial divisors covering B. Use the squarefree *members*, never the radicals of all rows. Dropping the others can only lower K and raise P.

Adding every prime square dividing Q costs less than 1/2 by the stated telescoping bound and covers every dropped row. In independent capped prime valuations both avoidance events decrease. Their intersection therefore has probability at least the product, giving P ≥ P_sf/2. This even works for even Q since ∑_{j≥1}(2j+1)⁻² < ∑_{j≥1}1/[4j(j+1)] = 1/4 and 2⁻² = 1/4. Taking radicals instead fails already for {9}, with avoidance changing from 8/9 to 2/3.

**3. Page 1 §2 — KEEP.** For ≤r distinct primes per squarefree member put R=2^r−1. Greedy weights may vanish but the first nonempty row gets positive weight. With capacities 1/h each row exhausts a divisor or already had one exhausted. Its weight is counted at most R times in the cost, so K_sf ≤ Rμ.

For μ=∑w_b, Y=∑_b b w_b 1_{b divides X} has mean μ. With L_h the total weight of multiples of h, joint hits give covariance factor gcd(b,c)−1 after multiplying by bc. Expanding into totients gives ∑φ(h)L_h² ≤ ∑φ(h)L_h/h ≤ Rμ over h>1. Avoidance implies Y=0, with no converse needed. Thus K_sf P_sf ≤ R², hence K ≤ 1/2 + 9/η at r=2 and P≥η. Empty input, including Q=1, gives (K,P)=(0,1). This is Atlas12 H5 plus §2 of this audit.

**4. Page 2 §3, lower bound and page 4 first paragraph — KEEP.** Conditioning on one coordinate preserves monotonicity of conditional means, giving the stated induction from the two-sample covariance identity. Remove unused h so h divides Q. Then ∏(1−1/h) ≥ exp(−2K) by −log(1−x) ≤ 2x for 0≤x≤1/2.

For the upper comparison each maximum of independent marks has the claimed upper tail bound. The equality p^(−a) is for the infinite geometric sum. Sampling conditionally on maxima is valid. For 15,63 the true intersection costs 1/315, versus 1/945 for independent full levels. Avoidance falls from 58/63 to 124/135. This disproves a universal replacement at full marginals. One requested level per prime needs no thinning.

**5. Shorter replacement for §3 [uses 4].** Extend X uniformly to modulus Q·rad(Q). Require each requested valuation to equal its exponent exactly. A hit now implies an original hit. At prime p the mutually exclusive labels a=1,…,v_p(Q) have probabilities q_a=(1−1/p)p^(−a). Independent replacement preserves each q_a and can only reduce the chance of any hit. Indeed, with all other coordinates fixed either some row already hits without p, or a hit asks for one label from a set J, of probability ∑_{a∈J}q_a before replacement and at most this sum after. Iterate over primes. This avoids quantiles and explains why using original *tail* probabilities as label masses is unsound.

**6. Page 2 §4 and page 3 §5 — KEEP.** Allocate on exact label subsets of each E_b with capacities π(S), the product of their mark probabilities. Each nonempty exhausted subset S buys h_S at cost ≤(3/2)^r π(S), using oddness. Each weight appears ≤R times. In particular w_b≤π(E_b), so the private gates with success probabilities w_b/(Rπ(E_b)) are valid. At fixed b each exact nonempty intersection group S has total other weight ≤π(S). Summing w_b w_c/[R²π(S)] gives ≤w_b/R, then ≤μ/(2R) over unordered pairs.

Conditioning on absence B of earlier disjoint events preserves the current marginal and decreases the joint probability with each neighbor by opposite monotonicity, including private marks. Dropping the denominator Pr(D|B)≤1 and using a union bound gives the stated hazard inequality. Its sum is ≥μ/(2R), hence P≤exp(−K/[2(3/2)^r R²]). If prior survival vanishes the final inequality is automatic. This multiplicative estimate assumes rank control on **all** rows. For squarefree rows, use the original independent prime indicators to omit (3/2)^r. Hence controlling only squarefree rank still gives P≤exp(−max(0,K−1/2)/(2R²)).

**REJECT removal of the offset with squarefree rank alone [uses 7].** Multiply every transversal in one t-batch copy from §7 by 9 and its modulus by 9. No row is squarefree. Now K=1/9 since 9 pays for all, and a useful h=3^a d with 3∤d occurs in a sampled row with probability ≤1/d≤9/h. Yet P≥1−(3/4)^t/9→1. Already t=5 gives P>27/28≥exp(−1/27), contradicting the unadjusted r=1 upper bound.

**7. Page 3 §6 and page 4 §7 — KEEP. REVISE attribution and wording.** Each reciprocal part overshoots by <1/28, and (5/7)^4>1/4. A useful divisor chooses ≤1 prime per batch. Its chance under the reciprocal sampling is ∏1/(p S_batch)≤1/h as all batch sums S_batch≥1. Thus each copy costs ≥1. Costs add on disjoint primes since h=1 is forbidden. Avoidance multiplies, and the union bound suffices for the displayed floor. The upper bound at P≥1/2 has the correct log 2. These establish exp(Θ(r)), with no limiting base proved. Cite the closer precedents in §17.

For N=608, Q=4725 and B={75,45,27,21,35}, W has 602 elements, lcm(B)=Q, and the gcd of the added speeds is 2, coprime to Q. At x=1/2±1/(3N) all even labels have distance ≥4/(3N) and all odd ones >1/6. A nonzero numerator residue has distance ≥(1−2/(3N))/b>1/N. Both signs give 4164 survivors. Paying each row separately costs 703/4725 and is optimal since ∑_{b multiple of h}1/b ≤ 1/h for every h>1 here. Change “optimizes over all relevant divisors” to “uses gcd representatives without loss”. The old program checks W once per sign and tests all added speeds as needed. The new test checks all 607 speeds on all 9450 lifts.

**8. Page 4 §8 — KEEP with explicit sequence quantifiers.** Take N→∞, 1≤m=o(√(N/log N)), Q and all rows allowed to vary, strict radius 1/N even for W. Use W=([1,N−1−m] minus {2}) ∪ {N−1} and V=QW plus m distinct speeds Qa/b with positive reduced a/b, b>1 dividing Q. Nonintegrality keeps additions separate from QW, so |V|=N−1 eventually. For 1/4<z<1/2 retain b<N/8 with a<N/2 even and az≤b, ignoring duplicates.

H3 is verified in §§11–13. For I=4∫_{1/4}^{1/2}P_z dz, z=1/2−δ and fixed 0<δ<1/4, monotonicity gives 4δP_z≤I≤P_z+4δ. Under the stated uniform squarefree rank bound, liminf p_N(V)/p_N(W)>0 iff ∃ fixed interior z, C<∞ and N₀ with K_z≤C for all N≥N₀. Under the same bound, the ratio tends to zero iff K_z→∞ for every fixed interior z, by subsequences. The implications from bounded K to positive survival and from vanishing to divergent K need no rank bound. For the converses it suffices to bound squarefree rank at **one** fixed interior z₀ uniformly in N, because the families shrink to its right. Atlas12 H6 defeats removing all complexity control, also by §7 with fewer copies if avoidance tending to one is desired.

**9. REJECT moving endpoint, all-points and limsup substitutions [uses 8].** Use one row per odd prime p≤B with denominator p, Q their product and N=2B⁴. All fractions below are reduced, distinct and eventually within the size cutoffs. With a=2p+2 the retention thresholds p/a rise to 1/2 from below. K_z diverges at every fixed interior z by divergence of ∑1/p, yet it is zero between the last threshold and 1/2 and at 1/2. The ratio tends to zero.

With a=3p+1 the thresholds rise to 1/3 instead. The limit ratio is 2/3 by bounded convergence, with divergent cost at every fixed z<1/3. Alternating these constructions separates positive limsup from positive liminf.

**10. REJECT pointwise transfer or unreduced input.** Take N=2^t, denominators the primes 5≤p≤t, common a=6N and Q their product. All are discarded so I=1. At z=1/3 either sign gives ax=3N±2 integral and one forbidden residue per p. Survival there tends to zero by independence.

With unreduced (a,b)=(2p,p²) over odd primes ≤B and Q their squared product, the apparent cost stays bounded by ∑1/p² but the true reduced tests have divergent cost and vanishing survival at N=2B⁴. With m=0 the ratio is one but W contains only N−2 labels. Odd Q can be relaxed in H3 since every retained b is odd by coprimality, and 2k+1 is uniform modulo their lcm even if Q is even.

## Independent derivation of H3 and sharp range

**11. Geometry [uses only the stated W].** The following holds throughout 1≤m=o(N). Let M=N−1−m. Split W-clear length into C where 2 fails and T where 2 clears. Speed 1 excludes neighborhoods of 0 and 1 where 2 fails. At x=1/2±z/N for 0≤z≤1/2 the even and odd distances are wz/N and 1/2−wz/N. The smallest even label is 4 eventually. Up to endpoints take 1/4<z<u with u=(N−2)/(2(N−1)) for even N and u=1/2 for odd N since all odd labels then are ≤N−2. Thus C=1/(2N)−1_{2 divides N}/[N(N−1)]. Do not transfer the even endpoint exactly to odd N. At N=17,m=2,z=31/64 W clears beyond that endpoint.

**12. Central lifts [uses 11].** For uniform k modulo Q, t=(k+x)/Q and a reduced row a/b give a rotated grid of size b for the added phase a(k+x)/b. Large b≥N/8 cost ≤2/N+1/b≤10/N. Smaller b need ||ax||≤b/N and cost at most 1/b. With a≥N/2 each sign traces length L=a/(4N)≥1/8 over the full z range, spending fraction ≤2(b/N)(L+1)/L near integers by splitting into unit intervals and a remainder. The mean cost is ≤18/N per row.

Still with b<N/8, for a<N/2 odd, distance ≥1/4 precludes hits. For a<N/2 even the nearest integer is a/2, so failure means exactly az≤b and b divides 2k+1. Repeated denominators merge after retention. Integrating both signs with Jacobian 1/N, extending the interval at cost ≤1/[N(N−1)], the central contribution to p_N(V) is CI+O((m+1)/N²) uniformly.

**13. Remaining length [uses 11].** T is the length clearing [1,M] and N−1. Farey neighbors a/u<c/v of order M have cu−av=1, u,v≤M and s=u+v>M. Indeed from any reduced left endpoint <1 choose the unique M−u<v≤M with av≡−1 mod u. The resulting c/v lies at most at 1 and any intermediate fraction needs positive integer coefficients in this unimodular basis, hence denominator ≥s. This also parametrizes each ordered coprime pair once.

The first M speeds clear exactly the gap J=((a+1/N)/u,(c−1/N)/v) when s<N. Any rational of denominator ≤M has opposite-sign coefficients or one zero in the basis, so its error is at least the smaller endpoint error. Write d=N−1−s, 0≤d<m. Then |J|=(d+1)/(Nuv). Summing without coprimality using 1/(uv)=(1/u+1/v)/s gives T≤H_N m(m+1)/[N(N−m)] with H_N harmonic. Thus in H3's stated range T=o(1/N), proving H3 by §12.

**14. Sharper asymptotic [uses 13].** For all 1≤m=o(N), write L=m² log(N/m)/N and c₀=∏_p(1−1/p²). Then

```math
T=\frac{c_0 L}{N}+o((1+L)/N).
```

For d≥1, u,v≥m, take u≤v by reflection. On J put y=ux−a, w=c−vx. Then vy+uw=1 and 0<y−1/N<(d+1)/(Nv), 0<w−1/N<(d+1)/(Nu). Hence (N−1)x=a+c+d a/u+y−w+d y/u has distance ≥(1−3m/N)/u>1/N since 0<d<u and u<N/2. Thus the whole gap survives N−1. For d=0 the total is O(log N/N²). Pairs with smaller denominator <m cost O(m²/N²) since ∑_{d<m}(d+1)∑_{u=m−d}^{m−1}1/u≤m² by summing first over u.

By symmetry the other terms sum to

```math
2\sum_{d=1}^{m-1}\frac{d+1}{N s_d}\sum_{\substack{m\le u\le s_d-m\\(u,s_d)=1}}\frac1u,\qquad s_d=N-1-d.
```

Replacing 1/s_d by 1/N and extending u through N costs O(m³(1+log(N/m))/N³). For fixed u, Möbius inversion gives

```math
\sum_{1\le d<m,\ (u,N-1-d)=1}(d+1)=\tfrac12 m^2\varphi(u)/u+O(m\tau(u)).
```

Indeed each divisor k of u selects one class of d modulo k with weighted sum m²/(2k)+O(m). Summing errors costs O(m log² N/N²) by ∑_{u≤N}τ(u)/u≤H_N².

Also ∑_{m≤u≤N}φ(u)/u²=c₀ log(N/m)+O(1) by expanding φ(u)/u=∑_{k|u}μ(k)/k and summing harmonically, with bounded error by ∑(1+log k)/k²<∞. All errors are little-oh on the stated scale since N/m→∞ and m/(N+m²)≤1/(2√N).

**15. Sharp uniform failure [uses 11–14].** For any sequence 1≤m=o(N), taking the supremum over all odd Q and m distinct reduced rows as in §8 at each N gives

```math
\sup |p_N(V)/p_N(W)-I|=\frac{2c_0L}{1+2c_0L}+o(1).
```

The upper bound is T/(C+T)+o(1) by §12 since the other contribution and TI both lie in [0,T]. For sharpness when m→∞ put B=min(m,⌊log₂(N/m)⌋), take all odd primes ≤B as denominators and fill to m with distinct primes >N. Use Q their product and a=2 throughout. This is a primitive full list. All small primes are always retained so K_z→∞ and I→0, and filler loss is ≤3m/N uniformly.

In §14 restrict to m≤u≤v, u≤N/(2B) and d≥1, plus reflections. Then ||2x||≥1/u−2y/u>B/N eventually because u>2 and (a,u)=1 for the Farey numerator a. Every small-prime row therefore clears at every lift. Omitting pairs with both denominators >N/(2B) costs O(m² log(2B)/N²)=o((1+L)/N) by the same harmonic sum. This attains the upper bound up to o(1). Bounded m is automatic by §13 and subsequences cover mixed growth.

For m∼λ√(N/log N), 0<λ<∞, this list has relative length tending to c₀λ²/(1+c₀λ²)>0 despite divergent cost at **every** z, already at rank one. Thus the little-oh in H3 is sharp for a uniform statement. Within m=o(N), L→0 iff m=o(√(N/log N)), by monotonicity of m² log(N/m) for m<N/√e.

## Comparison with earlier work

**16. Extension of §6 by weighted cloning.** For fixed r and 0<η<1 the supremum of squarefree K at P≥η equals the following supremum over finite hypergraphs of nonempty edges of size ≤r. Give vertices arbitrary weights x_i>0, activate independently with probability 1−exp(−x_i), require probability ≥η of no active edge, and minimize ∑_{S in cover}∏_{i in S}x_i with nonempty subedges only. It also equals the ordinary Bernoulli supremum with identical arbitrarily small positive weights used as probabilities. General prime powers change the squarefree supremum by less than or equal to 1/2 by §2.

Indeed replacing a Bernoulli probability x_i by 1−exp(−x_i) only increases avoidance at fixed price. Conversely clone each vertex into a disjoint batch of positive prices w_ij<1 and lift every edge to all transversals. At independent clone probabilities w_ij the effective activation is 1−∏_j(1−w_ij). The optimum is exactly the original optimum at weights s_i=∑_j w_ij. Lift a minimizing cover in one direction. In reverse choose one representative per batch independently with probabilities w_ij/s_i. Restrict any lifted cover to the representatives and project. It covers every original edge and its expected cost at s equals the lifted cost after unused terms are removed.

Choose clone prices all equal and tiny, or reciprocals of distinct fresh large odd primes. In each batch stop just before ∑_j −log(1−w_ij) would exceed x_i, possible by divergence of prime reciprocals. As max w→0 the sum tends to x_i from below and s_i→x_i by −log(1−w)=w+O(w²). Avoidance stays ≥η even at equality and optima converge as finite minima of polynomials. Prime reciprocals give actual squarefree denominators by unique factorization. This is the weighted version of [Przybyłowski–Riordan, Lemma 2.1](https://arxiv.org/pdf/2302.03327v3#page=3), with the empty payment forbidden. It equates suprema, without assuming an optimal base exists.

**17. Novelty vote — REVISE context, reject any priority inference.** The [Atlas12 report](../../references/earlier-divisors.md) already has H3, H4–5 and H6's random transversal. The material beyond it is the square-payment observation, uniform logarithmic comparison with nested exponents, and disjoint replication of a constant-mass example. [Park–Pham (1)–(3)](https://arxiv.org/pdf/2203.17207v2#page=1) uses a common parameter. [Zhao 8.1.2](https://yufeizhao.com/pm/8.pdf#page=2) counts ordered pairs with a half factor. [Hall–Tenenbaum (1.4)](https://tenenb.perso.math.cnrs.fr/PPP/Behrend.pdf#page=1) records Behrend's multiplicative avoidance inequality.

[Park–Vondrák, Definitions 2–3 and Theorem 1](https://arxiv.org/pdf/2306.12576v1#page=1) already yield qualitative boundedness for squarefree rank r. Write each vertex probability x as the union probability of t=max(1,⌈log₂(1/η)⌉) independent samples. Avoidance in one sample is ≥η^(1/t)≥1/2. Their contrapositive gives a half-cost cover at probabilities 1−(1−x)^(1/(tD))≥x/(tD), D=4⌊log₂(2r)⌋+7. Thus K_sf≤(tD)^r/2. A half-cost cover cannot use the empty set.

[Campos–Samotij, Proposition 1.1, §2 and Question 7.1](https://doi.org/10.1007/s00493-026-00214-1) already combine saturated subedges and Janson, with common p, r-uniform inputs and upper exponent using cover price p/(4r²) under p≤1/(4r). [Ortega, (1)–(2) and Theorem 1.1](https://arxiv.org/pdf/2612.46948v1#page=1) treats a rescaled common parameter with a vertex-count dependence. Those statements differ from a rank loss outside the cost at unchanged probabilities. No general threshold theorem or group-copying claim enters the audited proof. This source check is selective.

**18. Reproduction — KEEP.** All six original hashes checked and its optimized replay matched byte for byte. Run `python3 -OB ../../../../check_verifier_ast.py --strict verify.py`, then `python3 -OB -S verify.py | cmp - results.txt` here. Run `(cd ../.. && sha256sum -c manifest.sha256)` to check the integrated files. The independent code uses exact lengths, distances and totients from the shared oracle. Its exponential enclosures use e^x≥1+x and a positive Taylor partial sum.

For the two finite boundary runs, the upper bound on W length is C+2m²(3+⌊log₂(N/m)⌋)/[N(N−m)]. In §13 sum 1/u from m−d through M, bounding by 1+log(N/(m−d)), then use ∑_{j=1}^m log(m/j)≤m.

At N=1024,m=16 the first fourteen primes above N plus 3,5 yield I=8/15 and ratio >I+1/5 by exact whole-gap bounds and the filler mesh estimate. Divide the sum of CI and the gaps where N−1 clears and ||2x||>6/N by C plus **all** initial-segment gaps. Multiply by 1−42/N for the fourteen large primes, using independence of their residue coordinates from 3 and 5. This finite test illustrates the error. The asymptotic conclusion relies on §§11–15.
