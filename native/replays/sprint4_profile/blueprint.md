# A common distribution for the high speeds

External research draft, sprint four, base fd415a45. This addresses the sparse upper odd case and the free-G fractional question from sprint three (joint-revised, Step 10). All proof arithmetic is in ledger.py, verify.py and duals.json. The finite inequalities are necessary conditions on limits. No regularity of a list within a bin is assumed.

**Step 1. Two test families.** Let n→∞, H=⌊9n/4⌋. For reduced 0≤b<q use either of the following conventions throughout.

* Indexed. P₂ at b/q with n<q<2n and S₁ at (b+1/n)/q with q≤n. The blockers are integers 1≤v≤H with ‖vt‖<1/n.
* Ordinary. At b/q with n<q<3n, q≠2n, use ‖vt‖≤1/n. A missed index gives strict clearance.

Write S⊆[1,n] for omissions, A=S∩[1,n/2], B=S∖A, and subscripts o,e for odd, even. Put

    G={v∈(n,2n] : ν₂(v) is odd and ≥3},     F=([1,n]∖S) ∪ 2B.

Here ν₂ is the exponent of 2. Give F and G unit weight. Give each remaining v>n any weight in [0,1], with total W, and S weight zero. An index is deficient if its blockers have weight less than one.

**Step 2. Result.** Suppose |Bₒ|=o(n) and only o(n) pairs x,2x lie in S. If W≤|A|+o(n) and o(n²) indices are deficient, then |S|=o(n). In particular for each ε>0 there are δ>0 and n₀ such that for n≥n₀, |A|≥εn, |Bₒ| and the pair count each ≤δn, and W≤|A|+δn, at least δn² indices are deficient. This follows by contradiction taking δ→0.

Thus even giving G for free, the fractional cost to hit the rows avoiding F exceeds |A|+δn under those hypotheses. Truncation to weights ≤1 is harmless. With complete doubling, any actual exact cover of either family with |V|<n must omit ≥cn odd y in (n/2,n], for some absolute c>0 and all sufficiently large n (Step 15). This last assertion uses integrality. We do not give an explicit threshold.

**Step 3. Local tests.** Fix x∈S, t=x/n. For each coprime h with n<h<2n use the following lists after removing x, clipped at H. They contain all possible other blockers, all above n.

    P    h>n+x                                h−x,h,h+x,2h−x,2h,2h+x
    L    h<n+x and h+x<2n                     h,h+x,2h,2h+x,2h+2x
                                              also h+2x if 2h+x>3n

Omit 2h+x=3n. For P invert x at order h, giving residues 0,±x and 3h−x>H. In L with 2h+x>3n invert x at order h+x. For 2h+x<3n the ordinary convention inverts h at order 2h+x, giving residues 0,±h,±2h and the displayed list. In the indexed convention use S₁ at q=h−x with bx≡−1 mod q. A hit has v≡ix mod q, |v−in|<q for i=1,2,3. The first band gives x,h, the second h+x,2h (2x≤2n−q), the third can only add 2h+x (h+2x≤3n−q). Adjacent lifts fail the band or the height bound. The order-one convention is b=0.

Each index arises from boundedly many (x,h). In P and the h+x case inversion gives x, in S₁ use x∈(n−q,n], and above 2n inversion gives h. Discard o(n) exceptional x so the remaining omissions each have o(n) deficient trials, uniformly by truncation. Write λ(x)=∏_{p odd prime dividing x}(1−1/p). Counts of coprime h in a compatible class modulo four in an interval of length L equal λ(x)L/4+O(√n) by inclusion-exclusion. For even x only odd h are compatible. The same holds in any fixed power-of-two modulus with the obvious divisor.

**Step 4. Global bounds.** Pass to subsequential limits. Use a=lim |A|/n, T for total high weight divided by n, O for odd high weight divided by n, and Z for high weight outside multiples of four in (n,2n], divided by n. In particular O≤Z≤a since forced hits from Bₒ are negligible. Write b₂ for the limiting count divided by n of y∈B congruent to 2 mod 4. Then

    a≤1/3,   T≤5/12,   T≤a+b₂+1/8.

