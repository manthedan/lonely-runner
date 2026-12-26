# High holes with their doubles present, without assuming complete doubling
External Sprint 2, base 453570f1. Self-contained. Compare the joint count in Sprint 2 high Steps 2–4,
Sprint 1 doubling-revised Steps 5–8, short-orders Steps 3–7 and council/astra.md. No priority claim.

Step 1 [statement]. Let n≥3, C∈{9/4,5/2}, V⊆[1,H] integral, H=⌊Cn⌋. Write E,W for its odd, even members above n.
Let e=|E|/n, w=|W|/n, T=e+w, s=|[1,n]∖V|/n and f=|{n/2<x≤n:x∉V,2x∈V}|/n. Put U={1≤q≤n:q,2q∉V}.
For 0≤a<q, gcd(a,q)=1, test P: a/q, q≤2n and S3: (a+1/(3n))/q, q≤n. A hit has ‖vt‖<1/n for some v∈V.
For n→∞ with o(n²) missed indices and arbitrary U,
    s ≤ (1591/1600)T + 2w + o(1) for either height, and s ≤ (7488/7525)T + f + o(1) at C=9/4.
Thus if |V|≤n+o(n) then s≤(3200/9)w+o(1), and at 9/4 also s≤(7525/37)f+o(1).
If |V|<n and every test hits, w≥c for large n with absolute c>0, and at 9/4 even f≥c. S1 is unnecessary.

Step 2 [1, modular rules]. P through n requires a multiple of q. At n<q≤2n take ax≡1 mod q.
Only v≡0,±x mod q hit. S3 requires |v/3−in|<q with av≡−i mod q, so only i=0,1 work.
Thus the row consists of q,2q and all v>3(n−q) with av≡−1 mod q, clipped at H.

Step 3 [counts]. Put λ(x)=∏_{odd primes p|x}(1−1/p). In any interval of length L there are
Lλ(x)/2+O(√n) odd integers coprime to x≤n, by inclusion-exclusion with one class mod 2d per odd
squarefree divisor d, at most 2√n divisors. For odd x counting both parities doubles the main term.
Also λ(x)⁻¹≤1+log₂ n by bounding the j-th prime below by j+1. By nonnegative expansion and multiple counts,
Σ_{x≤n} λ(x)⁻² ≤ n ∏_{p odd prime}(1+((p/(p−1))²−1)/p) ≤ n exp(Σ_{j≥3}3/(j(j−1))) < 9n.
Thus in any set of Ω(n) orders q≤n, Ω(n) have q and φ(q) both Ω(n), since φ(q)≥qλ(q)/2.

Step 4 [1–3, partition]. Call missing x≤n holes. All but o(n) q≤n have a multiple in V, else all φ(q) P indices miss.
For q≤((3−C)/2−ε)n the interval (H−q,3(n−q)] has length ≥2εn. If q∈U then every unit among its last
min(q,2εn) positions gives a missed S3 row by Step 2: the next representative exceeds H.
For Ω(n) such q the count would be Ω(n²) by Step 3. Send ε↓0. Delete o(n) exceptional holes so those through
(3−C)n are double-free (no x and 2x) and the multiple test holds on survivors. Put aside the fn high holes
x>n/2 with 2x present (less any previously deleted). Remaining high holes belong to U, with x≤Cn/3 by the multiple test.
For the first bound only, also put aside every remaining even high hole. Together these two groups cost ≤2|W|
by charging an even multiple: factors 2,3,4 are possible, but 2 and 4 cannot occur at the same speed.

Step 5 [2–4, low even]. For a remaining hole x put t=x/n. In Steps 5–7 take odd h coprime to x.
At a P order invert x. For even low x≤n/2 use 2n−x<h≤2n, order h. Only h,h±x remain after x,
all odd above n since h−x>n and 2h−x>5n/2. The three length-x image intervals are disjoint.

