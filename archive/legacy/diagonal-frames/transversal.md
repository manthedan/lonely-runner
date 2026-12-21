# A conditioned transversal test with arbitrary congruences

[Main results and proof index](README.md)

## 1. Setup

Let $`A_N`$ be an almost cover on a tight grid as in [the diagonal theorem](diagonal.md#1-statement). Drop the test assumption altogether. Write $`F(x,J)`$ for its weak selection density on the positive horizontal axis times the profinite integers with measure $`dx\,dJ`$ using Haar probability. Put $`\rho=\int F`$. At each $`x,\alpha`$ take the weak pattern law of the bits of all horizontal multiples, defined by the simultaneous horizontal limits of all cylinder measures. In particular

```math
\Pr(b_m=1\mid x,\alpha)=F(mx,m\alpha)
```

by imposing divisibility by $`m`$ on the original indices and changing variables. For every positive integer $`k`$ put

```math
L_k(x,\alpha)=\Pr(b_1=\cdots=b_k=0\mid x,\alpha),
  \qquad L_0=1.
```

For Haar-typical $`\alpha\in\widehat{\mathbb Z}`$ put

```math
\phi_*(\alpha)=\prod_{p\mid\alpha}(1-1/p).
```

It is positive, since $`\mathbb E\sum_{p\mid\alpha}1/p<\infty`$. Write $`D(\alpha,J)=\gcd(\alpha,J)`$ for the product with prime exponents given by the smaller of the two input exponents. This is finite for Haar-almost all pairs by the same summability argument. For any nonzero integer $`q`$ define

```math
F_{q,\alpha}(x)=
  \mathbb E\big[F(x,J)\mid D(\alpha,J)=\gcd(\alpha,q)\big],
```

holding $`\alpha`$ fixed. The conditioning event has probability

```math
\gcd(\alpha,q)^{-1}
\prod_{p:v_p(\alpha)>v_p(q)} (1-1/p)
\ \ge\ \frac{\phi_*(\alpha)}{\gcd(\alpha,q)}.
```

**Criterion.** For almost every $`s>0`$, $`a>0`$ and $`\alpha`$, put $`k=\lfloor1/a\rfloor`$. Then

```math
L_k(s,\alpha)>0\quad\Longrightarrow\quad
\sum_{q\in\mathbb Z\setminus\{0\}}\int_{x>0,\ |a x-q|\le s} F_{q,\alpha}(x)\,dx
  \ge s. \tag{1}
```

In particular, for $`0<s<1`$ only positive $`q`$ occur. If the displayed sum is smaller than $`s`$, the horizontal pattern must almost surely have a hit by $`k`$, and $`\sum_{m\le k}F(ms,m\alpha)\ge1`$.

## 2. Proof

Use the ordinary frame with columns

```math
(s,a),\qquad (u,(1+a u)/s).
```

These are smooth local coordinates on the determinant-one frames for $`s>0`$. Take the full principal levels and write the profinite horizontal indices of the columns as $`\alpha,\beta`$. Their law is that of independent Haar variables conditioned on $`\gcd(\alpha,\beta)=1`$, independent of the real coordinates. This conditioning has positive probability, and the marginal of $`\alpha`$ is equivalent to Haar. Use uniform $`u`$ in $`[0,s]`$ at each fixed $`s,a`$. These changes on bounded charts are absolutely continuous, so the limit still has a hit almost surely by tightness and almost coverage.

Given the ordinary frame with levels, all central candidates are $`m(s,a)`$ for $`1\le m\le k`$. Their miss event has conditional probability $`L_k(s,\alpha)`$ by [the one-line law](../grid-lines/pairs.md#1-horizontal-profiles). It is conditionally independent of any one noncentral hit by [the two-line law](../grid-lines/pairs.md#1-horizontal-profiles), using the whole miss pattern as a single mark on the first line. Thus wherever $`L_k(s,\alpha)>0`$ the sum of the conditional hit probabilities off the central line is at least one.

At horizontal coordinate $`x=ms+nu>0`$ the vertical coordinate is $`(a x+n)/s`$. Consequently all noncentral candidates have $`n=-q`$, $`q\ne0`$, and satisfy $`|a x-q|\le s`$. For each $`q`$ average the sum over $`m`$ in $`u`$. The substitution $`x=ms-q u`$ gives density $`1/(|q|s)`$ per contributing $`m`$. At almost every $`x`$ there are exactly $`|q|`$ consecutive values of $`m`$, one for each residue modulo $`q`$. Averaging also over $`\beta`$, the mean at $`x`$ is therefore $`1/s`$ times the expected value of $`F(x,r\alpha-q\beta)`$ for $`r`$ uniform modulo $`q`$. Changing $`r`$ by a multiple of $`q`$ can be absorbed by translating $`\beta`$ by a multiple of $`\alpha`$, preserving the conditional law.

At $`p`$ write $`e=v_p(\alpha)`$ and $`b=v_p(q)`$. The law of $`r\alpha-q\beta`$ is Haar on $`p^e\mathbb Z_p`$ when $`e\le b`$, and uniform on the shell of exact valuation $`b`$ otherwise. Indeed one can take $`r`$ Haar profinite by the translation just observed. For $`e>b`$ the second basis index is a unit at $`p`$ and the other summand has higher valuation. These choices are independent across primes. This gives exactly the conditional law in $`F_{q,\alpha}`$. Summing by Tonelli proves (1).

## 3. A uniform tail consequence

Let $`B(y)=\int_{x>y}\int F(x,J)\,dJ\,dx`$. For every $`k\ge0`$, almost every $`0<s<1`$ and almost every $`\alpha`$ with $`L_k(s,\alpha)>0`$, we have

```math
B(y)\ \ge\ \frac{\phi_*(\alpha)}2
  \left(1-\frac{y}{(k+1)(1-s)}\right)_+
  \qquad(y>0). \tag{2}
```

For $`a>1/(k+1)`$ the central miss still has positive probability since $`\lfloor1/a\rfloor\le k`$. Integrate (1) on that interval up to $`A>1/(k+1)`$ and bound the left side by the integral over $`0<a<A`$.

Fix $`x,J`$, and put $`d=D(\alpha,J)`$. Its contribution is zero for $`x\le(1-s)/A`$. Otherwise a necessary condition is $`d\mid q`$, and the conditional density multiplier is at most $`d/\phi_*(\alpha)`$. We have

```math
d\sum_{r\ge1}\int_0^A 1_{|a x-dr|\le s}\,da\le 2sA.
```

Indeed put $`h=s/d`$, $`U=Ax/d`$. The windows $`[r-h,r+h]`$ for positive integer $`r`$ have total length with multiplicity at most $`2hU`$ inside $`[0,U]`$. On every unit interval use the periodic sum over all integers. For the initial piece $`[0,v]`$ with $`v=U-\lfloor U\rfloor`$ use $`(v-1+h)_+\le hv`$. Thus (1) gives $`s(A-1/(k+1))\le 2sA\,B((1-s)/A)/\phi_*(\alpha)`$, proving (2).

Consequently for $`0<\lambda<1`$ put

```math
C_\lambda=\inf_{y:\,2B(y)<\lambda}
  \frac y{1-2B(y)/\lambda}.
```

For almost every $`0<s<1`$ and $`\alpha`$ with $`\phi_*(\alpha)\ge\lambda`$, a hit is certain within

```math
m\le C_\lambda/(1-s).
```

Indeed take $`k=\lfloor C_\lambda/(1-s)\rfloor`$ so that some $`y`$ violates (2). In particular for a bounded grid $`x\le C`$ we can take $`C_\lambda\le C`$ and obtain the latter assertion with $`C`$ for almost every $`s,\alpha`$, without a cutoff on $`\phi_*(\alpha)`$.

## 4. Restrictions with no central candidate

Return to $`0<s<1`$. Taking $`k=0`$ allows all $`a>1`$. In this case we may replace $`\alpha`$ in (1) with **any positive integer $`D`$**. To justify the singular specialization, take $`\alpha`$ with exactly the valuations of $`D`$ through all primes up to $`P`$, and restrict further to

```math
\sum_{p>P,\ p\mid\alpha}1/p\le P^{-1/2}.
```

These conditions have positive Haar measure for every sufficiently large $`P`$ by the first moment on the independent remaining primes. For each fixed $`q`$, the conditional index law in $`F_{q,\alpha}`$ tends to that for $`D`$ in total variation uniformly on these choices. Indeed at $`p>P>q`$ the only change is to require a unit at primes dividing $`\alpha`$, losing probability at most $`P^{-1/2}`$. Also $`\phi_*(\alpha)`$ stays bounded below uniformly in $`P`$.

Integrate (1) on a bounded $`a`$-interval inside $`(1,\infty)`$ and average in these $`\alpha`$. The tail from $`x>Y`$ costs $`O_D(s B(Y))`$ on that interval by the same window calculation as §3. On $`x\le Y`$ only bounded $`q`$ occur, so one may pass to $`D`$ first, then let $`Y`$ increase. Taking all rational intervals yields (1) for $`D`$ and almost every $`s,a`$. For fixed $`a`$ the left side with $`D`$ varies continuously in $`s\in(0,1)`$ by dominated convergence. Indeed the conditional multiplier is bounded in terms of $`D`$ uniformly in $`q`$, and any $`x`$ occurs in at most two windows. Thus every $`s\in(0,1)`$ works for almost every $`a>1`$.

For example $`s=1/2`$ gives

```math
\sum_{q\ge1}\int_{(q-1/2)y}^{(q+1/2)y} F_{q,D}(x)\,dx
  \ge\frac12\quad(0<y\le1). \tag{3}
```

Use continuity in $`a=1/y`$ as well. At $`D=1`$, this includes $`B(1/2)\ge1/2`$.

Sending $`s`$ to zero gives

```math
\sum_{q\ge1}F_{q,D}(qy)\ge\frac1{2y}
  \quad\text{for a.e. }0<y<1. \tag{4}
```

To see this, divide (1) by $`2s`$ and integrate against a nonnegative continuous test $`\psi(a)`$ of compact support in $`a>1`$. The window average tends to $`\psi(q/x)/x`$. For $`s<1/2`$ and $`a\le A`$ on that support, a contributing $`x`$ is at least $`1/(2A)`$, with at most $`Ax+1`$ terms each bounded by $`\|\psi\|_\infty/x`$ before the density factor. This is integrable against the underlying profile using the same uniform conditional multiplier. Change variables to $`y=x/q`$ and compare against the right side $`\int\psi(1/y)\,dy/(2y^2)`$ to get (4).

## 5. Vanishing vertical coordinate

In the other direction, let $`a`$ tend to zero. Put

```math
\rho_{q,\alpha}=\int_0^\infty F_{q,\alpha}(x)\,dx.
```

We claim that for almost every $`s>0,\alpha`$,

```math
2\sum_{1\le q<s}\rho_{q,\alpha}<s
  \quad\Longrightarrow\quad
\Pr(\exists m\ge1:\ b_m=1\mid s,\alpha)=1. \tag{5}
```

In particular this holds for $`1<s<2`$ and $`2\rho_{1,\alpha}<s`$.

Suppose instead that the conditional probability of missing every positive multiple is positive. Then (1) applies for almost every $`a>0`$. Average it over $`0<a<A`$. At each fixed $`x,J`$ the average weight on the left tends as $`A\downarrow0`$ to the sum of the conditional density multipliers over $`0<|q|<s`$, discarding the null set of integer $`s`$. We justify domination for fixed $`s,\alpha`$. As in §3 put $`d=D(\alpha,J)`$. We have $`d\mid q`$ and each multiplier is at most $`d/\phi_*(\alpha)`$. For $`d\le2s`$ there are at most $`1+2s/d`$ such multiples for any $`x,a`$. For $`d>2s`$ only positive multiples occur, and the window estimate of §3 applies since $`s/d<1/2`$. In either case the averaged weight is at most $`4s/\phi_*(\alpha)`$. Integrability of $`F`$ proves (5) by dominated convergence and the equality $`\rho_{-q,\alpha}=\rho_{q,\alpha}`$.
