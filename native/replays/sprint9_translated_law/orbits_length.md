<!-- Sprint 9 (27 December 2026) source file chair/orbits/length.md, copied on import. Links to files outside this package were reduced to their text. Where it disagrees with blueprint.md, the blueprint wins. -->

# Length from missing indices

27 December 2026. This is a supporting proof for [the common-law draft](orbits_packing.md). It extracts the length assertion implicit in Linear §§5–9. Here are all the estimates, so its use needs no earlier analytic theorem.

1. Fix any α>0. There exist c,ξ>0 such that for sufficiently large n and any D, if W has at most n−1 distinct positive integer speeds of which k lie outside D·[1,n], then
   ~~~
   n^α ≤ k ≤ ξn    ⇒    |K_n(W)| ≥ c (k/n)².                               (1)
   ~~~
   For [Packing §4](orbits_packing.md) take α=1/2. Padding inside the grid increases difficulty, so take |W|=n−1. If (1) fails, choose a sequence with k≥n^α, k=o(n), and |K_n(W)|=o((k/n)²). There are at least k missing indices d<n. Keep g=n−d, σ=g/n, β(d), and the notation t=(a+Y/n)/(Dd) of Packing. Every contribution below has 0<Y<1 and clears all grid indices except d, including absent ones. Its times are disjoint from the contributions for other d. Counting one unit of Y-length over one numerator costs 1/(Ddn) of circle length.

2. The divisor count τ(d)≤C_ε d^ε for every ε>0, by comparing each prime-power count j+1 with p^(εj), allowing constants at finitely many small primes. The product of (1−1/p)^(−1) over primes p≤y is O(log(2y)). Indeed ∑_{p≤y} log(p)/p=O(log(2y)) by dyadic summation, since primes strictly between m and 2m divide the central binomial coefficient ≤4^m. Moving the exponent from 1 to 1+1/log y changes the product by a bounded factor for y≥3, by the mean value theorem on its logarithm. At this exponent expand and bound by the full sum of reciprocal powers, at most 1+log y by integration. Splitting the primes of d≤n at log n now gives β(d)≫1/log log n. Also
   ~~~
   ∑_{d∈J} β(d)^(−2) ≪ |J| + n^o(1),
   #{g<n : g>Y₀, gβ(n−g)≤T} ≪ T²/Y₀     for Y₀≥n^(α/2),                   (2)
   ~~~
   for integer intervals J⊆[1,n] and positive g. Expand the first sum over squarefree divisors. The coefficient at p is (1−1/p)^(−2)−1≤6/p, so the main term after division by each divisor is bounded by a convergent product. The rounding error is at most a fixed power of log n by the preceding product estimate. For the second bound sum the first estimate on dyadic ranges of g above Y₀.

3. Write each exception v/D=p/h in lowest terms. For d<n call an index charged if h=1 for some exception with d|p and m g<n where m=p/d. Each such label charges at most one index, by the inequality in [Packing §8](orbits_packing.md). Let z count exceptions with h>1. There are at least z uncharged indices among the missing d<n.

   For h>1 with d|p forbid h|a whenever m<2h or mσ<h. This protects Y≥min(1/2,σ) against central strict hits of these inputs. Count weight 1/h per restriction. For a given p/h the total is bounded, since the m are distinct and mσ<h implies p/n<m<p/n+h. For the later windows Y≥1/M use m<Mh instead, with total weight ≤M. At weight ≤A the surviving lift fraction over **every** fixed unit modulo d is at least exp(−2A) by the elementary decreasing-event argument in [Packing §10](orbits_packing.md). Nonzero residues over 0<Y≤U cost O(Dd k U/n) summed Y-length on one row by [Packing §7](orbits_packing.md). None of these three cited calculations uses a length conclusion.

4. If at least εk missing d<n are uncharged for some fixed ε>0, keep at least εk/2 with
   ~~~
   lift weight ≤A,   β(d)≥C_A k/n,   gβ(d)≥a k.
   ~~~
   Indeed total weight is O(k), the middle condition loses O_A(k²/n)=o(k) rows by (2), and the last loses O(a k) by first counting g≤ak and then using (2). Choose A large depending on ε, then the fixed C_A as large as needed, and a small. Use the intervals
   ~~~
   4σ/5 < Y < 9σ/10              if d≤n/3,
   21σ/20 < Y < 11σ/10          if d>n/3.
   ~~~
   In the second interval restrict w to w≤10n/11 as in Packing §5. This retains a fixed fraction of the units by inclusion-exclusion with error O(τ(d)). Both intervals are contained in (0,1). Higher multiples, if present, clear by Y≥1/2. Nonmultiples clear by wY≤g. In the first interval any h=1 central hit would require m=1, impossible since the speed is outside the grid. In the second it would imply a charge. Thus after the lift filter, the nonzero loss is dominated by available Y-length ≫_A Ddβ(d)σ, taking C_A sufficiently large. Each row contributes ≫_A gβ(d)/n², contradicting the assumed total. Therefore only o(k) rows are uncharged and z=o(k).

5. At each charged row take the least multiplier m with Dmd present. These distinct representatives use k−o(k) exceptions. Each has m≥2 and d>n/2 by mg<n. For fixed M≥2 test the rows with m≥M using
   ~~~
   1/M < Y < 11/(10M),        g<w≤g+Mg/4,        gcd(w,d)=1.
   ~~~
   The w range is in (g,n] because Mg<n. We have wY≤33g/40. All central h=1 hits are excluded and only o_M(k) rows have weight >1 in this filter. The number of w before lifting is Mgβ(d)/4+O(τ(d)). Hence whenever Mgβ(d)≥C k for a sufficiently large **absolute** C the available Y-length dominates O(Dd k/(nM)) and leaves ≫Dk/M. There can be only o_M(k) such rows by disjointness, for each fixed M.

6. With M=P for large fixed integer P, the last result and (2) bound the number of representatives with m≥P by O(k/P)+o_P(k), splitting at g=Ck/P. With M=2 the number with g>Pk is O(k/P)+o_P(k). The constants in the big-O bounds are independent of P. Moreover ≫k charged rows have
   ~~~
   k/4≤g≤C'k,       β(d)≥b₀,       lift weight for M=2 at most 1,
   ~~~
   for absolute C' large and b₀ small, by (2) and the weight bound. Use the same M=2 window but restrict w to be coprime to d P!. Inclusion-exclusion gives ≫k/√P choices, since β(dP!)≥β(d)β(P!), β(P!)≫1/log(2P), and τ(dP!)=o_P(k). Thus the available filtered Y-length is ≫Dk/√P with an absolute lower constant for all sufficiently large n depending on P.

7. Each exceptional representative Dm'(n−g') with m'<P, g'≤Pk has no nonzero hit in the last window. Its positive residue is impossible because the radius in residue units is d/n<1 and Y>0. A negative residue −j requires
   ~~~
   1≤j<11m'/20+1,     jw≡m'(g−g') mod d.
   ~~~
   The congruence follows by multiplying by w using aw≡−1. Both sides are O_P(k)=o(n), hence equal. Coprimality forces m'|j, so j=m' and w≤g, impossible. The O(k/P)+o_P(k) remaining exceptions cost at most O(Dk/P)+o_P(Dk) nonzero Y-length. Choose P large first and then n large. The ≫k rows each leave ≫k/(√P n²) of length, the final contradiction.
