# The Sharp Phase Diagram of Random Lonely Runners

Daniel Dubats

**Transparency note.** AI assisted drafting and verification. An Anthropic language model supplied the independent referee report and audit code. An OpenAI language model prepared this revision. The repository label AUDITED records independent cross-model AI verification. The manuscript awaits independent human review.

**Abstract.** Choose $`k`$ distinct speeds uniformly from the first $`M`$ integers.
Two mechanisms determine how far they can simultaneously move from a stationary observer.
A family of rational times forbids only three residue classes per denominator.
At typical times the available measure instead decays as the $`k`$th power of the length of a single admissible arc.
We locate the maximum to within a tight random error of order $`1/k`$ when the sampling fraction stays below one and the height grows at most exponentially.
We prove that this error cannot be reduced by deterministic recentering.
The two mechanisms exchange dominance at polynomial exponent $`5/3`$.
For arbitrary populations we give a finite probability estimate within one lap of the slowest sampled runner, even with prescribed initial positions.

## 1. Introduction and main results

Write $`\mathbb T=\mathbb R/\mathbb Z`$ with normalized length and $`\|x\|=\min_{m\in\mathbb Z}|x-m|`$. For a finite set of positive speeds and prescribed phases define

```math
L_I(V;\psi)=\sup_{t\in I}\min_{v\in V}\|vt+\psi_v\|,\qquad L(V)=L_{\mathbb R}(V;0).
```

We count only moving runners. Including the observer gives the $`k+1`$ runners of [4] and [7]. For integers we may take a maximum on one period. A uniform sample means a subset drawn without replacement, with every subset of size $`k`$ equally likely. Throughout $`k\ge2`$, $`M\ge k`$ are integers and logarithms are natural.

The classical question associated with Wills [8] and Cusick [3] asks for clearance at least $`1/(k+1)`$.
The spectrum studied by Kravitz [5] records possible values of the maximum.
Here we ask how the distribution on those values changes as the population grows.
For fixed dimension Czerwiński [4] obtained clearance approaching one half in probability.
Kravitz [5, Theorem 12.3] proved that the fixed-dimension argument also applies to arbitrary finite populations of positive integers.
Alon [1] gave the growing-dimension result at clearance one third for $`k\le(1-\varepsilon)\log_3 M`$, as discussed by Perarnau and Serra [6, Theorem 25].
For deterministic integer sets Hu and Jing [10] obtain $`(1+c)/(2k)`$ for an absolute $`c>0`$.
Our converse above $`(1+\varepsilon)\log_3 M`$ identifies the sharp leading constant.
The relation constraints of Beck and Everett [2] concern tight or exceptional deterministic instances.
In our second moment the relevant relations involve two times, and the largest contribution comes from near equality up to sign.
Rifford [7] studies how soon clearance occurs.
This motivates our separate finite-window result.

Set

```math
J=\log k,\quad N=kM,\quad B=\log N,\quad F=-M\log(1-k/M),
```

```math
S=\frac{2(2J-3\log J)}{3F},\qquad T=\frac{1-e^{-B/k}}2,\qquad C_k=\max\{S,kT/F\}.
```

Use $`F,S,C_k`$ only for $`M>k`$. We write $`X_k=O_{\Pr}(a_k)`$ when for each $`\varepsilon>0`$ there is a finite $`A`$ with $`\limsup\Pr(|X_k|>Aa_k)<\varepsilon`$. A relative equivalent in the table means convergence of the ratio to one in probability.

**Theorem 1.1 (interval phase diagram).** As $`k\to\infty`$, take $`V`$ uniform among $`k`$-subsets of $`[1,M]\cap\mathbb Z`$ and suppose $`M\ge(1+\eta)k`$ for fixed $`\eta>0`$ and $`\log M=O(k)`$. Then

```math
L=C_k+O_{\Pr}(1/k).
```

Implied constants may depend on $`\eta`$ and an upper bound for $`(\log M)/k`$. For no deterministic sequence $`a_k`$ does $`k(L-a_k)`$ converge to zero in probability. The following table gives the leading terms, including the deterministic endpoint and the superexponential limit separately.

| Height | Equivalent for $`L`$ |
|---|---|
| $`M=k`$ | $`1/(k+1)`$ exactly |
| $`M/k\to\lambda\in(1,\infty)`$ | $`4J/(3\lambda\log(\lambda/(\lambda-1))k)`$ |
| $`M/k\to\infty`$, $`\log M/J\to\alpha<\infty`$ | $`\max\{4/3,(\alpha+1)/2\}J/k`$ |
| $`J=o(\log M)`$, $`\log M=o(k)`$ | $`\log M/(2k)`$ |
| $`\log M/k\to c\in(0,\infty]`$ | $`(1-e^{-c})/2`$ ($`c=\infty`$ separate) |

Here $`e^{-\infty}=0`$. We make no uniform window assertion for $`M-k=o(k)`$ or unbounded $`B/k`$. For example the exact endpoint has no fluctuations. At the crossover the distinction between first order and window precision is substantial. In the polynomial range the equality $`S=kT/F`$ amounts to $`B=(8/3)J-4\log J+o(1)`$, by expansion of the exponential. The competing scales are within $`O(1/k)`$ when $`M`$ is within fixed multiplicative factors of $`k^{5/3}/J^4`$.

The transition at $`\alpha=5/3`$ is asymptotic. Comparing $`FS`$ with $`B/2-B^2/(4k)\le kT\le B/2`$ shows that at $`M=2k`$ the regular term wins at $`10^8`$ and the three-class term at $`10^9`$. At $`M=k^{3/2}`$ the corresponding sizes are $`10^{40}`$ and $`10^{60}`$. These are comparisons of centers. Small simulations cannot establish this transition or the window theorem.

**Theorem 1.2 (one lap).** For any population of $`M\ge2k`$ distinct positive real speeds with arbitrary phases fixed before sampling, draw a uniform $`k`$-subset $`V`$ and let $`v_1=\min V`$. Then

```math
\Pr\left(L_{[0,1/v_1]}(V;\psi)>\frac{\log k}{32k}\right)
  \ge 1-\exp\left(-\frac{128\sqrt{k}}{\log^2 k}\right).
```

On a normalized lap the closed bad arcs at radius $`b`$ cost $`2b`$ for the slowest runner and strictly less than $`4b`$ for each other runner (Section 3).
Thus every sample has clearance strictly above $`1/(4k-2)`$, even with prescribed phases.
This settles the threshold for $`k\le2980`$ ($`k<e^8`$).
It first beats $`1/(4k)`$ at 2981 and the sharper count at 2985, by monotonicity of $`\log k`$ and decrease of $`32k/(4k-2)`$.
For zero phases Rifford [7, Proposition 1 with $`d=k-1`$] counts one round of the slowest moving runner, exactly $`[0,1/v_1]`$ after fixing the observer.
His $`m+1`$ runners give $`m=k`$ and clearance at least $`1/(2k-1)`$, stronger through $`8\cdot10^6`$ since $`\log k<16`$ there.
Our gain is asymptotic, from order $`1/k`$ to order $`(\log k)/k`$ with high probability for arbitrary positive real populations and arbitrary fixed phases.

**Theorem 1.3 (positive measure).** Put $`p_k(V)=|\{t\in\mathbb T:\min_{v\in V}\|vt\|>1/k\}|`$. For a uniform sample from either integer interval $`[1,M]`$ or $`[M,2M)`$ and $`k\ge16`$,

```math
\Pr(p_k(V)\le1/50)\le200k^2/M.
```

**Why two centers appear.** Suppose first that a time forbids a proportion $`2d`$ of the population and sampling depletion can be neglected. There are $`N`$ points on a grid with mesh $`1/(kM)`$, the scale at which the Lipschitz loss is $`1/k`$. Balancing $`N(1-2d)^k`$ against one gives $`T`$. Nearby times have correlated successes, so this balance alone gives no lower bound. The proof in Section 6 estimates the total contribution from pairs near each rational relation and shows why the effective factor is $`kM`$.

For the other balance take denominators just below $`2/d`$. Each test then forbids about $`3Md/2`$ speeds. At linear height, avoiding a small set of $`b`$ specified speeds costs approximately $`(1-k/M)^b`$, which explains the factor $`F`$. There are of order $`k^2/J^3`$ relevant tests when $`d`$ has order $`J/k`$. Thus the second balance is $`(k^2/J^3)e^{-3Fd/2}=1`$, giving $`S`$. The factor $`J^{-3}`$ is essential at window precision. Section 5 recovers it independently from the measure of shells around a planar lattice configuration.

