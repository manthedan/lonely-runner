# Sprint 9: one closed safe time and probability laws after deleting two labels

Source: Sprint 9 (27 December 2026). The proof is too long for this file. Each step states its exact claim and names the file and section next to this blueprint that proves it. Where a copied file disagrees with a step, the step wins. The copied files are [chain.md](../replays/sprint9_pair_laws/chain.md) (the joined review, the main text), [direct.md](../replays/sprint9_pair_laws/direct.md) (the original sampling proof), [ledger.md](../replays/sprint9_pair_laws/ledger.md) (parameter review), [inputs.md](../replays/sprint9_pair_laws/inputs.md), [one_hit.md](../replays/sprint9_pair_laws/one_hit.md), [kernel.md](../replays/sprint9_pair_laws/kernel.md), [primes.md](../replays/sprint9_pair_laws/primes.md), [challenge.md](../replays/sprint9_pair_laws/challenge.md) (second review) and [test211.md](../replays/sprint9_pair_laws/test211.md).

## Notation and statements

n≥3 counts the runners including the stationary observer. V is a set of n−1 distinct positive integers of any size. ‖x‖ is the distance to the nearest integer. For a positive integer u, B_u={t∈ℝ/ℤ : ‖ut‖<1/n} (strict). For I⊆V, K_I={t : ‖vt‖≥1/n for all v∈V∖I} (closed, n unchanged), and S=K_∅. A law on K_I is a Borel probability measure μ on ℝ/ℤ with μ(K_I)=1. |·| is length. A pair is an unordered two-element subset of V.

**THM_S9_ONE_HIT.** There are absolute γ∈(0,1] and n₁ such that for n≥n₁ and every V, the set of t at which at most one v∈V has ‖vt‖<1/n has length ≥γ. No explicit γ or n₁.

**THM_S9_PRIME_KERNEL.** Fix b∈(0,1/4) and η∈(0,1/2). There is Z₀ such that for every Z≥Z₀ there is n₂(b,η,Z) with the following for n≥n₂ and a=b·e^(−Z). Let k be a random prime in (an,bn] with probability proportional to (log k)/k. Then (i) sup over real x of E[(n/k)·1{∃ integer z: |kx−z|≤k/n, k∤z}] ≤ 2+η. (ii) Every interval [(1−η)k,(1−η/2)k] with an<k≤bn contains ≥c(a,η)·n/log n primes, and every k has probability ≤C(a,b)(log n)/n. n₂ is not effective (Siegel–Walfisz).

**THM_S9_PAIR_LAWS.** There are absolute c>0 and n₀ such that for every n≥n₀ and every V the following are equivalent.
 (a) S≠∅ (one closed safe time, possibly isolated, possibly with equalities).
 (b) At least cn² pairs I each have one law μ_I on K_I with sup over all positive integers u of μ_I(B_u) ≤ 2/5.
 (c) Some pair I has, for every integer H≥n², a law μ_H on K_I with μ_H(B_u)<1/2 for all 1≤u≤H.
 (d) Some pair I={i,j} has a law μ on K_I with μ(B_i)<1/2 and μ(B_j)<1/2.
(b)⇒(c)⇒(d)⇒(a) hold for every n≥3. Only (a)⇒(b) needs n≥n₀. c and n₀ are not effective.

## Reverse direction

**Step 1 [elementary]:** (b)⇒(c): restrict the one law to u≤H. (c)⇒(d): take H≥max(n²,i,j). (d)⇒(a): t∈K_I∖(B_i∪B_j) lies in S, and μ(S)≥1−μ(B_i)−μ(B_j)>0. Proof: chain.md §9.

## Forward direction (a)⇒(b)

Throughout, t₀∈S is the given point and is never moved. L=log n. All o(1) are uniform in V and t₀.

**Step 2 [elementary]:** If |S|≥5/n, normalized length on S is a law on every K_I and charges each B_u at most (2/n)/(5/n)=2/5, so every pair works. Proof: chain.md §3. From now on |S|<5/n.

**Step 3 [uses THM_S9_ONE_HIT]:** Put E_i=K_{{i}}∩B_i (only i hits), α=β=γ/16, M=⌈200/β⌉, η=α/8. Then Σ|E_i|≥γ−|S| and |E_i|≤2/n, so ≥γn/4 labels are rich (|E_i|≥β/n). With H(i,u)=max(i,u)/gcd(i,u), normalized length on a rich E_i charges B_u at most (2/H(i,u)+8/n)/β; a charge >1/20 forces H(i,u)≤M. Call w marked if ‖lwt₀‖≤M/n for some integer 1≤l≤M. A test charging an unmarked rich i more than 1/20 misses t₀. If ≥αn rich labels are unmarked: for the Ω(n²) pairs {i,j} of them with H(i,j)>M², the law (δ_{t₀}+λ_i+λ_j)/3 (λ normalized length on E_i, E_j) lies on K_{{i,j}} and charges every B_u at most (1+2/20)/3<2/5. Otherwise ≥αn labels of V are marked. Proof: chain.md §3; ledger.md item 8.

