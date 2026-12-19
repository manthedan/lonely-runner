# Prime windows without a pair hypothesis

[Ramanujan large sieve](README.md) · [Interval profiles](intervals.md)

Take a set $`V`$ of at most $`N`$ distinct positive integer speeds $`v\le N^C`$, with $`C>0`$ fixed. Assign each reduced denominator $`q`$ to at most one speed $`v`$ divisible by $`q`$. Let $`I_v`$ count intervals around these primitive fractions at half-width $`1/(Nv)`$, and write $`\mu_v=\int I_v`$, $`f_v=I_v-\mu_v`$. For example, at each fraction keep just the least available speed.

Use fixed positive integers $`k,J`$, fixed $`0<a<b`$, and $`kb\le\theta<1`$. Take disjoint prime sets $`P_1,\ldots,P_J\subset [N^a,N^b]`$ with bounded reciprocal masses $`L_j=\sum_{p\in P_j}1/p`$. These masses may vary. On $`h\ne0`$ use

```math
\omega_v(h)_j=\#\{p\in P_j:p\mid h,\ p\nmid v\}.
```

For a polynomial $`F`$ in $`J`$ variables of total degree at most $`k`$, with bounded complex coefficients, put

```math
b_h=\sum_{v\in V}u_v\widehat f_v(h) F(\omega_v(h))
  \qquad(|u_v|\le1),\qquad b_0=0.
```

If $`Z_j`$ are independent Poisson variables with means $`L_j`$, then

```math
\boxed{\quad \sum_h |b_h|^2
  \le C_1(C,\theta)\left(\sum_v |u_v|^2\mu_v\right)
  \mathbb E|F(Z)|^2+o(1).\quad} \tag{1}
```

The constant is independent of all the prime sets, exponents $`a,b`$, degrees and coefficients subject to the indicated $`C,\theta`$. The error tends to zero for fixed parameters, an upper bound for the reciprocal masses and a coefficient bound. No typical-pair or almost-cover hypothesis is used.

In particular with $`F(z)=z_1/L_1-1`$ and $`L_1\ge1`$, writing $`X=\sum_v I_v`$,

```math
\sum_{h\ne0}\left|\widehat X(h)-
  \frac1{L_1}\sum_{p\in P_1,\ p\mid h}\sum_{v:\ p\nmid v}\widehat I_v(h)\right|^2
  \le 2 C_1(C,\theta)/L_1+o(1).
```

One can insist on many harmonic prime factors in each of any fixed number of disjoint windows. For integers $`r_j\ge1`$, $`\sum r_j\le k`$, use

```math
F(z)=\prod_j \frac{(z_j)_{r_j}}{L_j^{r_j}}-1,\qquad
(z)_r=z(z-1)\cdots(z-r+1).
```

