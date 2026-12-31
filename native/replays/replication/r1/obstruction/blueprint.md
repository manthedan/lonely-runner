# Translated congruences — two prime powers already suffice for failure

**1. Answer and conventions.** A row is one event [b,a] = {k = a mod b} for uniform k in Z/QZ, 1<b|Q. Its rank is the number of distinct primes in b.
P denotes avoidance. K is the minimum sum of 1/h for cylinders [h,t], 1<h|Q, such that **each whole row lies in one purchased cylinder**.
Containment means h|b and a=t mod h. We allow several rows per modulus. All families are finite. Positive avoidance in a sequence means a uniform positive lower bound.

* Even with odd Q, rank two, and vanishing fractions of first digits used at every prime, P can tend to one while K diverges (§§6–9). Rank one cannot do this.
* With one residue per modulus the first failing rank is three (§§4,10). Even rank two with any fixed power saving on multiplicities is safe in this direction.
* Bounded K alone does not force positive avoidance, even for distinct squarefree moduli (§5). A local slack hypothesis restores sufficiency.
* Allowing a specific kind of subdivision gives a cost J that is necessary at every fixed rank and sufficient under slack (§§2–3). The distinction between J and K is essential.

**2. A cost with subdivision.** Write L_p for the full power of p in Q. A leaf at p is a residue modulo L_p.
Subdivide each row into all completions to leaves on exactly its prime support. Thus [b,a] becomes the rows [B,t] with B the product of those L_p and t=a mod b.
Define J by covering each completed row with one nonempty subset of its leaf labels, priced at the product of 1/L_p over that subset.
No foreign coordinate can be used. Refining a purchased cylinder on its own primes preserves its cost, so J≤K.
Let u_p be the fraction of leaves at p used in at least one completed row involving p. For rank at most r≥1 and R=2^r−1,

    P ≤ exp(−J/(2R²)).    If all u_p ≤ 1−δ, 0<δ<1, then P ≥ exp(−c J),  c=−log(δ)/(1−δ).

The second inequality needs no rank assumption. To prove it, at each used prime preselect a uniform used leaf, and independently activate it with probability u_p.
On inactivity draw uniformly from unused leaves. All choices across primes are independent. Conditional on the preselection, every useful purchased cylinder is either impossible or requires a subset of activations.
Its conditional probability y is at most 1−δ. Avoiding all purchases implies avoiding all rows. Decreasing events in independent bits are positively associated
(for one bit use the covariance formula, then condition on one bit at a time). Thus conditional avoidance is at least ∏(1−y)≥exp(−c Σy) by concavity of log.
Average and use Jensen, since the expected sum is J. The slope is attained by rank-one gates using fraction 1−δ when realizable.

**3. Upper bound in §2.** At each prime replace the single uniform leaf by independent marks on all its leaves, each with probability 1/L_p.
Given other coordinates, absent an already forced hit, a set of m leaves can finish some row. Avoidance changes from 1−m/L_p to (1−1/L_p)^m, hence can only increase.
For a completed row E (a set of labels) give each nonempty subset S capacity π(S)=∏_{p in S}1/L_p, shared across rows.
Traverse rows, giving E weight w_E equal to the smallest residual capacity among these subsets, debiting every one of them by w_E.
Exhausted subsets cover, hence J≤Rμ with μ=Σw_E. Thin each row independently with private success probability w_E/(Rπ(E))≤1.
Its thinned hit A_E has probability w_E/R. For distinct E,F sharing S=E∩F nonempty, joint probability is w_E w_F/(R²π(S)).
For fixed E and S the F weights sum to at most π(S). There are at most R choices of S, so the unordered sum of shared-pair probabilities is at most μ/(2R).
Order the hits. For hit A_i let B exclude earlier hits disjoint in labels and D exclude other earlier hits.
Then Pr(A_i|B,D)≥Pr(A_i and D|B)≥Pr(A_i)−Σ_j Pr(A_i and A_j), summing over the earlier neighbors.
Indeed A_i is independent of B, and positive association gives nonpositive covariance of an increasing pair hit with decreasing B.
Multiplying conditional absence bounds and using 1−x≤exp(−x) gives at most exp(−μ/(2R)); a zero conditioning probability is immediate. This proves §2.

