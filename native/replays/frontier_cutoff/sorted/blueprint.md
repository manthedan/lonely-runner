# Phase 8 of 12 · Independent challenge to THM_FRONTIER_SORTED_CUTOFF

**Verdict.** Accept all three conclusions of the staged card **conditional on the stated inputs**.
I found no mathematical defect in the sorted implication. I checked the interface and definition of
THM_CUTOFF_OR_TIGHT, presuming its split (i) conclusion only. I give no verdict here on its proof or its other cases.
Both proposed cards are still PROVED_UNAUDITED. This is an AI review.

**Step 1 [domains and ties].** Let integer N tend to infinity, with 1 ≤ |V| ≤ N distinct positive
integers of unrestricted height. Use strict safe probability p_N at radius 1/N, with empty miss one.
Write E(S) for ordered equal-pair-sum quadruples in S, including repetitions. Set
N²d(v) = Σ_{a∈V} r_{V+V}(v+a) with ordered multiplicities. For S ⊆ V,
E(S) ≤ N²Σ_{v∈S}d(v) ≤ N²|S| max_S d for nonempty S. Sort **only actual speeds** by increasing (d(v),v)
to form U_l. Write H_a={v∈V : d(v)≥a}. Pad only the descending statistic with zeros to length N
and take `d_*` at rank floor(N/2)+1. For each a>0,
`d_*` ≥ a iff |H_a| ≥ floor(N/2)+1, including threshold equality. For any l>N/2,
`d_*` ≤ max_{U_l} d since fewer than N/2 actual speeds remain. This converse holds along the same
indices as the prefixes. A subsequence of prefixes alone makes no assertion on omitted indices.

**Step 2 [THM_PROGRESSION_PARTS_INPUT].** On any subsequence extract V = G ⊔ X with G tight
and E(X)=o(N³). Extract further so |X|/N → γ, |G|/N and p_N(G) converge. With r denoting
ordered representation counts and inner products over the integers, Cauchy twice gives
`N² Σ_X d = ⟨r_{X+V},r_{V+V}⟩ ≤ ||r_{X+V}||₂ E(V)^(1/2)` and
`||r_{X+V}||₂² = ⟨r_{X−X},r_{V−V}⟩ ≤ (E(X) E(V))^(1/2)`.
Since E(V) ≤ N³, |X ∩ H_a|=o(N) for every **fixed** a>0. This need not hold for a vanishing threshold.

**Step 3 [tight part].** Fix ε>0. Up to εN exceptions G lies in at most C progressions of rank
≤C and volume ≤CN for fixed C=C(ε). Inside any one, the s points of G with d≤a, a≥0, have at most
2^C CN possible pair sums by doubling the coordinate ranges, even without injectivity.
Their energy lies between s⁴/(2^C CN) and s a N². Thus at most
`(ε + C (2^C C a)^(1/3)) N` members of G have d≤a. This yields the two successive limits
(first N, then a↓0), and o(N) points for **any** a_N→0 through nonnegative values.
No uniform rate in ε or height was used.

**Step 4 [THM_GAIN55].** Suppose p_N(V)→0. Write k=|G|. If the miss limit for G is zero, eventually
|G|>211N/400. Indeed k=0,1 have miss ≥1−2/N, and for 2≤k≤211N/400,
p_N(G)≥p_{400k/211}(G)>10^−14 by shrinking the excluded radius. Choose fixed a>0 small
so limsup |G ∖ H_a|/N < min(7/800,τ/4) by Step 3. Then |H_a|>0.51N and
p_N(H_a) ≤ p_N(G)+2|G ∖ H_a|/N ≤ τ eventually. Hence `d_*`≥a eventually.
For any a_N↓0 the same bounds with o(N) deletions give miss tending to zero.

**Step 5 [THM_CUTOFF_OR_TIGHT, split (i)].** If instead lim p_N(G)>0, Step 2 provides exactly
the required split of the almost cover. Fix the input's absolute K≥4 and ξ>0 independently of
the tolerance, extraction and miss limit. With A_K(S)=B_K(V,S)−r_S³, we have
γ≥(1+ξ)/2 and liminf A_K(X)≥3/200. The score is defined eventually. For fixed a>0,
|H_a|≤N−|X|+o(N)<N/2 eventually by Step 2, so `d_*`→0. No chart, grid, band or finite
dichotomy from the input is required.