Indeed pair u with 2u for all u≤n/2 of even valuation. These disjoint pairs contain A and all upper even omissions of odd valuation, with at most one omission per pair apart from o(n) exceptions. Their number is n/3+O(log n). The other upper even doubles are in G of size n/12+O(log n), proving the first two bounds. All upper doubles from 4|y and all G lie in 8ℤ∩(n,2n], proving the third.

**Step 5. Prices for individual omissions.** Errors below vanish uniformly for retained omissions. In P take max(n+x,2n−x)<h<2n. Only h−x,h,h+x survive, disjoint over h. This gives for even x

    λ(x) min(t,1−t)/2 ≤ O+o(1).

For even x with t≤1/4 one also has λ(x)/8≤O+o(1). Use odd h>max(n+x,(H+x)/2) through 2n exclusively, taking the largest class of ⌊h/x⌋ modulo 3. Its available length before parity and coloring is at least 3n/4. Count coprime h first and then take a largest color by pigeonhole. A collision would require a difference x or 2x.

For odd x≤n/2 the first construction gives tλ(x)≤T+o(1) and (5/6)tλ(x)≤1/3+o(1). Indeed hits from G are possible only among the coprime even labels in (2n−2x,2n], at most tλ(x)n/6+o(n) by summing valuation classes. Sum through ⌊(log₂ n)/4⌋ using inclusion-exclusion on each progression. The remaining labels are multiples of a growing power of two and number o(n). Weight outside G is at most n/3+o(n) by Step 4.

Also for such odd x,

    c(t)λ(x)≤Z+o(1),    c(t)=1/4 for t≤1/3 and 15/64 otherwise.

Use all h≡2 mod 4 in Step 3. Inside (n,2n] there are no multiples of four. The odd h±x have separate residues and reach at most 2n+x, whereas odd 2h±x exceed 2n+x and have separate residues. Outside (n,2n] the even 2h and 2h+2x have distinct residues. The possible extra h+2x in L exceeds 2n since 2h+x>3n and h<n+x imply x>n/3. It is divisible by four. Drop centers with this extra in range and h+2x≡4 mod 8 to avoid 2h' collisions. The interval has length ≤n·min((3t−1)/2,3/4−3t/2)≤n/8, so this loses ≤nλ(x)/64+O(√n). All remaining lists are disjoint.

**Step 6. Counting low evens.** We have lim |Aₑ|/n≤(13/15)O. Split by divisibility by odd primes ≤P. For each pattern of probability w under independent divisibility of probability 1/p, let L be the truncated product for λ. Its odd roots have density w/2 on every fixed interval by CRT. Apart from ≤n/(Pη) labels the tail sum of reciprocal prime factors is ≤η, hence λ≥L(1−η). Drop those exceptions, rejected pivots and one endpoint per internal pair. Every remaining low even omission in the pattern is ≤2n(O+o(1))/(L(1−η)) by Step 5.
On each chain 2u,4u,… for odd u the maximum number up to that bound uses 2·4ʲu for j≥0. Summing over j gives at most (2/3)wn(O+o(1))/(L(1−η))+O_P(log n). Let n→∞, then P→∞, then η↓0. The mean reciprocal product is below 13/10 by Step 7.

**Step 7. The mark distribution.** Put Λ=∏_{p odd}(1−1/p)^{I_p} for independent Bernoulli variables of means 1/p. On each real interval within a fixed class mod 4 the limiting law of λ is this same law, by finite CRT and the tail bound in Step 6. The first and second moments of 1/Λ are below 13/10 and 2. Multiply the Euler factors 1+1/(p(p−1)) and 1+(2p−1)/(p(p−1)²) through 4096, then bound the tail sums of the increments by 1/4096 and 3/4096 via all integers. The product tail is at most one over one minus this sum.

Write D(z)=Pr(Λ≤z). We use D(z)≤z on [0,1] (sprint2_four Step 4). For z≤3/5 use Markov on 1/Λ−1. For t=1−z∈[1/5,2/5] avoid 3 and use the tail expectation ∑_{p>3}1/p²≤1/8 by telescoping over odd integers, giving Pr(Λ>z)≥(2/3)(1−1/(8t))>t. For 0<t<1/5 take an odd P within one of 1/t. Avoid all odd primes through P with probability ≥1/√P by the product over all odd integers. The analogous tail bound 1/(2(P+1)) gives Pr(Λ>z)≥1/(2√P)>t. Endpoints follow directly.