**4. When subdivision cannot help much.** Suppose for each nonempty prime set S the vectors of exponents on S of rows involving all of S
can be partitioned into at most w coordinatewise chains. Then K≤w R J.
Group optimal leaf purchases by their exact support S. Denote the union of the disjoint cylinders within each group by C_S. Every row has some S within its support
for which C_S occupies at least 1/R of its projection to S, by conditioning on that row and using the union bound.
Assign the row there. Within a chain its projected cylinders are nested or disjoint. Buy the maximal ones, costing at most R Pr(C_S) per chain. Sum.
In particular one arbitrarily deep prime per row and all other exponents ≤L (fixed L≥1) give w≤r L^(r−1), by fixing which prime can be deep and all other levels.
At rank one, exactly K=Σu_p and P=∏(1−u_p)≤exp(−K), by taking maximal rows separately at each prime.
At rank two, allow at most C b^(1−ε) rows per modulus for any fixed ε>0. Choose L with ε(L+1)>1.
Buy all rows with two exponents >L individually for total cost at most C(Σ_p Σ_{a>L}p^(−aε))²<∞. Apply the chain bound and §2 to the rest.
With at most M residues modulo p² among rows divisible by p² for each p, buying those projections costs ≤M Σ_p p^(−2).
Thus bounded rank only on squarefree rows suffices in this last case. One common center supplies M=1 and u_p≤1/p simultaneously.

**5. Sufficiency obstructions.** P≥1−K is sharp up to K=1 by disjoint residues at one prime. Taking p−1 residues gives P=1/p.
Even with distinct moduli and P strictly positive in each instance, take for each s=0,1,2 a disjoint batch of fresh primes ℓ>3 with Σ1/ℓ≥t≥1.
For each ℓ in batch s forbid k=s mod 3 and k=0 mod ℓ jointly. Conditional on k mod 3, survival is the corresponding product ∏(1−1/ℓ), so 0<P≤exp(−t).
K=1 exactly. For each s buy [3,s] or pay at least Σ1/(3ℓ) for that batch, since no other cylinder can cover two of its rows or cross batches.
These rows use just three global centers by CRT. Full use of the three first digits defeats slack even though all large primes use a single digit.

**6. The two-prime block.** Fix d≥1, n=2^d. For distinct odd primes p<q use local modulus (pq)^(n+1).
Read digits from least significant. At each prime l require digit one to be in [0, floor(√l)−1], leave digit two free. The two first-digit restrictions together have probability θ=⌊√p⌋⌊√q⌋/(pq).
Read the next n−1 digits at p as X_1,...,X_{n−1}, and at q in reverse order as Y_{n−1},...,Y_1. Convert each digit to its parity, declaring digit l−1 invalid.
Put c_j=2^(v₂(j)), the lowest set bit of j, viewed as a basis bit in d dimensions. At cut i=0,...,n−1 select X_j for j≤i and Y_j otherwise.
Require all selected digits valid and the XOR of c_j times the corresponding bits to be zero. Include every resulting residue modulo
b_i=p^(2+i) q^(n+1−i) as a separate row. Conditional on validity the selected bits are independent fair bits.
Each shape has mass θ(1−1/p)^i(1−1/q)^(n−1−i)/n, since the columns span all d bits.

**7. Exact minimum.** Give each row weight its own probability. A contiguous gap of m columns has at least ⌈log₂(m+1)⌉ distinct bits.
Indeed a block with k distinct levels has length ≤2^k−1 by splitting at its unique maximum valuation (two maxima would enclose a larger one).
Fix a cylinder modulo p^u q^v. It fixes active prefix and suffix lengths a=max(u−2,0), b=max(v−2,0).
Contained rows must have a≤i≤n−1−b. If nonempty there are m+1 cuts with m=n−1−a−b. At each cut, conditional on the cylinder,
the m free selected bits, given validity, force any target XOR with probability at most 1/(m+1) by the gap bound. Tag or validity requirements only lower this.
Thus all rows contained in the cylinder have total weight at most its price. Every cover costs at least the sum of weights, attained by buying rows individually.
Consequently θ/2≤K≤θ for p≥4n. Here J equals hit probability exactly, since all completed rows specify both full leaves and one can buy their union pointwise.

**8. Rare hits.** Fill any invalid digits with independent fair bits. Conditional on tags a true hit implies a hit of this fair sweep.
Write U_d for the probability of ever seeing zero in the fair sweep. Its initial XOR is uniform and independent of all increments c_j(X_j XOR Y_j),
since the bit differences are independent of Y. Every intermediate state is likewise uniform independent of the entire increment vector.
Split at step n/2. The high bit is constant on each half, with independent fair values. The lower bits agree across that step.
Conditional on those shared lower bits, the left walk read backwards and the right walk forwards are independent lower-dimensional walks from that same state
because c_{n/2−j}=c_{n/2+j}=c_j for 1≤j<n/2. If f is their conditional lower-bit hit probability, each half hits independently with probability f/2.
Thus U_0=1 and U_d=E[f−f²/4]≤U_{d−1}−U_{d−1}²/4≤4/(d+4), the last bound by taking reciprocals inductively.
Conversely the number of zero visits has mean one and second moment ≤1+2Σ_{m=1}^{n−1}1/(m+1)≤1+2d by §7 applied to increments. Hence U_d≥1/(1+2d).
All digits valid has probability ≥1/2 for p≥4n, independent of filled bits. Thus θ U_d/2≤J≤θ U_d, giving a gap of order d.

