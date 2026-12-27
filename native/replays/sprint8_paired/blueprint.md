# Equality for any number of paired accelerations

1. **Statement [THM_S8_PAIRED_GAPS].** Let n≥3, g≥1 be integers. Delete any collection of distinct gq_i from g[1,n−1] and insert gk_i q_i with integers k_i≥2. Write d_i=n−q_i in increasing order, B_i=k_i d_i. Assume

       B_i<n,           B_i+B_j≤n  whenever i≠j.                        (A)

   This includes arbitrarily many unequal factors with every 2B_i<n. No common divisibility condition on the holes is needed. Then L(V)=max_t min_{v∈V} ‖vt‖≥1/n, with equality if and only if for every i

       there is no integer F∈[d_i,B_i) coprime to q_i.                    (G)

   At equality the retained indices satisfy condition (*) of THM_W20A_TOP_ACCELERATION for all holes. This is a classification for already paired replacements under (A). It does not supply the pairing for arbitrary insertions. The two-edit pairing proof is in outliers. The archived matching result at small edit density records an earlier asymptotic classification. No priority claim is made.

2. **Baseline and sufficiency.** Scale out g. Every q_i>n/2, and each new speed k_i n−B_i is strictly between (k_i−1)n and k_i n. Thus the speeds are distinct, outside the original grid for insertions, and nonzero mod n. Time 1/n gives the lower bound. Under (G) every hole is even, since a power of two lies in [d_i,2d_i). Every unit residue at q_i has its representative in [d_i,n) retained, and at least B_i. This proves (*).

   If t were strict-clear, among the first n multiples including zero find a gap ≤1/n, take the least positive hitting index, and reflect as needed to obtain t=(U+x/n)/q_i modulo one, with gcd(U,q_i)=1 and 0≤x≤1. The index is a hole since every retained speed clears. Its replacement forces x>1/k_i. The retained representative F of −1/U has Fx>d_i and Fx<n. It therefore hits, a contradiction.

3. **Only an endpoint is needed.** Suppose L=1/n and i is the first failed gap. Put D=d_i, q=q_i. For **each** unit F∈[D,B_i) choose U with UF≡−1 mod q. On the open interval

       t=(U+x/n)/q,           1/k_i<x<D/F

   every original index except q is strict-clear. Indeed a hit w needs |wx−ne|≤q with integer e and w≡eF mod q. Only e=0,1 are possible for 1≤w<n. The former requires q and the latter gives w≤F because F+q≥n, so wx<D. The own replacement clears since 1<k_i x<k_i≤n−1. By finiteness some other insertion k_j q_j covers points arbitrarily close to the right endpoint and hence the endpoint itself. With no other insertion this already rules out a failed gap. The argument permits a change of blocker anywhere inside the interval.

4. **Endpoint divisibility.** Write eF=k_j(q_j−q)+m q for that insertion, where e≥0 since the displacement is positive and q<n. Its endpoint hit is precisely

       |k_j d_j−mn|≤F.

   Since B_j+F<n, necessarily m=0. Thus j<i, 0<e<k_j and F≥B_j. Put Δ=q_j−q=D−d_j. Then

       eF=k_j Δ,        H=F/gcd(F,k_j) divides Δ,        H≥B_j.          (1)

   Indeed H is coprime to q and thus to q_j, and H≥d_j. Apply the already established (G) for j. Also gcd(q_j,q) divides e and is <k_j.

5. **A minimum over all endpoint blockers.** Each j<i has d_j≥2 and every prime ≤k_j divides q_j, by taking its least power ≥d_j in (G). In particular all these q_j are even. A failed unit F=1 is impossible by (1). If q were odd, take a power of two in [D,2D). Since Δ is odd, (1) gives F|k_j, contrary to F≥k_j d_j. Thus q is even.

   Let p be the least prime not dividing q. In (1), F cannot be coprime to k_j since F>Δ. Hence p≤k_j for every endpoint blocker. Fix one blocker j minimizing B_j over all units F in this failed gap and all endpoint hits by other insertions. Write

       K=k_j,       d=d_j,        A=Kd,        b=gcd(q_j,q).

   We have b even, 2≤b<K, p is also the least prime not dividing b, and D>A since Δ≥H≥A. For **every** failed unit F and any of its endpoint blockers l, p divides q_l, so p does not divide q_l−q. Thus the entire p-part of F divides k_l. By (1),

       F=p^a v with a≥0  implies  v≥B_l≥A.                             (2)

   It suffices to produce a unit v<A and a nonnegative a with D≤p^a v<2D.

6. **Producing small units.** Any v≤K coprime to b is coprime to q. Also any prime power v∈[d,A) coprime to b is coprime to q, since its prime divides q_j by (G). For a finite set of available v<A, consider all their products with nonnegative powers of p. If the values obtained by scaling each v to [A,pA) have successive ratios <2, including the wrap ratio p times the least divided by the largest, then (2) fails. Indeed each v already supplies its predecessor one power below, and the scaled pattern repeats indefinitely. This covers every D>A. The cyclic ratio check is independent of the choice of normalizing interval [T,pT) by translating the logarithms modulo log p.

7. **Ordinary b.** Except for b=2,6 we can use just the integers v≤b+1 coprime to b. Let w count the distinct primes of b. When φ(b)>2p·2^w there is such a v in every half-open interval [X,2X) with b/(2p)≤X<b/2, by inclusion-exclusion with error at most 2^w. For any D>A choose a≥0 with X=D/p^a in that range. Then v gives the contradiction directly.

   Only a finite check remains. For w≥9 one has b>8(w+1)²4^w by the product of the first nine primes and induction, since each additional prime is ≥29. We have b/φ(b)≤w+1. Counting integers coprime to b in [2,p) gives p≤2+(w+1)2^w. These imply the strict totient inequality above. For w≤8 one has p≤23, so the inequality holds for b>2·23·256·9. The verifier enumerates the remaining b with φ(b)≤2p·2^w, normalizes all v≤b+1 coprime to b to [b+1,p(b+1)) and checks all cyclic ratios. Of 82 even cases only 2 and 6 fail.

8. **The exception b=2.** Here p=3 and K≥3. For 2≤d≤16 use all odd prime powers in [d,3d), which pass the cyclic test with multiplier 3 in the verifier. For d≥17 at least one of 5,7 divides q_j. Otherwise all the numbers in the successive triples

       (25,35,49)·5^a,     a=0,1,2,…

   would be units there. Their increasing list starts below 3d with successive ratios <3 including 125/49, contradicting (G). If 5 divides q_j use v=1,5. If 7 divides q_j use v=1,7,49. These are all below A≥51, and are units modulo q since b=2. The cyclic ratios with multiplier 3 are below two, as seen by normalizing to [51,153). This uses the small-prime idea in the independent review of outliers, with a finite initial check.

9. **The exception b=6.** Here p=5 and K≥7. For d≥50 take v=1,7,49,343, all units since 7|q_j and 7∤b. They are below A and their ratios after scaling by powers of 5 are bounded by max(7/5,625/343)<2. For 2≤d<50 the primes in [d,7d) above 3 pass the same cyclic test in the verifier. This exhausts all cases and proves Step 1.

10. **Application.** In particular the result applies after the pairing in outliers Step 8, or in local Step 7 for sufficiently large n. Combining with the latter, equality at n−1 speeds of bounded height and sufficiently small distance from a grid can be decided by checking the individual gaps (G) once the replacements are paired. There is no search over simultaneous phase values. If the local tests already give strict clearance, this pairing step is unnecessary.