**Step 8. Limits on each residue.** Within each class p mod 4 normalize the empirical measures by 4/n. Take weak limits in the real variable t=x/n, keeping λ(x) as an additional coordinate for retained omissions. The full limiting measure on (0,1) is dt times the law in Step 7. The omission measure is dominated by it. Disintegrate over t and take K_p(t) to be the essential supremum of the mark in that submeasure (zero if empty). Its density L_p(t) obeys L_p(t)≤D(K_p(t))≤K_p(t). For almost every t with positive submeasure, (t,K_p(t)) belongs to the support of the joint omission limit, by a countable basis and closedness. It is thus approached by retained x along a subsequence.
Let F_r be the limiting high weight density in class r, zero outside (1,9/4). These and all low densities lie in [0,1]. For h now scaled by n in either open region of Step 3, and p,r not both even, the following holds whenever the displayed image points are Lebesgue points, for the preceding t:

    K_p(t) ≤ ∑ a' F_{a'r+b'p}(a'h+b't).                              (1)

The sum runs over the Step 3 forms a'h+b't. To see this, count trials for the approaching x in a short fixed interval about h in class r. Coprime trials contribute the mark times interval length under normalization 4/n, up to vanishing error. For each image use all high weights of its residue on the image interval. The map is injective, and enlargement for the drift of x/n is harmless by bounded density. Divide by the original length and shrink. For a'=2 the factor two allows an entire residue class at the image. This argument evaluates (1) even on a chosen line when all image slopes are nonzero.

**Step 9. The base inequalities.** Use N=24 bins per unit, indexed from 0, and write inputs in units of 1/N below. The variables label(i,p) are bin means of L or F and mark(i,p) bin means of K. The two low variables vanish for upper odd classes. Scalar columns A,T,O,Z in ledger.py equal a,T,O,Z. For 0≤i<N and p=0,1, sum the low omission means in (i,p),(i,p+2). For 2i<N subtracting this sum from 2 bounds above the sum of low means in (2i,2p),(2i+1,2p). For 2i≥N the original sum is at most the corresponding high sum. This is doubling, with o(n) errors. In the upper case the high sum of class zero is also at least the low mean in (i,2) plus 2/3, since G occupies a third of this class and is disjoint from the doubles of that subclass.
Include Steps 4–6 and L≤K. For the prices in Step 5 take the smallest coefficient on the bin. For the other rows integrate (1) over 0<u<1 along

    Nt=i+u,     Nh=j+s u,     s∈{−2,2,1},     N≤j,j+s≤2N.

Use P if the segment stays in Nh≥N+Nt, L if it stays in Nh≤N+Nt and Nh+Nt≤2N. Skip segments with a constant image, including any identically on a P/L boundary. In L include h+2t whenever the condition is possible anywhere. Each term integrates as a' times the mean on a whole number of bins, with zero extension. Clearing denominators yields lines().

**Step 10. A bound at an unknown location.** Fix any admissible t in an odd low bin i, Nt=i+θ, 0<θ<1, taking p=1. Maximize the single value K₁(t), using the same global variables as Step 9. For each high bin and residue use two auxiliary variables for the integrals on its first and last θ portions in bin units. Each lies between max(0,F+θ−1) and min(F,θ), with F the bin mean. No independence of these integrals is required.
Integrate (1) with Nh in (j,j+1) for j=N,…,2N−1, all four residues. Use P for j>N+i, L for j<N+i, and their union when j=N+i. Include h+2t only if possibly needed. With l=a'j+b'i and u=l+a' the image is (l+b'θ,u+b'θ), and the factor a' cancels the Jacobian. For b'=0 use whole bins. For b'=1 subtract the first θ portion at l and add it at u. For b'=−1 add the last θ portion at l−1 and subtract it at u−1. At the switching bin omit the addition since P operates only on the last 1−θ part and a'≥1. For b'=2 bound the entire image by (l,u+2). All these are upper bounds on total available hits. This gives pivot(i). Negating every residue preserves the inequalities and all previously imposed symmetric caps, so its conclusion holds also for p=3.

