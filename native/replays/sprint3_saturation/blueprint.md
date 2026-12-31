# Saturation, integral progressions and two simultaneous omissions

Sprint 3, written against commit fd415a45. Steps 1–13 are self-contained.
The first packing in Step 14 is Astra's council suggestion. Step 15 handles the opposite branch.
All labels are integers. The finite replay does not certify limiting arguments.

**Step 1 [setting].** For n≥3 let V⊆[1,H], S=[1,n]∖V, T=|V∩(n,H]|, b=#{odd y∈S:y>n/2}.
For reduced 0≤a<q, test P₁ at a/q through q=n, P₂ at a/q for n<q≤2n, and Sⱼ at (a+1/(jn))/q through n.
A row contains all v∈[1,H] with ‖vt‖<1/n. A miss means the row avoids V. Count indices, with test type included.
Let p measure the set of times on the unit circle where all distances are strictly >1/n. Use H≤3n unless specified.
Write D(κ)=#{q≤κn:q,2q∈S} for 3/8≤κ≤1/2. This counts only pairs internal to [1,n].

**Step 2 [principal conclusions, uses 3–16].** Assume n→∞ with |V|≤n+o(n), b=o(n) and o(n²) P₂ misses unless otherwise stated.
* For any fixed 3/8<κ≤1/2 with D(κ)=o(n), limsup |S|/n < c(κ)=3/4−2κ/3,
  with a positive gap depending only on κ. At κ=1/2 this gives the requested deficit from 5/12 with P₂ alone, even at H=3n.
* At H≤⌊9n/4⌋ the same holds uniformly for varying κ∈[3/8,1/2] if also o(n²) P₁ indices miss.
  Alternatively, o(n²) S₃ misses suffice in place of P₁. With S₃ and no doubling hypotheses at all, limsup |S|/n<1/2.
* In particular for H≤3n and D(1/2)=o(n), if |S|≥(5/12−o(1))n and P₂ has o(n²) misses, then b=Ω(n).
  The same follows assuming p=o(1) instead of few P₂ misses. This leaves the general smaller-|S| regime open.
* Steps 3–8 give restrictions even with no bound on |V| or doubling. Steps 14–16 give actual disjoint packings.

**Step 3 [two finite systems].** Choose (L,r,D)=(30,0,{1,3,4,5}) or (21,5,{1,3,7}).
Use labels X₀,…,X_{L−1}, Y₀,…,Y_{2L−2}. For d∈D, d≤k<L−d and gcd(k+r,d)=1 the edge is
    {X_{k−d}, X_k, X_{k+d}, Y_{2k−d}, Y_{2k}, Y_{2k+d}}.
The minimum numbers of labels meeting all edges are 13,8 respectively. With all Y deleted they are 13,9.
For both versions the maximum disjoint packing and fractional transversal number are exactly L/3.
Use d=1, k≡1 mod 3 for disjointness, or weight every X by 1/3.

**Step 4 [finite proof of 3].** The replay enumerates 71 and 35 edges and solves both versions exactly.
For uncovered set M and budget t, accept if M is empty, reject if greedily taking disjoint edges already gives >t.
Otherwise branch over every v on the first uncovered edge, removing all edges containing v and decreasing t by one.
Every solution must take at least one branch. Induction on t proves exactness. The verifier rejects cost minus one
and checks a witness at cost, using vertex numbers i for Xᵢ and L+j for Yⱼ. This finite search is part of the proof.

**Step 5 [embedding, uses 3–4].** Suppose x≥1, gcd(x,2L)=1 and dx∈S for every d∈D. Count starts J satisfying
    n<J<2n−(L−1)x,     J≡rx mod L,     gcd(J,x)=1.
