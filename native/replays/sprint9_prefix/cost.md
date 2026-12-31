# The cost of a speed outside a bounded range

27 Dec 2026, phase 10. This arithmetic lemma is used in [the main proof](position.md). It allows an arbitrary dilation and unrestricted heights. I prove the estimates here. The argument for concentration of a gcd is related to the pinned divisor-window proof, §1 (repository file archive/legacy/progressions/coincidence.md), but uses the whole gcd rather than an arbitrary subset of factors.

**1. Trial and normalization.** Fix a nonempty open interval I with closure in (0,1/2), 0<η<1/4, integers K≥2 and R≥1. Put P=K!. Choose q uniformly among integers with q/n∈I, q≡1 mod P. Write x=q/n. There are (|I|/P+o(1))n choices as n→∞ at fixed parameters. Let G be any positive integer. Take z uniform in (1,1+η) and A independently uniform modulo Gq, conditional on

    gcd(A,q)=1,        ℓ∤A for every prime ℓ≤R dividing G.

The second test is empty at R=1. Use t=(A+z/n)/(Gq) modulo one. For a label v with v/G=u/b in lowest terms, define the charge to be φ(q) times the probability over A of a strict hit ‖vt‖<1/n, with q,z fixed. This is the number of positions removed, averaged over the admitted lifts. Charges of subevents are defined the same way. Let T=max(b,u/n).

A hit means for some integer r

    uA ≡ −r (mod bq),              |uz/n − r| < bx.                    (1)

Call r=0 central. Here are the three bounds needed for any list of ≤2n **distinct** labels.

* The expected noncentral charge of any one label with T>K/4 is at most
  2 sup I + o_{K→∞;I,η}(1) + o_{n→∞;I,η,K}(1), uniformly in R. Expectations include q and z. Equivalently the iterated upper limit in n then K of the supremum is at most 2 sup I.
* For R=1 the noncentral charge averaged in z is O_η(1) even for a single q.
* The expected total central charge divided by n tends to zero as R→∞ after n→∞ at fixed K. At R=1 any single label costs O_{I,K}(1) centrally in expectation.

**2. Congruence count.** Set g=gcd(u,q) and let M be the product of primes ℓ≤R dividing b and not q. Put β(M)=φ(M)/M. A solution requires r=gh with h prime to M, since u/g and A are units there. It fixes A modulo bq/g. There are gG/b solutions before restrictions, since gcd(u,b)=1. The allowed denominator in the law of A is Gφ(q) times the product of 1−1/ℓ over ℓ≤R dividing G and not q. Those of the latter primes not dividing b are still independent on the solutions. Consequently the charge for each such h is bounded by

    g/(b β(M)).

In particular the primes shared by b and q are not counted twice. With a=u/(ng), H=bx/g, the remaining condition is |az−h|<H. Let f(s) be the probability in z that |az−s|<H. It is a trapezoid, possibly triangular, with integral 2H, support in |s|≤2T/g, and maximum O_η(b/T) from the smaller of 1 and 2H/(aη). Thus

    average noncentral charge ≤ g/(bβ(M)) ∑_{h≠0,(h,M)=1} f(h)
                              ≪_η 1/β(M).                             (2)

Indeed there are at most 4T/g nonzero integers in the support. This proves the R=1 bound. When g>2T there is no noncentral charge.

**3. Small prime estimates.** We use only the following elementary bounds for X large.

    ∑_{ℓ≤X prime} log ℓ ≪ X,       ∑_{ℓ≤X prime} log ℓ/(ℓ−1) ≪ log X,
    ∏_{ℓ≤X prime}(1−1/ℓ)⁻¹ ≪ log X,       ∑_{ℓ≤X prime}1/ℓ ≤ log log X + O(1).

The primes in (m,2m] divide the middle binomial coefficient ≤4^m. Sum on dyadic intervals for the first two bounds. In the product replace 1 by σ=1+1/log X in the exponent on ℓ. The logarithm changes by O(1) by the second bound and 1−exp(−s)≤s. The resulting product is ≤∑_{k≥1} k^(−σ)≤1+log X. Take logarithms for the last bound. For M≤T, splitting its prime factors at log T and counting the remaining ones with multiplicity gives

    1/β(M) ≪ log log(10T).

We also use τ(u)≪_δ u^δ for each δ>0. At primes p large enough, j+1≤2^j≤p^(δj) for j≥0. Each smaller prime costs a bounded factor by taking the maximum ratio over j.

