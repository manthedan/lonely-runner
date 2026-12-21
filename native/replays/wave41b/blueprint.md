# Wave 41B · Random speeds at linear height and finite relation tests

Write $`V`$ for $`k`$ distinct positive integers, $`p(x)`$ for the circle measure where every $`\|vt\|>x`$, and $`L`$ for the maximum minimum distance. Thus $`p(x)>0`$ iff $`L>x`$. All probability bounds below concern uniform subsets. No novelty assumption is needed.

## THM_W41B_LINEAR

Take **any** population of $`M`$ distinct positive speeds. Put $`q=2x`$, $`0<q<1`$ and $`b=(1-Mq/(M-k+1))_+^k`$. Then

```math
\Pr\{p(x)\le b-s\}\le \exp(-2s^2/(kq^2))\qquad(s>0).
```

At each time let $`D`$ be the population hit count (closed arcs). The avoidance probability is at least $`(1-D/(M-k+1))_+^k`$ by sequential sampling. Integrate and use convexity and $`\int D=Mq`$. Exposing the ordered sample one speed at a time, couple two possible next choices by transposing them throughout the remaining permutation. Final sets differ by at most one exchange, changing avoidance measure by at most $`q`$ in either direction. Each Doob increment therefore has conditional range width at most $`q`$. The exponential bound follows by Hoeffding's lemma and optimization.

For $`M\ge2k`$ and $`x=\log k/(16k)`$ we have $`b\ge k^{-1/2}`$ using $`\log(1-y)\ge-2y`$ for $`0\le y\le1/2`$. For a decaying failure bound take instead **$`x=\log k/(32k)`$**, giving $`b\ge k^{-1/4}`$ and failure at most $`\exp(-128\sqrt k/\log^2 k)`$ for $`p(x)\le k^{-1/4}/2`$ ($`k\ge2`$). More generally $`M\ge(1+\eta)k`$ works with $`x=\eta\log k/(16(1+\eta)k)`$ for fixed $`\eta>0`$ by the same estimate. At $`M=k`$ the full initial segment has $`L=1/(k+1)`$ by the circular gaps of $`0,t,\ldots,kt`$ and equality at $`t=1/(k+1)`$. On $`[M,2M)`$ even the full set has $`L\ge1/3`$ at $`1/(3M)`$.

## THM_W41B_HEIGHT

On either $`[1,M]`$ or $`[M,2M)`$, for $`k\ge16`$ and $`M\ge k`$,

```math
\Pr\{p(1/k)\le1/50\}\le 200k^2/M.
```

First sample independently with replacement, $`q=2/k`$. Write $`I_v(t)`$ for hits, $`g=\mathbb E_v I_v`$, $`f=(1-g)^{k-1}`$, $`C(t,s)=\operatorname{Cov}_v(I_v(t),I_v(s))`$. The mean avoidance is at least $`(1-q)^k\ge(7/8)^{16}>1/10`$ by Jensen and monotonicity (differentiate). For $`h=\max(v,w)/\gcd(v,w)`$ the time covariance is at most $`q/h`$ in modulus. Indeed conditioning on the larger phase gives a rotated grid of size $`h`$ for the smaller, with arc discrepancy at most $`1/h`$. This works for arbitrary arcs of lengths at most $`q`$, including the diagonal bound.

The kernel $`D=\mathbb E_v[(I_v(t)-q)(I_v(s)-q)]`$ satisfies

```math
\|D\|_2^2\le q^2\mathbb E_{v,w}h^{-2}\le 5q^2/M.
```

Expand the square and use at most $`2h`$ ordered reduced pairs at height $`h`$ with at most $`2M/h`$ multiples off diagonal, and $`\sum_{h\ge2}h^{-2}\le1`$. Since $`D=C+(g-q)\otimes(g-q)`$ and the cross inner product is a variance, both $`\|C\|_2`$ and $`\|g-q\|_2^2`$ are at most $`\|D\|_2`$.

The variance of avoidance integrates the difference between the $`k`$th powers of $`(1-g(t))(1-g(s))+C`$ and $`(1-g(t))(1-g(s))`$. Both bases lie in the unit interval. Taylor's linear term integrates to $`k\langle C,f\otimes f\rangle`$. Since $`C`$ has zero row integrals, subtract $`(1-q)^{k-1}`$ from each factor. Cauchy and the Lipschitz bound give at most $`k(k-1)^2\|D\|_2^2`$. The remainder contributes at most $`\binom k2\|D\|_2^2`$. Thus variance is at most $`20k/M`$. Chebyshev with gap $`2/25`$ and a coupling that redraws on collision add up to at most $`3125k/M+\binom k2/M`$, proving the claim.