The first theorem concerns existence even when the winning set is very short. The third gives an absolute lower bound on its length at a smaller radius. In the proofs, constants implicit in $`O,\ll,\asymp`$ may depend on fixed separation $`\eta`$ and a fixed eventual upper bound on $`B/k`$. Two-sided comparison is denoted by $`\asymp`$. In estimates involving a fixed shift $`z`$, the starting index and errors tending to zero may depend on $`z`$. Tail constants will be independent of that shift.

## 2. Endpoints, strict hits and finite nets

For $`0<d\le1/2`$ let $`\mathcal B_d(t)=\{1\le v\le M:\|vt\|<d\}`$, with integer indices, and $`b_d(t)=|\mathcal B_d(t)|`$. We use strict hits when testing weak clearance. For a prescribed forbidden set of size $`b`$ the avoidance probability is

```math
P(b)=\frac{\binom{M-b}k}{\binom Mk}
  =\frac{\binom{M-k}b}{\binom Mb}
  \le\min\{(1-b/M)^k,e^{-Fb/M}\}.
```

The last bound assumes $`M>k`$. Counting disjoint ordered pairs of subsets in either order gives the equality. If feasible, the two ratios are products of $`k`$ or $`b`$ factors bounded above by $`1-b/M`$ or $`1-k/M`$, respectively. Infeasible choices give zero.

**Remark 2.1 (endpoint count).** For $`0<d<1/2`$ the expected number of successful left boundary labels equals

```math
\frac{k}{M}\sum_{v=1}^M\sum_{m=0}^{v-1}
  \frac{\binom{M-1-b_d((m+d)/v)}{k-1}}{\binom{M-1}{k-1}}.
```

This is an upper bound for $`\Pr(L\ge d)`$.

**Proof.** Zero loses.
Each individual winning set on the period is a union of closed intervals with left endpoints $`(m+d)/v`$ and right endpoints $`(m+1-d)/v`$.
An intersection of finitely many such unions is a finite union of closed intervals, possibly points.
Its first point, if present, must be a left endpoint of one participating interval since otherwise all extend to its left.
Count every label for which its speed is selected and its time wins, retaining multiplicities.
Conditional on selecting that speed, the remaining sample is uniform and the speed itself has distance exactly $`d`$.
Thus all strict hits belong to the remaining population.
Summing the conditional probabilities proves both claims.

**Lemma 2.2 (sharp floor).** For every $`t`$ and $`0<\gamma\le1/2`$,

```math
b_\gamma(t)\ge b=\lceil(M+1)\gamma\rceil-1.
```

Indeed slide a half-open arc of length $`\gamma`$ around the indexed points $`0,t,\ldots,Mt`$.
Each index contributes $`\gamma`$ to the integral of occupancy, so some position contains at least the ceiling of the mean.
Subtract the smallest index there from each other index.
The resulting distinct positive differences are at most $`M`$.
Lift the arc to a half-open real interval.
The lifted differences have modulus strictly below $`\gamma`$, even with coincident points.
At $`t=\gamma=1/d`$ for integral $`d\ge2`$ precisely the multiples of $`d`$ hit, giving $`\lfloor M/d\rfloor=b`$.
Thus even asymptotic doubling fails along these examples.
For $`M=k`$, two consecutive points in circular order among $`0,t,\ldots,kt`$ have gap at most $`1/(k+1)`$, including gap zero for coincidences.
Their index difference gives the upper bound and $`t=1/(k+1)`$ attains it.

**Lemma 2.3 (net).** For $`\gamma<\delta\le1/2`$ and $`U=\lceil M/(2(\delta-\gamma))\rceil`$,

```math
\Pr(L\ge\delta)\le U P(b)\le U\exp\left[-b\left(\frac{k}{M}+\frac{k(k-1)}{2M^2}\right)\right].
```

Indeed the minimum distance is $`M`$-Lipschitz since each term is. The nearest point on any translated uniform grid of size $`U`$ loses at most $`M/(2U)`$. Apply the union bound and Lemma 2.2. In the feasible sampling product use $`1-x\le e^{-x}`$ and $`(M-i)^{-1}\ge M^{-1}+iM^{-2}`$ for $`0\le i<k`$. In particular if $`M\ge2k`$ and $`\gamma=\delta-1/k>0`$, then $`bk/M\ge k\delta-1-k/M\ge k\delta-3/2`$. For $`k\delta\ge3/2`$ this nonnegative bound can be multiplied by $`1+(k-1)/(2M)`$ and the improvement then dropped. For $`k\delta<3/2`$ use $`P(b)\le1`$ directly. Both give $`Mk\exp(3/2-k\delta)`$.

## 3. Concentration on an orbit and within one lap

**Lemma 3.1 (exposure bound).** On a probability space of times fix a measurable region $`E`$ and $`P`$ candidate bad sets of measure at most $`q`$. Draw $`n`$ distinct labels uniformly and write $`Y`$ for the measure of $`E`$ remaining uncovered. If $`g`$ is the fraction of candidates covering a time, put

```math
H(x)=\prod_{i=0}^{n-1}\left(1-\frac{Px}{P-i}\right)_+.
```

For $`a=|E|>0`$ and $`s>0`$,

```math
\mathbb E Y\ge aH\left(a^{-1}\int_E g\right),\qquad
\Pr(Y\le\mathbb E Y-s)\le e^{-2s^2/(nq^2)}.
```

**Proof.** Given survival through $`i`$ draws, all $`Pg`$ bad labels are still available. The product therefore gives the exact survival probability, with zero after exhaustion. Up to its first zero its second derivative is a sum of products with two negative slopes and all remaining factors nonnegative. At that zero the slope increases to zero or stays zero. Hence $`H`$ is decreasing in the weak sense and convex, so integration and Jensen give the first assertion.

Expose an ordered sample as the start of a uniform permutation. Conditional on a prefix, interchange two possible next labels throughout the unexposed suffix. This bijection preserves conditional probabilities. The selected sets either coincide or differ by one exchange. Any increase in uncovered length lies inside the removed bad set and any decrease inside the inserted one. Thus the two conditional expectations differ by at most $`q`$. The increments of the conditional expectation martingale have conditional mean zero and range of width at most $`q`$.

For a centered variable in such a range the log moment generating function and its derivative vanish at zero. Its second derivative is the variance under exponential tilting, at most $`q^2/4`$ by measuring square deviation from the range midpoint. Twice integrating gives the bound $`\lambda^2q^2/8`$ for either sign. Iterating conditional expectations gives $`\mathbb E e^{\lambda(Y-\mathbb E Y)}\le e^{n\lambda^2q^2/8}`$. Apply Markov with $`\lambda=-4s/(nq^2)`$.

**Corollary 3.2 (unrestricted time).** For arbitrary positive real speeds take a basis of their rational span and divide the basis by a common denominator so all speeds are integer rows applied to the rescaled basis $`\beta`$.
On a torus of that dimension give the coordinates independent uniform laws and apply the rows followed by phase translation.
This gives the orbit law.
Indeed every nonconstant character of the basis torus has time average zero, since its frequency $`m\cdot\beta`$ is nonzero and integration over $`[0,A]`$ gives average of modulus at most $`1/(\pi A|m\cdot\beta|)`$.
Continuous functions follow by uniform approximation by trigonometric polynomials, for instance by convolution with products of Fejér kernels.
For clarity the one-dimensional kernel of order $`n`$ is $`n^{-1}|\sum_{j=0}^{n-1}e^{2\pi i jx}|^2`$.
Orthogonality gives mass one and the geometric sum bounds it by $`1/(n\sin^2(\pi x))`$ away from zero.
Outside any fixed box about zero one coordinate lies outside a fixed arc, so a union bound gives vanishing product mass there.
Uniform continuity inside the box and boundedness outside now give the asserted uniform approximation.
A nonempty open region contains a continuous nonnegative bump of positive integral, so the orbit visits it.
Each nonzero row gives a uniform coordinate by the same character test.

With closed hits of radius $`q/2`$, every hit has measure $`q`$.
Use Lemma 3.1 on the whole torus with $`n=k,P=M`$ and $`A=M/(M-k+1)`$.
The mean is at least $`(1-Aq)_+^k`$.
When $`M\ge2k`$ and $`q=J/(16k)`$, $`Aq\le1/2`$ and $`\log(1-y)\ge-2y`$ there by integration.
Thus the mean is at least $`k^{-1/4}`$.
Taking $`s=k^{-1/4}/2`$ gives failure at most $`\exp(-128\sqrt k/J^2)`$.
Positive uncovered measure gives strict clearance.
More generally $`q=(1-\varepsilon)J/(2Ak)`$ for fixed $`0<\varepsilon<1`$ gives mean at least $`k^{-(1-\varepsilon)/2}\exp(O(J^2/k))`$ by the log series.
Half this lower bound as deviation makes the exponent grow at least as a constant times $`k^\varepsilon/J^2`$.

