# Charging the motion of exterior terms

[Main results and proof index](README.md)

**Theorem.** For sets $`A_N`$ of at most $`N`$ distinct positive integers assume

```math
\lim_{C\to\infty}\limsup_N\frac{|A_N\setminus[1,CN]|}{N}=0,\qquad
\Pr_{t\in\mathbb R/\mathbb Z}\big(\|v t\|>1/N\ \forall v\in A_N\big)
  \longrightarrow0.
```

If $`\limsup_N |A_N\setminus[1,N]|/N\le1/20`$, then

```math
|A_N\triangle\{1,\ldots,N-1\}|=o(N).
```

Take any subsequence with limiting [profile](aperture.md) $`f(s,\alpha)`$, horizontal mean $`F(s)`$ and exterior mass $`B=\int_1^\infty F`$. Put

```math
G_0=\int_0^{1/2}(1-F),\qquad G_1=\int_{1/2}^1(1-F).
```

Then $`B\le G_0+G_1`$ by the total mass bound. We first suppose $`0<B\le1/20`$.

## 1. An integral comparison

For $`0<u\le1/2`$, $`0<d<u`$, additive Haar $`\alpha`$ and independent Haar profinite unit $`\gamma`$, let

```math
V^u_{M,r}=1_{\{|Md-r u|<u\}} f(M-Md+r u,M\alpha+r\gamma)
  \qquad (M\ge1,\ 0\le r\le M).
```