## THM_W41B_TRIPLES

Let $`R_j(H)`$ average over unordered $`j`$-subsets the count of nonzero integer relation vectors of sup norm at most $`H`$, allowing zero coordinates and counting both signs. If $`R_3(400N)\le1/30`$, then **$`p(1/N)>1/300`$** for $`N=k\ge64`$ or $`N=k+1,\ k\ge4`$.

Use hit count $`X`$ and its translate $`Y`$, departures $`A`$ and arrivals $`B`$. Choose the translation with $`u=\mathbb EA=\mathbb EB=1/3`$ by continuity from zero and shift average $`kq(1-q)>1/3`$, $`q=2/N`$. Each exclusive label region is an arc since $`q\le1/2`$. Put $`J(j)=1_{j\notin\{1,4\}}`$ and $`d=|X-Y|`$. Then

```math
2(J(X)+J(Y))\ge d(3-d)\ge2(A+B)-(A)_2-(B)_2-4AB.
```

Only gaps one and two matter on the left. On the right use $`d\ge A+B-2AB`$ and $`d^2=(A-B)^2`$. With falling factorials,

```math
P(j)=(j-1)(j-4)(3j-13)=3(j)_3-19(j)_2+52j-52\ge8J(j)-60\mathbf1_{j=0}
```

by checking through five and monotonicity thereafter. Each pair contributes $`2\lfloor400N/h\rfloor`$ to every containing triple, so the pair average floor is at most $`1/180`$. The grid bound gives total ordered error per arc test at most $`e=2(181/180)/400`$ using $`1/h\le(1+\lfloor400N/h\rfloor)/(400N)`$. Thus $`\mathbb E(X)_2\ge(k)_2q^2-e`$ and each of $`\mathbb E(A)_2,\mathbb E(B)_2,\mathbb E AB`$ is at most $`u^2+e`$ (same-label cross terms vanish).

