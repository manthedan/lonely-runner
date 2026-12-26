# Pure P2 packing for every n with no upper holes

External Sprint 2 at 453570f1. The terminal rows and chain idea come from opus-mixed, the coloring from packing and empty, and the density estimates draw on high and empty. All arguments and checks needed here are given independently.

**Step 1 [statement].** Let n≥3 be integral, H=⌊9n/4⌋ and S⊆[1,n] contain no pair x,2x. Write A=S∩[1,n/2], B=S∖A, F=([1,n]∖S)∪2B and X=(n,H]∖2B. Intervals of labels contain integers only.
Use only P2 rows r={1≤v≤H : ‖va/q‖<1/n} for n<q≤2n, 0≤a<q, gcd(a,q)=1. Let ν₂ be the maximum number avoiding F with nonempty pairwise disjoint parts r∩X.
Then ν₂≥|A| whenever 499|B|≤|A|, in particular for B=∅. For n≥160 and arbitrary B we prove ν₂≥⌈500|A|/499⌉−|B|.
The argument concerns this packing problem. It does not settle arbitrary B or imply a general cover theorem.

**Step 2 [prices, uses 1].** For 1≤x≤n/2, n+x<q≤2n and gcd(q,x)=1, choose ax≡1 mod q. Residues 0,±x are exactly the blockers modulo q since 1<q/n≤2.
The row is {x} and the two triples q,q±x and 2q,2q±x clipped to H, since 3q−x>H. The high part contains q−x>n. First triples are ≤2n+x and second triples >2n+x across all such q.
For 2n−x<q≤2n the second triple is absent since 2q−x>4n−3x≥5n/2. The φ(x) coprime q in this interval give disjoint high parts since distinct q differ by less than x.
Alternatively keep the largest class of ⌊q/x⌋ modulo 3, requiring also 2q−x>H when 4 divides x. Differences x,2x are impossible within one color. The only remaining possible collision requires difference x/2 in second triples, impossible for odd x or x≡2 mod 4 (both q odd) and excluded by clipping otherwise.
Let p(x) be the larger family size. Before deleting rows meeting 2B the high parts are disjoint. For x∈A at most |B| rows are deleted, and the rest avoid F.

**Step 3 [capacity, uses 2].** Let D(t) be the maximum size of a double-free subset of labels x≤n/2 with p(x)≤t, t a nonnegative integer.
Odd roots y give independent chains y,2y,4y,… . Each eligible run of length h contributes ⌈h/2⌉ by consecutive pairing and alternating selection.
For n≥160 we prove 500D(t)≤499t for all t. If A≠∅ let t=max over A of p. Then 500|A|/499≤t, so t≥⌈500|A|/499⌉. Step 2 gives Step 1, and A=∅ is immediate.

**Step 4 [3≤n≤159, uses 1–3].** Under 499|B|≤|A| here B=∅. For every a=1,…,⌊n/2⌋, verify.py counts p directly and tests D(a−1). If D(a−1)<a, every A of size a has some p(x)≥a.
The only exceptions are ties D(a−1)=a at n=24,…,30 with a=7 and n=144,…,147 with a=25. Any A missed must then attain the maximum on every chain. Enumerate all eligible subsets of each chain in decreasing cardinality, retaining every double-free choice at the first feasible size. Take all products.
For each resulting A, pool all Step 2 rows for x∈A, n+x<q≤2n, gcd(q,x)=1. Sort by (size of high part, least high label, q, x), taking every row disjoint on high labels from the previous choices. The verifier also checks the chosen rows by exact rational distances in native/oracle.py.
The numbers of candidate sets in increasing n are 1,1,1,1,2,1,1 and 24,24,24,24. Minimum packing sizes found are 7,8,7,7,7,8,7 and 29,28,30,29. This proves Step 1 even at all 104 tied sets without shifted tests.

**Step 5 [a block of n, uses 2–3].** Fix L≤n≤U≤6L/5 and extend chains to N=⌊U/2⌋. For odd y≤N put

    R(y)=max(φ(y), ⌈((L−y)φ(y)/y−(2^ω(y)−1))/3⌉),

where ω counts distinct prime divisors. This lower bounds p(y) whenever y≤n/2. Indeed the count of coprimes in (n+y,2n] differs from (n−y)φ(y)/y by ≤2^ω(y)−1 by inclusion-exclusion, with no error for divisor 1.
For even x=2^i y let J(y)=⌈Lφ(y)/(8y)−(2·2^ω(y)−1)/3⌉. If x≤n/4 then both n+x and (H+x)/2 are ≤5n/4. Thus the coloring interval has length ≥3n/4, its coprime density is φ(y)/(2y), and ω(x)=ω(y)+1. This proves p(x)≥J(y). If x>n/4 use φ(x)>nφ(y)/(8y).
Give root y price R and every even position 2^i y price min(R,max(J,2^(i−1)φ(y))). Extra labels beyond n/2 and lowering prices can only increase capacity.
Make a histogram recording min(R,max(J,4^j φ(y))) once for every 2·4^j y≤N, j≥0. Also record R once if the number of even positions is even, including zero.
Indeed below R the eligible even positions form a prefix, and its first, third, fifth,… positions count its capacity. At or above R the entire chain is eligible, gaining exactly one over the full even prefix if its number of even positions is even. Thus cumulative counts C(t) upper bound D(t) simultaneously for every n in this block.

