# Sprint 9: almost every order divides a member of one short primitive list

Source: Sprint 9 (27 December 2026). Each step states its claim and names the file and section next to this blueprint that proves it: [orders.md](../replays/sprint9_orders/orders.md) (O, the proof), [rough.md](../replays/sprint9_orders/rough.md) §1 (dyadic prime bound) and [orders_review.md](../replays/sprint9_orders/orders_review.md) (the independent review, items 2–10). Where a copied file disagrees with a step, the step wins.

## Statement

**THM_S9_ORDERS.** Notation: ‖x‖ distance to the nearest integer, L=log n. V is a set of at most n distinct positive integers (n is the parameter in the radius 1/n and is the same for every sublist). Fix 0<ζ<1/2 and A≥1. Suppose X⊆V with |X|>(1/2+ζ)n and, for M=max X and G₀=gcd X, log(M/G₀)≤L^A. Let f,g be positive functions of n tending to infinity. There is a rule, using only n,V,X,f,g, that gives G|G₀ with G₀/G≤g(n) and log(G₀/G)=o(L) such that, with f₀=min(f(n),n⁶),
 Y={v/G : v∈V, G|v, v≤M·f₀} is a set of integers containing X/G with gcd Y=1 and max Y≤f(n)g(n)M/G₀,
and for each fixed 0<δ<1/2 there is c=c(δ,ζ)>0 for which: along any sequence n→∞ of such (V,X) with no real t having ‖vt‖>(1+c)/n for all v∈V,
 #{integers r∈[δn,(1−δ)n] : r divides no member of Y}=o(n).  (A)
In particular, if the set of t with all ‖vt‖>1/n has length zero, then all but o(n) integers r≤n divide a member of Y (take n→∞ at fixed δ, then δ→0). Not effective: no rate in (A), and the rate depends on f and g.

Limits fixed before n: ζ,A,δ, then c, then ε (Step 5), then the constant T (Step 8); n→∞; ε→0 last. G and Y are chosen before δ,ε,T.

## Proof

**Step 1 [elementary]:** (Normalization.) F=⌊min(√L,(log g(n))^(1/4))⌋. Start with G=G₀. Write v/G=a_v/q_v reduced. While more than n/√F labels v≤M·f₀ have 1<q_v≤F, divide G by the lcm of these q_v. There are ≤√F steps, log(G₀/G)≤F^(3/2)log F, which is o(L) and o(log g(n)). Each new G is the gcd of the old G and the participating speeds, X stays integral, so gcd Y=1. At the stop ≤n/√F labels through Mf₀ have 1<q_v≤F, and for all v≤Mn⁶ with q_v≤n³: log a_v=O_A(L^A). Proof: O §§2, 18, 25; review item 3 and item 10.

**Step 2 [elementary]:** (Divisor in a narrow multiplicative window.) J(z)=1+log log(3z). For fixed C>0, uniformly over integers a with log a=O_A(L^A) and reals z_min(n)≤z≤n^10 with z_min→∞:
 J(z)·Pr_{1≤r≤n}[z·exp(−CJ(z)²)≤gcd(r,a)≤z]=o(1).  (2)
For log z>(log L)³: E log gcd(r,a)≤Σ_{p|a}log p/(p−1)=O_A(1+log L) and Markov. Otherwise bound the probability that r has any divisor in the window: with T(s) the number of prime powers ≤z^(1/100) dividing s and μ its mean (≍J), a twelfth-moment bound gives Pr(|T−μ|≥μ/4)≪J^(−6); additivity of T over factorizations r=dt forces one factor to be atypical; O_C(1+J²) dyadic ranges. Proof: O §§3–5, 17; rough.md §1; review item 4.

