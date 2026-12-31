# Phase 5 of 12 · Placement referee · 31 December 2026

**Step 1 [scope and verdict].** Accept the implication in [resolution §§1–5](../blueprint.md) conditional on the **full** bounded input below. Withhold any unconditional endorsement or supersession. I found no mathematical failure of the implication. The main risk is treating a lower bound without its uniform penalty, or an upper construction on one subsequence, as the required theorem. Neither would justify the full card. This is an independent AI review. I did not certify the bounded arithmetic, rerun a formal proof or obtain human review.

**Step 2 [brief].** The [six input cards](../inputs.jsonl) come from commit 0b4626126a12a1918d2c43e3ccc4c1673dc3a7e7. Consult [the proposed claims](../delta_claims.jsonl) and [price object](../delta_objects.yaml) for the statements under review. OBJ_REPLICATION_CENTRAL is used in Step 6.

**Step 3 [conventions].** Use the hypotheses of OPEN_REPLICATION_LIMIT, with integer Q allowed to vary without any upper bound, and natural logs iterated to at most one. Write d for depth, q=N−d for original index, H for omitted **depths**, I for physical insertions, S for the strict set, and P=N²|S|. Use m actual edits on each side. Let G be the infimum of P/m² for the given N,m,Q. All asymptotics below are along arbitrary sequences satisfying those hypotheses.

**Step 4 [conditional contract, THM_REPLICATION_CALIBRATION].** Assume [Steps 1–12](../bounded/blueprint.md), including the needed [certificate](../bounded/certificate.md), only as a hypothesis. For every fixed integral C≥1,T≥2 and all sufficiently large fixed R, a race with m depths d≤Cm and one integral t_d in [2,T] per depth satisfies

    P/m² ≥ γ_R + 10^(-4)/(M m) [ Σ_{d∈H,t_d>2} W_d + Σ_{d∈H*_R∖H}(1−a_d) ]
                  − O_{C,T}(1/R) − o_{C,T,R}(1).

Here γ_R≥Γ₂, H*_R includes **all** depths through N−1 with a_d<1, a_d=dM/(mρ_d), M=Eρ. Use the object's common finite-flag heights 1≤ρ≤(51/50)V, V=1/W, independently of the location choices. W uses odd primes through R. Assume also that for each η>0 a fixed C permits limsup P/m²≤Γ₂+η by doubling along **every** admissible sequence (the Step 12 construction). The entire multiplier bound, height equation and certificate remain conditional. There is no use of lower Steps 13–14 or of interval transfer.

## Location, reconstructed for the exact range in the question

**Step 5 [THM_REPLICATION_UNPAIRED, local L1].** Fix P≤K₀m² with fixed K₀. Pair d if some inserted speed is Qtq with t integral and td<N/2, choosing least t. Then t≥2, d<N/4 and t=ceil(tq/N). Each eligible speed identifies just one site. If u sites are unpaired, u insertions are unchosen, of which at most u are nonintegral in Q units. At u>0 use j=u and k≤u in the card, dropping the nonnegative depth bonus. Then

    (K₀+12)m² ≥ P+12mu ≫ u² log(eN/u) exp(−log log log N / u).

For u≤√N the factor after u² is ≫log N/log log N, otherwise the exponential tends to one and N/u→∞. Hence u=o(m). If log N>m³ then u=0 eventually. Neither a closest dilation nor a further radius bound is used.

**Step 6 [THM_REPLICATION_CENTERS, local L2].** Write the inserted ratios as reduced a/b, b|Q. For paired sites R_q=0 in OBJ_REPLICATION_CENTRAL. The largest integral contribution to D_q is 1/t, since a smaller multiplier would itself qualify. Put B_d=N²C_q. Their sum is ≤(K₀+12)m². For fixed A≥2 give d charge 1/b for each b>1 with q|a and a/q<Ab. A row has fewer than Ab possible integer quotients. Total charge is ≤Au=o_A(m). Outside o_A(m) sites the charge is ≤1/2, hence with probability ≥1/2 all nonintegral contributions are ≤1/A by the union bound on b|Z. There is no independence assumption about divisors. For A=2 this gives

    B_d ≥ (N/q)(3/10) U(d),     U(d)=#{d<F<5d/4 : gcd(F,q)=1},

since 5d/4<N. Here and below endpoints can be omitted in lower bounds.