Theorem 1.2 supersedes the unrestricted finite bound. We retain Corollary 3.2 for the orbit construction used in Section 6 and its adjustable asymptotic threshold.

**Proof of Theorem 1.2.** Order the population $`u_1<\cdots<u_M`$.
Conditional on $`\min V=u_r`$, the lap length $`1/u_r`$ is deterministic before any remaining label is exposed.
In normalized time $`[0,1]`$ the slowest hit has length $`2b`$, where $`b=J/(32k)`$.
A remaining normalized speed $`v>1`$ traverses $`\lfloor v\rfloor`$ full periods and a remainder shorter than one period.
The remainder maps injectively modulo one except possibly at endpoints and costs at most $`2b/v`$.
The total is strictly below $`4b=q`$ since $`(\lfloor v\rfloor+1)/v<2`$.
If $`J\le8`$ the union has length strictly below $`kq=J/8\le1`$.
Taking $`b=1/(4k-2)`$ instead gives total length strictly below $`(4k-2)b=1`$ for every size.

Suppose $`J>8`$. The probability of missing the first $`\lceil M/10\rceil`$ labels is at most $`(9/10)^k\le e^{-k/10}`$ by sequential sampling. For any other minimum the remaining $`n=k-1`$ labels are uniform among $`P=M-r\ge9k/5-1`$ candidates. Apply Lemma 3.1 outside the slowest hit, a region of length $`a=1-q/2`$. Since $`\int_E g\le q`$, the conditional mean is at least $`aH(q/a)`$. We retain each sampling denominator. Monotonicity of $`P/(P-i)`$ in $`P`$ and an upper integral for the increasing function of $`i`$ give

```math
\sum_{i=0}^{n-1}\frac{P}{P-i}\le P\log\frac P{P-n}
  \le \frac{9k}{5}\log(9/4)<\frac{3k}{2}.
```

For the middle inequality the integral decreases with $`P`$ and at $`9k/5-1`$ its denominator is $`4k/5`$. The final inequality follows from the first four terms of $`e^{5/6}`$. Also $`P/(P-i)\le9/4`$. Since $`J e^{-J}`$ decreases here and $`e^8>2500`$, $`q<1/2500`$. Every argument $`x=Pq/(a(P-i))`$ is below $`1/100`$. Consequently $`-\log(1-x)\le100x/99`$, and $`-\log a\le q`$. Together these imply

```math
-\log(aH(q/a))\le q+\frac{100}{99a}\frac{3kq}{2}\le J/5.
```

The last inequality uses $`a\ge999/1000`$ and $`k>2500`$. Taking the entire conditional mean as deviation bounds the conditional probability of zero length by $`\exp(-128 k^{3/5}/J^2)`$. Write $`\rho=128\sqrt k/J^2`$. On $`J>8`$, $`\rho`$ increases and exceeds one, $`k^{1/10}>2`$, and $`(k/10)/\rho=e^{J/2}J^2/1280>2`$ by $`e^4>50`$. Thus total failure is at most $`2e^{-2\rho}\le e^{-\rho}`$. This proves the asserted finite bound.

**Proposition 3.3 (simultaneous returns).** For comparison, on any positive window $`[0,W]`$ the fraction with all $`\|v_i t\|<b`$, $`0<b\le1/2`$, is at least $`b^k/2`$.
This answers the small-norm density question in [6, Section 11, Problem 8, display (23)], in the Bohr-set setting of Tao [9].
By reflection every symmetric window $`[-W,W]`$ has relative density at least $`\delta^k/2`$ for arbitrary real speeds with $`b=\delta`$, in particular $`\delta=1/(k+1)`$.
For integer speeds the literal clipped definition gives $`\delta^k/4`$ at $`N=1`$ as detailed below.
These simultaneous returns give no progress by themselves toward the large distances required by Rifford's conjecture.
Let $`\Phi(x)=(1-\|x\|/b)_+`$ and $`K(t)=(1-|t|/W)_+`$.
The first is the circular autocorrelation of an interval of length $`b`$ divided by $`b`$, the second the real analogue at length $`W`$.
Integrating the interval exponential and squaring gives coefficients $`b\,\mathrm{sinc}^2(bm)`$ and transform $`W\,\mathrm{sinc}^2(W\xi)`$ with $`\mathrm{sinc}(x)=\sin(\pi x)/(\pi x)`$ continued by one.
Quadratic decay gives absolute summability in each coordinate, so

```math
\int_{\mathbb R}K(t)\prod_i\Phi(v_i t)\,dt
  =W b^k\sum_{m\in\mathbb Z^k}\mathrm{sinc}^2(Wm\cdot v)\prod_i\mathrm{sinc}^2(bm_i)\ge W b^k.
```

All terms are nonnegative and the zero term suffices. The integrand is even and bounded by the desired indicator on its support. If times are clipped to $`[0,1)`$ apply this at $`\min(W,1)`$. For $`W=1/v_1\le1`$ the resulting mass relative to the symmetric window is at least $`b^k/4`$. For unbounded $`W`$ clipping alone limits that ratio to $`1/(2W)`$.

## 4. Three forbidden classes

We impose $`M\le k^2`$ only to cover the range where $`S`$ can determine the center. The proof does not use this cutoff.

**Proposition 4.1.** Under the hypotheses of Theorem 1.1 with $`M\le k^2`$, for each fixed real $`z`$,

```math
\Pr(L\ge S+z/k)\ge(1+C e^{3Fz/(2k)})^{-1}-o(1).
```

**Proof.** Put $`d=S+z/k`$ and $`Q=1/d`$. Since $`1\le F/k\le (1+\eta)/\eta`$ by integration of $`1/(1-x)`$, eventually $`d>0`$ and $`Q\asymp k/J`$. Consider integers $`n`$ in

```math
(2-2/J)Q<n<(2-1/J)Q.
```

For every invertible residue $`a`$ modulo $`n`$, taken up to sign, test time $`a^{-1}/n`$ using a modular inverse. The distances are multiples of $`1/n`$. Since $`1<nd<2`$, a strict hit is exactly a speed in one of $`0,a,-a`$ modulo $`n`$. These classes are distinct because a unit equal to its negative would force $`n\mid2`$. Opposite signs give reflected times with the same test.

Let $`W`$ count the tests.
To sum the totient, inclusion-exclusion over prime divisors gives $`\varphi(n)=n\sum_{\ell\mid n}\mu(\ell)/\ell`$, where $`\mu`$ is zero on nonsquarefree integers and otherwise the parity sign of the number of prime factors.
Writing $`n=\ell m`$ leaves a sum of $`m`$ over the scaled interval.
For endpoints $`x,y`$ of the original interval this sum is $`(y^2-x^2)/(2\ell^2)+O(Q/\ell+1)`$ by the triangular number formula, regardless of endpoint inclusion.
Sum through $`2Q`$.
Extending the main series to infinity costs $`O(Q)`$ and its coefficient is $`\sum\mu(\ell)/\ell^2=1/\zeta(2)`$ by absolutely convergent multiplication with $`\sum m^{-2}`$.
Halving for signs gives

```math
W=\frac{y^2-x^2}{4\zeta(2)}+O(Q\log Q)\asymp Q^2/J\asymp k^2/J^3.
```

The relative counting error is $`O(J^2/Q)=o(1)`$.

A single forbidden size is $`b=3M/n+O(1)`$ by counting complete blocks and a remainder. Any union of two has size $`O(MJ/k)`$. Uniformly for all such sizes the second sampling product in Section 2 yields

```math
\log P(b)=-Fb/M+O(kb^2/M^2)=-Fb/M+o(1).
```

Indeed on $`0\le x\le b`$, both $`M-x`$ and $`M-k-x`$ are bounded below by positive fixed multiples of $`M`$ eventually. The derivative of $`\log(1-k/(M-x))`$ has modulus $`k/((M-x)(M-k-x))`$. Summing the resulting errors at integers below $`b`$ gives $`O(J^2/k)`$. Write $`nd=2-\theta/J`$ with $`1<\theta<2`$. Expansion of the reciprocal gives

```math
3F/n=2J-3\log J+3Fz/(2k)+\theta+O((\log J+|z|)/J).
```

As $`F/M`$ is bounded, each success probability is comparable to $`W^{-1}e^{-3Fz/(2k)}`$ with constants independent of fixed $`z`$. In particular the count $`X`$ of successful tests has mean comparable to $`e^{-3Fz/(2k)}`$.

