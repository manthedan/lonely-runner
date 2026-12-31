# Exact two-prime matching law and forced selection among small totient ratios

Second addendum to sprint3_centers, written against commit fd415a45. Steps 1–5 are an independent finite theorem. Steps 6–13 use
Steps 1–7 of sprint3_centers_residues, which rely on sprint3_centers.

**Step 1 [graph].** For distinct odd primes p,l take two copies of Z/p × Z/l.
Write the first coordinate vertically and the second horizontally. Fix nonempty
A⊆(Z/l)∖{0}, B⊆(Z/p)∖{0}. The neighbors of a source (i,j) are
    (i,j+a) for a∈A when i≠0,       (i+b,j) for b∈B when j≠0.
Both origins are isolated. Write κ(B) for the minimum positive number of elements of B,
with repetition, whose sum is zero modulo p. Define κ(A) similarly using l.

**Step 2 [exact law, uses 3–5].** The maximum matching has size pl−D, where
    D=1                    if |A|,|B|≥2,
    D=min(l,κ(B))          if |A|=1,
    D=min(p,κ(A))          if |B|=1.
The last two expressions agree for two singletons.

**Step 3 [two increments].** On Z/k for odd prime k, any two different nonzero increments can
be scaled by a unit to d,d+1 with 1≤d≤k−2. Then the nonzero labels can be partitioned into
two sets each of which, after adjoining zero, admits a permutation by the allowed increments.
Indeed take translation by d+1 on {0,…,k} modulo k+1. Project to Z/k, identifying 0,k.
Every arrow adds d+1 if it does not wrap, and d if it wraps, modulo k. From each copy of zero
follow the cycle up to the next occurrence of either copy. The two paths become cycles through
zero after projection, with disjoint interiors. Add any untouched cycles to one of the two parts.
Undo the scaling. No projected arrow is a loop.

**Step 4 [assembly].** When both sets contain two different increments, apply Step 3 to B and A
to split the nonzero first and second coordinates respectively into two colors each.
In every row i≠0 move horizontally on the columns of the same color as i together with column zero.
In every column j≠0 move vertically on the rows of color different from j together with row zero.
These are disjoint blocks covering the full nonzero array. Each uses a permutation from Step 3,
so we obtain all pl−1 edges.

**Step 5 [one increment].** Suppose A has one element, scaled to 1. Given any matching put
Sⱼ={i: the horizontal arrow (i,j)→(i,j+1) is missing}. Form vertices (i,j) with i∈Sⱼ.
Each used vertical arrow (i,j)→(i+b,j) gives a directed edge (i,j)→(i+b,j−1) among these vertices:
the source cannot send horizontally and the target cannot receive horizontally.
Each indegree and outdegree is at most one and edges strictly decrease j in representatives
0,…,l−1, since vertical motion requires j≠0. Thus these are paths including isolated vertices.
Their number is Σ|Sⱼ| minus the number of used vertical arrows, exactly pl minus the matching size.
Every (0,j) is present. Two on one path must differ in j by at least κ(B).
Hence (0,j), 0≤j<min(l,κ(B)), belong to distinct paths. Conversely taking all possible horizontal
arrows misses l sources. Alternatively take a shortest cycle through zero with increments B (its
partial sums cannot repeat before closing). Use this vertical cycle in every nonzero column and
horizontal translation on every row off the cycle. This misses κ(B) sources. Interchange the axes
for the other singleton case.

**Step 6 [application setting].** Use the hypotheses of centers Step 2 for V, including n→∞,
V⊆[1,⌊9n/4⌋], |V|≤n+o(n), o(n) missing upper odds in (n/2,n] and o(n) x≤n with x,2x absent.
Suppose there are o(n²) failures in P₂ and S₁ together, or the measure of times with every distance
strictly >1/n is o(1). The letters A,B in this addendum refer only to the finite graph.
Let P consist of the 21 primes 11 through 97. For any fixed positive-length subinterval I of
[16/25,67/100] and any r=0 or 2, consider the labels y/n∈I, y≡r mod 4, belonging to one of
    Eₚ={y: p|y and λₚ(y)=∏_{odd primes h|y,h≠p}(1−1/h) ≥9999/10000},     p∈P.
The groups are disjoint. Every label here has λ(y)≤96/97<.99, outside the parent single-hole criterion.

**Step 7 [conclusion, uses 8–13].** Among these labels the upper limiting fraction omitted from V is at most
    (13/120)/Σ_{p∈P}1/(p−1) < 1/6.
The denominator counts a positive density up to a fixed factor. The numerator is the sharp local
bound from two-group tests on just these labels. No sharpness for actual test covers is asserted.

