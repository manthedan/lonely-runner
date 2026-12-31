# What the extra tests recover

Sprint 5 proof (extends Steps 1, 4 and 5 of the rejected rational draft, of which nothing is used). All sets here may have **arbitrary size** in [1,H], H=⌊9n/4⌋, n≥2. The examples below exceed the size budget of Questions A and B. Write E(t) for the strict row ‖vt‖<1/n, p for the measure of times with all selected distances >1/n, and L for maximum minimum distance. Fractions use reduced numerators. “BOTH” has the meaning in the frozen rational draft, with multiplicities restored whenever counting tests. The proofs use no external sprint result.

## 1. The ordinary implication is elementary

For nonempty V a maximizer of the minimum of the triangular waves ‖vt‖ has denominator at most 2H. At a positive maximum below 1/2 there must be active linear pieces of opposite slope, so (v+w)t is integral for two distinct active speeds. At 1/2 use 2vt integral. This is also the principle behind native/oracle.py, exact_L. For n≥3 the bound 2H−1 suffices to test clearance ≥1/n or >1/n. With two or more speeds at clearance 1/2, take the sum of two of them. For a singleton v≥2 use 1/(2v−1) if v>2 and 1/(2v) otherwise, with 1/2 for v=1. At n=2, V={4} needs denominator 8 for weak clearance.

For any E(t), take V=[1,H]∖E(t). Then L≥1/n, so some rational index through 2H has row contained in E(t). For empty V containment is immediate. Thus the strict rational rows through 2H generate exactly Full after minimization. The strict rows at every order through 5n are already present in BOTH plus O[3n,5n], before minimization. Indeed, an ordinary weak hit at b/q can be a boundary contact only if n divides q. P supplies n and 2n, and the extra range includes 3n itself. No shift is needed for this conclusion.

Consequently p>0 is equivalent to a rational **weak-row miss** through 2H, by continuity and the same maximum argument. A strict-row miss alone certifies L≥1/n. It can coexist with p=0, as in [1,n−1] or the tested Sprint 4 doubled list at n=74. If a formulation starts the extra range strictly above 3n, the order 3n must be accounted for separately. For instance at n=12, {2,17,19} occurs at 17/36 and is absent from BOTH and all strict orders 37 through 60.

For indexed counts the corresponding o(n²) equivalence also follows immediately. Native THM_WITNESS_DENSITY_EQ gives s²/24≤p≤4√s for s=K(V;2H)/H², K counting reduced strict-clearance witnesses. For the other direction use the same result with ambient height 3n to include orders through 5n. Changing the blocker rule on q=n,2n,…,5n costs O(n) indices. All fixed shifts here are plus endpoints with ambient denominator at most 4n, so native Wave 66B Step 10 at height 5n−1 gives o(n²) misses there too. Empty V is immediate. Thus indexed BOTH plus O[3n,5n] has o(n²) misses iff p=o(1).

## 2. Shifts alone also suffice

Put T=S₁(q≤H) ∪ S₂(q≤n) ∪ S₃(q≤n) ∪ S₄(q≤n). Then **T generates Full**. In particular the second finite observation of Step 5 holds for every n. The proof starts with the elementary endpoint fact in Wave 66B Step 2. In an open cell the strict row is constant, and at either boundary the row can only shrink. Reflection reduces to plus endpoints. Reducing k/v=b/q gives
`(k+1/n)/v=(b+1/(mn))/q`, with m=gcd(k,v) and mq≤H.
The cases m=1,3,4 and m=2 with q≤n belong to T.

**Large m.** If m≥5 the row contains q,2q,3q. For q≤7n/16, S₄(q) gives exactly this triple for every unit numerator, by the shifted congruence (blueprint.md Step 3). For 7n/16<q≤H/5 it suffices to avoid the one extra class in (4(n−q),H]. Choose a unit h modulo q in [q/6,q/2]. The case q=1 is impossible here. For odd q take (q−1)/2, for 4|q take q/2−1, for q≡2 mod 4 and q≥6 take q/2−2, and for q=2 take 1. Then
`H−5q < h ≤ 4n−8q` since H−5q<q/7 and 4n−8q≥8q/9. Choose b' with b'h≡−1 mod q. The lift 4q+h is at most 4(n−q) and the next exceeds H. Thus this S₄ row is again the triple.

