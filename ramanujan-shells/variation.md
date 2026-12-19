# Moving coefficients in the Ramanujan large sieve

[The constant-coefficient inequality](README.md) · [Applications to interval profiles](intervals.md)

Let $`0<\delta<1`$, $`H\ge2`$, $`1\le Q\le H^{1-\delta}`$ and $`B\ge1`$. For absolutely continuous functions $`b_q:[0,1]\longrightarrow\mathbb C`$, put

```math
D_B(b)=\int_0^1 (|b(x)|^2+B^{-2}|b'(x)|^2)\,dx.
```

For every $`\eta>0`$,

```math
\boxed{\quad
  \sum_{1\le h\le H}\left|\sum_{q\le Q} c_q(h)b_q(h/H)\right|^2
  \ll_{\delta,\eta} H B^\eta
  \sum_{q\le Q}\varphi(q)\big(D_B(b_q)+\|b_q\|_\infty^2\big).
  \quad} \tag{1}
```

There is a $`\kappa>0`$ depending only on $`\delta`$ such that the sup norm on the right may be dropped if $`B\le H^\kappa`$. In particular modulation $`b_q(x)=z_q e^{2\pi i \lambda_q x}`$ with $`|\lambda_q|\le B`$ costs at most $`O_{\delta,\eta}(B^\eta)`$, uniformly over the choices of phases for different denominators.

We use the notation of [the constant-coefficient proof](README.md), including smooth and rough integers relative to the same cutoff $`Y`$. Throughout, $`c,C`$ denote positive absolute constants which may change, with dependence on $`\delta`$ indicated by subscripts. All implied constants below are uniform in $`u`$ once $`u`$ is larger than a suitable constant depending only on $`\delta`$.

## 1. A quantitative tail for the transform

Let $`u`$ be large in terms of $`\delta`$, $`Y=H^{1/u}`$, and suppose $`u^2\le Y`$. For $`R`$ the projection to smooth $`q\le T`$ and $`P_{[a,b]}`$ the row projection to smooth integers in a given range within $`[1,H]`$, we claim

```math
\begin{aligned}
  \|P_{[T H^{\delta/2},H]} U R\|&\ll_\delta e^{-c_\delta u\log u},\\
  \|P_{(M/2,M]} U R\|&\ll_\delta
    \frac{e^{-c_\delta u\log u}}{\sqrt{\log H}}
    \qquad(T H^{\delta/2}\le M/2,\ M\le H).
\end{aligned} \tag{2}
```