Step 6 [2–4, low odd]. For odd low x take n+x<h≤2n, order h. Hits after x are h,h±x,2h,2h±x
clipped at H since 3h−x>H. Odd images h,2h±x are distinct across trials for fixed x:
2h±x>2n+x and those two forms are separated mod 4. Even h±x,2h have reuse ≤2 since h−x<2n<2h.
Also take the same orders allowing BOTH parities of h coprime to x. Reuse is then ≤3 because
the first triple is ≤2n+x and the second larger. On 2n−x<h≤2n reuse is one by Step 5's intervals.

Step 7 [2–4, high]. For x∈U, 1/2<t≤C/3, take h/n ∈ (max(1,3−3t),3−t] ∖ (3−2t,1+t].
For h≤5n/2−2x use P of order h+x≤2n. Only h,h+x,h+2x remain since 2h+x>H.
Otherwise use S3 at q=x, ah≡−1 mod x. Only h and possibly h±x remain:
h+2x>H, h−2x≤3(n−x), and h−x either exceeds n or lies at or below 3(n−x).
All retained images exceed n. The P images h,h+2x are at or below the split and strictly above 3n−x,
respectively, disjoint from the S3 images h. Separately h±x cannot repeat, since the whole h range
lies in a left-open interval of length ≤2x. For odd x these groups have opposite parity, giving no reuse.
For even x all images are odd, with reuse ≤2. The parameter length in n units is 2t up to t=2/3
and 4−4t thereafter. These rules only discard labels when clipping at H.

Step 8 [3,5–7, simultaneous restrictions]. A P index recovers x<q by inversion and determines h given the branch.
An S3 index in Step 7 determines x and h mod x, hence at most two h. After discarding o(n) more holes
each remaining x has o(n) missed trials uniformly by averaging. Put z=T+ε_n, b=e+ε_n for a common ε_n↓0
large enough for all normalized errors. Dividing the unit counts by n and applying the reuse bounds gives
  low even: λt/2≤b. Low odd: λmax(t,(1−t)/3)≤z and λ(1−t)/2≤2z−b from odd h.
  high: λmin(t,2−2t)≤z for odd x, ≤2b for even x. Here λ=λ(x). Never sum charges across x.

Step 9 [8, joint count]. Fix 0<η<1 and integer P₀≥11. Delete at most n/(ηP₀) labels x≤n with
Σ_{p|x,p>P₀}1/p>η by counting multiples. Group odd parts u of x=2ʳu by their set D of odd prime divisors ≤P₀.
Put λ_D=∏_{p∈D}(1−1/p), m_D the pattern probability for independent divisibility with probabilities 1/p.
CRT gives m_D L/2+O_{P₀}(1) odd u of this type per interval of length L. On survivors λ≥(1−η)λ_D.
Write α=z/((1−η)λ_D), β=b/((1−η)λ_D). Below count in units of m_D n, allowing O_{P₀}(log n) raw error
per pattern since only logarithmically many levels have integer labels. Endpoints do not affect these bounds.

Step 10 [4,8–9, low cap]. Double-free subsets of even x≤Mn have class count ≤M/3: for each u pair
levels r=1,2 then 3,4 etc., and sum M/2^{r+1} over odd r. Starting at r=0 gives ≤2M/3 for both parities.
For α<1/4 no odd low root qualifies, giving ≤2α/3. For α≥1/4 the low cap is 1/3 reduced by (1/2−α)₊/2:
roots αn<u≤n/2 have no low descendant and are forbidden. For 1/4≤α≤1/3 subtract also (1−3α)/6.
Indeed x/n<d=1−3α≤1/4 forbids the odd root. Its absence reduces the chain maximum by one if its number of even
descendants is even, i.e. u/n in ⋃_{j≥0}(1/(4·4ʲ),1/(2·4ʲ)]. The length below d is ≥d/3: at each left endpoint
it is exactly d/3 by summing the smaller intervals, and between endpoints it grows first at slope one then zero.
Thus the low bound on [1/4,1/3] is α−1/12≤3α/4. For α≥1/3 the low bound remains 1/3−(1/2−α)₊/2.