**4. Long sums at arbitrary sieve level.** For T large write L=exp((log log T)^3). If T/g≥L, uniformly in M and in any interval J of length O(T/g),

    #{h∈J : gcd(h,M)=1} ≤ |J| β(M)(1+o(1)) + o(β(M) T/g).

Indeed truncate inclusion-exclusion from above after an even number of terms of degree k, the smallest even integer ≥100 log log T. This is an upper bound by the alternating binomial identity applied to the number of prime divisors present. There are at most log₂ T primes involved, so rounding the integer counts costs exp(O((log log T)^2))=o(β(M)L). The error in the product is at most ∑_{j>k} (∑_{ℓ|M}1/ℓ)^j/j!, which is o(β(M)) by §3 and j!≥(j/e)^j. Integrate this bound on the superlevel intervals of f, including h=0 if eligible. By §2 the charge is at most

    (g/b)(2H(1+o(1))+o((b/T)T/g)) = 2x+o(1).                        (3)

All errors tend to zero at T→∞ for fixed η. No smoothness in the label is needed.

**5. The short exceptional range of g.** Uniformly as T grows, for q of §1,

    Pr(T/L ≤ g ≤ 2T) ≪ (log T)^(−1/3) + O_{I,K}(n^(−1/2)).             (4)

For T>n², T/L>n for large n, so this is immediate. Otherwise u≤n³. For d|u with gcd(d,P)=1 the probability of d|q is 1/d+O_{I,K}(1/n) by the progression count. For other d it is zero. These ideal divisibility probabilities are the ones obtained by taking independent geometric prime valuations with Pr(e_p≥j)=p^(−j), capped by their exponents in u, and setting those at primes dividing P to zero. Möbius inversion for the exact gcd costs at most O_{I,K}(τ(u)^2/n) in total error: for each possible d sum the divisibility errors over multiples of d dividing u. This gives the last term in (4).

In the ideal law put Z=exp((log T)^(2/3)). The expected log of the part on primes ≤Z is at most O(log Z) by §3. If g≥T/L uses only those primes, Markov costs O((log T)^(−1/3)). The probability of a repeated factor p>Z is ≤∑_{d>Z}d^(−2). For a prime p>Z with exponent exactly one, remove it and compare the resulting integer m with its probability under the **same** ideal law. For p∤m the old probability of pm is ≤2/p times that of m, also when the exponent was capped at one. At each m we need only primes

    p>Z,                 T/(mL) ≤ p ≤ 2T/m.

Their reciprocal sum is O((1+log L)/log Z) by splitting from the lower end into dyadic intervals and using §3. This is O((log T)^(−1/3)). Sum over m to prove (4). Now (2), (3), (4) prove the first assertion of §1 because (log T)^(−1/3) log log(10T)→0 and in (4) we need the rounding term only at T≤n². The bound of interest is an upper bound. It need not describe the exact expected cost.

**6. Central terms.** At a central hit q|u since A is a unit modulo q. Write u=mq. Then b|A and m z<b. In particular m<b, so b>1 and b has no prime factor ≤R. Also gcd(b,q)=1. The condition b|A costs exactly 1/b in the conditioned law for each such b. As q varies, the central charge for this label, averaged over q,z, is at most

    C_{I,K} 1_{u<bn} 1_{b>R} D_b(u)/b,     D_b(u)=#{m≤b : m|u}.

This proves the R=1 assertion per label. We need to sum it **without** assuming the individual ratio tends to zero at large b.

**7. Averaging over distinct labels.** In a dyadic band B≤b<2B and u<bn, each pair (b,u) is used at most once. The fourth powers of D_b(u) over even the full rectangle sum to at most

    4 B² n ∑_{d₁,…,d₄≤2B} 1/lcm(d₁,…,d₄) ≪ B² n (log(3B))^C

for some absolute C. For a fixed tuple just count multiples up to 2Bn. Bound the sum by the Euler product through 2B with local terms 1+∑_{j≥1}((j+1)^4−j^4)/p^j ≤ 1+C/p, then use §3. Hölder on the at most 2n selected pairs bounds the sum of D_b(u)/b in this band by O(n B^(−1/2) (log(3B))^(C/4)). The dyadic tail is o_R(n), uniformly even for unbounded G. This proves the last claim of §1 and completes the lemma.