With all $`L_j\ge1`$ the right side of (1) is $`O_{C,\theta,k}(1/\min L_j)+o(1)`$. These conclusions allow taking the speed-list limit for fixed parameters, then enlarging the masses by choosing the lower endpoints of the exponent windows sufficiently small. Indeed $`\sum_{N^a\le p\le N^b}1/p=\log(b/a)+O(1)`$ for fixed $`a,b`$, by the elementary Euler product estimates in [§1](README.md#1-smooth-integers-and-their-transform). At every stage the upper exponent can remain below $`\theta/k`$.

## 1. Exact shift denominators

Write

```math
F(z)=\sum_{|r|\le k} c_r\prod_j\binom{z_j}{r_j}.
```

Call a squarefree product $`d`$ of at most $`k`$ primes from the union eligible, including $`1`$. Write $`r(d)_j`$ for the number of its prime factors in $`P_j`$. Expanding the polynomial shows that $`b`$ is the Fourier sequence of the centered version of

```math
B(t)=\sum_v u_v\sum_{\substack{d\ \mathrm{eligible}\\(d,v)=1}}
  \frac{c_{r(d)}}d\sum_{\ell=0}^{d-1} I_v(t+\ell/d),
```

since averaging shifts by $`\ell/d`$ gives Fourier multiplier $`1_{d\mid h}`$. Group the shifts by their exact denominator $`s\mid d`$, with $`s=1`$ for the zero shift. For each such $`s`$ with $`(s,v)=1`$, the coefficient of an individual reduced shift is

```math
\gamma_{v,s}=u_v\sum_{\substack{s\mid d,\ d\ \mathrm{eligible}\\(d,v)=1}}
c_{r(d)}/d
  =\frac{u_v}s\big(A_{r(s)}+o(1)\big),\qquad
A_t=\sum_{r\ge t} c_r\prod_j \frac{L_j^{r_j-t_j}}{(r_j-t_j)!}.
```

Here $`r\ge t`$ means coordinatewise. For $`d/s`$ we sum products of reciprocals, omitting repeated primes and factors of $`sv`$. This changes the ordered sums by $`o(1)`$ uniformly in $`s,v`$, since the sum of squared prime reciprocals tends to zero and only $`O_{C,k,a}(1)`$ primes are excluded by $`sv`$.

At an original denominator $`q`$ owned by $`v`$ the reduced shifts of denominator $`s`$ give exactly the reduced fractions of denominator $`q s`$, once each. This follows from $`(q,s)=1`$ and the Chinese remainder theorem. The intervals retain their original widths.

## 2. Cost in the interval bound

Put $`j=\lfloor\log_2(Nv)\rfloor`$, using this index for width classes independently of the prime-set indexing above. Each new denominator $`q s`$ satisfies

```math
2^j\ge Nv/2\ge (q s)^{1+\delta},\qquad
\delta=(1-\theta)/(2(C+\theta))
```

for all large $`N`$, since $`s\le N^\theta`$ and $`q\le v`$. At each new denominator and width class use the sum of the interval profiles as input to [the interval variance bound](intervals.md). The total variation is bounded by twice the sum of absolute coefficients there. The required squared profile norm is therefore at most

```math
4\sum_{D,j}\varphi(D)2^{-j}
  \left(\sum_{\substack{v,q,s:\\q\ {\mathrm{owned\ by}}\ v,\ (v,s)=1\\
q s=D,\ \lfloor\log_2(Nv)\rfloor=j}}
|\gamma_{v,s}|\right)^2. \tag{2}
```

For fixed $`s,D`$ there is at most one term. The diagonal part of (2) is at most

```math
4\sum_v |u_v|^2\mu_v
\sum_{s\ {\mathrm{eligible}}}\frac{\varphi(s)}{s^2}|A_{r(s)}|^2+o(1),
```

using $`\varphi(qs)=\varphi(q)\varphi(s)`$, $`\mu_v=2\sum_{q\ {\mathrm{owned\ by}}\ v}\varphi(q)/(Nv)`$ and $`\sum_s1/s=O(1)`$ for fixed parameters.

For cross terms take $`s<t`$ with $`s q=t q'`$ and set $`g=\gcd(s,t)`$, $`s'=s/g`$, $`t'=t/g`$. We have $`t'\mid q\mid v`$, and at most one match for each $`t`$ once $`v,q,s`$ are specified. By $`\varphi(s)\le s`$ the absolute cross contribution is

```math
\ll\sum_v\mu_v\sum_{\substack{s<t\ {\mathrm{eligible}}\\t'\mid v}} 1/t=o(1).
```

To check the last step, $`\sum_g1/g=O(1)`$ over eligible $`g`$. For each $`v`$ there are $`O_{C,k,a}(1)`$ possible $`t'\mid v`$ made of eligible primes and each $`t'\ge N^a`$ since $`s'<t'`$. The number of possible $`s'<t'`$ is $`o(t')`$ uniformly, as all their prime factors exceed $`N^a/2`$. For instance the initial interval bound of [the rough integer argument](variation.md#2-rough-integers-in-intervals) gives $`O_{k,a,b}(t'/\log N)`$ using $`H=N^{1+kb}`$ and $`Y=N^a/2`$. This proves the estimate.

## 3. Summing the diagonal

Since $`\varphi(s)/s=1+o(1)`$ uniformly,

```math
\sum_s\frac{\varphi(s)}{s^2}|A_{r(s)}|^2
  =\sum_t |A_t|^2\prod_j\frac{L_j^{t_j}}{t_j!}+o(1)
  =\mathbb E|F(Z)|^2+o(1).
```

The first step expands the distinct prime tuples as in §1. For the last use

```math
\mathbb E\binom Zr\binom Zs
  =\sum_{i\le\min(r,s)}\frac{L^{r+s-i}}{i!(r-i)!(s-i)!}
```

for a single Poisson variable of mean $`L`$, by counting subsets by their intersection size and using the Poisson factorial moments. Multiply the identities and expand the polynomial. This proves (1) and the estimate for the product of falling factorials follows from the same formula with $`s=r`$.