Step 11 [4,8–10, first bound]. High odd holes require α≥1/3, then contribute ≤((α−1/2)₊+α/2−1/6)/2.
Adding to Step 10 gives ≤3α/4. This coefficient is sharp for these relaxed counts at C=5/2, independently of whether such densities arise in a cover:
α=β=1/2 allows all even exponents r≥0 through n/2 and odd x in [3n/4,5n/6], giving 1/3+1/24=3/8.
The mean of λ_D⁻¹ is ∏_{3≤p≤P₀ prime}(1+1/(p(p−1)))≤1591/1200. Multiply the first four factors
by 22/21 since the remaining increments sum to ≤Σ_{j≥13 odd}1/((j−2)j)=1/22 and ∏(1+a)≤1/(1−Σa).
Thus s≤2w+1/(ηP₀)+(1591/1600)z/(1−η)+o_{P₀}(1). Let n→∞, then P₀→∞, then η↓0.

Step 12 [4,8–10, C=9/4]. Now retain even high holes in U. All survivors through 3n/4 are double-free.
For α<1/4 there are no high holes so use 2α/3. For α≥1/2 use min(1/2,3α/4) by Step 10's pairing
through 3n/4, subtracting forbidden roots α<u/n<1−α/2 when α<2/3 (no descendants).
For 1/4≤α≤1/2 only even high holes matter (odd exceptions at endpoints only). If β<1/4 they too are forbidden so use
min(α−1/12,1/12+α/2) by Step 10. Otherwise cap β at 1/3, only relaxing the following allowed sets:
  even t∈(0,2β]∪[1−β,3/4], odd t∈[d,α], d=max(0,1−4α+2β).
These follow from Step 8. Through X∈[1/2,3/4] allowing all evens and these odd roots, the relaxed maximum is
  G(X)=X/3 + (1/2)Σ_{j≥0} length([d,α]∩(X/(2·4ʲ),X/4ʲ]).
Indeed the odd root adds one to the even-only maximum exactly for an even number of descendants.
The two even windows give G(2β)+G(3/4)−G(1−β), since each chain has at most one label above 1/2
through 3/4. Thus the upper-window increment is independent of omissions in the gap.

Step 13 [12, rational certificate]. Group patterns by D′=D∖{3,5,7}. Put a=z/((1−η)λ_{D′}),
so α=a·r/q with r/q the reciprocal product for D∩{3,5,7}.
The mean class bound over those three bits is ≤24a/25. For a≤1/10 use 2α/3 (α≤7/32), mean r/q=301/240.
For a≥2/3 use 1/2. For the rest verify.py checks a∈((i−1)/R,i/R], R=1200, i=121,…,800.
Tabulate prefix maxima through α≤k/R. In each α bin use its upper endpoint A for increasing bounds.
In Step 12's two-window case take β bins ending at B=l/R, 300≤l≤min(k,400). Replace the even windows
by those at B (larger since β≤B), and roots by [max(0,1−4A+2(B−1/R)),A] (larger since β≥B−1/R).
Apply Step 12 to these supersets before truncation, without requiring any single G term to be monotone.
Use j=0,…,7 in each G sum and add 4⁻⁸ to cover both positive tails by geometric summation.
Breakpoints 1/4,1/3,1/2 are grid points. The formulas for the α bins include the endpoint cases.
Average prefix values at k=⌈ir/q⌉ with CRT weights and divide by (i−1)/R. Maximum 108514327/114114560<24/25.
The full mean λ_D⁻¹ is <13/10 by multiplying through 401 with tail factor 401/400 (sum over integers >401).
Thus the tail beyond 7 costs ≤(13/10)(240/301). Multiply by 24/25, restore f, take limits as in Step 11.