**Step 11. Directed distribution calculation.** For M=8192 compute upper bounds c[j]/M on D(j/M), and r[j]/M on sup_{0<z≤j/M}D(z)/z. Use 10³⁰ mass units starting at M. For each odd prime through 4096 move a rounded-up 1/p fraction of each bucket k to ⌊k(p−1)/p⌋, in increasing order. This is a stochastic lower bound on the truncated product by a common-uniform coupling at each prime. The destination is processed before the source.
For Y=∑_{p>4096} I_p/p, the sum ∑_{p>4096}1/p² is bounded by 1/(3·4090). Each block of six starting m=4097+6j contains at most two primes, and the bounds 2/((m−1)(m−7)) telescope. Convexity gives E[4^(4096Y)]≤exp(3·4096/(3·4090))<3. Thus Y>1/512 costs ≤3/65536. Otherwise Λ is at least 511/512 times the truncated product. Use the cumulative mass through ⌊512j/511⌋ with that tail error, also taking the upper bounds j/M and 2(j/M)². On each ((j−1)/M,j/M] divide the unrounded bound by (j−1)/M when positive, also using 1 and 2j/M, then take running maxima. Round upwards in units of 1/M.

**Step 12. Exact induction.** For a pointwise pivot cap proved outside a null set, written as k/M, add for both odd classes in that bin

    mean K ≤ k/M,    mean L ≤ c[k]/M,    M mean L ≤ r[k] mean K.

These follow pointwise from Steps 8 and 11 before averaging. Repeat with the updated global restrictions. Each entry of duals.json is [i,k,weights] for one such update, followed finally by [−1,cost,weights] for column A. To verify an objective e on a box 0≤x≤U subject to Rx≤b, each nonnegative weight vector w gives

    10¹⁰ e·x ≤ w·b + ∑ U_j (10¹⁰ e_j − (wR)_j)₊.

verify.py checks all weights, each directed threshold and the final objective with integers. The search solver is not required. There are 8,353 base rows and 316 initial columns. The 43 certificates with 7,843 positive weights give a≤15387/10¹⁰<1/100.

**Step 13. Collapse.** By Step 5, odd low marks are ≤64a/15. Hence low odd density divided by n is at most (1/4)·2(64a/15)² by Step 7. By Step 6 it is at least 2a/15. These inequalities force a=0. Then O=0. Step 5 for upper evens bounded away from n requires zero marks, which have zero limiting mass. Thus |B|=o(n) also, proving Step 2.

**Step 14. Actual sets.** For |V|≤n+o(n), with o(n) undoubled upper omissions, the high speeds beyond 2B cost at most |A|+o(n). Adding missing forced doubles and G can only reduce deficiencies. Hence the hypotheses on S and missed tests imply |V Δ [1,n]|=o(n). Either missed-index hypothesis holds if the strictly clear time measure tends to zero. For indexed tests see sprint2_mixed Step 5. For ordinary strict misses one must also account for times arbitrarily close to 2n or 3n in denominator. Discard orders within ηn of either endpoint, at cost O(ηn²+n). The rest have margin ≥η/(3n) above 1/n. Arcs of radius η/(20n²) stay clear and are disjoint by reduced-fraction separation. Let η↓0.

**Step 15. Exact sets below size n.** Under complete doubling with |V|<n, exact coverage includes all ordinary orders in (n,2n) with the chosen blocker convention. We use the proof of sprint2_high Steps 6–7 with this interval together with the doubles guaranteed by complete doubling. The interval by itself would allow [1,n−1]. Briefly, reserve 2y for each omission y>15n/16. With m remaining omissions there are u≤m−1 unreserved high speeds. For every remaining x use odd coprime q∈(n+x,2n), discarding q±x in (15n/8,2n]. The available length is at least n/16, spread over at most three intervals. For x≥n/2 neither deletion is needed, otherwise at most n/4 length is lost. Each remaining row needs an unreserved high hit, with multiplicity at most three because the first triple is ≤2n+x and the second exceeds 2n+x, and each of the three maps in a triple is injective for fixed x. Thus λ(x)≪u/n+n⁻¹ᐟ². The elementary bound λ(x)≥1/(1+log₂ n) absorbs the rounding error. The reciprocal second moment over integers up to n is bounded by the same Euler product as in Step 7 by expanding nonnegative divisor weights. Hence m(n/u)²=O(n), forcing u≫n, contradicting Step 14. The claimed uniform c follows by subsequences.
