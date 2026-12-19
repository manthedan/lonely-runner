# Avoidance on a time quotient

[Results](README.md) · [Poisson representation](mixture.md)

We prove [the conditional lower bound](README.md#3-a-lower-bound-without-count-concentration). Circle time has period one here. Use the letters

```math
d_v=G/\gcd(G,v),\qquad A_v=v/\gcd(G,v)
```

for the reduced parts of $`v/G`$. We may assume $`\min_v d_v\to\infty`$ on the labels being counted. Indeed take a sufficiently slowly growing threshold in the hypothesis and drop the hits on the exceptional labels, preserving the election. This costs $`o(1)`$ in the mean of the conditional miss probabilities. We prove the bound with $`3/32`$ in place of $`1/16`$ after these omissions.

## 1. A finite number of offsets

Let $`J`$ be uniform modulo $`G`$. There are at most $`K`$ integers $`b_z`$. For each $`z`$ prescribe any finite family of divisors $`d`$ of $`G`$, requiring for avoidance that $`d\nmid J+b_z`$ for every prescription. If the sum of $`1/d`$ over all prescriptions is at most $`L`$ and the least $`d`$ tends to infinity, then

```math
\Pr(\text{avoid all prescriptions})\ \ge\ e^{-2L}-o(1), \tag{10}
```

uniformly for each fixed $`K,L`$. Empty families require no estimate.

Fix a prime cutoff $`P\ge2`$. Prescriptions supported only on primes at most $`P`$ can be omitted at cost $`o(1)`$ for fixed $`P,K`$. Indeed for every fixed exponent $`B`$, eventually each such modulus has some $`p^B`$ as a factor, so the cost is at most $`K\sum_{p\le P}p^{-B}`$, and one may send $`B`$ to infinity. Prescriptions containing $`p^2`$ for some $`p>P`$ can be omitted at cost at most $`K\sum_{p>P}p^{-2}`$.

Reveal $`J`$ at the primes up to $`P`$, with all powers present in $`G`$. Keep only prescriptions whose small-prime part divides $`J+b_z`$ and remove that part from them. The expected sum of the reciprocals left is at most $`L`$, since a small-prime part $`d_0`$ succeeds with probability $`1/d_0`$. Every remaining modulus is squarefree and greater than $`P`$.

At each $`p>P`$ dividing $`G`$, use one flag for each distinct residue $`-b_z\bmod p`$. A flag is one if $`J`$ has that residue. For $`r`$ distinct residues the resulting vector has total variation distance $`O(r^2/p^2)`$ from independent Bernoulli flags of probabilities $`1/p`$. Indeed in the independent vector the cost of two or more successes is bounded by the sum of the pair probabilities, and each single-success probability differs by at most $`(r-1)/p^2`$. Flags for different primes were already independent. Replace the vectors at total cost $`O(K^2\sum_{p>P}p^{-2})`$.

In the independent model the avoidance events are decreasing. Their intersection has probability at least the product of their probabilities. This follows by induction on the number of bits, since the conditional means of two decreasing functions are monotone in the same direction in the last bit. Thus conditional avoidance is at least $`\prod_d(1-1/d)\ge\exp(-2\sum_d1/d)`$ on the remaining prescriptions. Jensen's inequality, the expected reciprocal bound, and then $`P\to\infty`$ give (10).

## 2. Projected centers

Take $`x`$ uniform on $`[0,1)`$ and independently take $`J`$ uniform modulo $`G`$. The tested time is $`(x+J)/G`$. Enclose every retained hit by the raw interval of radius $`R/N`$ in phase. Use real lifts and keep a projected center $`z`$ at speed $`v`$ if

```math
z\in A_v^{-1}\mathbb Z,\qquad
|x-z|\le r_v=\frac{R d_v}{N A_v}.
```

It produces a raw hit precisely when $`d_v\mid A_v(J+z)`$, since then $`A_v(J+z)=d_v n`$ for an integer $`n`$. If $`z=b/q`$ in lowest terms, $`q\mid A_v`$ and this condition is $`d_v\mid qJ+b`$. For every fixed $`z`$ it takes the form $`d_v\mid J+b_z`$ with a **single common offset** for all participating speeds. Indeed $`q`$ is coprime to the lcm of their $`d_v`$.

Write

```math
w_z=\sum_{v\text{ at }z}\frac1{d_v},\qquad U=\sum_z w_z.
```

These are functions of $`x`$. There are only finitely many projected centers at fixed $`N,x`$, and $`\mathbb E U\le2R`$ by the raw first moment. Intervals may wrap around the quotient circle many times. The use of all real lifts makes the formulas valid in that case as well.

In two independent choices of $`J`$ at the same $`x`$, the probability, also averaged over $`x`$, of specified speeds $`v,w`$ hitting at **different projected centers** is at most $`4R^2/N^2`$. Indeed sum the raw pairs with weights $`1/(d_vd_w)`$. Their center separations are multiples of $`1/\operatorname{lcm}(A_v,A_w)`$ with multiplicity $`\gcd(A_v,A_w)`$ modulo simultaneous translation by an integer. Integrating over $`x`$ and summing these integer translates gives the overlap of the real intervals of radii $`r_v,r_w`$. It is an even decreasing function of absolute separation of integral $`4r_vr_w`$. Omitting separation zero, the discrete sum is bounded by its integral times the reciprocal spacing, giving the claim after multiplication by the weights and multiplicity. This includes $`v=w`$.

## 3. Isolated observations

Use $`k`$ independent choices of $`J`$ at this $`x`$, with $`k`$ large and fixed. They have the same joint time law as $`t+J_i/G`$ with independent uniform $`t,J_1,\ldots,J_k`$. Thus [the extension argument](extension.md) and [the mixture](mixture.md) apply to the limiting record. Indeed one can take the shifts random throughout the sampling proof, conditioning on them in the projection estimates. The individual time means are unchanged and the within-observation estimates hold uniformly. The same argument uses identical hypotheses for any fixed $`k`$.

Record additionally the bits for equality of projected centers between the observed hits and take a joint subsequential limit. These bits are only used for comparison and are left out of the sampling argument. In the limit any parallel pair has the same projected center bit equal to one. To see this first restrict both weights $`\beta_v,\beta_w`$ to be greater than some $`\delta>0`$. At different projected centers the bound of §2 and (1) of the [statement](README.md#1-several-observations) make the expected sum of $`|d(\{v,w\})-a_v a_w|`$ on these pairs $`o_\delta(1)`$. In the limit this precludes a parallel pair there, since its two frequencies agree at some $`a\in(0,1)`$ and $`a-a^2>0`$. This follows also by testing strict lower bounds on the weights and the error and using the open-set inequality. Exhaust positive weights.

Call an observation isolated if none of its hits in the limiting record belongs to a parallel class meeting another observation. We claim that, with $`b_L=e^{-2L}/2`$, the probability of fewer than $`k b_L/2`$ isolated observations is at most

```math
\frac{2R}{L}+\frac{4}{k b_L^2}+\frac{L}{k}. \tag{11}
```

Indeed at finite $`N`$ the event $`U>L`$ has probability at most $`2R/L`$. For fixed $`x`$ outside that event, call a projected center heavy if $`w_z\ge k^{-3}`$. There are at most $`L k^3`$ heavy centers. By (10) a single random lift avoids all their raw hits with probability at least $`b_L`$ for all large $`N`$ uniformly in such $`x`$. Conditional independence and Chebyshev's inequality leave at least $`k b_L/2`$ such lifts except with probability at most $`4/(k b_L^2)`$. The chance that two of the $`k`$ lifts have any common light center is at most

```math
k^2\sum_{z:\,w_z<k^{-3}} w_z^2\le L/k.
```

Hence except at the cost in (11) there are at least $`k b_L/2`$ lifts with no repeated projected center among their hits. This passes to the limit on the discrete count and bit strata by tightness. The implication for parallel pairs gives (11).

## 4. Misses

Use one color per observation. In the [mixed Poisson construction](mixture.md#2-the-law-of-the-classes), condition on all intensities and on the realized counts of types of size at least two. This specifies the isolated observations. On them the only possible hits are singleton classes, with independent Poisson counts of means at most $`2R`$. When there are at least $`k b_L/2`$ isolated observations, at least $`k b_L e^{-2R}/4`$ of them miss except with probability $`O_{L,R}(1/k)`$ by Chebyshev's inequality.

Consequently at the finite stage the upper limit, as $`N\to\infty`$, of the probability of fewer than $`k b_L e^{-2R}/4`$ misses is at most $`2R/L+O_{L,R}(1/k)`$. This follows from the preceding argument on every limiting subsequence, since this last event uses only the discrete counts. Conditional on $`x`$ the miss fraction has variance at most $`1/k`$ and mean $`\mathbb E[F\mid Gt=x\bmod1]`$. Thus the probability that this mean is less than $`3b_L e^{-2R}/16`$ has the same upper limit bound by Chebyshev again. Sending $`k\to\infty`$ gives the estimate with constant $`3/32`$ after the initial omissions. The $`o(1)`$ change in the conditional means in $`L^1`$ yields the claimed $`1/16`$ for the original list.

## 5. Limitations

First one cannot replace $`d_v\to\infty`$ by $`d_v\ge2`$. Take $`N=\binom{2h}h`$ and the products of $`h`$ out of $`2h`$ distinct odd primes exceeding $`N^4`$. Use the uniform law on the primes. The frequency is $`1/2`$ with the required pair estimate, since the intersection size of two independent uniform $`h`$-sets has variance $`O(h)`$. At speed $`v`$ a competing speed $`w`$ represents a fraction $`\gcd(v,w)/v<N^{-4}`$ of its centers, so the ordinary elected mean tends to two. Take two observations at shifts $`0,1/2`$. At a single speed they cannot both hit. At distinct speeds the simultaneous probability is $`O(N^{-2})`$, since the center separation grid has spacing $`1/\operatorname{lcm}(v,w)`$ and the overlap sum is bounded by its integral times the reciprocal spacing plus twice its maximum, with multiplicity $`\gcd(v,w)`$. The maximum term costs $`O(\gcd(v,w)/(N\max(v,w)))`$. Thus (1) precludes any parallel cross pair. The two counts tend to independent Poisson variables by the class law. For $`G=2`$ the conditional miss probability is zero with probability tending to $`(1-e^{-2})^2`$.

Second, even when all $`d_v`$ are primes tending uniformly to infinity, the conditional miss probability need not concentrate at its mean. We adapt [the projection example](../projection-cuts/heights.md#4-embedding-in-a-list-of-speeds). Take $`s,G,\mathcal R,M_0=|\mathcal R|,T`$ from that construction, writing $`M_0`$ for its $`M`$. Thus $`r=nd\in\mathcal R`$ lies in $`[T,2T)`$, $`n\mid s`$, $`d\mid G`$ is a prime tending uniformly to infinity, and $`(s,G)=1`$. The construction gives

```math
A(k)=\Pr_{j\bmod G}(\exists r\in\mathcal R:r\mid k+sj),
  \qquad \mathbb E_{k\bmod s} A(k)^2\gg M_0/T.
```

Use for $`\mathcal U`$ all the products of $`h`$ out of $`2h`$ fresh primes coprime to $`sG`$ and greater than $`h^3`$, with $`h\to\infty`$. Put $`N=C M_0|\mathcal U|`$ for a sufficiently large fixed integer $`C`$ and take all speeds $`usG/r`$, $`u\in\mathcal U`$, $`r\in\mathcal R`$. Their reduced denominators at $`G`$ are $`d`$. The uniform law on the fresh primes gives the same panel estimate as above, since each $`u`$ is used equally often.

For clarity the lower bound in the cited example requires no comparability of these new $`u`$. Each has $`\varphi(u)/u\ge1/2`$ eventually and none divides a different one. At projected centers $`k/(su)`$ modulo one with $`(k,u)=1`$, the reduced denominator is a multiple of $`u`$, so no speed of another block projects to that center. A lift admits a center in this block exactly when some $`r`$ divides $`k+suj`$. Thus the fraction of lifts is $`A(k)`$ and in every such lift the elected interval projects to radius at least $`T/(Nsu)`$. Squaring the nonnegative sum of the projected counts and keeping just the individual center squares gives at least

```math
\frac{2T}{Nsu}\,s\varphi(u)\,\mathbb E A(k)^2
  \gg M_0/N
```

from each block by the Chinese remainder theorem. Here one can sum over all real lifts as in §2, using the same bound for a periodized interval since its multiplicity is integral. The second moment is therefore $`\gg1/C`$, while the mean is at most $`2/C`$. The projected count variance stays positive for a suitable fixed $`C`$, and [the variance comparison](averages.md#1-counts-and-misses) gives the same conclusion for the projected miss indicator.
