# A sparse example defeating every fixed degree

[Statement and proof index](README.md)

## 1. The claims

Take any fixed $`0\le\alpha<1/2`$. There are sets of $`N`$ distinct positive integer speeds along a sequence $`N\to\infty`$, split into

```math
A=\{1,\ldots,\lfloor\alpha N\rfloor\},
  \qquad B=H B_0,\qquad H=N^4.
```

Here $`B_0`$ lies in $`[M,3M]`$ with $`M=o(N^2)`$ and $`M/N\to\infty`$. It has additive energy $`o(N^3)`$, meets every arithmetic progression of $`O(N)`$ terms in $`o(N)`$ elements uniformly for each fixed bound, and all but $`o(N^2)`$ of its ordered pairs have reduced height greater than $`CN`$ for every fixed $`C`$. The same statements hold for $`B`$.

Let $`F`$ be the times missed by $`A`$ at radius $`1/N`$, of measure at least $`1-2\alpha`$. Count **distinct** hit centers from $`B`$ at the same radius. Then on $`F`$,

* $`X`$ converges in law to a Poisson variable of mean $`\mu_0=2(1-\alpha)`$, with convergence of its first two moments.
* $`\mathbb E_F X^3\to\infty`$.
* For every fixed degree $`d`$,

```math
\sup_{\deg P\le d}
  \frac{|\mathbb E_F P(X)|^2}
{\mathbb E_F[(1+X)|P(X)|^2]}
\ \longrightarrow\ \frac1{1+\mu_0},
\tag{7}
```

where the denominator must be positive. Thus count polynomials do no better in the limit than constants. This value is below $`(28-8\mu_0+\mu_0^2)/40`$ throughout $`1\le\mu_0\le2`$.

In contrast, the Fourier test in [the sampling inequality, §§2–4](certificate.md) at $`\lambda=1`$ exceeds that threshold by a fixed amount for all sufficiently large $`N`$. Indeed (4) there applies to the limiting bounded expectation. Use $`H[-R N M,R N M]`$ for a sufficiently large constant $`R`$ depending only on $`\alpha`$, by (6) with $`r_v=H`$.

## 2. Constructing the lists

Let $`L\to\infty`$ through integers. Set

```math
N=\lceil L^2(\log L)^{1/4}\rceil,\qquad
D=64LN,\qquad M=DL,\qquad
W=\{a+Db:1\le a\le L,\ L<b\le2L\}.
```

Use $`B_0=W\cup R`$ with $`R`$ a uniformly random set of $`n=N-\lfloor\alpha N\rfloor-L^2`$ distinct integers from $`[M,2M)`$. The probability of overlap with $`W`$ is at most $`nL^2/M=O(1)`$, so we will choose $`R`$ conditioned to avoid $`W`$ after proving properties of probability tending to one. Indeed the exact product for avoidance has factors $`1-|W\cap[M,2M)|/(M-j)`$ for $`0\le j<n`$, and their product is bounded below by an absolute positive constant.

Write $`X_0`$ for the distinct count in $`B_0`$ at ordinary uniform time. It suffices to prove the claims in this law. Dilation by $`H`$ takes the distinct count in $`B`$ to $`X_0(Ht)`$, since on a fixed lift each hit numerator is unchanged and equality of centers is preserved. The density of $`Ht\bmod1`$ under uniform $`t`$ in $`F`$ is

```math
\frac1{H|F|}\sum_{j=0}^{H-1}\mathbf1_F((u+j)/H)
  =1+O_\alpha(N^2/H)
```

uniformly in $`u`$ off boundaries. Indeed $`F`$ has $`O(N^2)`$ boundary points. Thus all nonnegative expectation estimates transfer, even those on the exceptional sets below.

The expected additive energy of $`R`$ is $`O(n^2+n^4/M)`$ by counting solutions to $`a+b=c+d`$ according to the number of distinct entries. Four distinct entries have $`O(M^3)`$ choices, three have $`O(M^2)`$, and at most two have $`O(M^2)`$ together, using probability $`O((n/M)^j)`$ for $`j`$ distinct entries. Quadruples with a position from $`W`$ contribute $`O(L^2N^2)`$. Thus with probability tending to one the total energy is $`o(N^3)`$, giving the progression assertion by Cauchy–Schwarz on sums. The average gcd over distinct ordered pairs in $`[M,2M)`$ is $`O(\log M)`$ by summing $`d`$ over the common divisors $`d`$ of a pair. Consequently with probability tending to one all but $`o(N^2)`$ pairs in $`R`$ have gcd below $`(M/N)^{1/2}`$, proving the reduced-height property since $`|W|=o(N)`$.

## 3. The limiting law

For the raw count $`Y`$ on all $`M`$ possible labels of $`R`$ one has

```math
\mathbb E Y=2M/N,\qquad
\operatorname{Var}Y\ll M\log M/N.
```

