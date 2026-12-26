# Exactly which ordinary tests the two shifts force

Research appendix at 453570f1. No size assumption on V. See helium-triangle-review and helium-ceiling-review.

**Step 1 [notation].** Fix n≥3, H=⌊9n/4⌋, V⊆[1,H] integral. A row at t consists of v∈[1,H] with ‖vt‖<1/n.
Coverage means meeting each row. All fractions a/q have gcd(a,q)=1, 0≤a<q. Write P for ordinary q≤2n and
S_j for (a+1/(jn))/q with q≤n. Reflection absorbs the negative shifts. For 2n<Q≤3n index ordinary rows by the least positive signed inverse h of a mod Q.
Thus 1≤h<Q/2, gcd(h,Q)=1. Set s=Q−2h, so gcd(h,s)=1. Within the above range 2n<2h+s≤3n consider two triangles of integer parameters
    A = {0<s<h−n},       B = {h>n, h−s≤n, 8(h+s)≤9n}.
The row in B contains 2(h+s)≤H.

**Step 2 [equivalence].** The Step 7 test P∪S₁∪S₃ has exactly the same covering sets V as the following ordinary test.
- Take all reduced denominators ≤3n.
- Omit rows in A.
- For rows in B remove the single allowed blocker 2(h+s), leaving {s,h,h+s,2h,2h+s}.

Every omitted row can actually miss in a Step 7 cover, and every shortened row can miss in a cover of all ordinary
rows through 3n. Both types of discrepancy can separately have order n², with no constraint |V|<n.
Thus the distinction persists even in arguments allowing o(n²) exceptions.

**Step 3 [ordinary identities].** At denominator q≤n only multiples hit. At n<q≤2n use 0,±h mod q and at
2n<Q≤3n use 0,±h,±2h mod Q. For h>n the latter list in [1,H] is exactly
    {s,h,h+s,2h,Q,2(h+s)} ∩ [1,H].
Indeed Q+h and 2Q−h exceed H, and 2Q−2h=2(h+s). For S_j a hit is equivalent to the existence of an integer i with |v/j−in|<q and av≡−i mod q.

**Step 4 [third shift].** P∪S₃ is equivalent to P plus the extra range h≤n. For the forward implication
at Q use S₃ with denominator h and numerator b satisfying bQ≡−1 mod h. Only h,2h or v>3(n−h) with v≡Q mod h
can hit, since i=0,1 only. If h≤n/4 the last range is empty. Otherwise Q+h>H and Q−3h≤3(n−h), leaving
Q,Q−h,Q−2h, all ordinary hits. Conversely consider the S₃ row at denominator h. For h>3n/4 use the multiple
test at h. Otherwise take the largest Q≤3n in the specified unit class, including the sole class at h=1.
Then Q>3n−h≥H and Q>2h, so the only possible ordinary hits are h,2h,Q−h,Q−2h. Both latter labels exceed 3(n−h).

**Step 5 [first shift].** Now take S₁ at denominator d≤n with numerator b. Let s∈(n−d,n] satisfy bs≡−1 mod d.
If s=n both n and 2n hit the shift, so P suffices. Otherwise put h=s+d>n and Q=2h+s. Only i=1,2,3 can hit.
The first band gives exactly s,h. If Q≤3n then h+s<2n, the second gives h+s,2h, and the third gives only Q,
always clipping at H. Indeed 2s<2n−d and 2h<2n+d, while h+2s=Q−d≤3n−d<Q and 3h>H.
Thus the row has the five labels of Step 2 clipped at H. Conversely every h>n, h−s≤n, Q≤3n arises this way
by taking d=h−s and inverting −s, since s<n<h. Step 3 now gives exactly the shortening on B.

**Step 6 [other first shifts].** Suppose Q>3n in Step 5. Write L=h+s, R=h+2s.
- If L≤2n, then L>3n/2. At L invert s. Only s,h,L,R can hit, since 2L−s=Q>H. All four hit S₁ if in range,
as L belongs to band 2 and R>3n−d by Q>3n.
- If L>2n then 2s hits band 2 and s>n/2 by d≤n. If R≤3n use Step 4 at R with inverse s.
Here R>5n/2, so the only possibilities are s,2s,L,h. If R>3n then s>2n/3 and 3s hits band 3 if in range.
The ordinary denominator s has only s,2s,3s available. This proves Step 2's equivalence.

**Step 7 [sharp omission].** For any row in A remove its Step 3 labels from [1,H]. Since 3s<n, the only missing
speed through n is s and 2s remains. Thus P through n and every S₃ row are met. Every first band in S₁
contains n or two labels straddling n at distance ≤n, so cannot be lost since h−s>n.
For ordinary n<q≤2n only q=h,h+s need checking. The least signed inverse itself hits unless it is s.
Then respectively h−s or h+2s remains, since n<h−s<h and h+s<h+2s<2h, h+2s<2n by 2h+s≤3n and 3s<n.

**Step 8 [sharp shortening].** For any row in B remove its five Step 2 labels from [1,H]. Here s≤n/8 and h>2s.
For ordinary q≤2n the argument of Step 7 above still works, using h−s∈(s,h) and 2(h+s) at q=h+s.
At ordinary 2n<Q'≤3n the least signed inverse itself hits unless it is s,h or h+s. At s or h+s the double remains.
At h we have 0<Q'−2h<n. This label hits unless it equals s. Then Q'=Q and 2(h+s) hits instead.

**Step 9 [simultaneous losses].** In units n use V consisting of integers in
    (0,1] ∖ (18/100,23/100),   (1,123/100],   [159/100,182/100].