**m=2 and q>n.** From t=(b+1/(2n))/q move right until the first minus endpoint in the closed interval [t,(b+1/n)/q], or the right endpoint if there is none. At the stopping time the row is a subset of E(t), since new speeds can enter only just after a minus endpoint. If the right endpoint is used, it belongs to S₁. Otherwise reflect the minus endpoint and reduce as before. It cannot again have multiplicity 2 and reduced denominator q'>n. Indeed for such a minus endpoint (b'−1/(2n))/q' the integer qb'−q'b would satisfy
`1 < (q+q')/(2n) ≤ qb'−q'b ≤ q'/n+q/(2n) ≤ 27/16`.
This also handles simultaneous contacts. The remaining cases were already proved.

## 3. Multiplicities matter

The shifted equivalence preserves o(n²) misses. One direction uses Wave 66B Step 10 as in §1. Conversely suppose T has o(n²) misses. First count plus endpoints with m≥5. Denominators q<ηn cost at most Σ φ(q)⌊H/q⌋=O(ηn²). For larger q each missing triple forces at least cφ(q) missed S₄ indices with an absolute c>0, for n sufficiently large at fixed η. In the second range of §2 use **every** unit h in [q/6,q/2]. Inclusion-exclusion counts φ(q)/3+O(√q) such units, and φ(q)≥q/(1+log₂ q) by ordering the distinct prime factors. Each q accounts for at most O(φ(q)/η) original endpoints. Send η down to zero. In the m=2 movement, each stopping endpoint receives O(1) sources because their distinct reduced centers b/q are within 1/n² of it and q≤9n/8. Reflection preserves counts. This gives o(n²) misses on all plus endpoints through H.

For completeness the last implication to p=o(1) is Wave 66B Step 9 with no rank bound. Every time lies within 1/(nq) of a reduced b/q with q≤n by the shortest gap among 0,t,…,nt. Denominators q<ηn cost O(η) in measure. Otherwise from a strictly clear time walk at most 2/(ηn²) to (b+1/n)/q. Either it misses or a first boundary of a selected bad arc misses along the way. Include both signs by reflection. Counting these neighborhoods and sending η down to zero proves the assertion.

Counting **distinct sets** can fail even on Full. Let V be all odd speeds through H. Every missed row consists solely of evens. Its lifted hits (v,j) with |vt−j|<1/n are collinear. Otherwise pick two of minimum positive absolute determinant. An even j permits halving its pair. If both j are odd, average the pairs. Either way there is an integer hit with smaller positive determinant against the other vector. Hence each missed row is an initial ray of multiples of some d, and there are O(n log n) possible sets. Nevertheless for even d in (39n/100,2n/5) and coprime Q in (15n/4,31n/8), the ordinary inverse d gives exactly {d,2d,3d}. The negative representatives exceed H and Q<4n. This gives Ω(n²) strictly clear indices by elementary coprime counting, hence p bounded below. Here |V|∼9n/8.

## 4. Sharpness of the ordinary cutoff, even with BOTH

At n=20m+12 for m≥0 put e=9m+5, d=2e+1, s=d+e, w=d+2e. Then H=2d+e, H−1=d+3e, and Q=3d+4e=2H−1. Remove exactly W={e,d,s,w} from [1,H]. The resulting V hits BOTH and every ordinary strict test through 2H−2, but has p>0. This explains the low quadruple at n=12.

