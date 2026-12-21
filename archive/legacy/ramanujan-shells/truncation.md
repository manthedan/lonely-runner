# Short Möbius expansions in the totient norm

[Ramanujan large sieve](README.md) · [Interval profiles](intervals.md)

Fix $`C>0`$ and $`\epsilon>0`$. For $`N\ge2`$ write $`L=\log N`$. There is a fixed function $`\chi:[0,\infty)\to[0,1]`$, equal to one at zero and zero on $`[\epsilon,\infty)`$, with the following property. For $`t\ge1`$ put

```math
g(t)=\sum_{d\mid t}\mu(d)\chi(\log d/L).
```

For $`z_q`$ supported on $`R/2<q\le R`$, $`2\le R\le N^C`$,

```math
\boxed{\quad
  \sum_{r\ge1}\varphi(r)
  \left(\sum_{t>1}|g(t)z_{rt}|\right)^2
  \ll_{C,\epsilon}\frac1L\sum_q\varphi(q)|z_q|^2.
  \quad} \tag{1}
```

This describes a short approximation to Möbius inversion. For a reduced denominator $`q`$, the sum over its primitive centers can be replaced by the sum over full grids of denominators $`q/d`$ with coefficients

```math
\mu(d)\chi(\log d/L),\qquad d\mid q,\quad d<N^\epsilon.
```

The resulting coefficient at each primitive center of denominator $`r\mid q`$ is $`g(q/r)`$, equal to one when $`r=q`$. Thus (1) bounds the combined errors at every other denominator, even after taking absolute values **after** the divisor sum defining $`g`$. The spectral version for polynomial speeds appears below.

## 1. The cutoff

Use $`\chi(x)=e\exp(-(1-x/\epsilon)^{-3})`$ for $`0\le x<\epsilon`$ and zero for $`x\ge\epsilon`$. For $`k\ge1`$,

```math
\sup_x|\chi^{(k)}(x)|\le A_\epsilon^k(k!)^{4/3}. \tag{2}
```

For completeness, differentiating $`f(y)=\exp(-1/y^3)`$ for $`y>0`$ gives

```math
f^{(k)}(y)= f(y)\sum_{j=0}^k a_{kj} y^{-k-3j},\qquad
a_{k+1,j}=-(k+3j)a_{kj}+3a_{k,j-1},
```

starting at $`a_{00}=1`$ and using zero outside the indicated range. In particular the derivatives vanish in the limit at zero. At order $`k`$, $`|a_{kj}|\le\binom{k}j(4k)^{k-j}3^j`$ by following the recurrence. Put $`x=1/y^3`$ and maximize $`x^{k/3+j}e^{-x}`$. Its maximum is at most $`(4k/3)^{k/3+j}`$. Summation gives $`O(1)^k k^{4k/3}`$, yielding (2) by $`k!\ge(k/e)^k`$ and rescaling.

For $`t`$ with $`k`$ distinct prime divisors and $`x_p=(\log p)/L`$, the divisor sum for $`g(t)`$ is the mixed finite difference at zero with steps $`x_p`$. Integrating the $`k`$ derivatives gives

```math
|g(t)|\le A_\epsilon^k(k!)^{4/3}\prod_{p\mid t} x_p. \tag{3}
```

## 2. The weighted divisor estimate

Set $`\rho(t)=2^{-k}k!\prod_{p\mid t}(x_p/C)`$ for $`k`$ as above. If $`q\le N^C`$, then

```math
\sum_{t\mid q}\rho(t)\le2. \tag{4}
```

Indeed at fixed $`k`$ this is bounded by $`2^{-k}(\sum_{p\mid q}\nu_p(q)x_p/C)^k\le2^{-k}`$, by keeping the distinct ordered tuples in the power.

For any $`1\le Z\le N^C`$ and $`k\ge1`$ we have

```math
\sum_{\substack{Z/2<t\le Z\\ \#\{p:p\mid t\}=k}}
  \frac{\prod_{p\mid t}x_p}{\varphi(t)}
  \le \frac{A_C^k}{L\,k!\,(k-1)!}. \tag{5}
```