In fact for different labels $`v,w`$ their covariance in absolute value is at most $`2\gcd(v,w)/(N\max(v,w))`$. In the convolution calculation of [§2](certificate.md#2-a-finite-inequality-with-second-moments) the raw sum including zero differs from the integral by at most $`gJ(0)`$, by the two monotone Riemann bounds on each side. Sum this over pairs and include the single-label variance. Thus $`Y\sim 2M/N`$ in probability. Conditional on the time, the raw count in $`R`$ has hypergeometric law of population $`M`$, marked size $`Y`$ and draw size $`n`$. On times with $`Y\sim2M/N`$ this tends to the stated Poisson law. Indeed the probability of zero tends to $`\exp(-\mu_0)`$ by the product over draws and the ratio of successive fixed probabilities at $`k+1`$ and $`k`$ tends to $`\mu_0/(k+1)`$.

For each fixed $`k`$, the time probability of raw count $`k`$ in $`R`$ concentrates around its mean over $`R`$. Swapping one selected label for another changes it by at most $`4/N`$, by the total length of their hit intervals. Expose the ordered sample successively. The conditional expectations for two choices of the next entry differ by at most $`4/N`$ by the transposition coupling for the remaining draws. Hence the variance is $`O(n/N^2)`$ by summing the variances of the martingale increments. Shared centers in $`R`$ have probability $`o(1)`$ averaged over the lists, by the same gcd sum, since the contribution at zero was $`gJ(0)`$. Hits in $`W`$ cost at most $`2L^2/N=o(1)`$. This proves convergence in law for the distinct count, in probability over the choice of $`R`$, using arbitrarily many fixed probabilities by diagonalization. The upper bounds $`2|B_0|/N`$ for the mean and $`4|B_0|^2/N^2`$ for the second factorial moment from [§2](certificate.md#2-a-finite-inequality-with-second-moments) force convergence of both by truncation.

## 4. Large counts at many scales

Adapt the [distinct-count construction](../distinct-tails/sharp.md) with a smaller multiplier and with a lower bound on the displacement of the time. Let $`q\le\sqrt L`$ be good when $`\varphi(q)/q\ge1/5`$. In each $`[Q,2Q)`$ for $`Q`$ sufficiently large with $`2Q\le\sqrt L`$ there are $`\gg Q`$ good choices. Indeed $`1-\varphi(q)/q\le\sum_{p\mid q}1/p`$, whose average is at most $`\sum_{n\ge2}n^{-2}+o(1)<7/10`$.

For a unit $`r`$ modulo such $`q`$ and any $`s`$ modulo $`q`$, take the times

```math
t=r/q+\delta\bmod1,\qquad
\rho/2\le\delta\le \rho,\qquad
\|Dt-s/q\|\le\rho,\qquad \rho=1/(4LN).
```

These events are disjoint by separation of reduced fractions, then of the second residues. Each has measure $`\rho^2`$ since $`D\rho/2=8`$ is integral. On it the rows of $`W`$ hitting are exactly those with

```math
ar+bs\equiv0\pmod q.
```

Indeed the total displacement is at most $`3L\rho<1/N`$ and $`1/q-3L\rho>1/N`$. There are at most $`2L^2/q`$ such rows and at least $`cL^2/q`$ of them are primitive, for an absolute $`c>0`$. For completeness take $`\gcd(b,q)=1`$ and sum over $`b`$. There are $`\gg L`$ choices by full periods. The number of admissible $`a`$ coprime to $`b`$ for each is $`(L/q)\varphi(b)/b+O(\tau(b))`$ by inclusion-exclusion. The errors sum to $`O(L\log L)`$. The sum of $`\varphi(b)/b`$ over the allowed $`b`$ is $`\gg L`$ by Cauchy–Schwarz and

```math
\sum_{b\le2L} b/\varphi(b)
  \le 2L\prod_p(1+1/(p(p-1)))\ll L.
```

Two different primitive rows cannot share a center here. The denominator of such a center would divide their nonzero determinant, hence be at most $`2L^2`$. If the center is $`r/q`$, its distance from the time is at least $`\rho/2`$. Otherwise its distance is at least $`1/(2qL^2)-\rho`$. Both distances exceed $`1/(NM)`$ for large $`L`$.

The expected number of raw hits in $`R`$ is bounded by an absolute constant at **each** of these times. Indeed among the $`M`$ possible labels, fix a residue modulo $`q`$. Their phases progress in steps of $`q\delta`$, with total real displacement at most $`M\delta`$. Each passage through the hit arc costs at most $`2/(Nq\delta)+1`$ labels, giving a total over all residues at most

```math
q(M\delta+2)(2/(Nq\delta)+1)\ll M/N
```

because $`M\delta\ge8L`$ and $`q\delta\le1/N`$. Thus for each time the probability over $`R`$ of more than $`L`$ hits is $`O(1/L)`$.

Weight each of the events for $`q,r,s`$ by $`(L^2/q)^3`$ times time measure. Their total weight is comparable to

```math
(L^2/N)^2\log L\ \longrightarrow\ \infty.
```

In fact each good $`q`$ gives $`q\varphi(q)`$ events, so contributes a quantity comparable to $`(L^2/N)^2/q`$. With probability tending to one over the choice of $`R`$, deleting the times with more than $`L`$ hits in $`R`$ costs a vanishing fraction of the weight. On all remaining events

```math
cL^2/q\le X_0\le 3L^2/q.
\tag{8}
```

Choose deterministic $`R`$ satisfying all the asserted high-probability properties and disjoint from $`W`$. The total weighted lower bound proves divergence of the third moment. Moreover this divergence still holds when omitting any fixed number of multiplicative bands $`[z/2,2z]`$ of count values, even with $`z`$ depending on $`N`$. Indeed a band meeting (8) excludes only a bounded multiplicative range of $`q`$, of weight $`O((L^2/N)^2)`$ per band.

## 5. Polynomial tests

Let $`P_N`$ have degree at most $`d`$ and $`\mathbb E_F[(1+X)|P_N(X)|^2]=1`$. The constant $`a_N=P_N(0)`$ is bounded since the limiting mass at zero is positive. We show all positive-degree coefficients tend to zero. Otherwise $`Q_N(x)=(P_N(x)-a_N)/x`$ has, on a subsequence, a value at some $`u\in[0,1]`$ bounded away from zero in magnitude, by finite-dimensional interpolation. For $`x\ge2`$ and every complex root $`z`$ with $`x`$ outside $`[|z|/2,2|z|]`$ we have

```math
|x-z|\ge \tfrac13 |u-z|.
```

Factorizing $`Q_N`$ shows that outside at most $`d-1`$ such bands $`|P_N(x)|\gg_d x`$ for all sufficiently large $`x`$, with constants also allowed to depend on the positive lower bound. This contradicts the weighted norm by §4. Constant $`Q_N`$ is covered by the empty product, and $`d=0`$ needs no argument.

By Cauchy–Schwarz and tightness of $`X`$, the contribution to $`\mathbb E_F P_N(X)`$ from $`X>K`$ is uniformly small for large $`K`$. On bounded counts $`P_N(X)-a_N\to0`$. Along any subsequence with $`a_N\to a`$, first truncating the norm to bounded counts then removing the truncation gives $`1\ge(1+\mu_0)|a|^2`$. This proves the upper bound in (7), and constants give equality in the limit.

## 6. A necessary number of frequencies

In the same example, for each fixed $`0<\zeta\le2`$,

```math
\sup_{\substack{D\subset H\mathbb Z,\ 0\in D\\ |D|\le N^{2-\zeta}}}
S_D \longrightarrow \frac1{1+\mu_0}
  \qquad(\lambda=1).
\tag{11}
```

If $`\alpha=0`$ the restriction to $`H\mathbb Z`$ can be omitted. There is no upper bound on the magnitudes of the chosen frequencies. We include in the selection of $`R`$ one more condition of probability tending to one.

Let $`Y_R`$ be the raw count of the random part. Its unconditional time second moment is $`\mu_0+\mu_0^2+o(1)`$ with probability tending to one. Indeed the total absolute covariance bound from §3 averaged over $`R`$ is $`O(N\log M/M)`$, which tends to zero. Select $`R`$ satisfying this estimate with vanishing error. The distinct count in $`R`$ also has this second moment by the same argument as §3. Since $`Y_R`$ dominates it, the two counts differ by $`o(1)`$ in $`L^2`$ by subtraction of second moments. Adding the distinct centers of $`W`$ to the distinct count in $`R`$ changes $`L^2`$ by $`o(1)`$ by the first and second factorial bounds in §3 applied just to $`W`$. Thus

```math
\|X_0-Y_R\|_2=o(1).
```

Every nonzero Fourier coefficient of $`Y_R`$ has absolute value $`N^{-1+o(1)}`$ or smaller, uniformly. For $`|k|\le N^5`$ the raw formula of [§1](certificate.md#1-gaps-and-the-finite-matrix) bounds it by $`2\tau(|k|)/N`$ with $`\tau`$ the divisor count. For larger $`|k|`$ integrate the exponential on the $`O(NM)`$ individual hit intervals to obtain $`O(NM/|k|)`$. Hence by Parseval the total squared mass of the nonzero Fourier coefficients of $`X_0`$ on any set of at most $`N^{2-\zeta}`$ frequencies is $`o(1)`$.

On the full circle for $`X_0`$, the Gram matrix at $`\lambda=1`$ dominates the identity and has diagonal $`1+\mu_0+o(1)`$. Eliminate the coordinates other than zero by a Schur complement. The correction to the diagonal at zero is bounded by the squared sum just estimated since the inverse of the remaining principal matrix has operator norm at most one. This proves (11) for $`X_0`$ on the full circle. For $`X_0(Ht)`$ on the full circle, all Fourier coefficients outside $`H\mathbb Z`$ vanish, proving the assertion at $`\alpha=0`$.

For $`\alpha>0`$ and $`D\subset H\mathbb Z`$, divide all frequencies by $`H`$ and apply the density estimate in §2. The denominator changes by a factor $`1+o(1)`$ uniformly over polynomials, and the numerator before squaring changes by $`o(1)`$ times the square root of the original denominator by Cauchy–Schwarz. This proves (11).