It has size 141n/100+O(1). As before q or 2q is present through n, and the first band always hits since
a missing low s has s+d<123/100. A missing ordinary q∈(1,2] with missing least inverse s uses q−s for q≤141/100,
q+s for 141/100<q<159/100 and q−s for q>182/100. Yet every coprime h∈(124/100,125/100), s∈(18/100,23/100)
gives a lost ordinary row at 2h+s, since h,h+s,s are missing and 2h>9/4.

**Step 10 [simultaneous shortenings].** From [1,H] remove all integers in the following open intervals in units n
    (4,5)/100, (102,103)/100, (106,108)/100, (204,206)/100, (208,211)/100.
Ordinary q≤1 use q or 2q. For missing q∈(1,2] the third interval has 2q present and the second has q−s present
for any missing least inverse s. At Q'∈(2,3] the inverse or its double works unless the inverse h is in the second interval.
Now Q'−2h<1 works except if it belongs to the first interval. Then 2(Q'−h)∈(212,216)/100 works.
Every coprime h in the second and s in the first interval loses the shortened row. In both constructions there are
≫n² coprime pairs by inclusion-exclusion (density ∏_p(1−1/p²)), each giving distinct ordinary rows up to sign
in the numerator indexing, or distinct S₁ tests since d and s mod d recover s in (n−d,n].

**Step 11 [exception transfer].** The equivalence also preserves o(n²) missed tests in either direction, counting
indices rather than distinct sets of blockers. For Step 4 forward, discard h<εn at cost O(εn²), then any S₃ test
is reused for O(1/ε) choices of Q, up to sign. Let ε↓0. In reverse the largest-Q choice recovers h and the
prescribed class, and for h>3n/4 a missed S₃ implies all φ(h) ordinary rows miss.
Step 5 recovers d,s from Q,h and conversely. The case s=n costs only O(n) shifts. The L and R rows in Step 6
recover s up to sign and hence h with bounded multiplicity. A failure at the multiple test s in Step 6 costs
φ(s) ordinary misses. There are o(n) such s by the second moment Σ_{s≤n}(s/φ(s))²=O(n) from squarefree expansion
and Cauchy, since s>2n/3. Each accounts for O(n) shifts. This proves the transfer.

**Step 12 [size].** Normalize h,s by n. In (s,h) coordinates A has area ∫₀^{1/3}((3−s)/2−1−s)ds=1/12,
and B has area ∫₀^{1/16}(1/8−2u)du=1/256 with u=h−1. All ordinary pairs above 2n through 3n have area
∫₂³ Q/2 dQ=5/4 in (Q,h) coordinates, a determinant-one change. Each area gives its asymptotic count after
multiplication by n²∏_p(1−1/p²), by Möbius inversion over the common divisor (polygon errors O(n log n)).
So the ordinary indices above 2n are omitted in proportion 1/15 and shortened in proportion 1/320, asymptotically.

**Step 13 [scope].** Run python3 -OB native/replays/sprint_astra_parity/triangle.py from the base checkout.
It compares minimal row families by exact modular arithmetic for n=3,…,40 and checks both examples at n=116. These implications neither assume nor
establish a gap for size n−1. They identify exactly what can be transferred to ordinary tests without a size hypothesis.

**Step 14 [sharp upper endpoint].** More generally Step 2's equivalence and individual sharpness hold for every
integer 2n≤H≤18n/7 if B uses 2(h+s)≤H. In Step 4 forward, Q+h and Q+2h are ordinary hits. Only S₃ hits Q+kh with k≥3 need checking.
These require both h>(3n−H)/3≥n/7 and Q+3h≤H, hence h<4n/21 and n<Q−h<2n.
Use the ordinary denominator Q−h with inverse h instead. Since 2Q−3h>H its only possibilities are h,Q−2h,Q−h,Q,
all ordinary hits at Q. This choice is made by the parameter inequalities, independently of V.
In reverse use plain h for h>H/3≥2n/3. For h≤H/3 the largest Q>3n−h exceeds 2n, with
2Q−2h>6n−4h≥6n−4H/3≥H. The possible Q itself is also an S₃ label, and Q+h>H.
In Step 6 when L>2n and R≤3n, the extra possible R itself is an S₁ label since Q>3n, while R+s>3n.
When R>3n we still have 4s>8n/3>H. Steps 3,5,7 remain valid. Step 8 needs only s≤2n/7 and h>2s,
so 2s remains. These changes preserve Step 11 as the new Q−h choice recovers h and Q with multiplicity at most two.

**Step 15 [failure above the endpoint].** Let m be any positive multiple of 5. Set n=7m, H=18m+3, h=6m+1,
Q=15m, with gcd(h,Q)=1. Delete precisely the S₃ row at h with bQ≡−1 mod h, namely
    {v=3m−2, h, w=9m−1, 2h, Q}.
Indeed the last three lifts in the prescribed class above 3(n−h)=3m−3 are v,w,Q. All ordinary rows through 3n hit.
Up to n use 2v and 3h for the missing speeds. For missing q=w or 2h the only possible missing least inverse is v,
handled respectively by w+v and 2h−v. Above 2n, the least inverse or its double works unless it is h, since 2w≤H.
In that case Q'−2h∈(0,w) at order Q'≤3n cannot equal h by coprimality. It hits unless it equals v, leaving
Q'=Q where 2w hits. All five-label tests in B also hit since their s≤H/2−n<v for m≥5.
Thus no larger fixed height ratio up to 3 admits this equivalence for all large n. For 18m+3≤H′≤21m, increasing the height while keeping this
list cannot spoil ordinary hits, and even if B expands, every h'>n with 0<s'≤h' and 2h'+s'≤3n has
s' or h' present, except possibly s'=v and h'=w. In that case h'+s'=12m−3 remains.