To check this, order the $`k`$ distinct prime powers and divide by $`k!`$. For fixed first $`k-1`$ powers, the last lies in a dyadic interval. Its sum of $`x_p/\varphi(p^e)`$ is $`O(1/L)`$ by $`\varphi(p^e)\ge p^e/2`$ and [the elementary prime power estimate](README.md#1-smooth-integers-and-their-transform). For the other $`j=k-1`$ powers, retain only the product bound $`N^C`$ and allow repetitions. When $`j>0`$ use $`\sigma=j/(CL)`$, so the remaining ordered sum is bounded by

```math
e^j\left(\sum_{p,\ e\ge1}\frac{x_p p^{-e\sigma}}{\varphi(p^e)}\right)^j
  \le e^j\left(\frac{A}{L\sigma}\right)^j
  \le \frac{(A_C')^j}{j!}.
```

The middle bound follows by summing dyadic prime power intervals $`(2^{m-1},2^m]`$, $`m\ge1`$, with $`p^{-e\sigma}\le2^{-(m-1)\sigma}`$ and $`\sigma\le1/\log 2`$ whenever there is an admissible tuple. For $`j=0`$ the empty sum over tuples has weight one. This proves (5).

Combining (3) and (5) gives

```math
\sum_{\substack{Z/2<t\le Z\\t>1}}\frac{|g(t)|^2}{\rho(t)\varphi(t)}
  \le\frac1L\sum_{k\ge1} A_{C,\epsilon}^k k (k!)^{-1/3}
  \ll_{C,\epsilon} \frac1L. \tag{6}
```

Cauchy–Schwarz in the inner sum of (1), using (6) at $`Z=R/r`$ and $`\varphi(r)\varphi(t)\le\varphi(rt)`$, now bounds its left side by

```math
\ll_{C,\epsilon}\frac1L\sum_r\sum_{t>1}\rho(t)\varphi(rt)|z_{rt}|^2.
```

Apply (4) to finish the proof of (1).

## 3. Polynomial speeds

Let $`V\subseteq[1,N^C]`$ have at most $`N`$ distinct positive integer speeds, and for each denominator $`q`$ assign at most one owner $`v\in V`$ with $`q\mid v`$. Form the interval count $`X`$ at reduced fractions of denominator $`q`$ with half-width $`1/(Nv)`$ and scalar weight $`u_v`$, $`|u_v|\le1`$. For a fixed $`0<\alpha<1`$, retain only $`q`$ with $`v/q\le N^{\alpha/2}`$ and apply the short Möbius expansion above with $`\epsilon=\alpha/2`$ at every retained denominator. Call the resulting signed count $`Y`$. Then

```math
\operatorname{Var}(X-Y)\ll_{C,\alpha}\frac{\log(2+\log N)}{\log N}. \tag{7}
```

In particular, with the convention of integer Fourier frequencies on the circle,

```math
\sum_{\substack{h\ne0\\ v/\gcd(v,h)>N^\alpha\ \forall v\in V}}
|\widehat X(h)|^2=o_{C,\alpha}(1). \tag{8}
```

Each full grid in $`Y`$ has denominator $`q/d\mid v`$ at least $`v/N^\alpha`$, so a nonzero coefficient of $`Y`$ requires $`q/d\mid h`$ and (8) follows from (7) by Parseval.

Put $`K=\log(2+L)`$. The cost of dyadic shells below the speed is controlled by

```math
\sum_{q\mid v}\frac{\varphi(q)}v\log^2(v/q)\ll_C K^2. \tag{9}
```

Indeed if $`n`$ is uniform modulo $`v`$, then $`q=v/\gcd(v,n)`$ has the displayed law. The prime valuations of $`\gcd(v,n)`$ are independent and the tail at $`e\ge1`$ is at most $`p^{-e}`$. Hence the left side of (9) is bounded by a constant times

```math
\left(\sum_{p\mid v}\frac{\log p}p\right)^2+
  \sum_{p\mid v}\frac{\log^2 p}p.
```

The primes $`p\le L`$ satisfy the desired bounds by [the elementary prime estimates](README.md#1-smooth-integers-and-their-transform). For $`p>L`$, use $`\sum_{p\mid v}\log p\le CL`$ and the bounds on $`1/p`$ and $`(\log p)/p`$ there. This proves (9).

Let $`j=\lfloor\log_2(Nv)\rfloor`$. For the discarded denominators $`v/q>N^{\alpha/2}`$ the [interval variance theorem](intervals.md) gives the bound

```math
\ll_C \sum_v\frac1{Nv}\sum_{\substack{q\mid v\\ v/q>N^{\alpha/2}}}
\varphi(q)
  \ll_{C,\alpha} K^2/L^2
```

by (9). For each $`j`$ partition the retained denominators into the shells $`R/2<q\le R`$ with dyadic $`R`$, allowing the shell $`q=1`$ separately. The latter has no truncation error. At fixed $`j,R`$, the sum $`a_{r,j,R}`$ of absolute errors in the scalar weights at each smaller denominator $`r`$ is bounded by the inner sum in (1), with $`z_q`$ the original weight if the index belongs to the shell and zero otherwise. Enlarge $`C`$ by one if needed to include the last dyadic endpoint. The variation of the full error profile at $`r,j`$ is at most $`2\sum_R a_{r,j,R}`$, and its support lies in $`[-2^{-j},2^{-j}]`$.

Use the weights

```math
W_{j,R}=1+\left(\frac{\log(2^j/(NR))}K\right)^2.
```

They satisfy $`\sum_R W_{j,R}^{-1}\ll K`$ on dyadic $`R`$, by comparison with a convergent integral. Also $`W_{j,R}\ll 1+\log^2(v/q)/K^2`$ for each contributing $`v,q`$. By Cauchy–Schwarz over $`R`$ followed by (1) and (9),

```math
\begin{aligned}
  \sum_{r,j}\varphi(r)2^{-j}\left(\sum_R a_{r,j,R}\right)^2
  &\ll K\sum_{r,j,R}\varphi(r)2^{-j}W_{j,R} a_{r,j,R}^2\\
  &\ll_{C,\alpha}\frac K L
    \sum_v\frac1{Nv}\sum_{q\mid v}\varphi(q)
    \left(1+\frac{\log^2(v/q)}{K^2}\right)
    \ll_{C,\alpha}\frac K L.
\end{aligned}
```

All error profiles occur at $`r\le v`$, so $`2^j\ge r^{1+1/(2C)}`$ for large $`N`$. The interval variance theorem proves (7).
