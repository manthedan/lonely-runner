# An omitted odd speed near one quarter forces a strictly clear time

Sprint 3, written against commit fd415a45. This is a sufficient condition for a restricted family. It allows many omissions in the upper half. It gives no assertion when the near-quarter interval contains no qualifying omission.

**Step 1. Statement.** For n≥3, H=⌊9n/4⌋ let V⊆[1,H] have at most n−1 distinct positive integers. Intervals of labels always contain only integers. Write S=[1,n]∖V, A=S∩[1,n/2], B=S∖A, U={y∈S:2y∉V}. Define

    d = #{odd y∈B} + #{y∈U: y odd and y≤n/2, or 4 divides y}.
    R = {odd x∈A: 499n≤2000x≤501n and φ(x)/x≥99/100},     r=|R|.

Suppose d≤n/1000 and r≥1. There are M≥rn/20000 distinct reduced fractions of denominators in (n,3n) with every ‖vt‖>1/n. Disjoint arcs around these M times give measure at least M²/(40rn³) of strictly clear times on the unit circle. Also at least M indices of the original tests clear at ≥1/n, using only P2 (reduced a/q with n<q<2n) and S1 (times (a+1/n)/q with 0≤a<q≤n, gcd(a,q)=1).

In particular, with complete doubling (every y≤n has y or 2y in V) it suffices to have at most n/1000 odd omissions in (n/2,n] and a single qualifying omission x. When n=4, the assumptions force 2,3 and either 4 or 8 selected. Take t=1/6 in both cases. Its nearest distance is 1/3, and Step 8 applies. Below assume n>4.

**Step 2. Budget.** Set Z=V∩(n,H] with all multiples of eight in (n,2n] removed, and

    C(n)=Σ_{j≥0} #{odd m≥1: 4^j m≤n/2}.

Then |Z|≤C(n)+d−1. Indeed |V∩(n,H]|≤|A|+|B|−1. Every missing multiple of four in B except those in U costs a distinct discarded double. This leaves to bound |A|+#(B∩(2+4ℤ)). The odd y≤n/2 and all their doubles contribute at most one per pair plus an error for each y∈U. Remaining labels are multiples of four through n/2. Partition them into disjoint adjacent pairs 4^j m,2·4^j m, j≥1, m odd, clipping each pair at n/2. At most one omission per pair is possible apart from errors counted by d. This proves the claim. We did not impose any constraint on pairs starting at 2 modulo 4.

**Step 3. Four orders for one gap.** Fix x∈R. Use integers u∈(L,T] coprime to x, where

    L=max(n,⌊(H−x)/2⌋,2n−4x),      T=min(n+x,2n−3x−1).

The four rows below contain x and the displayed high labels, clipped at H. All displayed labels exceed n. For a row with denominator Q and inverse label b take the numerator 1≤a<Q given by ab≡1 modulo Q. Here rows are the full sets of speeds in [1,H] with distance ≤1/n, including equality.

    i       Q           b        high labels
    0       2u+x        u        u, u+x, 2u
    1–3     u+i x       x        u+(i−1)x, u+i x, u+(i+1)x.

Indeed 2n<2u+x<3n and 2u+x>H, so residues 0,±u,±2u leave exactly the first line since 2(u+x)>H. For i≥1 we have n+x<Q<2n, and residues 0,±x give the second line since 2Q−x>H. Equality is impossible in both cases. For i=0 we may alternatively use S1 at denominator q=u−x and numerator a with ax≡−1 mod q. Its strict blockers obey |v−kn|<q, v≡kx mod q for k=1,2,3. The first two bands give x,u and u+x,2u after clipping. In the third band u+2x≤3n−q, 2u+x>H. This confirms the same list for strict blockers. The shifted time also has distance exactly 1/n at v=q, so it is the ordinary fraction that supplies strict clearance. In the first band u+q>n+q and x>n−q. In the second 2x≤2n−q, u+x>2n−q and u+x<2n.

**Step 4. Disjoint choices.** Let z=u x⁻¹ mod 8. Choose the following indices, with one deletion.

    z           0     1      2      3      4      5     6     7
    indices     2    0,3    0,3    0,3    0,3     1     0     3