For two tests with intersection size $`I`$ the ratio of joint to product probability is $`\exp(FI/M+o(1))`$ uniformly. When denominators agree but signs represent distinct tests, the shared class consists precisely of the multiples of $`n`$. Thus $`FI/M\le F/n`$. There are at most $`2Q`$ partners per test. After dividing by $`(\mathbb E X)^2`$ the total from these ordered pairs is

```math
O_z\left(\frac JQ e^{(2J-3\log J)/3}\right)=o(1).
```

This uses the shared zero class only once in the union.

For distinct denominators, two prescribed classes intersect either trivially or in one class modulo $`nn'/\gcd(n,n')`$ by solving the two congruences. Hence

```math
I\le9\left(1+\frac{M\gcd(n,n')}{nn'}\right).
```

Since the gcd divides the nonzero difference, it is at most $`Q/J`$, so $`FI/M=O(1)`$. We claim that the sum of these exponents divided by $`W^2`$ tends to zero. The gcd term contributes at most

```math
O\left(\frac{k}{W^2}\sum_{n,n'\le2Q}\gcd(n,n')\right)
  =O(kQ^2\log Q/W^2)=o(1).
```

Here there are at most $`4Q^2`$ residue choices per denominator pair and the gcd sum is bounded by $`\sum_{\ell\le2Q}\ell(2Q/\ell)^2`$. The constant term contributes $`O(k/M)`$, sufficient if $`M/k\to\infty`$.

When $`M/k`$ is bounded, even the initial unit in the intersection estimate matters because $`M`$ can be much smaller than $`nn'`$.
Count pairs having any common speed directly.
Each $`w\le M`$ belongs to at most one test per denominator unless $`n\mid w`$, in which case at most $`2Q`$ tests use it.
Its degree is $`O(Q/J+Q\tau(w))`$, where the divisor count is uniformly $`k^{o(1)}`$.
Indeed for each $`\varepsilon>0`$ large primes satisfy $`a+1\le2^a\le p^{a\varepsilon}`$, and each remaining prime costs a finite factor $`\sup_{a\ge0}(a+1)p^{-a\varepsilon}`$.
Multiply over prime powers.
The sum of squared degrees divided by $`W^2`$ is at most $`O(MQ^2 k^{o(1)}/W^2)=o(1)`$.
Boundedness of the exponents proves the claim.
Every subsequence has a further subsequence of one of these two kinds.

On a bounded positive interval $`e^x-1\le Cx`$ by the mean value theorem. The individual probabilities divided by the mean are $`O(1/W)`$. Thus distinct denominators contribute at most $`1+o(1)`$ to the normalized second moment. The diagonal contributes $`1/\mathbb E X`$. Applying Cauchy-Schwarz to $`X`$ times the indicator of $`X>0`$ proves the proposition.

## 5. The upper bound by planar slices

**Proposition 5.1.** Under Theorem 1.1, for fixed $`z\ge0`$,

```math
\Pr(L\ge C_k+z/k)\le C e^{-3z/2}+o(1).
```

**Proof.** Put $`u=C_k+(z-1)/k`$ and $`D=Mu`$. Since $`(1-e^{-x})/x`$ is bounded above and away from zero on bounded positive intervals, $`ku\asymp B`$, $`D\to\infty`$ and $`1-2u`$ is bounded below by a positive constant eventually. Also

```math
Fu\ge(4/3)J-2\log J+(z-1)F/k.
```

An independent uniform translation of the grid of $`N`$ points loses at most $`1/(2k)`$ from the maximum. For any measurable region of times the expected number of grid successes at radius $`u`$ in it equals $`N`$ times the integral of $`P(b_u(t))`$ over that region, since each point is uniform. Null sets may therefore be dropped.

**The shortest vector.** Consider the lattice of points $`(uv,M(vt-p))`$ for integers $`v,p`$.
Its fundamental area is $`D`$.
The shortest nonzero sup norm $`h`$ satisfies $`h\le\sqrt D`$.
Indeed any square of side larger than $`\sqrt D`$ has two distinct points congruent modulo the lattice, by integrating its multiplicity on a fundamental cell.
Take differences and then let the side decrease, using discreteness.
A shortest vector is primitive, since dividing a common index factor would shorten it.
Choose its sign so its indices $`(n,p)`$ have $`n>0`$, possible since $`M>\sqrt D`$.
Write $`r`$ for the smaller absolute coordinate.
Discard rational $`t`$ so $`r>0`$.
Ties between shortest vectors may be settled in any measurable way, for instance by ordering their integer indices.

Lemma 5.2 (grid classification). Classify each translated grid point by its own shortest vector. A winning time gives a grid success by the Lipschitz estimate, even if the two points have different shortest vectors. A grid success with $`h<1`$ belongs to the following all-time event. Only for $`h\ge1`$ do we charge the expected number of successes.

For $`h<1`$ we have $`n<1/u`$ and $`\|nt\|<1/M`$. For each $`1\le m\le\lceil D\rceil-1`$ we have $`mn<M`$ and $`\|mnt\|<u`$. The forbidden subset of these multiples depends on $`n`$ alone. Even for existence over all times in this region a union over denominators suffices, costing at most

```math
u^{-1}P(\lceil D\rceil-1)\le u^{-1}e^{-Fu+F/M}=O(Jk^{-1/3})=o(1).
```

Counting grid points here would lose the saving.

**Lemma 5.3 (slice formula).** Reflect and interchange axes to put the vector at $`(h,r)`$.
The symmetric square of radius $`D`$ counts twice the hits and the origin up to bounded error.
Indeed the original inequalities are $`|v|\le M`$ and $`|vt-p|<u`$, with at most one $`p`$ per $`v`$, and opening the first faces costs at most two points.
By Bézout the primitive vector extends to a lattice basis.
Lines parallel to it through lattice points therefore have equations $`hY-rX=jD`$ for all integers $`j`$, and each has mesh $`h`$ along the first axis.
Only $`|j|\le h+r`$ matter.
On each line counting points differs from projected interval length divided by $`h`$ by at most one.
Integrate the number of lines at $`X=Dx`$ for $`-1<x<1`$.
The condition is $`|j+rx|<h`$, whose count almost everywhere is $`1+\lfloor h+rx\rfloor+\lfloor h-rx\rfloor`$.
Since $`r>0`$ equality at a face occurs at finitely many $`x`$.
At $`r=0,h=1`$ the open count would instead be one, explaining the null-set exclusion.
There are at most $`4h+1`$ lines.
Removing the origin and allowing two face points adds at most three to the discrepancy.
Thus the absolute error after halving is at most $`2h+2`$, and we obtain

```math
b_u(t)=D f(h,r)+O(h+1),\qquad
f(h,r)=\frac{1+2\mathbb E\lfloor h+U\rfloor}{h},\quad U\sim\mathrm{Unif}[-r,r].
```

**Lemma 5.4 (slice gap).** Always $`f\ge2-1/h`$ by dropping fractional parts at cost one. For $`1\le h\le3/2`$ the expected floor is at least $`h/2`$. Indeed for $`r<h-1`$ it is at least one. For $`h-1\le r\le1`$ the probability of reaching one is $`1/2+(h-1)/(2r)\ge h/2`$. For $`r>1`$ add the probability of reaching two, $`(h+r-2)/(2r)`$, giving $`1+(2h-3)/(2r)\ge h-1/2\ge h/2`$. Thus $`f\ge1+1/h\ge5/3`$. For $`3/2\le h<2`$ the sum of opposite floors is an integer strictly above $`2h-2\ge1`$, giving $`f\ge3/h`$. At $`h=2`$ those floors sum to three almost surely and $`f=2`$. For $`h>2`$ use $`2-1/h`$.

On $`|h-2|\le1/4`$, $`0<r\le1/2`$ we have

```math
f\ge3/2+(|h-2|+r)/10.
```

For $`r\le2-h`$ use $`3/h-3/2=3(2-h)/(2h)`$.
For $`r\le h-2`$ use $`1/2-1/h=(h-2)/(2h)`$ and $`h\le9/4`$.
Otherwise put $`\tau=(2-h)/r`$.
Only floors one and two occur, with probability $`(1-\tau)/2`$ of two.
Thus $`h(f-3/2)=1-\tau+3r\tau/2\ge3r/2`$ by minimizing the affine expression on $`[-1,1]`$.
This suffices since $`|h-2|<r`$.
Outside this neighborhood the gap is at least $`1/20`$.
For $`h\le7/4`$ use $`5/3`$ or $`3/h`$, and for $`h\ge9/4`$ use $`2-1/h`$.
In between with $`r\ge1/2`$, if $`h<2`$ then $`1/4<|U|<1/2`$ has probability $`1/(4r)\ge1/8`$.
The opposite floors then sum to three and elsewhere to at least two, giving $`f\ge(3+1/8)/2`$.
For $`h\ge2`$ their sum is at least three almost surely, giving $`f\ge4/h`$.

