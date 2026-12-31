# Exact clear measure for every subset of a grid in O(n log n) arithmetic operations

**1. Scope.** Sprint 5. Computational consequence of [the exact strip identity](../replays/sprint5_strips/extremes.md) §3. Let n≥3, D⊆{1,…,n−1}, V=g({1,…,n−1}∖D), g a positive integer. Let p denote the circle measure of times t with ‖vt‖>1/n for all v in V. There is no sparsity assumption. The empty speed set has p=1. With no deletions the full grid has p=0. The dilation drops out by the change of variable t↦gt modulo one. Use comparison, addition, multiplication, remainder and exact integer division as arithmetic operations. The representation below needs O(n) stored integers of O(n log n) bits and O(n log n) operations. This is not a bit complexity bound.

**2. Precomputation.** Set T=lcm(1,…,n−1). Tabulate b_j=T/j and H_j=Σ_{a≤j} b_a with H₀=0. Use a smallest-prime-factor sieve. The signed divisors of q are the squarefree divisors m weighted by μ(m), including m=1. Enumerate these by adjoining each distinct prime in turn and negating signs. Over all q<n their count is at most Σ_{m<n}⌊(n−1)/m⌋=O(n log n). Trial division using the factor table takes O(log n) operations per q, and the temporary lists can be discarded. Even Euclidean division to form the lcm takes O(n log n) operations since the smaller operand is ≤n at every step.

**3. Single contributions.** For q∈D put d=n−q. The uncut payment in units of 1/T² for n²p is

    2n d b_q Σ_{m|q} μ(m) [ H_{⌊(n−1)/m⌋} − H_{⌊(d−1)/m⌋} ] / m.

Here division by m is inside the sum and exact since ma≤n−1 in every contributing term. This is inclusion-exclusion on F in [d,n). If v is the first retained multiple of q in [2q,n), subtract 2n T b_v φ(q). Indeed the zero cut is q/v and d>n/2, so d/F>1/2≥q/v throughout this complete residue interval. Otherwise there is no subtraction. Compute φ(q)=Σ_{m|q} μ(m)q/m, valid also at q=1. Searching the multiples directly costs O(n log n) in total.

**4. Pair contributions.** Process deleted q in increasing order. Insert deleted F in decreasing order once F>n−q, including them permanently thereafter. For each insertion add 1 and b_F to two counters at every squarefree divisor m of F. Summing the respective counters against μ(m) over m|q gives C and A, the count and sum of b_F over eligible F coprime to q. No self-pair can contribute since 2q>n implies q>1. Add

    n b_q (T C − d A).

Indeed this sums nT²(q+F−n)/(qF) on **ordered** pairs. Thus the result divided by n²T² is p, exactly. For F=n−q the pair term vanishes while the single sum includes its endpoint. Every label is inserted at most once and queried once. All intermediate integers are bounded in absolute value by a polynomial in n times T² and T≤(n−1)!. The program returns the two numerators and common denominator, avoiding any final gcd in the operation bound. Fraction formatting is optional.

**5. Checks and scope.** Compare with direct oracle integration, with the explicit double sum, and with the empty and full grid values. Inserted non-grid speeds are outside this computation. Use [the general enclosure](../replays/sprint5_strips/measure.py) in that setting.