Step 14 [2–3,11–13, exact gap]. For |V|<n and every P hit, reserve 2x for each hole x>15n/16,
forced by 3x>H. The remaining hole count m exceeds the count of unreserved speeds above n. For each such x
take odd q coprime to x in (n+x,2n], excluding q±x∈(15n/8,2n]. For x≥n/2 neither deletion applies.
Otherwise they cost ≤n/4. Length ≥n/16 gives ≥nλ(x)/64 trials for large n by Step 3. At order q
inverting x requires an unreserved v>n since 2q−x>2n. Each v serves ≤9 orders per x by counting
divisors >n of v,v±x, all in (0,7n/2]. So m≥nλ(x)/576 and m(n/(576m))²<9n, proving s≫1.
Apply Steps 11,13 with T≤s. More generally |V|≤n+o(n) gives T≤s+o(1), proving Step 1.

Step 15 [1, continuous comparison]. If the measure of times with every distance >1/n tends to zero,
then o(n²) indices miss. For 0<δ<1/20, a missed test not followed by a strictly clear interval of length δ/n²
(open on the left) has some v∈V with vt−k∈[−(1+5δ/2)/n,−1/n] for an integer k.
For P this forces q within 5δn of n or 2n. For S3 it gives kq−av=1 and
3(n−q)−15δq/2≤v≤3(n−q), each v allowing at most one a. So exceptions cost O(δn²+n).
With q≥δn other intervals have bounded overlap at fixed δ by spacing ≥1/(4n²) of distinct reduced
centers and shifts ≤1/(3δn²). They number o_δ(n²). Smaller q cost O(δ²n²). Send δ↓0.
OPEN_W66B_STABILITY concerns endpoint counts, OPEN_CASE1_ALL_CN all fixed heights and actual almost covers.
Neither is resolved here. Mixed populations, positive f and the full finite test remain open.

Step 16 [independent council check]. At C=9/4 for odd low x take Step 6's odd h with 2h−x>H.
For odd h coprime to x in n<h≤n+x with 2h+x>3n invert x at h+x. Only h,h+x,h+2x remain, with h+2x>2n since x>n/3.
Otherwise in this short range use S1=(a+1/n)/d, d=h−x, ax≡−1 mod d. Hits have |v−in|<d, v≡ix mod d,
i=1,2,3. Bands give {x,h}, {h+x,2h}, {2h+x} clipped at H since h+x<2n, 2x≤n and 2h+x≤3n.
Extra odd 2h+x>2n needs x<n/4, disjoint in x from the last ordinary branch. Even h+x occurs once,
h−x and 2h lie on opposite sides of 2n. Total length ≥7n/8 gives the proposed (7/16)nλ(x)−O(√n) on |E|+2|W|.

Step 17 [failures]. For n=12m take evens in (n/2,n] and odds in (2n/3,2n]. Cost 11m, W empty.
P through n uses multiples in the even range for even q and odd multiples in the odd range for odd q.
Odd q>n are present. For even q>n write x+y=q for opposite inverse representatives, both odd.
If neither is present, x,y≤2n/3 so q+x is present. Pad below n to size n−1 if desired.
P plus S1 permits W empty at size n far from [1,n]: take (n/2,n] and odds in (n,2n].
P follows similarly using q−x>n/2 for missing x≤n/2. For S1 choose x∈(n−d,n] with ax≡−1 mod d.
If missing, h=x+d>n hits when odd. Otherwise x is odd and h+x≤2n hits in band two. Deleting n
loses O(n) tests since P multiples cost Σ_{q|n}φ(q)=n and other bands cost boundedly many a per q.

Step 18 [scope and replay]. From the base checkout run sh native/replays/sprint2_exterior/reproduce.sh.
Only Step 13 relies on finite arithmetic beyond short hand calculations. Other checks diagnose local rows, controls
and constants. The council's separate 808-bucket mesh also passes with its raw maximum at 127/1000, unused here.
No external draft is required as a lemma.