**Step 8 [density calculation].** For a single p, in each choice of nonzero residue classes modulo
the other primes in P the labels of Eₚ are asymptotically equally distributed. Their combined count
in the prescribed interval and class r is
    (θ+o(1)) |I| n/(4(p−1)),
where θ>0 is independent of p. To see this, the odd-prime factors of a random label in such a
scaled interval and class r have the limiting finite-pattern law of independent bits with means 1/h
by CRT. For the product λ the neglected logarithmic factors beyond R have mean O_I(1/R), by
−log(1−1/h)≤2/h and counting multiples, both on the labels and under the independent law.
The infinite product is positive almost surely and has no atoms. Indeed products for any finite
prefix are distinct by the largest prime on which two patterns differ. Each prefix atom has mass
≤∏(1−1/h) over that prefix, tending to zero since the reciprocal product dominates the harmonic
sum over odd integers through the last prime. Condition on the independent tail to bound any atom.
This argument also works after fixing or excluding finitely many primes. Thus truncation and Markov
give convergence at the specified thresholds. Take θ=Pr(λ≥9999/10000), positive by excluding all
small primes and making the mean tail arbitrarily small. This event excludes every p∈P.
To require p instead, change its bit from absent to present, multiplying the probability by 1/(p−1).
Fixing the nonzero residues of the other primes just splits these counts uniformly by CRT.

**Step 9 [local tests].** Partition I into finitely many fixed positive-length intervals of diameter
smaller than the common permitted width in residues Step 6 for the finitely many moduli pl.
Within each interval let the available labels be omissions in our groups. After removing o(n) of them,
no two-group certificate of residues Step 6 can remain. Indeed take a maximal collection of certificates
with disjoint sets of labels. By residues Step 7 the number is o(n). Each uses at most pl labels,
uniformly bounded. Removing their union suffices. Rephrase the test for p,l with both groups present:
take A to be the negatives modulo l of available Eₚ labels, and B the negatives modulo p of available
Eₗ labels. By CRT the arrows of Step 1 are exactly the allowed q→q−y residue assignments. For Eₚ
the condition gcd(q,y,pl)=1 just means q is nonzero modulo p, and likewise for Eₗ.
Every assignment has tail factor at least .9999. A matching of size at least (100/101)pl suffices,
since (100/101)·.9999=.99. Hence D>pl/101.

**Step 10 [concentration].** Since pl≥143, Step 2 forces one of the shift sets to be a singleton.
Also if pl≥202, neither set can contain two opposite residues, since then D≤2 even with the other
set a singleton. Direct an edge p→l when the available Eₚ labels occupy just one residue modulo l,
breaking ties arbitrarily so each unordered pair has one direction. Write wₚ=1/(p−1).
Relative to the common scale θ times the interval length times n/4, the available count from Eₚ
is bounded up to o(1) by
    cₚ=wₚ ∏_{p→l}wₗ.
This follows from simultaneous restriction modulo all outgoing neighbors by Step 8.
For an incoming neighbor l with pl≥202 the bound may also be multiplied by 1/2 for that modulus.
All choices are finite so variation with n is harmless.

**Step 11 [sum].** For any induced tournament the sum of cₚ computed within it is ≤1/9.
Indeed, with no vertex of outdegree zero it is ≤Σ wₚ/10<1/10. If there is a sink p, its
contribution is ≤1/10 and all others acquire a factor wₚ≤1/10. Induct from the empty tournament.
Thus with no sink, or a sink p≥13, the sum is below 13/120, using (1+1/9)/12 in the latter case.
For sink 11 with a neighbor l≥19, the sink bound halves, giving at most (1/2+1/9)/10.
If its only neighbors are 13 and 17 and both are present, their product is ≥202. Both contributions
have the factor w₁₁, and each has a further factor at most 1/2 from their mutual constraint.
The sum is ≤(1+(1/12+1/16)/2)/10. With at most one of them present the sum is ≤(1+1/12)/10=13/120.

**Step 12 [sharpness of this relaxation].** Take every E₁₁ and one fixed nonzero class of E₁₃ modulo 11,
and no other group. The bound is attained asymptotically by Step 8. For their modulus 143 the matching
misses at least two labels by Step 2, so even unit weights give ≤141/143<.99. Hence the two-group
certificate test of Step 9 alone cannot yield a smaller numerator. Summing Step 11 over the partition
and restoring the o(n) discarded labels proves Step 7.

**Step 13 [checks].** The replay checks the exact weight sum, splitting construction and all nonempty
shift-set pairs at (3,5),(5,7),(3,11) against integer matchings with independently checked vertex
cover bounds. These finite checks supplement the proof for general primes.