**Minor arcs.** On $`h\ge B^2`$, $`h^2\le D`$ gives $`b_u\ge2D-O(D/B^2)`$. If $`M\le k^{11/10}`$, the grid expectation here is bounded by $`\exp(B-2Fu+O(Fu/B^2))=o(1)`$ since $`B\le2.1J`$ and $`Fu=O(B)`$. Otherwise $`F/k=1+O(k/M)`$ by the log series, and

```math
kT-k^2T/F=O(Bk/M)=o(1)
```

since $`\log(kM)/M`$ decreases in this range. Use the first sampling bound. Writing $`w_T=e^{-B/k}`$, the base is at most $`w_T+(-2(z-1)+o(1))/k`$ since $`ku/B^2=o(1)`$. Now $`Nw_T^k=1`$ and $`w_T`$ stays above a positive constant. The inequality $`1+x\le e^x`$ gives $`O(e^{-2z})`$ after taking powers, absorbing $`2/w_T`$ in the constant.

**Intermediate arcs.** The set $`h\le A`$ has measure at most $`2A^2/(Mu)`$ by summing $`\|nt\|\le A/M`$ for $`n\le A/u`$. For sufficiently large fixed $`A`$ and $`A<h<B^2`$, $`b_u\ge1.8D`$ eventually since $`h/D\le D^{-1/2}`$ even at linear height. Its grid expectation is at most

```math
2kB^4u^{-1}e^{-1.8Fu}.
```

For $`B\le J^2`$ this is $`O(k^{-0.4}J^{7+3.6})=o(1)`$ since $`1/u=O(k/J)`$. For $`B>J^2`$, $`Fu\ge ku\asymp B`$ dominates $`2J+4\log B`$, so again this vanishes. The same latter argument removes all $`1\le h\le A`$ when $`B>J^2`$, using $`b_u\ge1.5D-O_A(1)`$ and $`F/M=O(1)`$.

**Major arcs.** Remain in $`B\le J^2`$ and $`1\le h\le A`$.
Outside the local neighborhood the grid expectation is $`O((k/u)e^{-(1.5+\epsilon)Fu})=o(1)`$ for the fixed gap $`\epsilon>0`$, since the extra factor $`k^{-4\epsilon/3}`$ beats every power of $`J`$.
Inside, group by $`j=\lfloor J(|h-2|+r)\rfloor`$ and put $`\rho=(j+1)/J`$.
One coordinate of the vector is within $`\rho`$ of two in modulus, the other within $`\rho`$ of zero.
In either ordering there are $`O(1+\rho/u)=O(\rho/u)`$ choices for $`n`$, because $`u=O(J^2/k)=o(1/J)`$.
For each, uniformity of $`nt`$ modulo one costs $`O(\rho/M)`$ in measure for the other coordinate.
The expected number in this shell is at most

```math
C\frac{k}{u}\frac{(j+1)^2}{J^2}\exp(-3Fu/2-j/10),
```

using $`Fu/J\ge1`$ eventually. Summing the convergent weighted geometric series gives $`O(e^{-3z/2})`$ since $`(k^2/J)J^{-2}e^{-2J+3\log J}=1`$ and $`1\le F/k\le C`$. Combining the regions proves Proposition 5.1.

## 6. Continuous time and the lower window

The next estimate works without arithmetic hypotheses on the speeds. It identifies the exponential scale using two independent times. The finer interval estimate will require resolving the exceptional pairs on that scale.

**Lemma 6.1 (correlation kernel).** On the orbit probability space of Section 3 let $`I_v`$ indicate a closed hit of phase length $`q`$, including the prescribed translation. Put $`g=M^{-1}\sum_v I_v`$, $`G_0=1+\log M`$, and

```math
R_{uv}=\int(I_u-q)(I_v-q),\qquad
\Delta(t,s)=M^{-1}\sum_v(I_v(t)-q)(I_v(s)-q).
```

For independent orbit points $`t,s`$,

```math
\int \Delta^2=M^{-2}\sum_{u,v}R_{uv}^2\le3G_0q^2/M,\qquad
\int(g-q)^2\le q\sqrt{3G_0/M}.
```

**Proof.** For irrational speed ratio every nonzero two-dimensional character has nonzero frequency, giving independent uniform phases. Otherwise write the speeds as coprime integer multiples of a common positive speed and call the larger integer $`h`$. Conditional on the phase of the larger, the common phase is uniform on a translated grid of $`h`$ points. Multiplication by the smaller integer permutes the residue classes. A translated interval of length $`q`$ contains between $`hq-1`$ and $`hq+1`$ grid points by rounding, so integrating on the larger hit gives $`|R_{uv}|\le q/h`$, including $`h=1`$.

For each fixed speed at most $`2h`$ ratios have height $`h`$. Through $`M`$ their squared bounds sum to at most $`2q^2G_0`$, by comparison of the harmonic sum with an integral. Beyond $`M`$ at most $`M`$ terms remain, each at most $`q^2/M^2`$. Expanding the square of $`\Delta`$ separates the time integrals, proving the first bound. The second is Cauchy-Schwarz on the average of $`R_{uv}`$.

For fixed $`k`$ and prescribed starting positions, Beck and Everett [2, Corollary 6] extend [4] to give clearance at least any fixed $`0<\lambda<1/2`$ with probability tending to one for uniform integer samples as $`M\to\infty`$. Here dimension grows and the population may consist of arbitrary distinct positive reals.

**Proposition 6.2 (arbitrary populations at large height).** For fixed $`0<a<1`$ and $`M\ge k^{12}`$, uniformly in the population and phases,

```math
\Pr\left(L_{\mathbb R}(V;\psi)>(1-M^{-a/k})/2\right)\longrightarrow1.
```

**Proof.** Set $`w=M^{-a/k}`$, $`q=1-w`$, $`z=w^2/(kG_0)`$. Retain the region $`G`$ where $`|g-q|\le z`$, of measure $`m`$. Lemma 6.1 and Chebyshev give

```math
1-m\le q\sqrt{3G_0/M}/z^2\le\sqrt3 k^2 G_0^{5/2}M^{-1/2+4a/k}=o(1).
```

Indeed $`k^2\le M^{1/6}`$ and eventually $`4a/k<1/12`$, so even the logarithmic factor is absorbed. First sample independently with replacement. Let $`X`$ be uncovered measure in $`G`$. A single draw avoids both times with probability

```math
w^2-w(g(t)+g(s)-2q)+\Delta(t,s),
```

by expanding the product of the two non-hit indicators. On $`G^2`$ with $`|\Delta|\le z`$ this is at most $`w^2+3z`$. Elsewhere in $`G^2`$ bound by one marginal, at most $`w+z`$. Independence of draws and integration give

```math
\mathbb E X\ge m(w-z)^k,\qquad
\mathbb E X^2\le(w^2+3z)^k+\frac{3G_0q^2}{Mz^2}(w+z)^k.
```

The squared mean divided by $`w^{2k}`$ has lower limit at least one since $`kz/w\le1/G_0`$. On the same scale the first upper term is at most $`e^{3/G_0}`$. The other is at most $`3e^{1/G_0}G_0^5 M^{a-1+4a/k}`$ since $`kq\le a\log M`$ by $`1-e^{-x}\le x`$. Eventually $`4a/k<(1-a)/2`$, so this tends to zero. Cauchy-Schwarz gives $`\Pr(X>0)\to1`$. Conditional on no repetition the unordered sample is uniform. Redraw independently as a subset upon collision, changing any event probability by at most $`\binom k2/M=o(1)`$. Strict clearance follows by the open-set argument in Section 3.

Consequently for $`2k\le M\le e^k`$ all populations have clearance greater than $`\log M/(384k)`$ with probability tending to one. Below $`k^{12}`$ use Theorem 1.2, and above it take $`a=1/2`$ and $`1-e^{-x}\ge x/2`$ for $`0\le x\le1`$. For $`M>e^k`$ the latter argument gives clearance greater than $`(1-e^{-1/2})/2`$ eventually. The high-side integer cutoff for $`e^k>k^{12}`$ is $`46`$ since $`12\log45>45`$, $`12\log46<46`$ and $`x-12\log x`$ increases for $`x>12`$. In particular superpolynomial supplies cannot keep typical clearance of order $`J/k`$.

**Proposition 6.3 (regular times).** Consider the interval population with $`M\ge k^{1+\epsilon}`$ for a fixed positive $`\epsilon`$. Assume $`\limsup(\log M)/k=c_*<\infty`$. Put $`d=T+z/k`$ for fixed real $`z`$, $`q=2d`$ and $`w=1-q`$. Then

