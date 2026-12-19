# Counting separated pairs on a narrow window

[Main results and proof index](README.md)

Consider one ordinary linear lattice at level one with speed row $`b`$ and $`\gamma=\gcd(b)>0`$, and a sparse list $`V`$ as in [the rank reduction](../slope-rank/README.md#1-the-result). We require only

```math
d_v=\frac{\gamma}{(\gamma,v)}\le N^D
  \qquad(v\in V) \tag{1}
```

for fixed $`D\ge1`$. Thus $`d_v`$ is the order of $`v`$ modulo $`\gamma`$. Use uniform time modulo one. For $`q\ge1`$ write $`I_v`$ for the indicator of a winning hit at phase radius $`1/(qN)`$, retaining the original election. Fix $`R\ge1`$ and let $`J`$ indicate existence of a nonzero point $`(x,z)`$ of the linear lattice with $`\|x\|\le R`$ and $`|z|\le R/q`$.

For every $`\eta>0`$ we prove

```math
\lim_{q\to\infty}\limsup_{N\to\infty}
q^2\mathbb E\!\left[J\sum_{\substack{v,w\in V\\
  d_v/(d_v,d_w)\ge N^\eta}} I_v I_w\right]=0. \tag{2}
```

The fixed $`q`$ need not be prime.

## 1. A projection and a new election

Take any $`s\mid\gamma`$ and $`U\subset V`$ with defects

```math
b_v(s)=s/(s,v)>1\quad(v\in U).
```

Let $`F=\sum_{v\in U} I_v`$, $`\delta=|U|/N`$, and let $`H_s`$ be the count on $`\{w\in V:s\mid w\}`$ at the same radius **electing within this last list**. This increases or preserves the terms in that list. Moreover $`H_s`$ is a function of $`st\bmod1`$. Indeed a shift by $`1/s`$ preserves every hit and translates its center by $`1/s`$, preserving the new election. The event $`J`$ is also unchanged since $`s\mid\gamma`$.

For each fixed $`q`$ one has, uniformly in these choices,

```math
\mathbb E F\le2\delta/q,\qquad
\|H_s\|_2\ll1,\qquad
\mathbb E[JH_s]\ll_{R,d} q^{-2}+o_q(1). \tag{3}
```

The second bound follows from the diagonal and the ordinary distinct-center bound $`4/(qN)^2`$ per ordered pair. For the last one, the sublist is sparse. Its [conditional first moment](../progressions/external.md) in any joint limit is constant and at most $`2/q`$. The fixed radius change also follows on using $`N'=\lfloor qN\rfloor`$, $`B'=(N/N')^{1/d}B`$ and the same $`b`$, reading the original lattice by the limiting diagonal rescaling. The endpoint change costs $`o(1)`$ by the first moment. Apply this to the closed event defining $`J`$, of limiting Haar probability $`O_{R,d}(1/q)`$ by Siegel's formula. Uniformity follows by taking subsequences for any chosen $`s`$ and using the second bound to truncate. The argument also gives the upper limit assertion if the event is read by approximation from above.

Write $`P_s`$ for projection onto functions of $`st\bmod1`$. We obtain

```math
\mathbb E\!\left[J\sum_{v\in U}\sum_{w\in V:\ s\mid w} I_v I_w\right]
  \le \mathbb E[J H_s F]
  \ll_{R,d} \delta (q^{-3}+o_q(1))
  +\|P_sF-\mathbb E F\|_2. \tag{4}
```

Here and below $`o_q(1)`$ tends to zero with $`N`$ for each fixed $`q`$. The factor $`\delta`$ on this error is important when several projections are added.

We use two estimates for the last norm. If every $`b_v(s)\ge N^\theta`$ for fixed $`\theta>0`$, it is $`o_q(1)`$ by [flat projection](../flat-projection/README.md#1-the-flat-projection-theorem). If every $`b_v(s)`$ is a multiple of a specified integer $`r`$, it is

```math
\ll (\delta/r)^{1/2}+
  \delta^{3/4}r^{-1/4}. \tag{5}
```

Indeed in [the combined projection estimate](../wide-grids/projection.md#2-the-combined-estimate) take the frequency cutoff to infinity and exponent $`1/2`$. The retained mass there is at most $`\delta`$ and the probability in (2) there is at most $`1/r`$. Both estimates apply to $`F`$ with its original election, since its numerator weights depend only on numerator gcds and have sum at most one at each real center.

## 2. A large-prime part

Fix $`0<\theta<1`$. Count first all pairs with

```math
\sum_{p>N^\theta}\big(\nu_p(d_v)-\nu_p(d_w)\big)_+
  \omega_p\ge\eta/2,
  \qquad \omega_p=\log p/\log N. \tag{6}
```

For every $`p>N^\theta`$ and $`a\ge1`$ with $`p^a`$ dividing some $`d_u`$, independently include the integer $`p^{\nu_p(\gamma)-a+1}`$ with probability $`1-\exp(-\omega_p)`$. Take $`s`$ to be the least common multiple of those included, or one if empty. Then $`s\mid w`$ exactly when every test with $`a\le\nu_p(d_w)`$ was omitted, of probability at least $`\exp(-D)`$ by (1). Independently, the probability that some test with $`\nu_p(d_w)<a\le\nu_p(d_v)`$ was included is at least $`1-\exp(-\eta/2)`$ on (6). Such a test forces $`b_v(s)\ge N^\theta`$.

Apply (4) with $`U=\{v:b_v(s)\ge N^\theta\}`$. The flat projection error is uniform at fixed $`\theta,q`$, by the theorem for arbitrary sequences. Averaging and using nonnegativity shows that the normalized upper limit in $`N`$ for (6) is $`O_{D,\eta,R,d}(1/q)`$. The implied constant is independent of $`\theta`$.

## 3. Adding the smaller primes

Choose $`0<\nu<1/2`$ so that $`\nu D/(1-\nu)<\eta/4`$. For primes $`p\le N^\theta`$ and integers $`a\ge1`$ with $`p^a`$ dividing some $`d_v`$, use

```math
\begin{aligned}
  t_a &= a-\lfloor\nu a\rfloor,\qquad
    s_{p,a}=p^{\nu_p(\gamma)-t_a+1},\qquad
    U_{p,a}=\{v:p^a\mid d_v\},\\
  r_{p,a}&=p^{1+\lfloor\nu a\rfloor},\qquad
    \delta_{p,a}=|U_{p,a}|/N,\qquad \omega_p=\log p/\log N.
\end{aligned}
```

On this list $`r_{p,a}\mid b_v(s_{p,a})`$. A partner $`w`$ is a multiple of $`s_{p,a}`$ exactly when $`\nu_p(d_w)< t_a`$. Thus for each pair in (2) outside (6) the sum of $`\omega_p`$ over tests in (4) including that pair is at least $`\eta/4`$. Without rounding down from $`a`$ to $`t_a`$ it is at least $`\eta/2`$. The missing exponents satisfy

```math
\nu_p(d_w)<a\le\nu_p(d_w)/(1-\nu).
```

Their total weight is at most $`\nu D/(1-\nu)`$ by (1).

For all the tests in this section

```math
\sum_{p,a}\omega_p\delta_{p,a}\le D,\qquad
\sum_{p,a}\frac{\omega_p}{r_{p,a}}\ll_\nu\theta+1/\log N.
```

The first bound again follows by summing prime-power weights within each $`d_v`$. For the second, each value of $`\lfloor\nu a\rfloor`$ occurs $`O_\nu(1)`$ times, so the sum at $`p`$ costs $`O_\nu(\omega_p/p)`$. Use $`\sum_{p\le z}(\log p)/p\ll\log(2z)`$.

Weight (4) by $`\omega_p`$ and sum, using (5) and Hölder's inequality with the last two bounds. After multiplying by $`q^2`$ and taking the upper limit in $`N`$, these pairs cost at most

```math
O_{R,d,D,\eta}\big(q^{-1}
  +q^2(\theta^{1/2}+\theta^{1/4})\big). \tag{7}
```

Add the estimate in §2. We may now let $`\theta`$ decrease to zero at each fixed $`q`$ and then send $`q`$ to infinity. This proves (2).
