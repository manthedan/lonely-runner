# How much of a thin clear set can lose every lift?

**Phase 3 research draft, 31 December 2026.** [Independent W4 and S1 audit](audit.md) · [Limits of the new criterion](ceiling.md) · [Strict length and typical survival](length.md) · [Exact controls](results.txt)

### Conclusions

**Step 1 [setting].** Let N≥3 and Q≥1 be integers. Write m positive integer speeds outside Qℤ as Qa/b in lowest terms, 1<b|Q. A lift of x is t=(k+x)/Q for k mod Q. Let F be the set of real x where **no** lift clears all these speeds strictly at radius 1/N. Write |·| for length. For every interval I of length 0 < s ≤ 1 put X=min(N,N²s). No height bound, no randomness in the speeds. Rank means ω(b), the number of distinct prime factors of b. Write τ for divisor count and φ for Euler’s totient. Logarithms are natural unless marked.

**Step 2 [Steps 4–12].** At rank at most two let D≥1 bound the number of **distinct orders b<N/2 with b≤1024m on each fixed set of prime factors**, not the number of rows. Set y=⌈2048 D log(2D)⌉ and B=2³² D y². Then

```math
|F\cap I|/s\le 8192 B m/X.
```

In particular for squarefree orders of rank ≤2 the price is O(m/X), sharp in order even on one component of an actual exterior (Steps 25 and 25b, even with every order exactly 6). For m≥1 arbitrary powers permit D=(1+log₂(1024m))², so m≤X^{1−ε} suffices for a vanishing exceptional fraction even at unrestricted heights. This goes beyond [S1](../../chair/interval/survival.md), which at s comparable to 1/N reaches m≤N^{2/3−ε} for rank two.

**Step 3 [Steps 4–7,13–23].** For m sufficiently large, uniformly in all other data, the following bounds hold. Implicit constants may depend on the fixed displayed parameters.
* At any fixed rank bound r≥3 and (r−2)/r<α<1, |F∩I|/s ≪ m^{1+α}/X.
* With no rank restriction, for any 0<d<2, write S=√(log m log log m). Then |F∩I|/s ≪ m² exp(−d S)/X.

Thus when s≤1/N and M=N√s→∞, almost every base has a strict lift for m≤M^{r/(r−1)−ε} at fixed r≥2, or m≤M exp(c√(log M log log M)) at unrestricted rank for fixed c<1. Compare S1's powers 1+1/(2r−1) and coefficient 1/√8. For bounded m use ν alone (θ=0 in (2)), conditioning at b<R as in Step 6 with R=X^{1/3}, discarding x with Y_R>1/√R by Step 5. Orders ≥R cost O(m log R/R) by (2) applied to a suffix reaching R as in Step 13. For smaller omitted orders (2) costs O(log R)Y_R. For growing m use Step 2 for r=2. Otherwise the scales follow by taking α near (r−2)/r or d near 2 and using eventual monotonicity of the bounds in m. These are **sufficient** bounds for existence, not thresholds for uniform k. The cutoff obstruction in [the companion note](ceiling.md) is for the proof rule alone.

### Proof idea

At one base x, many different forbidden classes at the same order force many large numerators. Step 4 gives a square-sum estimate even inside a prescribed residue. The integral of its right side is small because large numerators stay in contact for less time. At rank two treat the prime supports as a weighted graph and choose the last prime by its incident weight. At higher rank charge only the new part of a modulus after earlier digits have been prescribed. Both orders of revelation can depend on x.

### Common calculations

**Step 4 [1].** A hit means |ax−j|≤b/N and ak+j=0 mod b for some integer j. When b<N/2, a contact has just one j. For a fixed b keep one representative per **distinct target class** of k, preferring smaller a. Suppose n retained classes are equal mod u|b. Among them with a≤A the number is at most 1+7Ab/(Nu).
Indeed the vectors (a/A,N(j−ax)/b) have radius ≤√2 in an angular range π. Distinct classes force nonzero cross determinant aj'−a'j divisible by u. Angles are separated by at least Nu/(2Ab). Ordering by increasing a and summing therefore gives

