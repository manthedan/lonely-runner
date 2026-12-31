# Two left reflections force coprime excess
Companion to sprint5_dyadic and sprint5_dyadic_uniform (“the parents”), written against commit fd415a45.

**Step 1 [claim].** Let n→∞ and V⊆[1,⌊9n/4⌋] integral, |V|≤n+o(n), M=o(n²), liminf min_{g=1,2}|V Δ g[1,n]|/n>0. Here M counts misses in either ordinary or indexed tests as in the parent, and the indexed family need only include P₁,P₂,S₃. Let M_q count misses specifically at order q in the unshifted tests. Write V*(q)={v∈V:gcd(v,q)=1}, λ(q)=φ(q)/q for odd q.
There is an absolute δ>0 such that uniformly for missing odd q with (2−δ)n<q<2n,
    |V*(q)| ≥ (1+δ)nλ(q) − M_q − o(n).
When M=0 the error can be removed for all sufficiently large n. In particular, if limsup |V*(d)|/n≤φ(d)/d for all fixed odd squarefree d, **only o(n) odd labels in this whole interval can be absent**. Unlike the two-sided measure theorem THM_TOTAL_COPRIME, this proves saturation only on the left, for finite tests.

**Step 2 [uses THM_SPRINT5_UNIFORM_DETECTION].** Fix its absolute c, decreased to ≤1/8. Among odd labels v/n∈(2−c,2) with λ(v)>1−c at most M/(cn) are absent. Set b=c/16. All but o(n) integers h∈(bn,2bn) have h or 2h selected by the pure test of the parent dyadic Step 3. If M=0 this holds without exceptions for n large. Indeed the window (3n−3h,3n−2h) is above 9n/4 and contains a unit mod h for h≥3. Indeed its length is h and it omits at most one class, whereas 1 and −1 are distinct units. The condition h>bn implies h≥3 eventually.

**Step 3 [CRT count].** Take an odd q with q/n∈(2−c/4,2). Count even h∈(bn,2bn) coprime to q with λ(q−h),λ(q−2h)>1−c. Both reflected labels lie in the strip from Step 2. For a fixed large P, first avoid h≡q and h≡q/2 mod each odd prime p≤P not dividing q. The two excluded residues are distinct. At primes dividing q the coprime condition suffices. The count before the large-prime tests is
    H=(bn/2)λ(q) ∏_{2<p≤P, p∤q}(1−2/p) + O_P(2^ω(q)).
Here and below products over p are over primes. This follows by fixing the small residues and using inclusion-exclusion on divisors of q. For each p>P not dividing q, either single prohibited residue costs H/p+O_P(2^ω(q)) by the same calculation. Summing the two reciprocal losses gives at most 2H/P+O_P(2^ω(q) log n). Since 2^ω(q)=n^{o(1)} and λ(q)≥1/(1+log₂ q) by ordering the prime factors, choose P>8/c fixed. For large n at least H/2 remain with total reciprocal loss below c. Hence there are at least A n λ(q) such inputs for the absolute A=(b/8)∏_{2<p≤P}(1−2/p)>0.

**Step 4 [distinct duplicates].** Take δ=min(c/4,A/2) and q as in Step 1. For each unit 0<l<q/2 the labels congruent to ±l mod q give a disjoint list within V*(q). At most M_q of the φ(q)/2 lists are empty since q is missing and 2q exceeds height. For each h from Step 3 except at most 2M/(cn)+o(n) exceptions, both q−h and q−2h are selected and at least one of h,2h is selected. Thus the list of h or of 2h has an extra selected label. These choices for different h never collide since the two interval images (b,2b),(2b,4b) are disjoint and lie below q/(2n). Therefore
    |V*(q)|≥φ(q)/2−M_q+A n λ(q)−2M/(cn)−o(n),
which proves the bound. Both exceptional counts vanish when M=0.

**Step 5 [total-count consequence].** If a linear number of these odd q were absent, pass to a subsequence and keep a positive proportion with λ(q)≥η>0 by the bounded second moment of q/φ(q). Discard o(n) labels to have M_q=o(n) uniformly. Since Σ_{q≤2n} Σ_{p>P,p|q}1/p≤2n/P, a fixed sufficiently large P leaves a choice with tail loss <δη/4 for all large n. Take d the product of odd primes ≤P dividing q. Then φ(d)/d≤λ(q)+δη/4 and |V*(q)|≤|V*(d)|≤nφ(d)/d+o(n), uniformly since only finitely many d occur. This contradicts Step 1.

**Step 6 [scope].** The one-sided construction replaces the two opposite shifts of THM_TOTAL_COPRIME Step 5 by a double and two negative shifts. The coprime count hypothesis is needed only in Step 5. The included finite verifier checks the duplicate inequality on eight lists for every tested odd order in the indicated sample band, including non-coprime residue controls. The parent replays contain the global finite arithmetic.