```math
\Pr(L\ge d)\ge\left(1+\frac{C(w_0)}{Nw^k}\right)^{-1}-o(1),\qquad
w_0=\tfrac12 e^{-(c_*+1)}.
```

**Proof.** Eventually $`w=e^{-B/k}-2z/k\ge w_0`$ and $`kd\asymp B`$. In this proof $`D=Md`$, $`R=B^{20}`$ and $`\sigma=B^{-3}`$. For every fixed $`A>0`$, $`D/B^A\to\infty`$ and $`k^2d/M=o(1)`$. Indeed if $`B\le J^2`$, use $`M/k\ge k^\epsilon`$ against powers of $`J`$. Otherwise $`M=e^B/k`$ and $`J<\sqrt B`$, so $`M/k`$ dominates every power of $`B`$. All estimates below hold uniformly in the retained times.

**Removing exceptional single times.** Retain $`t`$ if the lattice

```math
\Lambda_t=\{(v/M,(vt-p)/d):v,p\in\mathbb Z\}
```

has shortest nonzero sup norm at least $`D^{-2/3}`$. A shorter vector has, after a sign change, $`1\le v\le MD^{-2/3}`$ and $`\|vt\|\le dD^{-2/3}`$. The case $`v=0`$ would have norm at least $`1/d`$. Summing over $`v`$ discards measure at most $`2D^{-1/3}`$. The dual lattice consists of vectors whose scalar products with the lattice are integers. In the plane rotating a basis by a right angle and dividing by its signed determinant gives a dual basis up to signs and order, by taking scalar products. The area here is $`1/D`$, so the dual minimum is at least $`D^{1/3}`$.

**Counting pairs.** For retained $`t,s`$ use the lattice and dual

```math
\Lambda=\{(v/M,(vt-p)/d,(vs-\ell)/d)\},\qquad
\Lambda^*=\{(M(c-at-bs),da,db)\},
```

with independent integer indices in each description. Pairing the vectors gives $`cv-ap-b\ell`$, and varying the primal indices separately proves the dual description. The determinants in modulus are $`1/(Md^2)`$ and $`Md^2`$. Counting primal points in $`(0,1]\times(-1,1)^2`$ gives the joint strict hit count since $`d<1/2`$ makes each integer correction unique.

We need a bound for all nonzero dual vectors in a cube, including multiples along a short line when another independent vector is present. Every nonzero primal vector has sup norm at least $`D^{-2/3}`$ because at least one projection onto coordinates $`(1,2)`$ or $`(1,3)`$ is nonzero. For any independent dual vectors $`u_1,u_2`$,

```math
u_1\times u_2=Md^2 v,\qquad 0\ne v\in\Lambda.
```

Indeed for a dual basis matrix $`A`$ and integer columns $`m,n`$, the cross product of $`Am,An`$ equals $`(\det A)A^{-{\mathsf T}}(m\times n)`$ by taking scalar products with $`Ax`$ and expanding determinants. Absorb orientation into $`v`$. Thus every rank-two plane generated by dual points has lattice area at least $`Md^2D^{-2/3}=dD^{1/3}`$ by applying this to a basis of the full plane intersection.

For $`Y\ge1`$ let the span of points in $`[-Y,Y]^3`$ have dimension $`j`$.
When $`j=2,3`$, choose $`j`$ independent points from the cube.
Rounding coefficients in this basis approximates every point of the span to Euclidean distance at most $`j\sqrt3Y/2`$.
Hence the nearest-point cells of the full lattice in the span have this radius bound.
Their interiors are disjoint, ties lie on countably many bisectors of measure zero, and translation tiles the span, so each cell has volume the covolume by integration on a fundamental parallelepiped.
Cells centered in the cube fit in a ball of radius $`O(Y)`$ in the span.
Division by the respective covolumes bounds the total count by

```math
O\left(\frac{Y^2}{dD^{1/3}}+\frac{Y^3}{dD}\right).
```

In rank one the count is $`O(1+Y/d)`$ because a nonzero dual point has either a nonzero last coordinate pair or first coordinate of modulus at least $`M`$. Rank zero contributes only the origin.

**Lemma 6.4 (Poisson summation).** For either the planar or spatial counting box, move each face outward or inward by $`\sigma`$ and convolve with a nonnegative smooth function of integral one supported in the sup ball of radius $`\sigma`$, obtained by rescaling a fixed bump. Call the resulting functions $`\phi_+,\phi_-`$. They sandwich the indicator even at its half-open faces, since touching a support face alone has zero integration measure. Their integrals differ from the box volume by $`O(\sigma)`$. With Fourier kernel $`e^{-2\pi i x\cdot\xi}`$,

```math
|\widehat\phi_\pm(\xi)|\le C_m(1+\sigma\|\xi\|_\infty)^{-m}.
```

Indeed the box transform is bounded by its volume and integration by parts $`m`$ times in a largest coordinate gives the decay for the rescaled bump.
Periodize each smooth function over the lattice.
Integration over one cell unfolds its Fourier coefficients to the transform on the dual divided by covolume.
Absolute convergence follows from the decay and polynomial lattice counts, and the resulting continuous series equals the periodization.
Indeed in lattice basis coordinates their difference has every coefficient zero.
Each product Fejér mean therefore vanishes, and the uniform approximation in Corollary 3.2 forces the difference to vanish.
Evaluating at zero gives $`\sum_{v\in\Lambda}\phi(v)=(\det_{+}\Lambda)^{-1}\sum_{\xi\in\Lambda^*}\widehat\phi(\xi)`$, where $`\det_{+}`$ denotes covolume and $`\Lambda`$ here denotes either counting lattice.

Divide by $`M`$.
In three dimensions the multiplier of the dual sum is $`d^2`$.
In shells $`Y<\|\xi\|_\infty\le2Y`$, $`Y=2^iR`$ for $`i\ge0`$, the preceding counts give after multiplication a bound $`O(dY^3)`$ before decay, with constant $`4096`$.
Indeed in the doubled cube the cells above lie in a ball of radius $`5\sqrt3Y<9Y`$.
Its area or volume is below $`4096Y^j`$.
Divide by $`dD^{1/3}`$ or $`dD`$ and use $`D\ge1`$.
In rank one there are at most $`1+4Y/d`$ multiples, and rank zero contributes nothing to the shell.
Summing the resulting decaying bound costs a geometric factor $`128/127`$.
Thus with $`m=10`$ the tail is $`O(d B^{30}R^{-7})=o(d/B^3)`$.
In the plane the multiplier is $`d`$, and separation by $`D^{1/3}>R`$ gives at most $`O(Y^2)`$ points by disjoint squares, with no short nonzero points.
This proves the marginal hit fraction is $`2d+O(d/B^3)`$.

If the short spatial points through radius $`R`$ span zero or at least two dimensions, the joint fraction is $`q^2+O(d/B^3)`$. Indeed the zero term contributes $`4d^2+O(d^2\sigma)`$ and in rank at least two the entire short contribution apart from zero is bounded by $`O(dR^2/D^{1/3}+dR^3/D)=o(d/B^3)`$ by the cell estimate. The use of the full plane intersection here prevents an extra uncounted short line.

**Lemma 6.5 (rank-one law).** Otherwise take a primitive generator with indices $`(a,b,c)`$ and put $`e=M(at+bs-c)`$. Neither $`a`$ nor $`b`$ can vanish, since this would give a planar dual vector shorter than its minimum. The generator has $`|a|,|b|\le R/d`$, $`|e|\le R`$.

Extending the line to all multiples costs at most the absolute tail already estimated. The joint hit fraction, up to $`O(d/B^3)`$, equals the probability of two strict hits for uniform $`x\in[0,1]`$ and uniform phases on the fiber

```math
ay+by'=ex\pmod1.
```

To see this, choose $`y`$ uniform and then $`y'`$ uniformly among the $`|b|`$ solutions. This is translation invariant under the kernel of the displayed homomorphism. Averaging a character of indices $`(i,j)`$ first in $`y'`$ kills it unless $`j=nb`$ for some integer $`n`$. Integration in $`y`$ then requires $`i=na`$, leaving $`e^{2\pi i nex}`$. This proves the annihilator assertion even for disconnected fibers and gives both uniform marginals.