Write $`A_u`$ for their sum omitting $`(1,0)`$. These remaining terms have real arguments $`x>1`$ on their support. Put $`h(d,\alpha)=1-f(1-d,\alpha)`$. The [moving boundary law](../half-interval/half.md#1-moving-the-boundary) yields for every fixed $`u`$, almost everywhere in $`(d,\alpha,\gamma)`$,

```math
A_u\ge h. \tag{1}
```

Only §1 of that proof is used here. Its derivation of the law requires no hypothesis on completeness through half the interval.

Recall the integration rule there. At given $`M`$ each $`x`$ with $`0<|x-M|<u`$ occurs once for each $`r=0,\ldots,M-1`$ if $`x<M`$, and each $`r=1,\ldots,M`$ if $`x>M`$. The Jacobian is $`1/M`$. At each $`r`$ the index $`J=M\alpha+r\gamma`$ has density

```math
\frac M{\varphi(M/g)}1_{\{(M,J)=g\}},\qquad g=(M,r),
```

relative to additive Haar, with $`\varphi`$ Euler's totient. Summing in $`r`$ cancels the Jacobian. In particular, at $`u_*=1/2`$,

```math
E=\int(A_{u_*}-h)\,dd\,d\alpha\,d\gamma=B-G_1,
  \qquad 0\le E\le G_0. \tag{2}
```

Put

```math
q_\alpha=\left(\frac{11}{20}-\frac{14}{100\psi(\alpha)}\right)_+,
  \quad D_\alpha=1-\frac{1}{2(1-q_\alpha)},\quad t_\alpha=1/2-D_\alpha.
```

Here $`0\le q_\alpha\le.41`$, so $`0<D_\alpha\le1/2`$. By [the transverse estimate (2)](aperture.md), $`h`$ vanishes for almost every $`(d,\alpha)`$ with $`D_\alpha<d<1/2`$.

Approximate $`t_\alpha`$ from below by its dyadic truncations $`t`$. For each truncation the value $`u=u_*-t`$ has finite range. Hence for almost every $`\alpha,\gamma`$ the following argument applies simultaneously to them all. Since $`u\ge D_\alpha`$, (1) gives

```math
\int_0^{u_*}(d+t)h(d,\alpha)\,dd
  \le\int_0^u (d+t)A_u\,dd.
```

For the summand of slope $`\lambda=r/M`$, substitute $`\widetilde d=d+\lambda t`$. Its arguments now equal those at $`u_*`$ and depth $`\widetilde d`$. The original eligibility implies the new eligibility, and $`0<\widetilde d<u_*`$. The transformed weight $`\widetilde d+t-\lambda t`$ is nonnegative throughout this larger interval. We may therefore bound the right side above by

```math
\int_0^{u_*}\left((d+t)A_{u_*}-
  t \sum_{M,r}\frac rM V^{u_*}_{M,r}\right)dd.
```

Since $`A_{u_*}-h\ge0`$, bound its weight by $`u_*+t`$, then let $`t\uparrow t_\alpha`$. Using $`t_\alpha/(u_*+t_\alpha)=q_\alpha`$ and integrating gives

```math
E\ge\int q_\alpha\sum_{M,r}\frac rM V^{u_*}_{M,r}
\,dd\,d\alpha\,d\gamma. \tag{3}
```

## 2. Conditioning on one exterior term

For $`x>1`$ write $`M`$ for its nearest integer, ignoring null boundaries. Let $`Z`$ be the mass of $`f(x,J)`$ on

```math
x>M\quad\text{or}\quad M\nmid J.
```

We prove

```math
E\ge\frac9{100} Z. \tag{4}
```

Fix such $`x,J`$ in the integration rule of §1. Write $`g=(M,J)`$, $`m=M/g`$ and $`K=J/g`$. If $`m=1`$ then $`x>M`$ and only $`r=M`$ contributes. Otherwise the values $`r=g h'`$ with $`1\le h'<m`$, $`(m,h')=1`$ contribute equally, and the average slope $`h'/m`$ is $`1/2`$. We use $`h'=1`$ in the case $`m=1`$.

At each of these choices we condition on

```math
m\alpha+h'\gamma=K.
```

The conditional law factors over primes. At $`p\mid m`$ it gives additive Haar $`\alpha_p`$, since $`K_p`$ and $`h'`$ are units there. At $`p\nmid m`$ we have $`\alpha_p=(K_p-h'\gamma_p)/m`$ with $`\gamma_p`$ uniform on units. These follow by the coordinate changes at each prime, as in [the rough index argument](../half-interval/half.md#3-rough-indices-exclude-interior-slopes). Thus the local factors of $`\mathbb E[1/\psi(\alpha)]`$ under this conditioning satisfy

```math
\begin{array}{ll}
  p\mid m &: 1+1/(p(p-1)),\\
  p\nmid mh' &: \text{at most }B_p=1+1/(p-1)^2,\\
  p\mid h' &: \text{at most }p/(p-1).
\end{array}
```

Indeed in the middle case the probability that $`p\mid\alpha`$ is at most $`1/(p-1)`$. The full expectation is obtained by monotone convergence.

Put $`C=\prod_p B_p<2.83`$, verified below. For $`m=1`$ it follows that the conditional mean of $`q_\alpha`$ is at least $`.55-.14C>.09`$. For $`m\ge2`$ use the probability

```math
\Pr(H=h')=\frac{2h'}{m\varphi(m)},\qquad 1\le h'<m,\quad(h',m)=1.
```

This weights the equal choices by slope divided by mean slope. We show below that the expected $`1/\psi(\alpha)`$ under this mixture is at most $`2.64`$. Thus the equal-choice mean of $`q_\alpha r/M`$ is at least $`(.55-.14\cdot2.64)/2>.09`$. This proves (4) by (3).

## 3. Averaging the totient costs

For odd primes write

```math
v_p=\frac{p-2}{(p-1)^2+1}\le\frac1p,\quad
W(h')=\prod_{\substack{p\mid h'\\p>2}}(1+v_p),\qquad
T=\prod_{p>2}(1+v_p/p)<1.162.
```

Indeed $`(p/(p-1))/B_p=1+v_p`$. At two the ratio to $`B_2`$ equals $`3/4`$ when $`m`$ is even. For odd $`m`$ it equals $`(1+1_{\{h'\equiv K\bmod2\}})/2`$. Denote the relevant ratio by $`b(h')`$. We need only bound

```math
C\,\mathbb E[b(H)W(H)].
```

The two Euler product estimates use all primes through $`P=2000`$ and multiply by $`(P-1)/(P-2)`$ for the tail. Its log before bounding is at most $`\sum_{n>P}(n-1)^{-2}\le1/(P-1)`$ by integration.

Put $`R_m=2^{\omega(m)}/\varphi(m)`$ with $`\omega`$ counting distinct prime factors. For $`(d,m)=1`$,

```math
\left|\Pr(d\mid H)-1/d\right|\le R_m.
```

In fact $`\sum_{h'\le m,\ a\mid h'} h'=m^2/(2a)+e`$ with $`|e|\le m/2`$ from the floor formula. Use inclusion-exclusion on primes of $`m`$ with $`a`$ equal to $`d`$ times the selected divisor, and divide by $`m\varphi(m)/2`$. When $`m,d`$ are odd, imposing a parity as well gives main term $`1/(2d)`$ and error at most $`2R_m`$ by using $`2d`$ and subtraction. If $`(d,m)>1`$ the probability is zero.

Expand $`W`$ in divisors $`d`$ of $`H`$. The weights are products of $`v_p`$ on odd squarefree $`d`$, hence at most $`1/d`$. Using the preceding probability bounds gives

```math
\mathbb E[b(H)W(H)]\le
  \frac34 T+\frac32 R_m(1+\tfrac12\log m).
```

We used $`\sum_{d\le m,\ d\ {\mathrm{odd}}}1/d\le1+\frac12\log m`$, by comparing each $`1/d`$ for $`d\ge3`$ to $`\frac12\int_{d-2}^d dx/x`$.

For $`m\ge2^{17}`$ we have $`R_m(1+\frac12\log m)\le1/30`$. Indeed $`R_m\le12 m^{-2/3}`$, by bounding the product for $`R_m m^{2/3}`$ at each prime by its value at exponent one or zero. Only $`2,3,5,7`$ can increase it. The resulting bound for the expression decreases with $`m`$, and $`1+\frac12\log(2^{17})<7`$. For any $`m`$ meeting the $`1/30`$ bound the estimate

```math
2.83\left(\frac34\cdot1.162+\frac{3}{2\cdot30}\right)
  <2.64
```

suffices.

The [rational check](check_drift.py) verifies the displayed constants. For $`2\le m<2^{17}`$ use the preceding bound if $`7R_m\le1/30`$. Otherwise the checker evaluates the finite sum for $`b(H)W(H)`$ with both parities of $`K`$ covered by the larger parity sum for odd $`m`$. It sieves $`\varphi(m)`$ and $`2^{\omega(m)}`$, and computes upper bounds on $`W(h')`$ by rounding up to a multiple of $`10^{-6}`$ after each prime factor. All these direct cases also give $`2.83\,\mathbb E[b(H)W(H)]\le2.64`$.

## 4. Successive halvings

For each $`u\le1/2`$ the contributions to $`A_u`$ with positive slope integrate to at most $`Z`$, by the rule in §1. In fact, among the exterior terms with nearest integer $`M`$, only the slope zero occurs if $`M\mid J`$ and $`x<M`$. On $`u/2<d<u`$ there is no slope zero in $`A_u`$, since such a term would require $`M\ge2`$ and $`Md<u`$. By (1) the integral of $`h`$ on this strip is at most $`Z`$. Taking $`u=1/2,1/4,\ldots,2^{-k}`$ gives

```math
G_1\le 2^{-k-1}+kZ.
```

Write $`z=20B=2^{-n}y`$ with $`n\ge0`$ an integer and $`1/2<y\le1`$. Use $`k=6+n`$ together with (2), (4) and [the lower-half bound](aperture.md). Then

```math
\begin{aligned}
  y/20=2^n B
  &\le 2^n(G_0+G_1)\\
  &\le \frac1{128}
    +2^{-n}\left(1+\frac{100(6+n)}9\right)\frac{61}{100000}y^2\\
  &\le \frac1{128}+
    \left(1+\frac{600}9\right)\frac{61}{100000}y^2<y/20.
\end{aligned}
```

The coefficient is largest at $`n=0`$, and the last strict inequality follows by convexity from $`y=1/2,1`$. This contradiction excludes $`B>0`$. Hence $`G_0=0`$ by the positive dyadic constants in [the lower-half argument](aperture.md#4-the-lower-half), since $`B=0`$ and $`\psi>0`$ almost surely. Then (1) at $`u_*`$ gives $`G_1=0`$ as well. The limiting law was arbitrary, proving the theorem.