```math
n(n-1)\le (14b/u)\sum a/N. \tag{1}
```

**Step 5 [4].** For R≥1 define G(x) by adding a/(Nb) for each contact with b<N/2 and a≤N. Define Y_R(x) by charging 4/N for each b≥N/2, and 1/b for each contact with b<N/2 and a>N/(8R). For uniform x on I,

```math
\mathbb E G\le 6m/X,\qquad \mathbb E Y_R\le34 R m/X.
```

Indeed the fraction with contact is at most 2b(1+2/(as))/N by counting integers. G, Y_R are nonnegative sums over the original list, even before compression.

**Step 6 [4–5].** Handle a≤N/(8R), b<N/2, possibly imposing a further upper cutoff on b. For handled contacts at b<R the cross determinant even between differing b is at most 1/4 in absolute value. Thus j/a reduces to one c₀/d₀. For each such b avoid d₀k+c₀=0 at one prime of b. The denominator d₀ is a unit there and a given prime loses at most one residue. The resulting uniform product law ν on the full prime-power coordinates of k pays density at most 2 on each. With n_b the number of retained classes at handled b≥R and G_b the corresponding contributions to G,

```math
n_b\le 1+7b/(8R),\qquad \sum_{b\ge R}(n_b/b)^2\le 28G+2/R
```

by (1) and n²≤1+2n(n−1). With G≤1/R this last bound is 30/R.

**Step 7 [6].** For a chosen ordering of the primes reveal k by whole prime-power coordinates. First sample primes ≤y by ν. For each later prime p let U_p be the ν_p probability of a hit among the retained constraints whose **last** prime is p, given the actual past. If U_p≤θ≤1/2 sample ν_p conditioned to pass these constraints. Otherwise use ν_p and count the path as a possible failure. Call the resulting law μ. For every prescribed class mod l|Q, even given a prefix strictly before its first prime,

```math
\Pr_\mu(k=a'\bmod l\mid\text{prefix})\le (1-\theta)^{-\omega(l)}/\varphi(l). \tag{2}
```

Indeed each prescribed coordinate costs its uniform probability times at most (1−θ)^{-1}p/(p−1) given every past. Average over intervening coordinates. This adaptation of [S4](../../chair/interval/survival.md) never conditions on future digits. The ordering below is chosen at fixed x **before** the sampling.

### Rank at most two, including a sharp power law

**Step 8 [6–7, rank ≤2].** The bound is trivial for m=0 or 1024m>N. Otherwise take R=B, restrict the handled orders in Step 6 further to b≤1024m, and take θ=1/2. Fix x with G≤1/B and Y_B≤1/128. For a support A of one or two primes write w_A=Σ n_b/b on that exact support. Then σ²=Σ w_A²≤30D/B by Cauchy. Contacts at b≥B using only primes ≤y have total mass ≤yσ under uniform k by counting supports. Even under μ they cost ≤16yσ by (2).

**Step 9 [8].** Assign the primes >y from last to first. With h unassigned ones left, consider only supports using these h and the initial small primes. Their total weight is at most (h+y)σ by Cauchy. Some unassigned p has incident weight ≤2(h+y)σ/h<1/256. Make it last among them and remove it. Thus every terminal weight $`w_{\{p\}}+\sum_{q\prec p} w_{\{p,q\}}`$ is ≤1/256. Unused coordinates can be added arbitrarily.

**Step 10 [7–9].** Fix such p. For b=p^e q^f with q earlier, let n_b(z) count classes requiring the current value z mod q^f. On the full q coordinate define T_q=Σ_b 1_{n_b(z)>0}/p^e and Z_q=Σ_b (n_b(z)−1)_+/p^e on this pair. Then

```math
U_p\le 2\left(w_{\{p\}}+\sum_{q\prec p}(T_q+Z_q)\right),\qquad T_q\le D/p.
```

Given the past before q the conditional expectation of T_q+Z_q is $`\le 4w_{\{p,q\}}`$. For the second moment, (1) with u=q^f gives