Write N for their count and N' for the count also satisfying 2J>H. Put Xᵢ=J+ix, Yⱼ=2J+jx.
For each edge invert dx at P₂ order h=J+kx. Indeed each prime dividing d divides L, so gcd(h,dx)=1.
Only residues 0,±dx hit, even allowing equality, since n<h<2n. After dx only the edge remains, clipped to H,
since h−dx>n and 3h−dx>3n. Starts have disjoint labels. X<2n<Y, equality of X labels forces equal indices modulo L,
and equality of Y labels forces equal indices modulo 2L since starts differ by multiples of L and x is a unit modulo 2L.
Indices of tests are distinct within a fixed x and system. Recover dx<h by inversion and k from h mod L.

**Step 6 [finite price, uses 5].** Define W₃₀(x)=13N and W₂₁(x)=8N+N'. Clipping cannot lower the price.
Adjoin one formal label per missed row to cover its original edge. Thus at least (W_L(x)−T)₊ tests are strictly clear.
Over any set of qualifying x for one system, at least M=Σₓ(W_L(x)−T)₊/|D| distinct such fractions occur
because the recovered dx gives at most |D| choices. With h=2n−q each has margin ≥h/(nq)≥h/(2n²).
Open arcs of radius h/(12n³) remain strictly clear and are disjoint by reduced-fraction spacing ≥1/(4n²).
At most 2n fractions per h give Σ h≥M²/(4n), so p≥M²/(24n⁴). More generally p=o(1) implies o(n²)
missed P₂ indices by the same estimate for all misses at q<2n, discarding q=2n.

**Step 7 [small-scale consequence, uses 6].** For x≤n/2000 with λ=φ(x)/x≥999/1000, x is a unit modulo 2L.
Inclusion-exclusion gives N≥(n−(L−1)x)λ/L−O(√n) and at H≤⌊9n/4⌋ also
N'≥(7n/8−(L−1)x)λ/L−O(√n), since x has at most 2√n divisors. Hence
    W₃₀/n ≥ (13/30)(1−29/2000)·999/1000−o(1) > 5/12,
    W₂₁/n ≥ (8+7/8−180/2000)·999/21000−o(1) > 5/12   (H≤⌊9n/4⌋).
Assume T≤(5/12+o(1))n and o(n²) P₂ misses. Outside o(n) such x some member of {x,3x,4x,5x} is selected.
At H≤⌊9n/4⌋ some member of {x,3x,7x} is also selected. For exact covers these hold for every such x eventually.
For approximate covers at this latter height, every fixed 0<ε≤1 has Ω_ε(n) selected odd labels ≤εn.
Take x≤min(ε/7,1/2000)n in the second assertion, using Step 8 and multiplicity at most three.

**Step 8 [sieve].** In each fixed positive-length scaled interval within (0,1), in either odd class modulo four,
a positive proportion has φ(x)/x>1−η for every fixed η>0. Exclude divisors among odd primes ≤P.
The remaining progression union has positive density by CRT. Its limiting mean of Σ_{p|x,p>P}1/p is
Σ_{p>P}1/p²≤1/P by CRT at every fixed prime and counting multiples for the summable tail.
Choose P>2/η and use Markov and 1−φ(x)/x≤Σ_{p|x}1/p. In particular one can approach any fixed endpoint
from a fixed side with ratio tending to one after deleting o(n) labels, by diagonalization.

**Step 9 [chains].** Delete upper odd holes and at most D(κ) other holes so no remaining pair q,2q with q≤κn occurs.
On each odd-root chain through 2κn with root ≤n/2, consecutive pairing bounds omissions by the ceiling of half its length.
Equality on a chain of odd length forces exactly the even-indexed positions starting at the root. Among these positions,
odd roots give n/4+O(1), positive even exponents give Σ_{j≥1} 2κn/(2·4ʲ)+O(log n)=κn/3+O(log n)
by summing the floors through nonempty levels. Above 2κn all evens are available, giving (1−2κ)n/2+O(1).
Thus |S|≤c(κ)n+b+D(κ)+O(log n). Near equality with b+D(κ)=o(n) loses only o(n) chains and o(n) available evens.
The counting ceiling is attained up to rounding by taking the indicated positions and all these evens.