Periodize $`\phi_\pm(x,y/d,y'/d)`$ in the last two variables with period one.
Its coefficient at $`(na,nb)`$ equals $`d^2`$ times the partial Fourier transform of $`\phi_\pm`$ at $`(dna,dnb)`$.
Multiply by the surviving character and integrate $`x`$ over the real line.
The result is exactly the line sum with frequencies $`(-ne,dna,dnb)`$ and multiplier $`d^2`$.
Smoothness and compact support justify the integrations.
Replacing the smoothed function by the original box costs $`O(d\sigma)`$ since each phase boundary strip has length $`O(d\sigma)`$ and on the two end strips in $`x`$ of total length $`O(\sigma)`$ even one enlarged hit has probability $`O(d)`$.
Eventually $`d(1+2\sigma)<1/2`$ by $`w\ge w_0`$, so there is no multiplicity.
Explicitly, the line integral is $`d^2\sum_{n\in\mathbb Z}\widehat\phi_\pm(-ne,dna,dnb)`$, since the positive character in $`x`$ reverses the first Fourier sign.
Each marginal costs at most $`8d\sigma`$ on the phase strips for $`0<x<1`$.
The end strips cost at most $`4\sigma\cdot 3d`$ together for $`\sigma\le1/4`$.
Thus the replacement costs at most $`28d\sigma`$.

**Lemma 6.6 (fiber loss).** Write $`m=\max(|a|,|b|)`$.
Conditioning in the direction leaving $`m`$ solutions shows that the joint probability is at most $`q(q+1/m)`$.
For $`m\ge2`$ it is also at most $`q-c_1d`$ with $`c_1>0`$ depending only on $`w_0`$.
Indeed for $`q\le1/4`$ the conditional bound is at most $`3/4`$, and for $`m\ge2/w_0`$ it is at most $`1-w_0/2`$.
In fact translate the grid coordinate by $`\lfloor m/2\rfloor/m`$, preserving the law and the other indicator.
This separation $`s`$ lies in $`[1/3,1/2]`$.
The two translates of the grid indicator disagree with probability $`2\min(q,1-q,s)`$ by interval overlap.
By the triangle inequality this is at most twice the disagreement probability of the original pair, which itself equals twice the loss from $`q`$ by uniform marginals.
Since $`q=2d`$, we may take $`c_1=\min(w_0,1/3)`$.

For $`m=1`$ reflection reduces the two hits to intersecting equal arcs translated by $`ex`$. At circular separation $`r`$ the intersection length is $`(q-r)_++(q-1+r)_+`$ by lifting the arcs. Thus the average loss from $`q`$ is

```math
\int_0^1\min(q,w,\|ex\|)\,dx\ge c_2\min(d,|e|).
```

For $`|e|\le1`$ integrate on $`[1/4,1/2]`$ where the norm is at least $`|e|/4`$. For $`|e|\ge1`$ complete periods cover at least half the integration length and half of each period has norm at least $`1/4`$. These give $`c_2=\min(1/4,w_0)/4`$.

**Integration of the second moment.** Let $`X`$ be the measure of retained times avoiding strict hits for the sample. At a retained time the hit fraction $`p=q+O(d/B^3)`$ satisfies $`1-p\ge w_0/2`$. The sampling factors $`1-p/(1-i/M)`$ differ from $`1-p`$ by $`O(di/M)`$ for $`0\le i<k`$, so their log product is

```math
k\log w+O_{w_0}(kd/B^3+k^2d/M)=k\log w+o(1).
```

Since the retained measure tends to one, $`\mathbb E X=(1+o(1))w^k`$. For pairs with joint hit fraction at most $`q^2+O(d/B^2)`$ the fraction avoiding both is at most $`w^2+O(d/B^2)`$ by inclusion-exclusion. Sampling without replacement raises this upper bound to the $`k`$th power at most, giving $`(1+o(1))w^{2k}`$ since $`kd/B^2=o(1)`$.

This covers rank zero and higher rank as above, and $`m>B^2`$ by the grid bound. It also covers $`|e|>B^5d`$. Indeed as a function of fiber shift the conditional joint probability is periodic, nonnegative and has mean $`q^2`$, since averaging the shift gives independent uniform phases. Averaging over length $`|e|`$ costs at most $`(1+1/|e|)q^2`$ by completing the last partial period. The remaining coefficient pairs number $`O(B^4)`$ and their strips have total measure $`O(B^9d/M)`$ by uniformity modulo one.

Except for $`m=1`$, $`|e|<d`$ taken together, the loss estimates give joint avoidance at most $`w-c_3d`$ for one draw after absorbing the smoothing error. The integrated sample contribution is therefore

```math
O(B^9 d w^k e^{-c_3kd}/M)=o(w^{2k}).
```

Indeed $`Nw^k=(1-2z e^{B/k}/k)^k`$ stays between positive constants for fixed $`z`$, so division by $`w^{2k}`$ leaves at most a constant times $`B^9kd e^{-c_3kd}`$, tending to zero. On the unit exceptions the single-draw bound is $`w-c_2|e|+O(d/B^3)`$. Taking powers costs at most $`Cw^k e^{-c_2 k|e|}`$ by $`w_0\le w\le1`$. For each of the four sign choices the signed error has density $`1/M`$ on $`[-d,d]`$ before restriction. Integration costs at most

```math
C(w_0)\frac{w^k}{M}\int_0^d e^{-c_2kx}\,dx\le C'(w_0)w^k/N.
```

Together $`\mathbb E X^2\le(1+o(1))w^{2k}+C'(w_0)w^k/N`$. Cauchy-Schwarz proves Proposition 6.3.

**Completion of Theorem 1.1.** The comparison of centers reduces to comparing $`(4/3)J-2\log J`$ with $`kT`$, increasing in $`M`$.
At $`M=k^2`$ the latter is $`(3/2)J+o(1)`$, and at $`M=k^{11/10}`$ it is $`(21/20)J+o(1)`$ by Taylor expansion.
Thus when $`S`$ wins we can use Proposition 4.1, and otherwise Proposition 6.3 applies with $`kT/F=T+o(1/k)`$ by Section 5.
In the second case $`C_k\le T`$, so the lower bound at $`T+z/k`$ also holds at $`C_k+z/k`$.
For $`z<0`$ we have $`\liminf Nw^k\ge e^{-2z}`$ by the displayed formula for $`Nw^k`$.
The two lower bounds therefore approach one as the fixed shift tends to minus infinity after taking lower limits in $`k`$.
Proposition 5.1 gives the other tail.
Both estimates hold along either subsequence of winning centers, including ties.

Choose a fixed $`z>0`$ so large that the limiting upper bound at $`C_k+z/k`$ is below one half. At $`C_k+(z+1)/k`$ the lower limit of the success probability is positive by the same two propositions since $`F/k`$ and $`e^{B/k}`$ are bounded. For any deterministic center, compare it to the midpoint of these thresholds. On one side the upper event forces deviation at least $`1/(2k)`$, on the other the lower event does. Their probabilities are bounded below uniformly eventually, proving the width claim.

For finite $`\lambda>1`$ use $`F/k\to\lambda\log(\lambda/(\lambda-1))`$ and $`B/J\to2`$.
For diverging $`M/k`$ use $`F/k\to1`$.
When $`B=o(k)`$ we have $`kT\sim B/2`$, giving the polynomial and intermediate rows and the equality of leading coefficients at $`\alpha=5/3`$.
When $`\log M/k\to c>0`$ finite, $`T\to(1-e^{-c})/2`$.
At window precision the correction to $`(1-M^{-1/k})/2`$ is $`M^{-1/k}J/(2k)+O(J^2/k^2)`$ by expanding $`e^{-J/k}`$.
At infinite rate Proposition 6.2 and $`L\le1/2`$ suffice.
For zero rate even without separation from full sampling, Lemma 2.3 at any fixed positive radius with half that radius as grid loss gives exponential decay against $`\exp(o(k))`$ points.
Thus convergence holds also at the two endpoint limits.
In testing $`|L-L_*|>\varepsilon`$ for any limiting value $`L_*`$, the lower event is empty if $`L_*-\varepsilon\le0`$ and the upper event is empty if $`L_*+\varepsilon\ge1/2`$, including equality.
Taking $`L_*=1/3`$ gives the rate $`\log3`$.
For ratios separated to either side of this rate the corresponding probability conclusions follow by passing to convergent subsequences in the extended rate interval.

For completeness the interval satisfies $`\Pr(L\ge B/k)=o(1)`$ uniformly for $`M\ge2k`$. Above $`B/k=1/2`$ the event is impossible. Otherwise $`B/k`$ is bounded, so the upper proof applies. We have $`kC_k\le\max\{(4/3)J,B/2\}`$ eventually and $`B\ge2J`$. Thus $`B-kC_k\to\infty`$ and any fixed positive shift is eventually admissible. Taking the shift to infinity proves the assertion.

## 7. Positive measure and further questions

**Proof of Theorem 1.3.** Start with independent draws with replacement, $`q=2/k`$, and let $`Y`$ be uncovered circle length for closed hits. In either interval each integer speed gives uniform phase, so $`\int g=q`$. Jensen gives