**Step 6 [definitions and comparison].** For N≥5 and S ⊆ V with |S|>N/2, use the unique root x_S>0
of Σ_{v∈S}min(vx_S,1)=(2|S|−N)/5 by strict growth up to saturation. Extend
b^S_v=(1−vx_S)₊ by zero off S. Then Σ b^S=(N+3|S|)/5 and r_S=2Σ b^S/N = 1+(3/5)(2|S|/N−1) ∈ (1,8/5].
Use one uniform midpoint t. Hits at t±x_S/N with the same numerator n require
|vt−n|+vx_S/N<1/N, equivalent to |vt−n|<b^S_v/N. Weak hit conventions give the
same integrals after discarding null boundaries, including collapsed arcs.
Keep the least speed in V at each center, and let Z_S count its shortened hits when in S.
D_V counts all distinct full centers at t. Thus B_K=E[(Z_S)₃ 1_{D_V≤K}].
Shortened time radii (1/v−x_S)₊/N are nonincreasing with speed, so re-electing inside S gives
the union of its raw shortened hits, which contains all the retained ones. Since D_S≤D_V,
B_K(V,S)≤T_K(S), with equality for S=V. Dropping the cutoff also increases or preserves B_K.

**Step 7 [signed widths].** For two such lists U,W write e=|U △ W|. All differences on U ∩ W
have one weak sign because the roots are scalars. Their signed sum is
`Σ_{U∖W}(3/5−b^U_v) − Σ_{W∖U}(3/5−b^W_v)`
by Step 6, of magnitude ≤3e/5. Including exceptional sites gives total absolute change ≤2e.
Couple at the same t, translating each start separately. Integration over at most v centers per v
gives E|Z_U−Z_W|≤4e/N. The same bound for internal elections follows by counting changes in raw
hits before taking unions. For the **common** event D_V≤K both counts are ≤K, so the consecutive
increments 3n(n−1) of (n)₃ cost at most 3K² per unit. The benchmark cubes change by
≤3(8/5)²(6/5)e/N<10e/N for e>0 and agree for e=0. Thus
`|A_K(U)−A_K(W)| ≤ M e/N`, M=12K²+10. Moving the cutoff is outside this estimate.

**Step 8 [uniform interval].** Fix 0<η<min(ξ/16,1/(1000M)) and integer J>2/η before τ.
In Step 5 use I=[γ−2η,γ−η]. Eventually I ⊆ [1/2+η, |V|/N] since γ≥1/2+ξ/2
and |V|≥|X|. Choose one j/J strictly inside. For every t∈I, l=floor(tN)>N/2 eventually.
For any fixed a>0, |X ∖ H_a|=(γ+o(1))N exceeds even the largest l, so the largest prefix
has max d tending to zero. By Steps 1 and 3, uniformly on I the prefixes have energy o(N³)
and meet G in o(N) points. Hence |U_l △ X|=|X|−l+2|U_l ∩ G|≤2ηN+o(N).
Step 7 gives liminf inf_{t∈I} A_K(U_l) ≥ 3/200−2Mη > 13/1000 > 1/100.
The input margin gives strict limiting slack. A strict finite inequality alone would be insufficient.

**Step 9 [compactness].** If the finite assertion failed for fixed τ>0 with these J,K,η, choose
increasing N_i and failures at a=δ=1/i. Then p_N(V)→0. On the extraction in Step 2, Step 4
gives the first alternative at 1/i by eventual inclusion of H_a for a fixed small a, or Step 8
gives the second. Thus the constants work uniformly in V and height for large N. Both alternatives
are allowed. Replacing B_K by its untruncated moment preserves this lower-bound test.

**Step 10 [sequences and the open question].** Assume p_N(V)→0. When `d_*`→0 the first alternative at each fixed
tolerance eventually fails. Any extraction as above must reach Step 5. Step 8 gives one fixed j
on a subsequence with l=floor(jN/J), l/N→j/J>1/2+η/2 and the asserted strict excess. If liminf `d_*`>0,
every contrary subsequence for any a_N↓0 instead reaches Step 4, a contradiction.
A positive answer to OPEN_FIXED_CUTOFF_TRIPLES applies to the Step 8 prefixes with ε=η/2,
the same N, their own r_S and one fixed K. If full indexing is demanded, fill missing N with
the N powers 3^i for 0≤i<N, of energy 2N²−N by ternary digits. By Step 6 even limsup
(T_K−r_S³)≤1/100 contradicts Step 8. This excludes every `d_*`→0 subsequence of an almost
cover and forces the Step 4 threshold conclusion. The upper bound itself remains open.

**Release notes.** No substantive mismatch. Spell out ascending speed, S ⊆ V including equality,
and U_{floor(jN/J)} in the card. The replay's Step 8 disclaimer about no uniform floor should be
read unconditionally. Under the proposed upper bound even an ineffective positive floor for `d_*`
on sufficiently good near covers follows by diagonalizing hypothetical p_N(V),`d_*`≤1/i.
No numerical K, J or such floor is computed. See sources.md for controls and assurance.