Drop index 0 when z∈{3,4} and 2u≤H. Denote the number retained by P(n,x).
Each row avoids multiples of eight through 2n after deleting x. In fact u+4x and 2u both exceed 2n, while all retained positions u+jx with 0≤j≤3 have z+j nonzero modulo eight. The positions u+jx for 0≤j≤4 are disjoint across different u since T−L≤x. For fixed u, the two choices 0,3 have disjoint such positions. Doubles 2u cannot collide with one another. To collide with u'+4x one must have z'=2z−4 mod 8. The surviving index 0 with 2u≤H has z=1,2 or 6. Then z'=6 or 0, and neither admits index 3. Thus for each fixed x the high parts are pairwise disjoint. At least P(n,x)−|Z| rows have no blocker in V.

**Step 5. Exact finite bound.** We claim

    P(n,x) ≥ C(n)+n/1000+n/20000−1.                       (1)

For 5≤n≤40000 the totient condition requires x prime and ≥101, since every prime factor is ≥101 and x≤10020<101². The verifier checks all 91,852 such pairs. For residue z the unconstrained count through endpoint b is ⌊(b−zx)/8⌋−⌊(L−zx)/8⌋. Sum with the table multiplicities through T, subtract the two deleted classes through min(T,⌊H/2⌋), then subtract the contribution of the at most one multiple of x in the interval. All tests are integer inequalities.

**Step 6. Uniform estimate.** For n≥40000 put λ=φ(x)/x, h=2^ω(x) with ω counting distinct prime factors. Inclusion-exclusion gives λ times length divided by eight, up to error h per residue class on any integer interval, since x is odd. The table before deletions has twelve entries. The deletion region has length at most n/8. Since T−L≥(1/4−5/2000)n−1 (split at x=n/4),

    P(n,x) ≥ λ[(3/2)(T−L)−n/32]−14h ≥ (3366/10000)n−3/2−14h.

Every prime dividing x exceeds 2⁶, so h≤x^(1/6)≤(n/3)^(1/6)≤5n/40000. Also C(n)≤n/3+log₂ n≤n/3+16n/40000 by the geometric sum with rounding error at most 1/2 per nonempty level and monotonicity of (log n)/n. At n=40000 the remaining margin in (1) is positive, as is its linear slope. This proves (1).

**Step 7. Counting.** Steps 2–6 give ≥n/20000 successes per x. All fractions are distinct. For Q<2n the reduced numerator determines x by inversion. Then u is the unique representative of Q mod x in (L,T]. For Q>2n inversion gives u, hence x=Q−2u. For the S1 index the unique x∈(n−q,n] solving ax≡−1 mod q determines u. Thus the original indexed count holds as well.

**Step 8. Measure.** At each ordinary fraction counted let h be 2n−Q or 3n−Q according to its band. The clearance margin is at least h/(3n²) by integrality of the numerator distance. The open arc of radius h/(20n³) remains strictly clear since speeds are at most 9n/4. Distinct centers are separated on the circle by more than 1/(9n²) and these arcs are disjoint. At most 2r centers have any fixed h, at most one per x and band. Therefore Σ h ≥ M²/(4r), giving the asserted measure.

**Step 9. Limiting consequence.** If V⊆[1,⌊9n/4⌋], |V|≤n+o(n), d=o(n) and either o(n²) original indices fail to be blocked or strictly clear times have measure o(1), then r=o(n). Indeed the budget only loses o(n) and Steps 7–8 still work, with half the row surplus. The eligible odd integers in the interval have positive lower density. Restrict to odd numbers avoiding primes ≤P for a fixed large P. On that progression union the average of Σ_{p|x,p>P}1/p is asymptotically at most Σ_{m>P}m⁻²≤1/P by CRT through any fixed M>P. Indeed the weighted tail beyond M is ≤n/M on all labels, so after division by the progression count it tends to zero as M→∞ at fixed P. Taking P=200 makes the upper limiting fraction failing the ratio test at most 1/2 within the restricted set. Markov and the product bound 1−λ≤Σ1/p finish. Thus these eligible speeds must be present up to o(n) omissions. This gives an arithmetic restriction in a specific interval, beyond a bound on the total number of omissions.

**Step 10. Scope.** The row construction is motivated by sprint2_four and sprint2_clearance. All deductions above are direct. The proof establishes a sufficient condition and no general implication that d is small. The numerical window is chosen for clarity. No optimality is asserted.