**Step 4 [uses THM_POLYNOMIAL_HEIGHT_MAJORITY]:** Apply that card with N=n and b=1/2 to V (n−1≤n distinct positive integers; its p_n(V) is the length of strict avoidance, which equals |S|<5/n<c(1/2) for large n because ties are finitely many). It gives U⊆V with |U|>51n/100 and max U/gcd U≤n^C, C absolute. Put σ=1/100, G=gcd U, H₀=max U; so log(H₀/G)≤C·L≤n^(1/3). Only these two facts are used. Proof of the use: direct.md §1; ledger.md item 3. *Changed on import:* chain.md §2 obtains the same two facts with an unspecified σ from a separate structural argument of the sprint, which is not packaged here because the repo card is stronger (see BATCH report).

**Step 5 [elementary]:** (Scale before primes.) For each integer R∈[n^(2/3),n/L^10] put B=H₀·2^R, T=nL⁶/R, F=R·log T. Build g|G: at primes q≤T lower ν_q(G) by ⌊R/q⌋ (not below 0); at primes q>T start from G and divide once by q while q divides e_w for ≥T/L³ labels with 1<e_w≤n⁴. Here d_w, e_w are the parts of g/gcd(g,w) at primes ≤T, >T. Then A=B/g has log A=O(F)=o(n/L); at the end every q>T divides <T/L³ of the orders e_w∈(1,n⁴]; Σ_{R: d_w>1}1/d_w≤2 for each w. Averaging R with weight 1/F (total weight →∞) gives one R with
 #{w: 1<d_w≤n⁴ or B<w≤Bn⁴}=o(n) and (F/n)(Σ_{d_w>1}1/d_w+Σ_{w>c₀nB}min(1,4nB/w))=o(1), c₀=η/2.  (A)
Fix it. X={w/g : g|w, w≤B} contains U/g; the m=|V|−|X|<(1/2−σ)n other labels are outsiders. s=g·t₀ (a fixed real representative) has ‖vs‖≥1/n for v∈X, and ≤(1−α)n members of X are unmarked at s. Proof: chain.md §4; direct.md §§3–6.

**Step 6 [uses THM_S9_PRIME_KERNEL]:** Constants: D₁=⌈1000/σ⌉, E₁=⌈1000D₁/σ⌉, 0<b<min(1/(8M),1/(10E₁)); then a from the kernel card at (b,η); all before n. Draw k from the kernel law, p a uniform prime in [(1−η)k,(1−η/2)k], J uniform mod p. A shifted position is Y=(ks+J)/p; put h=1/(4n²A) and t=(Y+δ+K₀)/g with δ∈[−h,h], K₀ mod g. A core contact ‖vY‖≤(1+1/n)/n (v∈X) gives an integer z with |kvs−z|≤p(1+1/n)/n<k/n, vJ≡−z mod p and k∤z (closed safety at t₀, equality included). A marked v would force k|z, so marked labels make no contact. A contact with p∤v (moving) fixes J; by (i) of the kernel card the expected number of moving contacts is ≤(1−α)(2+η)/(1−η)<2−α, so probability ≥α/2 has at most one. Grids (k,p) with a stationary contact (p|v, radius (1+η/4)/n, any w=gv≤Bn⁴) have total probability O(FL/n)=o(1) and are discarded: for fixed v,p at most one k is possible, and joint atoms are O(L²/n²). Proof: chain.md §5; ledger.md items 11–12; challenge.md §2.

**Step 7 [elementary]:** (Two conditionings, in this order.) At a fixed position: first sample δ uniform and the lift coordinates of K₀ at primes ≤T uniform; given these, condition the remaining independent prime-power coordinates on missing every outsider with 1<e_w≤n⁴ (each such event costs ≤2/T and has O(T/L²) neighbours, so the conditioning changes any test that is bounded after fixing O(L) large coordinates by a factor 1+o(1)). Bounds per position: e_w>n⁴ costs ≤(1+o(1))(2/n+n^(−4)); e_w=1,d_w>n⁴ costs ≤2/n+1/d_w; e_w=1,w>Bn⁴ costs ≤2/n+4nB/w. The o(n) remaining outsiders have total averaged cost o(1) by (A); Markov discards o(1) more position mass. Second, **inside each retained position**, reject all remaining outsider hits: their union costs ≤(2+o(1))m/n+o(1)≤1−2σ+o(1), so the rejection multiplies any charge by ≤1/σ. Grid and position weights are never changed. Proof: chain.md §6; ledger.md items 13–14. (Correction applied: the factor is 1/σ, and the rejection is inside positions; test211.md §1 shows the joint order gives a different law, 24/209 against 288/2693.)

**Step 8 [elementary]:** (Owners.) Position mass ≥α/2−o(1) has at most one core contact. If mass ≥α/8 has none: condition on those positions; with Step 7 this is one law on S, hence on every K_I, selection factor ≤8/α. Otherwise mass ≥α/4 has exactly one (moving) contact; on one grid different J have different owners, so with Z the number of such J, E Z≥d·n with d=(1−η)aα/4 and ≥d²n²/8 pairs {i,j}⊂X occur together on grids of probability ≥d²/4. For such a pair condition the grid on joint occurrence and let μ_I=(δ_{t₀}+ν_i+ν_j)/3, ν the Step 7 laws at the two positions, I={gi,gj}. Every non-owner core label is strictly missed on the whole displacement (Ah=1/(4n²)) and outsiders are rejected, so μ_I(K_I)=1. Proof: chain.md §7; ledger.md item 15.