```math
\mathbb E_\mu[Z_q^2\mid\text{past before }q]\le
  4D\sum_b \frac{\sum_z n_b(z)(n_b(z)-1)}{q^f p^{2e}}\le56D\sum_b G_b.
```

The sums over z use each class modulo q^f once. This use of (1) after projecting is essential.

**Step 11 [10].** A risk U_p>1/2 requires ΣT_q≥1/16 or ΣZ_q≥1/16. By the chord bound exp(t)≤1+(exp(1)−1)t on [0,1], successive conditioning with exponent p/D gives

```math
\Pr(\sum T_q\ge1/16)\le \exp\big((p/D)(-1/16+4(e-1)/256)\big)\le e^{-p/(32D)}.
```

For Z_q subtract each conditional mean before revealing q. The differences are pairwise orthogonal and the means sum to ≤1/64. Thus the second probability is ≤2¹⁵D Σ_{b ending at p} G_b by Step 10 and Chebyshev.

**Step 12 [8–11].** Summing over p costs ≤32D exp(−y/(32D))+2¹⁵D/B. The omitted rows cost at most 16Y_B+16m(2/N+1/(1024m)) by (2) and the uniform b-point grid bound 2/N+1/b, using the extra term for orders above 1024m. Together with 16yσ this is <1/2. Hence this x has a strict lift. Markov on Step 5 gives (6+128·34)Bm/X, proving Step 2.

### More prime factors, via projected counts

**Step 13 [6–7].** For Step 3 take T=m(log m)^4, θ=1/log T, and handle a≤N/(8R), b≤T. We may assume X≥mR for the R used below (otherwise the bound is trivial), hence N>2T eventually. Use G≤1/R and Y_R≤(log T)^{-2}. By Step 5 the exceptional fraction for these premises is O(mR(log T)²/X). For b≤T the omitted contacts cost O(log T)Y_R by (2) since l/φ(l)≤1+ω(l). For b>T take the shortest suffix of the prime powers of b in reveal order reaching product l≥T. Then ω(l)≤1+log₂T. Given the past before this suffix, the grid has at most 2l/N+1 hits. Equation (2) gives cost O(log T)(2/N+1/T) per row. Thus the total omitted cost is o(1) at each such x.

**Step 14 [13].** Among orders b≥R retained at this x, put aside a set to be paid by union bound, always including those supported entirely on primes ≤y. For remaining orders, construct an order of primes >y from last to first. When testing p as next to remove, restrict to orders still supported on unassigned and initial primes and write b=p^e c f with p∤cf. For each fixed c≥1 use the load

```math
L_{p,c}=\sum_{e\ge1,f}\min\{1/R,n_b/(p^e f)\}. \tag{3}
```

Only orders containing p enter. Each b contributes once for a given c. The task is to make **every** such load small for the chosen p. Ignore primes unused in these orders until adding their coordinates under ν. There are at most T used primes.

**Step 15 [7,14].** Expand U_p^j for fixed positive integer j using the union bound 2/p^e per matching constraint. A consistent tuple of earlier targets of final least common multiple l costs O_j(log T)/l by (2), since l≤T^j. In building the tuple let l₀ be the current least common multiple. For the next b=p^e d' set c=(l₀,d'), f=d'/c. The new least common multiple is l₀ f, also for overlapping powers. By Step 4 at most min(n_b,1+7p^e f/(8R)) choices match the required class mod c. Hence after including 1/f and 1/p^e the total extension weight at each c|l₀ is at most

```math
2(1+\log T)/p + L_{p,c}.
```

If τ(l₀)≤H_j throughout, the j-th moment is therefore at most O_j(log T)·[2H_j(2(1+log T)/p+max_c L_{p,c})]^j. This is summation of tuple weights, **not** conditional independence after earlier matches.

**Step 16 [13–15, fixed r].** Choose (r−2)/r<α₀<α and R=m^{α₀}. Take y=m^η with η>0 sufficiently small and rη<α₀. Orders on the initial primes number O_r(y^r(1+log T)^r), so their μ cost is o(1) by Step 6 and (2). Choose (1−α₀)/2<z<α₀/(r−2) and η<z. Write h for the number of unassigned primes >y.