**Step 10 [full prefix, uses 7–9].** Suppose κ=1/2 and |S|/n→5/12, hence T≤(5/12+o(1))n.
Take odd x with x/n∈4⁻⁴(1/24,1/20) and λ≥999/1000. These give Ω(n) candidates, all ≤n/2000.
The chains rooted at x,3x,5x have lengths 13,11,11 through n. All three reach capacity except for o(n) choices of x
(each damaged chain excludes at most three candidates). Therefore x,3x,4x,5x are all holes, contradicting Step 7.

**Step 11 [shorter prefix, uses 8–9].** Suppose κ<1/2 fixed and |S|/n→c(κ). Almost every odd x in (κn,n/2]
and its double are holes, by single-position chains and the excess evens above 2κn.
Take such x approaching n/2 in scaled units with φ(x)/x→1. In either specified odd class mod 4 one can also demand
o(n) P₂ misses at coprime q∈(2n−x,2n) with inverse x. Indeed a missed index recovers x, so Markov discards o(n) labels.
These φ(x)−O(1) rows after x have disjoint high parts q−x,q,q+x,2q−x clipped at H.
The first three ranges are disjoint and ≤2n+x, while 2q−x>4n−3x≥2n+x. Thus T≥n/2−o(n), impossible for κ>3/8.

**Step 12 [endpoint, uses 8–11].** Let κ=3/8 and H≤⌊9n/4⌋. Here T≤n/2+o(n).
Almost all odd roots u with 3n/128<u≤n/32 attain capacity on five-position chains through 3n/4.
Thus z=4u is missing for almost all these u. Choose one with φ(u)/u→1 and o(n) missed P₂ trials as in Step 11.
Invert z at odd coprime q∈(5n/4,11n/8). There are ≫n such orders, and 2q−z>H. Only q,q±z remain,
all odd in (n,3n/2), with reuse ≤3. Hence Ω(n) odd speeds must be selected there.
With few P₁ misses almost every even y∈(3n/4,n] has 2y selected because y is almost always missing and has no higher multiple.
Indeed Σ_{y≤n}y/φ(y)=O(n) by squarefree expansion with product ∏_p(1+1/(p(p−1))), so Ω(n) failures lose Ω(n²) indices.
Thus almost all multiples of four in (3n/2,2n] are selected. Step 11 spends the entire T up to o(n), hence only o(n)
trials there can have two selected labels. For each odd residue of v∈(2n−2x,3n/2) choose x in the opposite class mod 4; the strip (n,2n−2x] holds only o(n) labels since x/n→1/2.
Then q=v+x is a selected multiple of four in the terminal range and coprime to x apart from o(n) choices.
This excludes all but o(n) such v, a contradiction.

**Step 13 [third shifts, uses 8–12].** At S₃ of order q the only possibilities are q,2q and v>3(n−q) with av≡−1 mod q,
by |v/3−in|<q and av≡−i mod q. If q≤(3/8−ε)n, the interval (⌊9n/4⌋−q,3(n−q)] has length ≥2εn.
Its last min(q,⌊2εn⌋) integers give distinct residues with no eligible lift. For Ω(n) such missing pairs, Ω(n) orders
have q and φ(q) both Ω(n) by Step 12, so inclusion-exclusion gives Ω(n²) misses. Send ε↓0 to obtain D(3/8)=o(n).
At saturation choose x as in Step 11 with o(n) missed S₃ tests at order x too, again by Markov.
Since x,2x are holes, φ(x)−o(n)=n/2−o(n) distinct selected speeds exceed 3(n−x)≥3n/2, contradicting Step 12's z trials.
This proves Step 2 also without P₁. For uniformity take κ_n→κ, changing D by o(n). A vanishing gap
would give equality on that subsequence. For fixed κ the same diagonal argument gives a gap independent of the sequence.

