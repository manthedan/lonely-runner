# Strict clearance from the distribution of omissions

Second sprint. This is a strict-denominator variant of the proof in native/replays/sprint2_ranges/. It uses its analytic Steps 7–13, with a fresh finite check. It also gives a lower bound on time spent strictly clear.

**1. Statement.** For n≥3 let V be any n−1 distinct positive integers through H=⌊9n/4⌋. Let A be the missing integers in [1,n/2], B those in (n/2,n], and a=|A|, b=|B|. Write p for the measure on the unit circle where all distances ‖vt‖ exceed 1/n.
If a≥499b, there is a reduced fraction with denominator strictly between n and 3n at which **all distances exceed 1/n**. In particular this holds whenever V contains the entire upper half (n/2,n]. With J=a−499b≥0, there is a collection of M such fractions satisfying

    M ≥ max(1,J²/12000000),       p ≥ M²/(40 a n³).

In particular when B is empty, p≥(a/n)³/(40·12000000²). These event counts give explicit lower bounds without any threshold on n. The case a≥499b implies a≥1 since |V|<n. For the original finite test P,S₁,S₃ we also obtain an index clearing at least 1/n, using only P₂ or S₃.

**2. Strict orders.** For 1≤x≤n/2 and n+x<q<2n coprime to x, take t=x⁻¹/q with inverse modulo q. Its non-strict blockers ‖vt‖≤1/n are exactly x and the high part

    {q−x,q,q+x,2q−x,2q,2q+x} ∩ (n,H].

Use the larger of two families as in ranges/ Step 2, now with q<2n. The terminal family uses [2n−x,2n) and has size φ(x). The left endpoint can equal n+x only for n=2x, where x>1 divides this endpoint. Also 2q−x≥5n/2>H. The second family uses the largest class of ⌊q/x⌋ modulo three, requiring 2q−x>H for 4|x. Each family has disjoint high parts by the same collision calculation. Write p₋(x) for their larger size.

**3. Capacity.** Let D₋(t) be the largest size of a subset of [1,n/2] containing no x and 2x together and having p₋≤t throughout. For integral t≥0 and n≥160,

    500 D₋(t) < 499 (t+1).

For 160≤n<200000000 the 95 blocks in strict.cpp start at L=160 and end at U=min(199999999,L+⌊L/d⌋), with d=10 when L<5001 and d=5 otherwise. The next starts at U+1. Use ranges/ Step 5 with R(y) computed using L−1−y since the odd color interval has length n−1−y. Here we only use φ for even positions. On the odd-root chain up to N=⌊U/2⌋ assign price R to y and min(R,2^(i−1)φ(y)) to 2^i y for i≥1. These are lower bounds on prices at every n in the block, up to the actual chain endpoint. Extra positions may only increase capacity.
Below R, count every other eligible even position starting at 2y. At R add the root exactly when the full even prefix has even length, including zero. Thus record min(R,4^jφ(y)) whenever 2·4^j y≤N, and R for that extra root. Cumulative counts C(t) bound D₋(t). Check 500C(t)−499(t+1)<0 through N, sufficient since all records lie there. Arithmetic bounds are as in ranges/ Step 6. The verifier recompiles, checks coverage and compares the full transcript.
For n≥200000000 use ranges/ Steps 7–13 verbatim after changing the price. In Step 7, losing the endpoint costs at most one coprime order before division by three. The total error is ≤2^ω(x)/3≤√(4n/27)<√n/2, so z and both chain indicators are unchanged. Thus the same stronger bound applies when D₋(t)>0.

Consequently for every nonempty double-free subset of k low omissions there is a single x in it with p₋(x)≥⌊500k/499⌋. This is the floor since 500k<499(t+1) at its maximum price t.

**4. Small inputs.** At n=3,…,159 and k≥1, if D₋(k−1)<k then one omission supplies ≥k disjoint high parts. The verifier computes each chain maximum by searching its subsets in decreasing size. The only exceptions are ties at n=8, 24…32, 112…113, 144…147, respectively k=3,7,25,25. Here every candidate must attain each chain maximum. Over all 173 products of maximizing choices the verifier packs k rows from Step 2, allowing several distinct x. It checks each selected row by direct rational distance using native/oracle.py. In particular for any double-free set of k low omissions there are k disjoint high parts also in this range.

**5. Missing pairs.** Let d count x with x and 2x both in A. If d>0 and n≥5, for each such x use every integer Q in (H+2x,3n) coprime to x, again taking inverse numerator. Here 2n<Q<3n and Q−2x>H, so the only non-strict blockers are x,2x. These reduced fractions are distinct because the inverse label is recovered uniquely. Their count is at least d²/12.
Indeed L=3n−1−H−2x≥n/8 (direct for n=5,6,7), and L≥x except when n=4x. In the exception one may include 3n for counting because x>1 divides it. Thus complete blocks give at least nφ(x)/(16x) orders, since ⌊u⌋≥u/2 for u≥1. Also

    Σ_{x≤n/4} x/φ(x) ≤ (n/4)∏_p(1+1/(p(p−1))) < 3n/4

by positive squarefree expansion, 1+t≤exp(t), exp(1)<3 and Σ_{m≥2}1/(m(m−1))=1. Cauchy gives the count. For n=4 and d>0 the list is {3,4,v} with 5≤v≤9. Use 1/11 for v≤8 and 2/11 for v=9. For the original test, any such missing pair clears at least 1/n on S₃ of order x, using numerator 1 or 0 at x=1. A strict blocker there must be a multiple of x since x/n+H/(3n)≤1, and must be smaller than 3x.

**6. Many orders.** The number of selected labels above n is a+b−1. If d=0 Step 3 supplies ≥a+b disjoint high parts for n≥160 since a≥499b. For smaller n we have b=0 so Step 4 suffices. Thus at least one row is clear. Together with Step 5 this proves existence, and covers the numerical count when n<160.
For n≥160, if d≥J/1000 and d>0, Step 5 gives M≥J²/12000000. Otherwise remove one lower endpoint for each of the d pairs to make A double-free. Repeatedly use Step 3 and discard the chosen x. At stage j starting at zero there are at least a−d−j remaining. The number of clear orders at that x is at least

    ⌊500(a−d−j)/499⌋ − (a+b−1) ≥ (J−500d−500j)/499.

Use all j for which the right side is positive. Each has a remaining label. Inverse recovery makes their fractions distinct across stages. Summation dominates the integral of the positive part over j≥0, giving M≥(J−500d)²/(2·500·499)≥J²/1996000. When J=0 use the existence result.

**7. Measure.** Set h=2n−q or 3n−Q in the respective denominator bands, also h=1 in the n=4 exception. At each clear fraction the margin above 1/n is at least h/(3n²) by integer spacing. An arc of radius h/(20n³) stays strictly clear since H≤9n/4. These arcs are disjoint as distinct reduced fractions are separated on the circle by at least 1/(9n²). For a given h there are at most 2a fractions by the two denominator choices and the inverse label in A (the n=4 exception uses one). Hence Σh≥M²/(4a) by sorting, giving the stated measure. The argument uses an explicit collection, not all possible clear fractions.