```math
\mathbb E Y=\int(1-g)^k\ge(1-q)^k\ge(7/8)^{16}>1/10.
```

Indeed the derivative of $`x\log(1-2/x)`$ is $`\log(1-y)+y/(1-y)`$ at $`y=2/x`$. This expression starts at zero for $`y=0`$ and has derivative $`y/(1-y)^2\ge0`$ with respect to $`y`$.

Use Lemma 6.1 with time on the circle. For both intervals each reduced ordered pair of height $`h\ge2`$ has at most $`2M/h`$ possible multiples. There are at most $`2h`$ such reduced pairs and exactly $`M`$ diagonal pairs in the population. Thus

```math
\|\Delta\|_2^2\le\frac{q^2}{M^2}\left(M+4M\sum_{h\ge2}h^{-2}\right)\le5q^2/M,
```

where $`1/h^2\le1/(h-1)-1/h`$. Put $`C(t,s)=\operatorname{Cov}_v(I_v(t),I_v(s))`$ with $`v`$ uniform in the population. For functions write $`(a\otimes b)(t,s)=a(t)b(s)`$. Expanding about the two means gives

```math
\Delta=C+(g-q)\otimes(g-q).
```

For any real bounded function $`a`$ the inner product $`\langle C,a\otimes a\rangle`$ is the variance over $`v`$ of $`\int I_v a`$ by expansion. In particular the cross term in the squared norm is nonnegative, so $`\|C\|_2\le\|\Delta\|_2`$ and $`\|g-q\|_2^2\le\|\Delta\|_2`$.

Let $`A=(1-g)\otimes(1-g)`$.
The one-draw joint avoidance probability equals $`A+C`$.
Independence and Fubini identify $`\operatorname{Var}Y`$ with the integral of $`(A+C)^k-A^k`$.
Both bases lie in $`[0,1]`$, hence Taylor's second derivative bound makes the integrated remainder at most $`\binom k2\|C\|_2^2`$.
The first-order integral is $`k\langle C,f\otimes f\rangle`$ for $`f=(1-g)^{k-1}`$.
Each row integral of $`C`$ is zero since the second hit indicator integrates to the same $`q`$ for every speed.
Symmetry gives zero column integrals too.
Thus subtracting $`(1-q)^{k-1}`$ from both factors leaves the inner product unchanged.
By Cauchy-Schwarz and the derivative bound $`k-1`$, this term is at most

```math
k\|C\|_2(k-1)^2\|g-q\|_2^2\le k(k-1)^2\|\Delta\|_2^2.
```

The two coefficients sum to at most $`k^3`$. Substitution gives $`\operatorname{Var}Y\le20k/M`$. The gap from the lower mean bound to $`1/50`$ is $`2/25`$. Chebyshev and the collision coupling of Proposition 6.2 therefore give

```math
\Pr(p_k(V)\le1/50)\le3125k/M+\binom k2/M\le200k^2/M
```

since $`3125/16+1/2<200`$. The bound is valid also when its right side exceeds one.

**Open problems.** Does $`k(L-C_k)`$ have a limiting law along sequences with fixed limiting sampling fraction and exponential rate away from the crossover? Near $`M\asymp k^{5/3}/J^4`$ both mechanisms compete. A joint limit for counts of rational witnesses and connected components at regular times would distinguish a genuine interaction from an independent superposition. The range $`M-k=o(k)`$ also requires separate analysis.

A universal vanishing upper bound at linear height for arbitrary populations is impossible. Every subset of the integers in $`[M,2M)`$ has clearance at least one third at $`1/(3M)`$ without shifts, since all phases then lie in $`[1/3,2/3)`$. Rationally independent speeds even give supremum one half by the orbit argument. A meaningful upper-bound problem is to identify population hypotheses weaker than consecutiveness which still force typical clearance $`O(J/k)`$.

## Appendix A. Verification and repository map

The companion verify_paper.py runs with Python 3 under the optimization and bytecode flags -OB via reproduce.sh. Failed checks raise exceptions. It uses integers and rational fractions, including rational series enclosures for numerical comparisons. The source snapshot is manthedan/lonely-runner at commit 72ef57a65352ff03ba0a305393aad002138e5320. The following identifiers refer to native/replays in that snapshot. The checks test finite instances and algebraic steps. The limiting arguments rely on the proofs above.

**Section 2.** Remark 2.1 belongs to THM_W46C_RATIONAL, checked by endpoints and check_oracle_and_endpoints against exact piecewise-linear maxima. Lemmas 2.2 and 2.3 correspond to THM_W42D_FLOOR and THM_W42D_NET, checked by audit_floor and audit_net_and_sign_repair.

**Section 3.** Lemma 3.1 and Corollary 3.2 use THM_W41B_LINEAR and THM_W42D_SHIFT, tested by audit_linear and audit_shift_and_doob. Theorem 1.2 strengthens THM_W44C_SAMPLE by retaining the convex product and changing the rank cutoff. The original finite-window argument is tested by audit_sample and the additional constants by check_lap_constants. Proposition 3.3 is THM_W44C_BOHR, tested by audit_bohr.

**Sections 4 and 5.** Proposition 4.1 corresponds to THM_W46C_RATIONAL, with check_rational_witnesses_and_linear_height testing short intervals and common classes. Proposition 5.1 corresponds to THM_W46C_UPPER. The tests check_lattice_slice_and_repairs and check_arc_examples include open faces, the failure at zero transverse coordinate, the local gap and both short and long shortest vectors.

**Sections 6 and 7.** Lemma 6.1 and Proposition 6.2 correspond to OBJ_W42D_KERNEL, THM_W42D_PAIR and THM_W42D_BRIDGE, checked by audit_pair_and_bridge_identities.
Proposition 6.3 is THM_W46C_REGULAR, tested by check_3d_duality_cofactor_and_fibers.
Theorem 1.1 uses OBJ_W46C_CENTER, THM_W46C_WINDOW, THM_W42D_INTERVAL and THM_W42D_PHASE, with check_window_algebra and audit_interval_and_phase.
Theorem 1.3 is THM_W41B_HEIGHT, tested by audit_height.
For example, with $`M=2^{20}`$, $`k=2`$, $`u=1/4`$ the two tests use $`t=1/n+1/(10Mn)`$.
At $`n=7`$ the shortest coordinates in decreasing order are $`(7/4,1/10)`$ and $`f=12/7`$.
At $`n=1024`$ they are $`(256,1/10)`$ and $`f=2`$, with $`256>B^2`$.
In each case the candidate vector comes from index $`n`$.
A smaller positive index has second coordinate of modulus at least $`M/n-1/10`$, and a larger index already exceeds the proposed length in the first coordinate.
The tiny positive shift moves every residue by less than one grid spacing, so the checker counts complete arithmetic progressions by testing their endpoints.
The zero transverse coordinate at $`h=1`$ serves as a negative control for applying the integrated floor formula without its positivity hypothesis.

The companion adds directed rational bounds for the conditional survival product and the two branches of the center, adapting tests from the Anthropic model audit. It incorporates the corresponding audit routines from wave42a, wave43b, wave45a and wave46d and the exact maximum routine from native/oracle.py.

## References

[1] N. Alon, The chromatic number of random Cayley graphs, European Journal of Combinatorics 34 (2013), 1232–1243.

[2] M. Beck and S. Everett, Lonely Runner Relations, arXiv:2609.06259v3 (2026).

[3] T. W. Cusick, View-obstruction problems in n-dimensional geometry, Journal of Combinatorial Theory, Series A 16 (1974), 1–11.

[4] S. Czerwiński, Random runners are very lonely, Journal of Combinatorial Theory, Series A 119 (2012), 1194–1199. arXiv:1102.4464.

[5] N. Kravitz, Barely lonely runners and very lonely runners: a refined approach to the lonely runner problem, Combinatorial Theory 1 (2021), Paper 17.

[6] G. Perarnau and O. Serra, The Lonely Runner Conjecture turns 60, arXiv:2409.20160v3 (12 August 2025), Computer Science Review.

[7] L. Rifford, On the time for a runner to get lonely, Acta Applicandae Mathematicae 180 (2022), Paper 15. arXiv:2111.13688.

[8] J. M. Wills, Zwei Sätze über inhomogene diophantische Approximation von Irrationalzahlen, Monatshefte für Mathematik 71 (1967), 263–269.

[9] T. Tao, Some remarks on the lonely runner conjecture, Contributions to Discrete Mathematics 13 (2018), 1–31.

[10] X. Hu and Y. Jing, Near optimal gap in the Lonely Runner Conjecture, arXiv:2610.23790 (2026).