**9. Amplification and multiplicities.** Pair consecutive fresh odd primes, keeping q≤2p. The retained Σ1/p diverges.
Indeed prime reciprocals diverge since bounded sums would bound ∏_{p≤x}(1−1/p)^(−1) by exp(2Σ1/p), contradicting its harmonic partial sum lower bound.
The first primes of pairs carry at least half the mass, and discarded first primes grow geometrically. Hence Σθ diverges since θ≥1/(8p) on retained pairs.
For integer t≥2 set d=t², take p≥4n and enough disjoint pairs for t≤Σθ≤t+1. Use Q the product of block moduli.
No nontrivial cylinder contains rows from two blocks, so K≥t/2, while 1−P≤4(t+1)/(d+4) tends to zero. All u_p tend uniformly to zero.
This works even with a prescribed multiplicity cap f(b) eventually ≥b^(1−ε) for every ε>0. For fixed d start sufficiently far out,
since each shape has ≤θ b≤b/p≤b^(1−1/(2(n+3))) rows by q≤2p and b≤p^(2(n+3)).

**10. Distinct moduli.** Refine each original row [b,a] of §9 into rows requiring that row and k=0 mod ℓ, one per fresh odd prime in its own private batch of reciprocal sum H≥1.
Enlarge Q accordingly. Moduli are distinct of rank three. Hits only decrease. Split the old weight 1/b as 1/(bℓ H).
Any cylinder involving a fresh prime can contain only its unique new row and has sufficient price. Every other cylinder inherits the old capacity test.
Thus K is unchanged by §7 and the old cover. This proves the rank threshold with one row per modulus.

**11. Actual speeds, pointwise only.** For any nonempty odd-modulus family take Q the lcm of row moduli and m the number of distinct rows.
Take N a multiple of 2Q with N>8Q and N>m+6, as large as desired. Use QW for W=({1,...,N−m−1} minus {2}) union {N−1}.
For each [b,a] put g=gcd(2a+1,b). Choose a unit 1≤c<b solving c(2a+1)=−g mod b.
After division by g the coefficient is a unit modulo b/g. Lift the solution avoiding zero at primes of b absent from b/g by CRT.
Add speed QA/b with A=3Ng+2c. These reduced fractions are distinct since A determines g and c by 0<2c<3N, then b,c,g determine a uniquely, and no denominator is one.
The N−1 moving speeds have gcd one since W contains 1 and each full prime power of Q occurs in some denominator.
At x=1/2+1/(3N), all W clear strictly at radius 1/N (even labels ≥4, odd labels at distance >1/6).
For t=(k+x)/Q, A(k+x) modulo b is c(2k+1)+g+2c/(3N); the error is <2b/(3N). Hence ‖(QA/b)t‖≤1/N exactly on [b,a].
Reflection gives the other base point with k replaced by −1−k. For an explicit margin, perturb x by at most 1/(20N²). Since A≤(3N+2)b the combined error remains <b/N, and W still clears by the same estimates with N|x−1/2| between 1/4 and 2/5.
For §§9–10 all g=1 by the first-digit tags and fresh zero residues, so 3N<A<3N+2b. These numerators lie outside the small-numerator filter of Copies §8.
No uniform interval length, relative-length counterexample, global lonely time, or assertion about first failures follows.

**12. Dependencies and controls.** Self-contained elementary arguments. The shared-capacity and thinning argument adapts Copies.typ §§4–5. The exterior W comes from Atlas12/read/chair/divisors/REPORT.md H2 (paths in RESEARCH.md).
No external theorem beyond elementary arithmetic and probability is invoked. The bundled verifier imports dist_to_int from the project's native/oracle.py.
It compares exact optima and probability laws on 512 subfamilies, verifies the sweep by counting paths and small words, checks all relevant cylinder capacities on three blocks,
checks two complete finite races at both base points, and tests private-prime weights and a two-batch parity variant of §5. The small blocks also test primes below the asymptotic cutoff.