We use the classical [Selberg interval polynomials, p. 4](https://arxiv.org/pdf/1906.03534#page=4) of degree $`H`$ bracketing an arc a.e., with means $`q\pm1/(H+1)`$. The upper polynomial is nonnegative so every coefficient is bounded by its mean. Integrating products retains only relations, giving $`\mathbb E(X)_3\le(k)_3 q^3(1+1/800)^3(31/30)`$. Combining the inequalities gives

```math
60p(1/N)\ge4/3-31e-24((801/800)^3(31/30)-1)-T,\quad T=3(k)_3q^3-19(k)_2q^2+52kq-52.
```

For $`N=k`$, $`T=4/k+48/k^2`$. Otherwise $`T=s(-20+112s-144s^2)\le0`$ on $`0<s=1/N\le1/5`$ by monotonicity of the bracket. The result follows. Examples include powers of any integer $`B>400N`$ by reduction modulo $`B`$ after removing the smallest power. More generally one may start with a block of $`l`$ arbitrary speeds and append each speed above $`400N`$ times the preceding sum. If the block has no pair relation at the cutoff, only triples inside it contribute, giving $`R_3\le((2H+1)^2-1)\binom l3/\binom k3`$ for $`H=400N`$ by solving for one coefficient. This tends to zero for fixed block size (the speeds may vary with $`k`$).

## THM_W41B_SIEVE

Let $`\lambda=2\alpha\ge2`$, $`q=\lambda/k`$, $`m`$ the least odd integer at least $`12\lambda`$, $`k\ge m`$, $`\rho=1/(100\cdot32^{\lceil\lambda\rceil})`$ and $`H=\lceil k/\rho\rceil`$. If $`R_m(H)\le\rho`$ then $`p(\alpha/k)\ge e^{-2\lambda}/2`$. This is linear cutoff and bounded support for each fixed multiple.

Indeed $`R_j\le R_m`$ by padding and averaging. Write $`U,W`$ for the Selberg upper and lower polynomials, $`a=\int U\le q(1+\rho)`$. The upper product dominates the true product and exceeds it by at most the sum replacing one upper factor by $`U-W`$ (telescope). This difference polynomial is nonnegative with mean at most $`2q\rho`$. Thus averaged joint hit probabilities differ from $`q^j`$ by at most

```math
a^j-q^j+\rho a^j+2j q\rho a^{j-1}(1+\rho)\le 5(j+1)\rho q^j
```

using $`(m+1)\rho\le1/4`$ and $`(1+\rho)^{m+1}\le4/3`$. Odd Bonferroni therefore loses at most $`5(1+\lambda)e^\lambda\rho\le e^{-2\lambda}/4`$ against the independent truncation (use $`e^3<21`$ and decrease of $`(n+1)(21/32)^n`$ for integers $`n\ge2`$). The latter is at least $`(1-q)^k-\lambda^{m+1}/(m+1)!\ge e^{-2\lambda}-4^{-12\lambda}`$ by the next Bonferroni bound and $`n!\ge(n/e)^n`$. Powers of $`H+1`$ again qualify. For growing $`\lambda`$ this test requires $`\max V\ge ((H+1)^m-1)/(mH)`$ since some subset has no relation and all digit sums with digits zero through $`H`$ are distinct there. Thus polynomial height cannot support unbounded multiples via this particular test.

## BARRIER_W41B_MOMENTS

At mean two, mass $`2/3,1/3`$ at one and four matches Poisson factorial moments through degree three. Hence no single-count cubic minorant of the zero indicator has positive Poisson expectation. For exact binomial moments at $`q=2/k`$, $`k\ge4`$, the **optimal** cubic lower bound is $`(s-4s^2)/3`$, $`s=1/k`$. Indeed put masses

```math
(s-4s^2,\ 2-4s+8s^2,\ 8s-8s^2,\ 1-5s+4s^2)/3
```

at $`0,1,3,4`$ respectively. These are nonnegative and match factorial moments through order three by expansion. The minorant $`-(j-1)(j-3)(j-4)/12`$ attains equality on that support.

For any speeds bounded by $`2M`$, $`\mathbb E\binom Xr\ge\binom kr/(kM)`$ at $`x=1/k`$ by the common interval around zero. Hence bounded raw factorial moments of fixed order $`r`$ require $`M=\Omega(k^{r-1})`$. This does not rule out trimmed counts.

## THM_W41B_ENERGY

For either population, $`M\ge k^2`$, the expected sum over unordered sample triples and all relations with **all coordinates nonzero** of the product of triangular Fourier weights $`w(a)=k^{-1}(\sin(\pi a/k)/(\pi a/k))^2`$ is $`\Theta(k^2/M)`$ as $`k\to\infty`$.

Write the vector as $`n`$ times a primitive vector of maximum modulus $`d`$. For $`d\le M`$ the relation probability is at most $`8/(Md)`$ by solving for a maximal coordinate. The other two have exactly $`d`$ residue pairs modulo $`d`$ by surjectivity, each residue occurring at most $`2M/d`$ times. Divide by $`(M)_3\ge M^3/2`$. For $`d\le k/n`$ sum $`O(d^2)`$ vectors per shell with weight at most $`k^{-3}`$, giving $`O(1/(Mkn^2))`$. Above $`k/n`$ use $`w(nd)\le k/(nd)^2`$ and $`\sum_{a\ne0}w(na)=O(1/n)`$ by splitting at $`k/n`$. Summing $`O(k/(Mn^4d^3))`$ gives the same bound. For $`d>M`$ use probability $`O(1/M)`$ by uniqueness and total weight $`O(k/M)`$ by the tail of one coordinate. This suffices since $`M\ge k^2`$.

Conversely take $`k/4\le d\le k/2`$ and integers $`a,b\in[49d/100,51d/100]`$. In $`av+bw=dz`$ choose $`v,w`$ in the population bands at fractions $`[1/5,3/10]`$ and $`[7/10,4/5]`$ of its length from its lower endpoint. Then $`v<z<w`$ by substitution, and at least $`d`$ residue pairs work even without primitivity. Each has $`\gg M/d`$ representatives per band. Thus probability is $`\gg1/(Md)`$ for ordered draws (randomly order each triple, using symmetry of the full sum). All three weights are $`\gg1/k`$ by the sine chord. Summing these $`\gg k^3`$ vectors and multiplying by $`\binom k3`$ proves the lower bound.