**Step 7 [LEM_SHELL_TOWER, Steps 5–6].** Fix 0<α<1/10. Remove the unpaired and A=2 exceptional sites and at most αm more with B_d>(K₀+12)m/α. For all remaining d, U(d)=O_{K₀,α}(m). Directly apply the shell lemma with i=m to consecutive remaining depths larger than X=exp((log m)^4). There are at most 1+log* N=o(m) of them. This bypasses the deep-site split in [local L3–4](../projection.md).

**Step 8 [check of the bypassed L3].** If log N>m³, Step 5 gives all integral rows. Then Σ_{d≤F<td,(F,q)=1}(d/F−1/t)≤B_d≪m². Here is an elementary replacement for the prime estimates in L3. Write β=φ(q)/q. The reciprocal sum on primes dividing q above log N is O(1) by their count. Below log N, apart from 2,3,5, bound by the sum on the eight unit classes mod 30, at most (4/15)log log N+O(1). As the squares are summable, β≫(log N)^(−4/15). Inclusion-exclusion counts units in an interval of length H with error ≤2^ω(q)=N^{o(1)} in upper bound, since ω(q)!≤q for the number of distinct prime factors. If d≥N^θ for fixed θ>0 the shell alone gives ≫dβ, impossible. Thus d=N^{o(1)}. If td≥N^θ, each of ≫_θ log N disjoint dyadic blocks between N^{θ/3} and N^{θ/2} gives ≫dβ by d/F−1/t≥d/(2F). Their sum is ≫_θ(log N)^(11/15)≫m^(11/5), also impossible. On log d>m³ the lemma with i=m² applies and h(d)=√(log d)/10 satisfies h(d')>exp(h(d)) for successive sites. Up to exp(m³) at most one retained d>X survives the i=m bound since exp((log m)²/2)>m³ eventually. The extra bounds are consistent but unnecessary in Step 7.

**Step 9 [LEM_PREFIX_SIEVE, local L4].** Remove d<αm at cost ≤αm. All remaining q lie in a common interval of length X. Pad to m distinct positive integers in that interval, moving the interval to start at 1 if X>N. Set Y=(log m)^8, b(q)=∏_{p≤Y,p|q}p/(p−1). With fixed integer K≥2/α the shell has length d/4≥m/(8K), upper endpoint five times the length and ≤KX. Off o_K(m) sites U(d)≥d/(8b(q)), so d≤D m b(q) for fixed D depending on α,K₀.

On any interval of positive integers of length L, Σ b(q)²≪L+1+Y². Indeed expand in squarefree divisors with nonnegative coefficients c_p=(p/(p−1))²−1. The length factor is bounded by ∏(1+c_p/p)<∞ and the rounding factor by ∏_{2≤j≤Y}(j/(j−1))²≤Y². Thus on 2^j B<b(q)≤2^{j+1} B the entire possible interval has length ≤2^{j+1}DmB. Summing the moment bounds divided by (2^j B)² costs O(Dm/B+(1+Y²)/B²). Fix B large so this is ≤αm eventually. The other d satisfy αm≤d≤DBm, b(q)≤B.

**Step 10 [LEM_PREFIX_SIEVE, local L5].** Fix large integral T after B. Apply Step 6 at A=T and use the first, unfiltered prefix bound with fixed integer K≥T+2/α. Where t>T, on at least half the lifts D_q≤1/T. Every full dyadic block (F₀,2F₀) in [d,Td/2] has at least F₀/(2B) units off one common o_K(m) exception set. Indeed the block is inside [1,KX], below N eventually since T,DB are fixed and m=o(N), and meets the length and endpoint conditions. Each unit contributes ≥d/(4F₀) before the prefactor N/q. Thus B_d≥floor(log₂(T/2))d/(8B), contradicting Step 7 for T sufficiently large. No constant in this last lower bound decays with T.

For any δ>0 take α sufficiently small. Eventually at most δm sites in total are unpaired, too deep (d>Cm) or have t>T, for fixed integers C,T. This is counting tightness. The cutoffs depend on K₀,δ, never on Q.

## Projection at the strict radius

**Step 11 [THM_REPLICATION_CELLS, P2].** Apply charts only to a **new** list with all omissions paired, d<N/4. If there are no omissions S is empty by spacing. Otherwise some original fails by spacing 0,X,…,(N−1)X with X=Qx mod 1. On a new strict time the failing index has reduced center since all proper divisors are retained. Reflect to write X=(h+z/N)/q, 0<z<1, h a unit, hF=−1 mod q, d≤F<N. Lower-dimensional boundaries cost zero. A single has z<d/F. In a pair the other failure is F, and orient at larger depth so F=q+Δ, 0<Δ<d. Each chart including reflection has P-weight 2N/q<3 per unit z. Own clearance requires z>1/t_d, so cleared singles have F<t_dd<N/2.

**Step 12 [direct residual count, P2].** With x=(k+X)/Q, a deleted row a/b requires |Nf+az|≤bq for f=ah−qj and b|ak+j. At fixed f and h, j is determined and the lift fraction is 1/b. For g=gcd(a,q) there are ≤2(bq+a)/(Ng) possible nonzero multiples f of g and ≤g values h per f. Each costs at most min(1/(Nqb),2/(Na)) before scaling and reflection. The total ≤4(bq+a)min(1/(bq),2/a)≤12 per q. For f=0, q|a, z≤bq/a and the q possible h give ≤4N²/a. An integral central hit at an unmodified retained q adds nothing since a smaller multiplier would have been chosen. This remains true when t_d is decreased.

**Step 13 [later exclusion, P2].** For a deleted later partner a=t(N−e), b=1, e>d, let j' = −f. Then 0≤j'≤t, j'F+t(e−d)=0 mod q. On singles j'≤(t(N−e)z+q)/N and zF<d give

    0 < j'F+t(e−d) < q(te+F)/N < q.

On pairs replace F by Δ. The sum is then in (0,te]⊂(0,q). Thus both cases exclude a hit. No large-height congruence was replaced by an equality without controlling the range.

**Step 14 [finite projection, Steps 11–13].** Fix m≤L<N/4. Retain only paired omissions at d≤L and their selected partners. Restore the other originals. For each of the u unchosen rows designate one retained q|a if any and double every designated site. Call the result V₁. The entire new strict length at designated singles or incident pairs costs ≤3u(L+m) in P units. At a designated d there are at most d choices d≤F<2d and at most m incident pairs. Elsewhere later deleted partners cost zero by Step 13. At most 2u unchosen or changed rows cost ≤24mu off zero. For each unchosen row the possible additional central q beyond the designated one number ≤aL/(N−L)² by spacing of distinct integers a/q. Their cost totals ≤4N²Lu/(N−L)²≤8Lu. Thus N²|S(V₁)∖S(V)|≤38Lu≤40Lu, even when many more than u later partners were dropped.

**Step 15 [clipping and filling].** Change k retained t>T to doubles. Central intervals stay covered, so directed gain ≤12mk. Add doubles on ℓ unused depths through m to reach m omissions. Every gain meets a new omission, costing ≤3(m+m) per added site by Step 11. The ceiling test guarantees legality throughout. Calling the result V', we get

    P(V')≤P(V)+40Lu+12mk+6mℓ,
    |H' △ H|≤2ℓ,       |I' △ I|≤2(ℓ+u+k).

Indeed ℓ original sites were restored, u rows were unchosen, and at most u selected rows changed at designations. For the insertion count, ℓ−u later partners plus u unchosen rows account for ℓ deletions before redesignation and clipping. Neither list inclusion nor monotone decrease of price is assumed.

## Limits, stability and strict separation

**Step 16 [Steps 4, 10, 15].** Taking L=Cm, we have ℓ,k≤δm and Cu/m→0 for fixed δ,C. Only u pays C. First obtain limsup G≤Γ₂ from Step 4 with arbitrary η. Bounded price for infimizing sequences also follows directly by doubling depths 1,…,m in Step 11. Along any N,m,Q choose V with P/m²≤G+1/m. Comparing to V' gives liminf G≥Γ₂−18δ by the bounded liminf. Send δ↓0. A failure of uniformity would choose a sequence of offending Q and those same near minimizers. No existence of a finite unrestricted minimum or convergence of a fixed (C,T) optimum is needed.

**Step 17 [flag counting].** For j=1,2, E V^j=∏_{2<p≤R}(1+((p/(p−1))^j−1)/p) is bounded absolutely since each correction is O(p^−2). Thus 1≤M≤M₀ uniformly. Fix R first. For 0≤s≤1 count d with a_d<s by each residue mod ∏_{p≤R}p. The available length is smρ_d/M within each class, eventually below N−1 even at the maximum ρ. Chinese remaindering gives exactly the independent flag law across the complete residue system for every shift N. Hence the count is sm+O_R(1), uniformly in s. Similarly Σ_{H*_R} V_d=m E(ρV)/M+O_R(1)≤O(m)+O_R(1) with absolute first constant. No counting law on adversarially selected H is needed.

**Step 18 [Steps 4, 15–17].** Take two near minimizers at the same N,m,Q. Fix δ, choose common C,T as in Step 10, then one R so both O_{C,T}(1/R) errors are ≤δ. For either projected list limsup of the sum of both penalties divided by m is ≤19·10⁴M₀δ, by γ_R≥Γ₂. Missing ranks <1−√δ cost at least √δ each. The remaining rank band contains at most √δ m+O_R(1) sites. Equal sizes up to O_R(1) bound excess sites too. On H*_R, Cauchy–Schwarz bounds the square of the number of occupied nondoubles by their Σ W_d times Σ_{H*_R} V_d. The limsup fraction of nondoubles is therefore O(√δ), including the excess sites.

The projected omissions and insertions differ by O(√δ) in limsup fraction from H*_R and its physical doubles, common to both lists. Step 15 adds at most O(δ) in limsup. The triangle inequality and δ↓0 prove the two o(m) comparisons. Every original hole missing its double costs either a discrepancy of holes or a discrepancy of insertions against the same pattern, by injectivity of doubling. This proves necessity. R may be enormous compared with C,T, but it is fixed before the size limit and all surviving constants are absolute.

**Step 19 [price object only].** Put b=log 2−1/2>0. Use infinite odd-prime W and V=1/W, finite almost surely by Step 17 and monotone convergence. Dropping the nonnegative integral leaves b∫xWh. With λ=1/E V, the indicator of xW<λ has mass one and minimizes this linear term by the sign of (xW−λ)(h−1_{xW<λ}). Its cost is b/(2 E V)>0. Conversely take all x<6/7 and 6/7<x<9/7 when the flag at 3 is one. This has mass 1 and incurs zero directed cost since 9/14<6/7. By independence E W=∏_{p>2}(1−1/p²)=8/π² and E(W r₃)=E W/4, replacing 8/9 by 2/9. The product follows by unique factorization and Σ n^−2=π²/6 (Parseval for x on (−π,π), with sine coefficients 2(−1)^{n+1}/n). The cost b(36+45/4)E W/98=27b/(7π²)<4b/π² proves the claimed strict separation. The upper witness is already in [r01/limit Step 19](../blueprint.md).

## Strongest dissent and disposition

**Step 20 [reject a converse even at identical omissions].** Take N=2^(m⁴) and arbitrary Q. Then log* N=o(m). For every near minimizer Step 5 forces u=0 eventually. Change any one insertion to a fresh w>QN² congruent to 1 mod Q. No eligible partner can be that large. By injectivity each old partner was indispensable to its site. Now j=1 unpaired and k≤1 nonintegral, so THM_REPLICATION_UNPAIRED gives P+12m≫log N/log log N. Thus P/m²→∞ despite only one changed row. This consequence uses no calibration.

**Step 21 [even with perfect doubling].** Along primes q→∞ take m=floor((log q)^(1/4)), N=q+m³. Under Step 4 one can choose near-optimal all-double lists by a diagonal choice of fixed boxes of growing accuracy. Such lists must retain q. If q is omitted, every integral central multiplier is ≥2. Every m³<F<5m³/4 is coprime to q, so THM_REPLICATION_CENTERS gives P+12m≫m³. Move any one doubled omission to q and double q instead. This preserves one partner per hole and perfect doubling, changes just one site and one insertion, and makes the normalized price diverge. Positions cannot be controlled in the reverse direction by label count alone.

**Step 22 [tests].** [Exact replay](verify.py), [output](results.txt) and [method and scope](checks.md) include a finite rise even at Step 14, large rational insertions in Q units and an equality at 2td=N. The tests do not certify asymptotics.

**Step 23 [decision].** This answers every mathematical part of OPEN_REPLICATION_LIMIT **if** the bounded premise is established. The suggested transfer route is historical context, not an extra question. Leave the card OPEN now.