**Step 6 [160≤n<200000000, uses 5].** For 160≤n≤194 check Step 3 directly at every t≤⌊n/2⌋ using the actual prices. For larger t it follows from D(t)≤⌊n/2⌋≤97 and 500·97<499·98. Starting at L=195 take U=min(5000,L+⌊L/10⌋), then L←U+1 through 5000 (34 blocks). Starting at 5001 take U=min(199999999,L+⌊L/5⌋) similarly through 199999999 (59 blocks). For each block check 500C(t)−499t≤0. It suffices to test occupied prices since the score starts at 0 and decreases between jumps. All records are ≤N since R≤max(y,⌈L/3⌉)≤N.
The two respective maxima at occupied prices are −475 and −33476. intervals.py implements both sweeps. For speed the default replay replaces the second by ranges.cpp, with exactly the same histogram. ranges.txt gives L,U,C(N),maximum occupied score and first occupied maximizing t. The verifier reruns the count and checks every endpoint.
The odd sieve starts with φ(y)=y and multiplies once by (p−1)/p at each prime divisor p while doubling 2^ω from 1. The eight smallest odd primes have product 111546435>10^8, so a byte suffices for 2^ω. In ranges.cpp the products in R, J and the score use signed 64-bit or wider arithmetic, with absolute values below 7·10^16. Other integers are below 4·10^8, including the final overshoot of the chain. For negative numerators a nonpositive quotient is discarded by max with a positive price.

**Step 7 [analytic reduction, uses 2–3].** Now n≥N₀=200000000. Define λ(x)=∏ over odd primes p dividing x of (1−1/p), z=t/n+1/(2√n), w=y/n and s=z/λ(y) for odd root y.
Since 4^ω(x)/x≤8/3 by prime factors, the error from counting coprimes and dividing by three is ≤√n/2. For odd roots eligible at t we need max(w,(1−w)/3)≤s. For eligible even x on this chain we need x/(2n)≤s from φ(x).
Also any eligible label forces s≥1/8. For even x≤n/4 the coloring interval has length ≥3n/4 even after the extra restriction for 4|x, and φ(x)/x=λ(y)/2. For x>n/4 use φ(x). Odd eligibility already requires s≥1/4.
Choose k≥0 with 4^k N₀≤n<4^(k+1) N₀. There are ≤8+k distinct odd primes in y, since the first nine have product 3234846615>2N₀ and further factors exceed 4. The first eight give λ>8/25 and each extra factor exceeds 1/2. Thus, unless D(t)=0,

    z≥1/(25·2^k),     nz≥8000000·2^k,     √n/(2nz)≤25/(2√N₀)<1/1000.

**Step 8 [chain profile, uses 7].** For j≥0 and w>0 use the following two indicators at argument s≥0.

    E_j(s,w) = 1{4^j w ≤ min(1/4,s)}
    O_j(s,w) = 1{1/4 < 4^j w ≤ 1/2,  1−3s ≤ w ≤ s}

Their sum over j bounds the chain capacity. The E terms count every other position of the allowed even prefix. When the odd label is eligible, s≥1/4 so this prefix is full. Its length is even exactly on the disjoint bands 1/4<4^j w≤1/2, granting the possible extra O term.
Truncate to j<r=6+k and call the resulting function f(s,w). Discarded even counts total ≤n/(3·4^r) by summation, discarded odd counts ≤n/(2·4^r) by disjointness. Each indicator is a nested interval in w as s increases, and its increment between any two s is a single interval. For O₀ only the upper endpoint moves, for O_j with j≥1 only the lower one moves.

**Step 9 [continuous envelope, uses 8].** Write μ(s) for half the integral in w>0 of the untruncated sum. A piecewise affine upper bound h(s) is

    [0,1/4]      2s/3           [1/4,7/24]   s/2+1/24
    [7/24,5/16]  2s−19/48       [5/16,1/3]   s−1/12
    [1/3,1/2]    s/2+1/12       [1/2,∞)      1/3.

The even integral after halving is min(2s/3,1/6). At s≥1/4 add (min(s,1/2)−1/4)/2 for O₀. The j≥1 bands have total length 1/12, appear first at 7/24 and contribute length 3s−7/8 through 5/16. For 5/16≤s≤1/3 at least (1−3s)/3 of their length is missing. Indeed their union below any l≤1/8 has length ≥l/3, by scaling l by powers of four to [1/16,1/4] where the length is 1/48+min(l−1/16,1/16). This gives all pieces.