**Step 9 [elementary]:** (Every output, law fixed first.) Fix u≥1; f=g/gcd(g,u), U'=u/gcd(g,u). If f≥D₁: each shifted law charges ≤(1+o(1))(2/n+1/D₁)/σ<1/20. If f<D₁ and U'h>E₁/n: charge ≤(2D₁/n+D₁/E₁)/σ<1/20. In both cases μ_I(B_u)≤(1+2/20)/3<2/5. Otherwise log U'=O(F); the event p|U' has probability O(F/n)=o(1) after the bounded selection; for p∤U' a hit needs ‖U'Y‖<(D₁+E₁)/n, which fixes at most one J. If the anchor t₀ and a shifted position both hit, with r=round(U's) one gets U'z≡ikr mod p at owner i, and for fixed (i,u,p) at most one k allows this (two would give p | k'z−kz' with 0<|k'z−kz'|<p). These grids cost O(L²/n) per owner. Off these u-dependent exceptional grids at most one of the three positions hits, so μ_I(B_u)≤1/3+o(1). In the zero-contact case the same bounds give charge o(1)+1/20. Hence sup_u μ_I(B_u)≤2/5 for n≥n₀. The exceptional grids depend on u; the law does not. Proof: chain.md §8; ledger.md item 16; challenge.md §3.

**Step 10 [uses THM_S9_ONE_HIT, THM_S9_PRIME_KERNEL, THM_POLYNOMIAL_HEIGHT_MAJORITY]:** Steps 2, 3, 8, 9 give ≥cn² pairs in every case, c=min(1/2, c₃, d²/8)>0 absolute (c₃ from Step 3). With Step 1 this proves THM_S9_PAIR_LAWS.

## The two inputs

**Step 11 [elementary] (THM_S9_ONE_HIT):** N(t)=#{v: ‖vt‖<1/n} has mean 2−2/n. If |{N≤1}|→0 along a sequence then ∫(N−2)₊→0. (i) Under this hypothesis only, pairs of reduced ratio height ≤An are o(n²): otherwise a gcd-graph estimate gives ≫n disjoint triples of labels with pairwise ratio height ≤S², and a time within 1/(nS⁶) of a common unit forces three hits on a set of summed length ≫1. (ii) Shift the last ε/n of each hit interval of the fastest ⌊αn⌋ labels forward by ε/(nv); the shifted mass αε−o(1) must create new hits, which a count of interval pairs bounds by 2αε²+4α²ε+o(1); α=ε=1/16 is a contradiction. Proof: one_hit.md §§1–10; checked in inputs.md §§1–2.

**Step 12 [uses INPUT_SIEGEL_WALFISZ] (THM_S9_PRIME_KERNEL):** (ii) is the modulus-one case with partial summation. For (i), take x=x_n. If n‖dx_n‖→∞ for each fixed integer d≥1: exponential sums Σ Λ(k)e(ℓkx_n) over k≤tn are o(n) — for approximating denominators q≤(log n)^40 by the cited theorem (B=52 suffices), for larger q by the identity Λ=Λ_≤+μ_≤*log−μ_≤*1*Λ_≤+(μ_>*1)*Λ_> cut at ⌊X^(2/5)⌋ and Cauchy–Schwarz — so (k/n,kx_n) equidistributes against du/u × Haar and the limit is ≤2Z before normalizing by Z+o(1). Otherwise x_n=r/h+λ_n/n with h fixed; the relevant m=kr−hz are nonzero and prime to h, and the limit is ≤Z+o(Z) uniformly in h,λ. Choose Z before n. Proof: kernel.md §§1–8; inputs.md §§3–4; primes.md §§2–4 (only these sections of primes.md are used).

## A finite example and what it refutes

**Step 13 [exact, verify.py]:** n=211, g=13, W=2n²(n−1)+1, V=g·([1,210]∖{2,3})∪{W,gW}, I={1625,1651}, t₀=1/(ng)∈S is isolated. A law μ₅ on K_I built from five grids has μ₅(B_u)≤7/18 for all u≤n² (both erased labels included) but μ₅(B_u)≥400562197/758723295>1/2 at u=3146221. A law μ₁₆ on the same K_I from sixteen grids has μ₁₆(B_u)≤211/528<2/5 for every u≥1. So FALSE_S9_SAME_LAW_ALL_HEIGHTS is false; (c) lets the law depend on H for this reason. Proof: test211.md §§1–4.

## Scope

No step produces a point of S; at a strict cover every pair fails (d) by the weights 1/2 on the two erased labels. Nothing is proved for a prescribed pair. Not used and not claimed: the limiting price 1/3, any rate, the preassigned laws of ledger.md items 6 and 17–20, and the finite-horizon result of ledger.md item 7.