Here is a proof together with a version stable under perturbations. Use units of n in the rest of this section. In the exact construction use e,d,s,w,H divided by n, singleton sets E,D,S,W about those four labels and C=H/n. For the interval version fix any δ>0 and put
```
0<t=min(1/1000,δ/8),   u=t/10,    C=9/4,
e=9/20−t,    d=9/10−t,    s=d+e,    w=d+2e,
L₀=2d+e,     R₀=d+3e,      Q₀=3d+4e.
```
Use E,D,S,W for the open intervals of radius u about the four centers and remove all integer speeds in their union after rescaling. Use u=0 in the exact case, interpreting the intervals as singletons, with the same definitions of L₀,R₀,Q₀. The exact centers have L₀=C and R₀=C−1/n. For the open intervals L₀=9/4−3t and R₀=9/4−4t. The labels near L₀,R₀ below are therefore in range, with errors at most 3u, and they lie above all four intervals. The separations d−2e=2d−w are 1/n in the exact construction and t in the interval construction.

1. P₁ and S₃ contain q,2q for q≤n in original units. In scaled units a removed low q belongs to E or D and its double survives. For S₁ take y in (1−q,1] with by≡−1 modulo q (congruences refer to original integer labels). At y=1 the speed n survives. Otherwise both y and h=y+q hit. If removed, y∈E∪D and h∈S∪W. For y∈E only h∈S is possible since w−e>1. Then 2y+h near R₀ is in band 3 since 2y+h>3−q. For y∈D, 2y survives and lies in band 2 since 2y>2−q. These inequalities follow from d+R₀>3 and 2d+e>2 with slack exceeding 5u.
2. In P₂ the order and both positive inverse representatives summing to the order hit. For all three to be removed the only sums are E+D into S and E+S into W. In particular D+D misses W by the separation above. Adding the D representative to an order in S, or the E representative to one in W, gives a surviving lift near L₀ or R₀.
3. At an ordinary order z in (2,2C] let h be the smaller positive signed inverse. It hits since h<z/2≤C. If h∈E∪D then 2h survives. Thus a miss requires h∈S∪W. If z−h≤C, it must be removed too. In the same interval as h this leaves the positive small speed z−2h. Otherwise h∈S, z−h∈W, so z>3 and 2z−3h lies near 2w−s=R₀ and hits.
4. If z−h>C, the hit z−2h is positive and ≤C since h≥s−u>C/2. For h∈S it exceeds the top of D by z−h>C≥2d+e with the stated slack. In S it would give the additional hit |z−3h|≤2u, nonzero by coprimality, since z>3. Thus z−2h must be in W. For h∈W it exceeds the top of E by C≥d+3e, and is below S since 2C−2(w−u)<s−u. It must be in D. In either case |z−Q₀|≤3u. This proves the exact cutoff and in the interval construction excludes all z≤9/2−δ.
5. For coprime integer labels with normalized values e' and d' within u/4 of e and d (the exact pair in the singleton version), set s'=d'+e', w'=d'+2e', z=3d'+4e'. Then 4<z<9/2, and s' is invertible modulo z in original units since z=3s'+e'. Inverting s' gives precisely the four hits
`s', z−2s'=w', z−3s'=e', 4s'−z=d'`.
The complementary lifts z−s', 2s', 3s', 2z−4s'=2w' all exceed C. The hit criterion uses residues ±1 through ±4, with no equality since 4<z<5. The surviving speeds have clearance at least 5/(zn)>1/n. In the interval construction there are Ω_δ(n²) such pairs by Möbius inversion. The order and signed inverse recover each pair, and the ordered four labels recover it too. Thus a single V passes all the shorter tests while missing Ω_δ(n²) distinct high rows and having p bounded below. These rows are even minimal. Repeat the singleton removal argument for each individual pair. Any proper subrow would be witnessed at an order through 2H by §1, and Steps 3–4 force z=3d'+4e' and h=s' or w'. The latter gives the forbidden hit 3w'−z=2e', while h=s' gives the whole row. For those individual pairs the required strict inequalities persist and 2d'+e', d'+3e' remain ≤C.

The interval version gives |V|=(9/4−8u)n+O(1). None of these obstructions imply failure of the sprint's size-constrained claims. The verifier checks the interval estimates at both endpoints of the t range. Direct row and oracle checks cover the first four singleton examples.