**Step 10 [patterns, uses 9].** Let P={3,5,7,11,13} and J⊆P be exactly the primes of P dividing y. Put m=∏_{p∈J}p, Q=30030/m, ρ=2φ(Q)/(mQ), b=m/φ(m)≤1001/384. Thus 1/λ(y)=b g(y), where g uses the factors p/(p−1) above 13.
For d coprime to 30030, roots of this pattern divisible by d are dm times integers coprime to Q. Their count in any interval of length l is ρl/(2d) with error ≤δ_J. Take δ_J=(max V−min V+φ(Q))/Q for V(i)=Q·#{1≤v≤i:(v,Q)=1}−iφ(Q), 0≤i≤Q. Periodicity and the linear decline between integer jumps give this bound for either endpoint convention.
verify.py checks Σδ_J=323357/3003<108. Also for every u≥0 the half-integral of f(bu,w) averaged with weights ρ is ≤Σρ h(bu)≤βu with β=884/1000. The maximum ratio is 2121793/2402400 at u=2/9 by checking all positive breakpoints c/b from Step 9, since the sum is continuous affine between them, vanishes at zero and is eventually constant.

**Step 11 [positive divisor weights, uses 10].** Expand (g(y)−1)²=Σ_{d|y}c_d on squarefree d>1 coprime to 30030. Here c_d=∏_{p|d}(2p−1)/(p−1)²−2∏_{p|d}1/(p−1)≥0 by each prime factor.
With D=40000, verify.py checks Σ c_d/d<V=952/10^6, Σ_{d≤D} c_d<C=723/1000 and Σ_{d≤D} c_d/d>9447/10^7. Hence Σ_{d>D} c_d/d<T=73/10^7.
For the first bound take X₀=100000 and G_i=∏_{13<p≤X₀}(1+((p/(p−1))^i−1)/p). The omitted sum u=Σ_{p>X₀}1/(p(p−1))≤1/X₀ and Σ_{p>X₀}1/(p(p−1)²)≤1/X₀². Bounding the second product tail by a geometric series and first from below by 1+u gives

    Σ c_d/d ≤ G₂/(1−2u−1/X₀²)−2G₁(1+u)+1.

This increases in u since G₂≥G₁. Substitute 1/X₀. Round G₂ up and G₁ down at each multiplication at scale 10^18. For d≤D enumerate products of increasing primes, rounding c_d up and c_d/d down separately at the same scale.

**Step 12 [one integral for all thresholds, uses 8–11].** Put τ=27/25, W(v)=2/(v−1)³ for v≥τ and S₀=∫W=625/4. Write f_v=f(bzv,w) on each pattern. Pointwise

    f_g ≤ f_τ + (g−1)² ∫_τ^∞ W(v)(f_v−f_τ) dv.

For g≤τ this is immediate. For g>τ restrict the integral to v≥g, of mass 1/(g−1)². All increments are nonnegative.
Sum over y, expanding Step 11. Apply Step 10 to the baseline and each increment for d≤D. The total rounding error is ≤2r·108·(1+S₀C) since there are 2r intervals per pattern for each. With M(u)=Σ_J (ρ/2)∫ f(bu,w) dw and V_D=Σ_{d≤D}c_d/d the main term divided by n is

    (1−S₀V_D)M(τz)+V_D∫ W(v) M(vz) dv ≤ βz(τ+V/(τ−1)).

Indeed S₀V<1, M(u)≤βu and ∫vW(v)dv=τS₀+1/(τ−1) over this range.
For d>D drop the subtraction and replace b by 1001/384 once across all patterns. At argument s, summing f(s,y/n) over all multiples of d costs ≤(7/3)sn/d. The E counts give 4/3 by summing lengths from zero, the disjoint O bands lie in y≤sn. This has no rounding error.

**Step 13 [conclusion, uses 7–12].** Since r≤6·2^k, dividing by nz and including discarded levels gives

    D(t)/(nz) ≤ β(τ+V/(τ−1)) + T(7/3)(1001/384)(τS₀+1/(τ−1))
                 + (12·108/8000000)(1+S₀C) + 125/(6·4^6)
              = 45934233403/46080000000 < 997/1000.

Step 7 gives t>999nz/1000 whenever D(t)>0. Hence D(t)<(997/999)t<(499/500)t in this case. Together with Steps 3–6 this proves Step 1.

**Replay.** From the checkout root run `sh native/replays/sprint2_ranges/reproduce.sh`. Use `--dp` for a second C++ implementation of all 59 blocks, with a linear sieve and the path dynamic program at every distinct price on each chain. Use `--python` for the slower integer-only Python implementation without a compiler. All use the repository oracle. The default needs C++17 and about 800 MB of memory.