**Step 3 [elementary]:** (Unit grids.) ρ=(1+c)/n, c<1/10; j uniform on units mod b>1; z independent uniform on [−x,x]. Then Pr(‖j/b+z‖≤ρ)≪ρ·b/φ(b) (no translation allowed) (4). Remove the ≤εn orders r with Π_{p|r,p>K}(1−1/p)^(−1)>1+ε, K=K(ε); the rest are good. For good r, b|rq, and any real z'≥q with z'→∞ (z'=q when q>F): uniformly in x and in an extra fixed translation,
 Pr(‖j/b+z‖≤ρ)≤(1+ε+o(1))2ρ+exp(C₁J(z')²)·min(1/b,ρ/(bx))  (5)
(truncated inclusion–exclusion over primes ≤max(K,(log z')²)); for q=1 the factor exp(C₁J²) is O_ε(1). If 1<b≤(1−δ)n and bx≤δ/2 there is no hit at all, since c<δ/4. Proof: O §§6–10, 17; review items 5–6, 8.

**Step 4 [elementary]:** (Trial.) For a good r∈[δn,(1−δ)n] dividing no member of Y sample t=N/(rG)+y with N uniform on units mod rG, τ uniform on [T,2T], and y uniform on [−e^(−τ)/(nM),e^(−τ)/(nM)], T a constant with e^(−T)<δ/4. For v∈X: v/G is an integer not divisible by r, the centre is ≥1/r from ℤ and the displacement is ≤e^(−T)/n, so v is strictly safe at ρ. For other v put a=a_v, q=q_v, d=gcd(r,a), b=rq/d; the centre of vt is a uniform unit fraction of denominator b (also when r,q,G share primes), with displacement half-width x=(v/M)e^(−τ)/n. Proof: O §§11, 18; review item 7.

**Step 5 [elementary]:** (Costs outside X, per good missing r.) (i) v>Mn⁶: ≤2ρ+o(1/n). (ii) q>n³: unit discrepancy O(b^(−3/4))=o(1/n) beyond 2ρ. (iii) v≤Mf₀, 1<q≤F: O_ε(J(F)/n) each by (4), o(1) in total by Step 1. (iv) b=1 (q=1, r|a, hence v>Mf₀): for x<1/2 the hits are the nested intervals |y|≤ρ/v in the one common y, union ≤(1+c)e^(2T)/f₀=o(1) per r; for x≥1/2 each costs ≤4ρ and the event r|a has frequency O_A((1+log L)/L) over r. (v) b>1 otherwise: with Q=2nqx/δ (fixed by the row and τ before r), no hit if b≤r and bx≤δ/2; the band δ/2<bx≤exp(2C₁J(Q)²) forces (δ²/2)Q·exp(−2C₁J(Q)²)≤d≤Q and costs O_ε(ρJ(Q)) by (4); above it (5) gives ≤(1+ε+o(1))2ρ. For v≤Mf₀, q>F also split at d<q·exp(−CJ(q)²) (use (5)) and q·exp(−CJ(q)²)≤d≤q (band of (2) at z=q). For q=1, v≤Mf₀: the band δ/2<bx≤B₀ has τ-length ≤log(2B₀/δ); choose B₀ then T so that the row costs ≤(1+2ε)2ρ. Proof: O §§12, 19–22; review items 8–9.

**Step 6 [elementary]:** (Averaging the band charges.) The band charges of Step 5 are counted for every integer 1≤r≤n (zero on r that are excluded or not missing), then averaged over r and integrated in τ; by (2) their mean over r is o(1) after summing over v. They are never divided by the proportion of missing orders. Proof: O §§12, 20, 23; review items 7, 9.

**Step 7 [elementary]:** (Budget.) Choose c<min(δ/4,1/10) with (1−2ζ)(1+c)<1, then ε small. If no t is strictly safe at ρ, the closed hits of V∖X cover every trial, so at each good missing r the total charge is ≥1, while the non-band charges sum to ≤(1/2−ζ)·2(1+c)(1+3ε)+o(1)<1. Hence good missing r carry a fixed positive band charge each, and by Step 6 there are o(n) of them; with the ≤εn discarded orders and ε→0 this is (A). Proof: O §§13, 23; review item 10.

**Step 8 [elementary]:** (Zero length.) If strict avoidance at 1/n has length zero, the strictly safe set at 1/n is open and empty, so no t is strictly safe at (1+c)/n for any c>0; apply (A) for each δ and let δ→0. max Y≤f₀·M/G≤f(n)g(n)M/G₀. Proof: review item 2; O §25.

## Scope

*Stated as reviewed, weaker than parts of the source:* the seed must have log(M/G₀)≤(log n)^A for a fixed A. The sprint's variant for seeds of larger height (a trimmed list) is a separate, unreviewed argument and the untrimmed estimate is false there; it is not claimed. The composition O §14 with other sprint notes is not claimed. (A) is a density statement: it allows a density-zero set of missed orders that contains every prime in a window, gives nothing for one prescribed r, and does not say the witnesses are distinct. A near cover (length →0 but positive) does not give the premise of (A). The theorem produces no safe time and does not separate equality from failure: [1,n−1] has zero strict length and satisfies the conclusion.

*Remark, no card:* by THM_POLYNOMIAL_HEIGHT_MAJORITY at b=1/2 a seed with ζ=1/100 and log(M/G₀)≤C·L exists whenever strict avoidance has length <c(1/2), in particular at length zero. The review (item 13) checked this implication from the statement only.
