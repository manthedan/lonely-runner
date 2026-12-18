# Stability with a parity bias

[Main results and proof index](README.md)

Let $`A_N`$ be a set of at most $`N`$ distinct positive integers, tight on the scale $`N`$ and almost covering at radius $`1/N`$. Thus

```math
\lim_{C\to\infty}\limsup_N\frac{|A_N\setminus[1,CN]|}{N}=0,
  \qquad
\Pr_{t\in\mathbb R/\mathbb Z}(\|vt\|>1/N\ \forall v\in A_N)
  \longrightarrow0.
```

Assume that for every fixed bounded open interval $`I\subset\mathbb R_{>0}`$ and every positive integer $`r`$, the counts $`L_N(r)=\#\{j\in A_N:j/N\in I,\ r\mid j\}`$ satisfy

```math
L_N(r)=\frac{(r,2)}{r} L_N((r,2))+o(N). \tag{1}
```

Here $`(r,2)`$ denotes greatest common divisor.

**Theorem.** If

```math
\limsup_N |A_N\setminus[1,N]|/N\le1/4,
```

then $`|A_N\triangle\{1,\ldots,N-1\}|=o(N)`$.

## 1. Profiles

Pass from an arbitrary subsequence to a limiting [horizontal pattern law](../half-interval/direct.md#1-patterns-and-a-transverse-window). At position $`s>0`$ and horizontal index $`\alpha\in\widehat{\mathbb Z}`$ write $`f(s,\alpha)`$ for the conditional probability of a selected label. The bit at multiplier $`m`$ has mean $`f(ms,m\alpha)`$. Write $`R`$ for the first selected multiplier, with empty minimum infinity. No independence between these bits is used.

With additive Haar probability on $`J\in\widehat{\mathbb Z}`$, put

```math
F_i(x)=\mathbb E[f(x,J)\mid J\equiv i\bmod2]\quad(i=0,1),
  \qquad F=(F_0+F_1)/2.
```

Then $`0\le F_i\le1`$. The [unit average](../scalar-frames/README.md#1-setting-and-profiles) under (1) equals $`F_{J\bmod2}(x)`$ for almost every $`x,J`$. Indeed the integrals of $`f`$ and this parity profile agree on every event $`r\mid J`$, which together generate the valuation data and are closed under intersection. Averaging over multiplication of $`J`$ by a uniform profinite unit is conditional expectation given those data. Consequently when $`J`$ has an absolutely continuous, unit-invariant distribution, the expectation of $`f`$ can use the parity profile. Tightness and the size bound give

```math
B=\int_1^\infty F\le1/4,\qquad
\int_0^1(1-F)\ge B. \tag{2}
```

## 2. Matching the upper half

Take almost any $`0<s<1,\alpha`$ where $`R\ge m`$ has positive conditional probability, $`m\ge2`$. For $`1/m\le a\le1`$, [the transverse test (2)](../half-interval/direct.md#1-patterns-and-a-transverse-window) gives

```math
\min(s,(1-s)(1/a-1))
  \le\sum_{q\ge1}\int_{\substack{x>1\\|ax-q|\le s}}
\mathbb E[f(x,J)\mid(J,\alpha)=(q,\alpha)]\,dx. \tag{3}
```

The cited proof uses $`a<2/m`$ for its final integral, but the offset argument giving (3) works throughout $`1/m<a<1`$, since fewer than $`m`$ central candidates occur. Here $`(J,\alpha)`$ uses the smaller valuation at every prime. For almost every $`\alpha`$ the conditioning event has positive measure for each $`q`$, since $`\sum_{p\mid\alpha}1/p<\infty`$. It is invariant under units. Hence the conditional mean is $`F(x)`$ for odd $`\alpha`$ and $`F_{q\bmod2}(x)`$ for even $`\alpha`$. At most two $`q`$ occur at a given $`x`$, of opposite parities when both occur. Thus the right side is bounded by $`2B`$, and continuous in $`a`$ by dominated convergence. This justifies the closed range in (3).

Suppose $`1/2<s<1`$. If $`m(1-s)\ge1`$, take $`a=1-s`$ in (3) to get $`s\le2B\le1/2`$, impossible. This excludes $`R=\infty`$ and ensures $`m(1-s)<1`$ for each possible $`R=m\ge2`$. Taking $`a=1/m`$ in (3) now gives $`(m-1)(1-s)\le1/2`$. Therefore under

```math
(x,J)=(ms,m\alpha)
```

each such first selection has

```math
m-1<x<m,\qquad x\ge b_m=m-\frac{m}{2(m-1)},\qquad
m\mid J. \tag{4}
```

These images are disjoint between different $`m`$. On its image the change of variables preserves the product of Lebesgue and additive Haar measure. The law with density $`\Pr(R=m\mid s,\alpha)`$ thus pushes forward to a density at most $`f(x,J)`$, by the bit-$`m`$ marginal.

For $`x>1`$ away from integers let $`m=\lceil x\rceil`$ and define

```math
w_i(x)=1-1_{\{x\ge b_m\}}
\begin{cases}
  1/m & m\text{ odd},\\
  2/m & m\text{ even},\ i=0,\\
  0   & m\text{ even},\ i=1.
\end{cases}
```

By the unit average and the conditional frequencies of $`m\mid J`$ in each parity, the integral of $`1-F`$ on $`(1/2,1)`$ is at most $`\frac12\sum_i\int_1^\infty (1-w_i)F_i`$. In particular by (2),

```math
2\int_0^{1/2}(1-F)\ge\sum_i\int_{X_i} w_i F_i,
  \qquad X_0=(2,\infty),\quad X_1=(1,\infty). \tag{5}
```

Indeed $`w_0=0`$ on $`(1,2)`$. Write

```math
C=\sum_i\int_{X_i} F_i\le2B\le1/2.
```

## 3. Odd inputs

On $`0<s<1/2`$ we claim $`F_1(s)=1`$ almost everywhere. For a counterexample on a set of positive measure use (3) at an odd $`\alpha`$ where $`R\ge2`$ has positive probability. At $`a=1/2`$ the right side is at most $`B`$ since the intervals are disjoint. Thus $`s\le1/4`$. Integrate (3) against $`da/a`$ on $`[1/2,1]`$ and divide by $`s`$. The left side is at least

```math
\int_{1/2}^1\min(1,3(1/a-1))\,\frac{da}a
  =1+\log(3/2)-3\log(4/3)>.53.
```

By [the dyadic estimate](../half-interval/direct.md#the-dyadic-estimate), the right side is at most $`3B\log2<.525`$, impossible. Here $`\log(3/2)>.4`$, $`\log(4/3)<.29`$ and $`\log2<.7`$ follow by comparing

```math
\log\frac{1+t}{1-t}\quad\text{with}\quad
2t\quad\text{and}\quad 2t+\frac{2t^3}{3(1-t^2)}
  \qquad(0<t<1)
```

using the power series. Put $`h(s)=1-F_0(s)`$ on the lower half. The left side of (5) is $`\int_0^{1/2} h`$.

## 4. Even inputs

For $`k=1,2`$ and $`0<s<1/(2k)`$ put

```math
H_1(s)=h(s),\qquad H_2(s)=h(s)+h(2s)-1.
```

Take $`1/(k+1)<a<1/k`$ and

```math
1<v<1+\min(s,(1-s)(1/a-1)).
```

For almost every such frame we have

```math
H_k(s)\ \le\
\sum_{q\ge1}\
\sum_{\substack{l\ge0,\ x=qv+ls\\ |ax-q|\le s}}
F_{q\bmod2}(x). \tag{6}
```

All these positions lie in $`X_{q\bmod2}`$.

Indeed take the basis $`(s,a),(v,(av-1)/s)`$ of determinant $`-1`$, signing the second vector for an oriented convention. The real parameters give a smooth chart. The central line offers exactly $`k`$ candidates. The other candidates have $`q\ge1`$ and no negative $`l`$ can occur, since $`l\le-1`$ would give

```math
ax<q-q s(1-a)-as\le q-s.
```

Use the [two-line formula](../grid-lines/pairs.md#1-horizontal-profiles) with original horizontal indices $`\alpha,\beta`$ of the basis. Almost coverage and tightness give a hit almost surely on the ordinary limiting frame, as in [three and five levels](../scalar-frames/three-lines.md#1-frames-near-a-horizontal-vector). A central miss has conditional probability $`P_k(s,\alpha)`$ with

```math
P_k(s,\alpha)\ge1-\sum_{m=1}^k f(ms,m\alpha).
```

Its joint probability with a hit at $`x`$ off this line is $`P_k(s,\alpha)f(x,l\alpha+q\beta)`$ given the frame with original congruences.

For clarity we recall the change of law in the cited proof. Fix $`D\ge2`$. Independently at each prime $`p\le D`$ take $`\alpha_p`$ uniform in $`p^{A_p}\mathbb Z_p`$ with $`A_p>\max_{1\le q\le D}v_p(q)`$, and $`\beta_p`$ uniform on units. At remaining primes keep the original law of a Haar pair conditioned to be primitive. This is an absolutely continuous change of the original data. Each individual index $`m\alpha`$ or $`l\alpha+q\beta`$ is absolutely continuous and unit-invariant. In particular the former is even, the latter has parity $`q\bmod2`$, and $`P=\mathbb E P_k(s,\alpha)\ge H_k(s)`$.

For $`1\le q\le D`$ the off-line index is unit-invariant and absolutely continuous even conditional on almost any fixed $`\alpha`$. At $`p\le D`$ adding $`l\alpha_p/q`$ preserves the unit law of $`\beta_p`$. At larger primes $`q`$ is a unit, and the new coordinate has additive Haar law for $`p\nmid\alpha`$ and uniform unit law otherwise. The product is absolutely continuous since $`\sum_{p\mid\alpha}1/p<\infty`$ almost surely. Thus the two-line formula through $`D`$ and just the off-line hit bound afterwards give

```math
P\le P\sum_{q\le D,l} F_{q\bmod2}(x)
  +\sum_{q>D,l} F_{q\bmod2}(x),
```

with the ranges in (6). When $`H_k(s)>0`$, divide by $`P\ge H_k(s)`$ and let $`D\to\infty`$. If the sum is finite its tail tends to zero, and if infinite the bound already holds. Hence the sum in (6) is at least one whenever $`H_k(s)>0`$.

Integrate over $`v=1+\theta s`$ with $`\theta`$ uniform on $`(b,c)`$ where

```math
0\le b<c\le\min(1,(1/s-1)(1/a-1)).
```

For each $`q,l`$ substitute $`x=q(1+\theta s)+ls`$. This gives

```math
\begin{aligned}
  H_k(s)&\le
    \sum_i\int_{X_i} F_i(x)
    \sum_{\substack{1\le q<x\\q\equiv i\bmod2}}
    \frac{1_{\{|ax-q|\le s\}}}{s}
    \frac{N_q(s,x)}{q(c-b)}\,dx,\\
  N_q(s,x)&=\#\{l\in\mathbb Z_{\ge0}:
    l+qb<(x-q)/s<l+qc\}.
\end{aligned} \tag{7}
```

This holds for almost every $`s`$ simultaneously for all the displayed choices of $`b,c`$ and $`a`$, including the closed angular endpoints. Indeed (6) holds almost everywhere in $`v`$ for almost every $`(s,a)`$, so one may integrate over any subinterval. For fixed $`s`$ the right side of (7) is continuous in these parameters as long as $`c>b`$. There is at most one $`q`$ per parity at each $`x`$, and $`N_q\le q(c-b)+1`$, so dominated convergence applies. The same extension holds with left side one if $`H_k(s)>0`$. If $`h(s)>0`$, take $`k=1`$, $`a=1/2`$ and $`(b,c)=(0,1)`$. Since $`N_q\le q`$ this gives

```math
h(s)>0 \quad\Longrightarrow\quad s\le C. \tag{8}
```

## 5. A short argument for small exterior mass

Suppose $`0<C\le1/4`$. Integrate (7) for $`k=1`$ over $`0<s<C`$ using $`(b,c)=(0,1)`$ and $`a`$ uniform on $`[1/2,1-s]`$. By (8),

```math
\int_0^{1/2}h\le\sum_i\int_{X_i} K_i(x) F_i(x)\,dx,
```

where

```math
K_i(x)=\sum_{\substack{1\le q<x\\q\equiv i\bmod2}}
\int_0^{1/4}\frac{|[1/2,1-s]\cap[(q-s)/x,(q+s)/x]|}{s(1/2-s)}\,ds.
```

We show $`K_i<w_i`$ almost everywhere on $`X_i`$, contradicting (5).

Each $`q`$ contributes at most $`2\log2/x<1.4/x`$ by the interval length $`2s/x`$. Only $`x/2-1/4\le q<x`$ can contribute.

* For $`x\ge5`$ there are at most $`x/4+9/8`$ such $`q`$ per parity. Thus $`K_i<1.4(1/4+9/40)<2/3\le w_i`$.
* For $`4<x<5`$ there are at most two and $`w_i\ge4/5`$.
* For $`1.4<x<4`$ there is at most one. In fact $`q=1`$ requires $`x\le2.5`$, so it cannot accompany $`q=3`$. Here $`w_i`$ is at least one up to $`x=9/4`$, at least $`2/3`$ to $`x=10/3`$, and at least $`1/2`$ thereafter. Each exceeds $`1.4/x`$ in the respective range.
* For $`1<x\le1.4`$ only $`i=q=1`$ matters. Above $`s=1/8`$ bound the intersection length by $`(1-1/x)(1-s)`$ using the lower endpoint $`(1-s)/x`$. Thus

```math
K_1(x)\le
  \frac{2\log(4/3)}{x}
  +(1-1/x)(2\log2+\log(3/2))<1=w_1(x).
```

Indeed $`\log(3/2)<.41`$ by the same series as in §3.

## 6. Larger exterior mass and conclusion

For $`1/4<C\le1/2`$, the [weighted windows](window.md) use both $`k=1`$ and $`k=2`$ in (7) to give

```math
\int_0^{1/2} h <\sum_i\int_{X_i} w_i F_i,
```

again contradicting (5). Consequently $`C=0`$, and (8) makes the lower half full almost everywhere. This gives the hypothesis of [stability from the lower half](../half-interval/README.md#1-two-criteria) since the initial subsequence was arbitrary. Applying that theorem gives the conclusion.