**Step 14 [two odd holes].** Now H=⌊9n/4⌋. Suppose odd holes x/n→1/4, y/n→3/8 with both totient ratios tending to one.
For each line trim o(n) at both ends dominating the deviations by a factor ten. Keep parameters coprime to the indicated hole.
Use S₁ at q=h−x with ax≡−1 for 1<h/n<5/4. After x only h,h+x,2h remain, clipped at H.
Indeed |v−in|<q and v≡ix mod q require i=1,2,3. The first two bands give x,h then h+x,2h.
In band three h+2x≤3n−q and 2h+x>H. The same list holds for non-strict blockers at ordinary order 2h+x∈(H,3n)
inverting h, by residues 0,±h,±2h. Also use P₂ at even q/n∈(7/4,2) inverting x and odd q/n∈(15/8,2) inverting y.
Their remaining lists are q−x,q,q+x and q−y,q respectively. In eighths of n write Jᵢ=(i,i+1)n/8.
The first family uses J₈ through J₁₁ and even doubles above 2n. Ordinary lower labels lie in J₁₂,J₁₃ with opposite
parities across families. Centers separate by parity in J₁₄,J₁₅. The extra q+x labels above 2n are odd. Hence all high
parts are disjoint, with (1/4+1/8+1/16−o(1))n rows. Boundaries between adjacent bins may be included in their union.

**Step 15 [odd and even holes, uses 14].** Replace y by an even hole z/n→3/4 with ∏_{odd primes p|z}(1−1/p)→1.
Trim as before. Use S₁ with h in J₉, then P₂ inverse x at the next three sets of orders and inverse z at the last.
The disjoint high parts lie in the indicated bins, with e,o marking parity.

    S₁ J₉             9,11
    P₂ J₁₀ odd        8e,10o,12e
    P₂ J₁₄ even       12o,14e,16o
    P₂ J₁₅ both       13,15,17
    P₂ J₁₄ odd        8o,14o

Here 2h>H on the first line, 2q minus the hole exceeds H on the others, and q+z>H on the last.
Each image is injective on its line. This gives (2+1+1+2+1)n/16−o(n) rows by inclusion-exclusion.

**Step 16 [scope of packings, uses 8–9,14–15].** Either pair gives 7n/16−o(n) rows with disjoint high parts.
For few indexed misses require additionally o(n) misses per chosen hole. This holds outside o(n) exceptional labels
by Markov since ordinary indices recover the pivot, and the shifted index recovers x uniquely in (n−q,n].
Under full-prefix saturation, the three-position chains rooted in (n/8,n/4] already supply x near n/4
and z=4u near 3n/4 from odd u near 3n/16 by Step 8. Either y or 2y missing near 3n/8 also suffices with x
when the totient and miss conditions hold. With no internal pairs, deleting rows meeting forced doubles of upper holes
costs at most their count, so at saturation the residual packing exceeds |S∩[1,n/2]| by at least n/48−o(n).

**Step 17 [sharp endpoint control].** For n=4ʲ+7, j≥2, select the odd labels in (n/2,2n) and the labels through 3n/4
whose 2-adic valuation is odd. Counts are 3·4^{j−1}+5 and 4^{j−1}+1. Through 3·4^{j−1} the latter count is 4^{j−1}
by the recursion f(4m)=m+f(m), f(3)=1, and among the next five only the second qualifies.
Then |V|=n−1, b=D(3/8)=0 and |S|/n→1/2. All P₂ and S₁ tests hit. For odd P₂ order use q itself.
For even order one inverse representative ±a⁻¹ is odd and >n/2. For S₁ let n−q<x≤n satisfy ax≡−1 mod q.
Use x if odd and >n/2. Otherwise x<n and h=x+q hits if odd. If h is even, coprimality forces x odd ≤n/2,
so h+x is odd, >n/2 and ≤2n, and |h+x−2n|<q. This example fails P₁ at even orders above 3n/4.