**Step 17 [16].** For h<y the load for every c is O_r((1+log T)^r y^{r−1}/R) by counting f. For y≤h≤m^z and c>1 replace y^{r−1} by O_r(h^{r−2}), since f uses only the primes of c and at most r−2 others. For c=1 sum over the h possible p. By Step 6 this is at most r Σ_b n_b/b ≪_r (1+log T)^r h^{r/2}/√R. Choose a p whose c=1 load is at most that average. All bounds save a fixed power of m.

**Step 18 [16].** For h>m^z choose p≥h/2 with Σ_{p|b}n_b≤2rm/h by averaging. For any c, f≤R m^{−δ} costs O((1+log T)m^{−δ}) in (3). Larger f cost O_r(m^{1+δ}/(h²R)). Take 0<δ<2z+α₀−1. Thus at every removal the chosen p admits a uniform power saving.

**Step 19 [15–18].** H_j≤(1+log₂T)^{jr} since at most jr primes occur and the powers in l₀ are ≤T. Markov at θ and summation over ≤T primes work for sufficiently large fixed j. The total failure probability is o(1), so every x admitted in Step 13 has a strict lift. Absorbing (log T)² into m^{α−α₀} proves the first bound of Step 3.

**Step 20 [13–15, unrestricted].** Choose d<d₀<2 and R=m exp(−d₀ S). Put y=exp(a S) for fixed 0<a<min(1/4,1/(2d₀)). For any η∈[a,2] and at most 2 exp(η S) primes, the number of integers ≤F supported on them, log F=log m+O(S), is at most

```math
F\exp\big((-1/(2\eta)+o(1))S\big). \tag{4}
```

Indeed take δ=log log m/(2η S) and bound the count by F^{1−δ} times the Euler product with exponent 1−δ. With H=exp(η S), the log product costs O(1) for higher powers. At primes ≤√H it costs O((log m)^{1/4} log log H), on (√H,H] it costs O(√log m) by [audit §2](audit.md), and above H at most O(H H^{δ−1})=O(√log m). These are o(S) uniformly. Initial-prime orders thus cost o(1) by (2) and Step 6.

**Step 21 [20].** Also put aside b with τ(b)>exp(ρ S) for a sufficiently small **fixed** ρ>0 chosen after j. For each fixed integer J, Σ_{b≤T} τ(b)^J ≪_J T(log T)^{O_J(1)} by summing τ(b)^J/b by Euler product (at a prime the positive powers cost O_J(1/p)). Taking Jρ>d₀ shows the discarded μ cost is o(1), using n_b/b≤2/R and (2). Hence H_j≤exp(jρ S) by submultiplicativity.

**Step 22 [20].** For h<y use (4) on all available orders with η=a,F=T to bound (3) by exp(−Ω(S)). For h≥y some p≥h/2 satisfies Σ_{p|b} n_b≤2m log₂T/h. If h≤exp(2S), write η=(log h)/S. Split f at

```math
F=R\exp((1/(2\eta)-\varepsilon)S)
```

with 0<ε<2−d₀. Below the split (4) and O(log T) exponents cost exp((−ε+o(1))S). Above it the cost is ≤2m log₂T/(h p F) ≤exp((d₀−2η−1/(2η)+ε+o(1))S). Since 2η+1/(2η)≥2, both save exponentially in S.

**Step 23 [14–15,20–22].** Always L_{p,c}≤2T/(Rp) by counting f, in particular when h>exp(2S). Thus for p≤exp(2S) the extension bound before H_j saves exp(−κ S) for some fixed κ>0. Here h>exp(2S) implies p>exp(2S)/2 by the choice of p. For larger p the bound is ≤exp((d₀+o(1))S)/p. Choose j with jκ>3 and j(2−d₀)>3, then j²ρ<1/2. In Step 15 Markov at θ and summing over p gives o(1), using Σ_{n>exp(2S)} n^{-j}≪exp(2(1−j)S) on the large side. Combining all errors as in Step 19 proves Step 3, absorbing (log T)² by d₀>d.

Continue with [Applications and limits of the window proposal](examples.md). These additions have no independent review.