Define $`\sigma=(\log u)/(4\log Y)\le1/8`$. Conjugate $`U,A,B`$ from [the commutator](README.md#2-a-commutator-on-a-shell) by $`\operatorname{diag}(n^s)`$, for $`0\le s\le\sigma`$, and denote the resulting matrices by $`U_s,A_s,B_s`$. The symbol $`B_s`$ here refers to the lowering matrix, separate from the parameter $`B`$ in (1). Write $`P_0=P_{[1,H]}`$, $`K_s=P_0 U_s R`$. Entrywise differentiation gives

```math
K_s'=P_0 A_s P_0 K_s + K_s R B_s R.
```

Both products are finite since $`A_s`$ raises indices and $`B_s`$ lowers them. We have

```math
\|P_0 A_s P_0\|+\|R B_s R\|\ll \sqrt{(\log H)\log Y}\,Y^\sigma.
```

Indeed the proof of [the bounds (4) and (5)](README.md#2-a-commutator-on-a-shell) gives a factor squared at most an absolute constant times

```math
(\log H)\sum_{p\le Y,\ k\ge1}\frac{\log p}{p^{k(1-2s)}}
  \ll (\log H) Y^{2\sigma}\log Y.
```

The terms $`k\ge2`$ sum absolutely even with the upper bound $`s=1/8`$, and for $`k=1`$ use (2) of the constant-coefficient proof. For $`B_s`$ the weights only decrease. Since $`\|K_0\|\le1`$, the differential equation and integration give

```math
\|K_\sigma\|\le \exp\big(C\sigma\sqrt{(\log H)\log Y}\,Y^\sigma\big)
  \le\exp(C u^{3/4}\log u).
```

For example this follows by iterating the integrated norm inequality and summing the exponential series. Undoing the conjugation on $`n\ge T H^{\delta/2}`$ costs a factor at most $`H^{-\sigma\delta/2}=\exp(-\delta u\log u/8)`$. This gives the first bound in (2).

For the second, with $`P=P_{(M/2,M]}`$, the shell estimate gives $`\|P A_\sigma P_0\|\ll Y^\sigma\sqrt{\log H}`$. The $`k\ge2`$ terms still sum absolutely and the $`k=1`$ sum is over a dyadic interval. As in the constant-coefficient proof, apply the commutator identity to $`P U_\sigma R`$ to obtain

```math
(\delta/2)(\log H)\|P U_\sigma R\|
  \le \|P A_\sigma P_0\|\|K_\sigma\|+\|P U_\sigma R\|\,\|R B_\sigma R\|.
```

The last norm is $`O((\log H)/\sqrt u)`$, by the untwisted estimate. Absorb it and undo the conjugation as above, absorbing $`Y^\sigma=u^{1/4}`$ in the exponential saving. This proves (2).

## 2. Rough integers in intervals

The bound $`1/\psi\ll\log Y`$ and the lower bound $`1/\psi\ge\sum_{n\le Y}1/n\ge\log Y`$ give

```math
\sum_{a\le H,\ a\ \mathrm{rough}}\frac1a
  \le\prod_{Y<p\le H}(1-1/p)^{-1}\ll u.
```

Consequently the number of rough integers in $`(1,X]`$ is $`O(u X/\log Y)`$ for $`1\le X\le H`$, by separating one prime factor as in [§3](README.md#3-smooth-coefficients).

In any interval of positive numbers of length $`Z\ge Y^6`$, the number of rough integers is $`O(Z/\log Y)`$. We give the short upper-bound sieve argument. Put

```math
G=\sum_{m\le Y}\frac{\mu(m)^2}{\varphi(m)},\qquad
y_m=\frac{\mu(m)}{\varphi(m)G},\qquad
\lambda_d=d\sum_{d\mid m,\ m\le Y}\mu(m/d)y_m.
```

Then $`\lambda_1=1`$, $`|\lambda_d|\le d`$ and $`\sum_{m\mid d,\ d\le Y}\lambda_d/d=y_m`$ for $`m\le Y`$. Also $`G\gg\log Y`$ by writing each integer up to $`Y`$ as a square times a squarefree number and using $`\sum_{k\ge1} k^{-2}<\infty`$. The sum of $`(\sum_{d\mid n,\ d\le Y}\lambda_d)^2`$ over the interval majorizes the desired count and equals

```math
Z\sum_{d,e\le Y}\frac{\lambda_d\lambda_e}{\operatorname{lcm}(d,e)}
  +O(Y^4)
  =Z\sum_{m\le Y}\varphi(m)y_m^2+O(Y^4)=Z/G+O(Y^4),
```

using $`\gcd(d,e)=\sum_{m\mid(d,e)}\varphi(m)`$. This proves the interval bound.

## 3. Smooth coefficients with variation

Let $`1\le T\le W H^{-\delta}`$, $`W\le H`$, and define

```math
F_n(x)=\sum_{q\le T,\ q\ \mathrm{smooth}}c_q(n)b_q(x),\qquad
E=\sum_{q\le T,\ q\ \mathrm{smooth}}\varphi(q)D_B(b_q).
```

Assume $`B\le H^{\delta/4}`$, $`u\ge 32/\delta`$ and $`u^2\le Y`$, with $`u`$ sufficiently large for (2). We claim

```math
\sum_{1\le h\le W}|F_h(h/W)|^2
  \ll_\delta W\big(1+uB e^{-c_\delta u\log u}\big) E. \tag{3}
```

Every $`h`$ has the form $`n r`$ for smooth $`n`$ and rough $`r`$, with $`F_h=F_n`$. Partition $`[0,1]`$ into $`\lceil B\rceil`$ equal subintervals $`J`$, assigning endpoints to either neighboring interval. For absolutely continuous $`f`$ on each such interval,

```math
\sup_J|f|^2\ll B\int_J(|f(x)|^2+B^{-2}|f'(x)|^2)\,dx. \tag{4}
```

This follows by starting at a point with squared value at most its average and integrating the derivative, using Cauchy–Schwarz. In particular $`\sup_{[0,1]}|f|^2\ll B D_B(f)`$.

If $`n\le W H^{-\delta/2}`$, then the interval for $`r`$ given by $`nr/W\in J`$ has length at least $`H^{\delta/4}/2\ge Y^6`$ for large $`H`$. By §2 and (4) the contribution for each such $`n`$ is

```math
\ll \frac{W}{n\log Y}D_B(F_n).
```

Sum by the isometry of $`U`$ applied at each $`x`$ to the values and derivatives. This costs $`O(W E)`$.

For $`n>W H^{-\delta/2}`$ and $`r>1`$, use the initial interval count in §2 and the global supremum estimate in (4). This part contributes

```math
\ll\frac{Wu B}{\log Y}
\sum_{\substack{n\ \mathrm{smooth}\\W H^{-\delta/2}<n\le W}}\frac{D_B(F_n)}n
  \ll_\delta W u B e^{-c_\delta u\log u}E
```

by the first bound in (2) and $`1/\psi\ll\log Y`$. Finally take $`r=1`$ in this same range of $`n`$. Split into shells $`(M/2,M]`$ starting at $`M=W`$ and halving $`M`$. In each intersecting shell, $`M/2>W H^{-\delta/2}/2\ge T H^{\delta/3}`$ for large $`H`$. Use the shell bound (2) with a smaller gap parameter, for instance $`2\delta/3`$, and (4). The contribution is

```math
\ll B\sum_{\substack{n\ \mathrm{smooth}\\ M/2<n\le M}}D_B(F_n)
  \ll_\delta B M e^{-c_\delta u\log u}E.
```

Here $`1/(\psi\log H)\ll 1`$ is sufficient. Summing the geometric series proves (3).

## 4. Varying coefficients at arbitrary denominators

For the moment retain the restrictions on $`B,u,Y`$ in §3. Expand the rough part as in [§4](README.md#4-arbitrary-coefficients). Each $`h\le H`$ has at most $`2^u`$ rough divisors. The functions associated to the rough divisor $`a`$ and smooth $`d`$ are

```math
g_{a,d}(x)=\sum_{\substack{a\mid t,\ td\le Q\\t\ \mathrm{rough}}}\mu(t/a)b_{td}(x).
```

After $`h=a m`$, apply (3) with $`T=Q/a`$, $`W=H/a`$ and $`g_{a,d}`$ in place of $`b_q`$, observing $`h/H=m/W`$. By Cauchy–Schwarz and §2,

```math
a D_B(g_{a,d})\ll u
\sum_{\substack{a\mid t,\ td\le Q\\t\ \mathrm{rough}}} t D_B(b_{td}).
```

Each rough $`t\le H`$ has at most $`2^u`$ divisors and $`t/\varphi(t)\le (1-1/Y)^{-u}\ll 1`$ since $`Y\ge u^2`$. Thus the left side of (1) is

```math
\ll_\delta H 4^u u\big(1+u B e^{-c_\delta u\log u}\big)
\sum_{q\le Q}\varphi(q)D_B(b_q).
```

Take $`u=u_0+A\log(2B)/\log\log(10B)`$ with $`u_0,A`$ sufficiently large in terms of $`\delta`$. This makes $`u B e^{-c_\delta u\log u}`$ bounded, and $`4^u u\ll_{\delta,\eta} B^\eta`$. Fix $`\kappa>0`$ sufficiently small in terms of $`\delta,u_0,A`$. When $`B\le H^\kappa`$, $`H`$ large, this ensures $`\kappa\le\delta/4`$ and $`2u\log u\le\log H`$, giving $`u^2\le Y`$. This proves (1) without the sup norm in the indicated range. Bounded $`H`$ is immediate by (4).

If $`B>H^\kappa`$, let $`w_q=\|b_q\|_\infty`$. Use the full divisor expansion

```math
\sum_{q\le Q}c_q(h)b_q(h/H)=
  \sum_{a\mid h,\ a\le Q}a\sum_{t\le Q/a}\mu(t)b_{at}(h/H).
```

Cauchy–Schwarz first over divisors of $`h`$, then with reciprocal weights over $`t`$, followed by summation over $`h`$, bounds the left side of (1) by

```math
\ll \max_{h\le H}\tau(h)\,\log(2H)
\sum_{at\le Q} (H/a)a^2 t w_{at}^2
  \le H^{1+o(1)}\sum_{q\le Q}\varphi(q)w_q^2.
```

Indeed $`q/\varphi(q)\le\tau(q)`$, and for every $`\alpha>0`$ the divisor count is $`O_\alpha(q^\alpha)`$ by bounding $`e+1\le p^{\alpha e}`$ at all sufficiently large primes and adjusting the constant at the finitely many others. Since $`B^\eta> H^{\kappa\eta}`$, this proves (1).
