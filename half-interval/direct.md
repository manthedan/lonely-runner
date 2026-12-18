# Direct replacements with arbitrary congruence dependence

[Main results and proof index](README.md)

Let $`A_N`$ be a set of at most $`N`$ distinct positive integers. Assume

```math
\lim_{C\to\infty}\limsup_N\frac{|A_N\setminus[1,CN]|}{N}=0,\qquad
\Pr_t\big(\|v t\|>1/N\text{ for every }v\in A_N\big)\longrightarrow0
```

for uniform time on the circle. No equidistribution of the labels is required.

**Theorem.** If

```math
\limsup_N |A_N\setminus[1,N]|/N\le 1/40,
```

then $`|A_N\triangle\{1,\ldots,N-1\}|=o(N)`$.

Translation of the argument to a dilated template is by discarding $`o(N)`$ arbitrary speeds and dividing by a common positive integer, whenever the hypotheses hold after that operation. In that case one can apply [sharp template stability](../template-stability/README.md) to the original lists.

## 1. Patterns and a transverse window

Use any subsequential [horizontal pattern law](../grid-lines/pairs.md#1-horizontal-profiles), extracting further as needed. Write $`J`$ for the original index in $`\widehat{\mathbb Z}`$ with additive Haar probability $`dJ`$. At horizontal position $`s>0`$ and index $`\alpha`$, take the joint law of the bits of membership at all positive multiples $`m`$ of the input. Let $`R`$ be the first selected multiplier, with empty minimum infinity. Write

```math
f(s,\alpha)=\Pr(R=1\mid s,\alpha),\qquad F(s)=\int f(s,\alpha)\,d\alpha.
```

The mean of bit $`m`$ at that input is $`f(ms,m\alpha)`$, by restriction to multiples and a change of variables. We have $`0\le f\le1`$ and by tightness and the unrestricted count near the origin

```math
\int_0^\infty F\le1,\qquad B=\int_{1}^\infty F\le1/40,\qquad
G=\int_0^1(1-F)\ge B.
```

All valuations of a Haar index are finite almost surely. Put

```math
\psi(\alpha)=\prod_{p\mid\alpha}(1-1/p).
```

This is positive almost surely since $`\mathbb E\sum_{p\mid\alpha}1/p<\infty`$.

Let $`0<s<1`$, $`\delta=1-s`$ and $`m\ge2`$. If the event $`R\ge m`$ has positive conditional probability at $`(s,\alpha)`$, we claim that for any $`0<t\le1`$

```math
m\delta\ge t
  \quad\Longrightarrow\quad
  \frac{B}{\psi(\alpha)}\ge
  b_m(t):=\frac{t(m/2-\log 2)}{(m-t)\,3\log 2}. \tag{1}
```

These assertions hold almost everywhere, simultaneously in the displayed parameters.

Use the [conditioned transversal test](../diagonal-frames/transversal.md#2-proof) at vertical coordinate $`a\in(1/m,2/m)`$. Recall the argument. Use the basis $`(s,a),(u,(1+au)/s)`$ with original horizontal indices $`\alpha,\beta`$ a uniform primitive pair, meaning no prime divides both. The ordinary frame has a hit almost surely, by almost coverage on compact horizontal windows followed by tightness. A central miss is independent of each hit off its line conditional on all ordinary data, by the [two-line law](../grid-lines/pairs.md#1-horizontal-profiles). There are fewer than $`m`$ central candidates. A positive conditional chance of a central miss therefore forces a sum of at least one of the off-line hit probabilities.

Off the central line the horizontal candidates $`x=l s-q u>0`$ have $`q\ge1`$ and $`|a x-q|\le s`$. For $`q\ge2`$ they all exceed one. For $`q=1`$ avoid the interval $`[\delta/a,1]`$ by choice of $`u\in[0,s]`$. The set of such offsets has length

```math
\min(s,\delta(1/a-1)).
```

Indeed $`x`$ runs through a translated lattice of spacing $`s`$, and the interval has length $`(1-\delta/a)_+`$. Use the lower bound on these offsets and integrate the sum restricted to $`x>1`$ over *all* offsets and over the conditional law of $`\beta`$. The averaging in the cited proof gives

```math
\min(s,\delta(1/a-1))
  \le \sum_{q\ge1}\int_{x>1,\ |a x-q|\le s}
\mathbb E\big[f(x,J)\mid(J,\alpha)=(q,\alpha)\big]\,dx. \tag{2}
```

Here $`(J,\alpha)`$ denotes the product with the smaller valuation at each prime. It is almost surely finite. At a fixed $`J`$, writing $`d=(J,\alpha)`$, the conditional density in (2) is at most $`d\,1_{d\mid q}/\psi(\alpha)`$.

Integrate (2) in $`da/a`$. The right side is at most $`3s(\log2)B/\psi(\alpha)`$ by (3) below with $`h=s/d`$ and $`U=2x/(md)`$, changing variables to $`z=ax/d`$. If $`\delta\ge t/m`$, then the minimum on the left, divided by $`s`$, is at least $`t(1/a-1)/(m-t)`$ since the latter is at most one on this interval. Its integral gives (1).

### The dyadic estimate

For $`0<h<1`$ and $`U>0`$ we have

```math
K_h(U)=
  \sum_{\ell\ge1}\int_{U/2}^{U}1_{|z-\ell|\le h}\,\frac{dz}{z}
\ \le\ 3(\log2) h. \tag{3}
```

For $`1/3\le h\le1/2`$ there is no overlap of positive measure, and for $`2/3\le h<1`$ the multiplicity is at most two. These give the claim directly.

Write $`S(u)=\sum_{\ell\ge1,\ U/2<\ell+u<U}1/(\ell+u)`$, so that $`K_h(U)`$ is the integral from $`0`$ to $`h`$ of $`S(u)+S(-u)`$. For $`0<u<1`$, if the first positive integer hit by the $`+u`$ test is $`k`$, its last integer is at most $`2k`$ since $`U<2(k+u)`$. With shift $`-u`$, first integer $`j`$ gives last at most $`2j-1`$. Empty sums cost zero.

For $`1/2<u<2/3`$, if $`j=1`$ then $`U<2(1-u)<1`$, so $`S(u)=0`$ and $`S(-u)\le3`$. Otherwise $`S(-u)\le 2/(2-u)\le3/2`$ and $`S(u)\le (k+1)/(k+u)\le4/3`$. This gives

```math
K_h(U)\le\log2+3(h-1/2)\le3(\log 2)h
  \qquad(1/2<h<2/3).
```

For $`0<u<1/3`$ we show

```math
S(u)+S(-u)\le(1+u)^{-1}+(1-u)^{-1}.
```

If the positive shift has at most $`k`$ terms and both sums occur then $`j\ge k`$ because the first possible integers are the least positive ones above $`U/2-u`$ and $`U/2+u`$. The sum is at most $`k/(k+u)+k/(k-u)`$, giving the claim. Empty sums in this case also satisfy the claim.

If the positive shift has $`k+1`$ terms, then $`2k+u<U<2k+2u`$. The negative shift uses only integers from $`k+1`$ to $`2k`$, since $`3u<1`$. For $`k\ge2`$ the total is at most

```math
1/k+2k/(k+2/3)\le2.
```

For $`k=1`$ use $`(2+u)^{-1}+(2-u)^{-1}\le (1-u)^{-1}`$ after separating the term $`(1+u)^{-1}`$. Integrating now gives $`K_h(U)\le\log((1+h)/(1-h))`$ for $`h\le1/3`$. Convexity of this last function and the endpoint values give (3).

## 2. Matching holes to replacements

Take

```math
\sigma=\frac{41}{100},\qquad a_0=\frac{197}{200},\qquad
t_m=1-\min\left(\frac{\sigma}{a_0},
  \sigma(m-1)(1/a_0-1)\right).
```

The [rational check](check_direct.py) gives

```math
b_2(2\sigma)>c_1=\frac{1025}{10000},
  \qquad b_m(t_m)>c_2=\frac{1385}{10000}\quad (m\ge2). \tag{4}
```

For the second inequality one checks $`2\le m\le68`$. For $`m\ge68`$ the argument $`t_m`$ is constant and the expression increases with $`m`$ since $`\log2>t_m/2`$.

Define

```math
H(s)=\Pr_\alpha(f(s,\alpha)<1),\qquad
\eta_i=\Pr_\alpha(\psi(\alpha)\le B/c_i)
```

with additive Haar input. By (1) with $`m=2`$, $`H(s)\le\eta_1`$ almost everywhere on $`\delta\ge\sigma`$. At a root with $`\psi(\alpha)>B/c_2`$, every possible first selected $`m\ge2`$ satisfies $`m\delta<t_m`$. Moreover that first hit is almost surely finite, since (1) would fail at sufficiently large $`m`$ for a positive chance of no hit at all.

For each $`m\ge2`$ push the conditional probability of $`R=m`$ at these latter roots forward under

```math
(s,\alpha)\longmapsto(x,J)=(ms,m\alpha).
```

The map takes $`ds\,d\alpha`$ to $`dx\,dJ`$ restricted to its image, since the factors $`1/m`$ and $`m`$ cancel. Each pushforward density is at most $`f(x,J)`$, by the bit-$`m`$ marginal. The images carrying mass lie in

```math
m-t_m<x<m,\qquad m\mid J. \tag{5}
```

These regions are disjoint, all with $`x>1`$. Hence the part $`f_*`$ of $`f`$ on $`x>1`$ outside their union satisfies

```math
\int f_*\le B-G+\eta_2\le\eta_2. \tag{6}
```

Indeed the roots omitted from the matching have total measure at most $`\eta_2`$.

## 3. A second choice of frames

We prove for almost every $`s`$ with $`0<\delta<\sigma`$ that

```math
(1-a_0)\delta H(s)\le 2\int f_*. \tag{7}
```

Use the basis

```math
(s,a),\quad (w,(aw-1)/s),\qquad
a_0<a<1,\quad \delta<w<\delta/a,
```

of determinant $`-1`$. One may sign the second column for an oriented convention. These are smooth coordinates for the real frames. Denote their original horizontal indices by $`\alpha,\gamma`$. The input with coordinates $`(M,d)`$ has

```math
x=Ms+dw,\qquad z=(ax-d)/s,\qquad J=M\alpha+d\gamma.
```

An eligible point has $`x>0`$, $`|z|\le1`$, hence $`d\ge0`$. Also

```math
M=(1-aw)x/s+w z>-1.
```

If $`M=0`$ and $`d\ge1`$ then $`|z|>1`$ by the strict upper bound on $`w`$. The central line $`d=0`$ has only the first basis column as a candidate. Off it, one necessarily has

```math
1\le d\le M,\qquad x>1.
```

Indeed $`d(1-aw)/s\le aM+1<M+1`$, with $`(1-aw)/s>1`$, and $`s+w>1`$.

Take additive Haar $`\alpha`$ and independently a uniform profinite unit $`\gamma`$. In this paragraph we state the limiting version of the frame test. The two limiting operations are justified in §4. At $`w=\delta/a`$, for almost every $`s,a`$ we have

```math
H(s)\ \le\
\sum_{\substack{M\ge1,\ 1\le d\le M\\ |aM-d|\le1}}
\mathbb E_{\alpha,\gamma}
f(Ms+d\delta/a,M\alpha+d\gamma). \tag{8}
```

The candidate $`M=0,d=1`$ at the endpoint is absent in (8), by taking $`w`$ strictly below the endpoint before passing to the limit. Under the ordinary primitive pair law the assertion before taking limits is obtained by the same conditional independence as in §1. Indeed, if $`f(s,\alpha)<1`$, the off-line sum is at least one for almost all such frames.

The density $`\rho_{M,d}(J)`$ of $`M\alpha+d\gamma`$ relative to additive Haar is

```math
\rho_{M,d}(J)=\frac{M}{\varphi(M/g)}\,1_{\{(J,M)=g\}},
  \quad g=(M,d),\qquad
\sum_{d=1}^M \rho_{M,d}(J)=M, \tag{9}
```

where $`\varphi`$ is Euler's totient. Indeed the residue $`d\gamma`$ is uniform on the gcd class modulo $`M`$, and the remaining digits are uniform by the $`\alpha`$ input.

At the limit in (8) we have

```math
z=aM-d,\qquad x=M-\delta z/a.
```

No point in (5) contributes. To see this, since $`|x-M|\le\sigma/a_0<1/2`$, the only possibilities for the integer $`m`$ in (5) are $`M`$ and $`M+1`$. At $`m=M`$ the divisibility $`M\mid J`$ forces $`M\mid d`$, hence $`d=M`$ and $`x=M(s+\delta/a)>M`$. At $`m=M+1`$ one has

```math
x-M=\delta(d/a-M)
  \le \min(\sigma/a_0,\sigma M(1/a_0-1))
  =1-t_{M+1}.
```

Both cases contradict the interval in (5).

Thus replace $`f`$ by $`f_*`$ in (8). Integrate in $`\delta\,da`$, at fixed $`s`$, by substituting $`x=Ms+d\delta/a`$. For each $`x`$ there is at most one $`M`$ in the contributing range, and $`aM\le d+1\le2d`$. The coefficient of $`f_*(x,J)`$ is therefore bounded by

```math
\sum_{d=1}^M \frac{2}{M}\rho_{M,d}(J)=2,
```

since the change of variables gives $`a^2/d\le2/M`$. This proves (7).

## 4. Passing to (8)

### The unit restriction

Keep $`w`$ strictly below $`\delta/a`$. At every prime $`p\le P`$, independently use additive Haar $`\alpha_p`$ and a uniform unit $`\gamma_p`$. Keep the ordinary uniform primitive pair at all other primes. This changes the ordinary law absolutely continuously, so the conditional assertion preceding (9) still holds. The marginal of $`\alpha`$ tends in total variation to additive Haar, since the remaining Haar pair is conditioned on an event of probability at least $`1-\sum_{p>P}p^{-2}`$. For each fixed $`M,d`$, the law of $`M\alpha+d\gamma`$ tends in total variation to (9), since beyond $`P>M`$ multiplication by $`M`$ is invertible and the additive law there is unchanged under independent unit restrictions on $`\gamma`$ alone.

Here is a uniform estimate for the tail. Write $`\rho^{(P)}_{M,d}`$ for the density before taking this limit. For $`X\ge1`$, at almost every $`J`$ we have

```math
\sum_{1\le M,d\le X}\rho^{(P)}_{M,d}(J)\ll X^2, \tag{10}
```

with an absolute constant. Factor the density over the primes through $`P`$ and the remaining primes. On the latter, put $`g=\prod_{p>P}p^{v_p((M,d))}`$. The density there equals

```math
\prod_{p>P}(1-p^{-2})^{-1}\;
g\,1_{\{g\mid J\}}\psi_{>P}(J/g),
  \qquad
\psi_{>P}(K)=\prod_{p>P,\ p\mid K}(1-1/p).
```

Indeed after dividing by the common factor each primitive linear combination has the first-entry law of a primitive pair. The product formula follows on finite coordinates and then by bounded convergence at fixed $`M,d`$. On the small primes the density has the form (9) with modulus the part of $`M`$ supported on those primes. Thus for fixed $`M`$ and $`g\mid M`$ supported above $`P`$, the sum of this latter density over $`d=gd'`$ with $`1\le d'\le X/g`$ is at most $`2X/g`$. Use complete residue systems, since the modulus divides $`M/g`$ and $`g`$ is invertible modulo it. We may drop any further gcd restrictions on $`d'`$ in this bound.

There are at most $`X/g`$ choices of $`M`$. Thus (10) follows from

```math
\sum_{\substack{g\mid J\\p\mid g\ \Rightarrow\ p>P}}
  \frac{\psi_{>P}(J/g)}{g}=1.
```

On each prime at valuation $`v`$ use $`\sum_{i=0}^{v-1} p^{-i}(1-1/p)+p^{-v}=1`$. Exhaust the primes using positivity of $`\psi_{>P}(J)`$ almost surely.

For fixed $`s`$, integrate the off-line sum in $`da\,dw`$. Substituting $`x=Ms+dw`$ costs $`1/d`$. The condition $`|ax-d|\le s`$ costs at most $`2s/x`$ in $`a`$. Here $`M,d\ll x`$ and $`d\gg x`$, the last assertion by $`a>a_0`$ and $`d\ge1`$. Thus (10) bounds the tail at $`M>T`$ by a constant times $`\int_{x>sT}F(x)\,dx`$. The same estimate holds at the limit by (9). Therefore the integrated tail is uniformly negligible, giving the off-line inequality for almost every $`s,a,w`$ under the stated independent additive and unit inputs.

### The real boundary

Now at fixed such $`s`$ take $`w=(1-\epsilon)\delta/a`$ for $`a_0<a<1-\epsilon`$, along a full-measure sequence $`\epsilon\downarrow0`$. This substitution is permitted by Fubini and the nonzero derivative in $`\epsilon`$. Each fixed term converges in mean in $`a`$. Indeed the vertical boundary has a null set of angles, the real substitutions have derivative of absolute value $`d(1-\epsilon)\delta/a^2`$, and the fixed residue density is bounded. Continuous approximation proves the convergence.

Uniformly in small $`\epsilon`$ the same integration as at the end of §3 bounds the tail in $`\delta\,da`$ by a constant times $`\int_{x>sT} F(x)\,dx`$. To check the unique $`M`$ rule here, $`M`$ is within $`w\le\sigma/a_0<1/2`$ of $`(1+\epsilon\delta/s)x`$, since $`M=(1-aw)x/s+wz`$. Also $`aM\le 1+(1+\epsilon\delta/s)d\le 3d`$. The extra factor $`1/(1-\epsilon)`$ in the change of variables is bounded. This proves convergence in mean on the increasing angle windows, extending by zero outside them. Thus the inequality passes to (8).

## 5. The exceptional set

Suppose $`B>0`$ and put $`z=40B\le1`$. The [checker](check_direct.py) verifies the rational bounds

```math
\eta_1<\frac{13}{1000}z^2,\qquad
\eta_2<\frac9{10^6}z^2. \tag{11}
```

For completeness here is the calculation. Separate the primes at most $`23`$ by the exact subset dividing $`\alpha`$. This gives $`512`$ events of known product probabilities, with a specified factor $`\psi_0`$ in $`\psi`$. On each event use Markov's inequality with any of the exponents

```math
r=2,3,5,8,12,18,24,32,42,50,65,80,100,135,180.
```

For $`i=1,2`$ the corresponding conditional probability is bounded by

```math
z^2 \left(\frac{1}{40c_i\psi_0}\right)^r
  \frac{500-r}{500-2r}
\prod_{23<p\le500}\left(
  1+\frac{(p/(p-1))^r-1}{p}
\right).
```

Here $`z^r\le z^2`$. Above $`500`$ the logarithm of the remaining product is bounded by $`\sum_{n>500} r/(n(n-r))\le r/(500-r)`$ by Bernoulli's inequality and integral comparison. Use $`\exp v\le1/(1-v)`$. The checker takes the best of the listed bounds on each event and adds with the event probabilities.

Finally integrate (7) on $`\delta\in(B/10,\sigma)`$ and use (4) for the larger deficits. This gives

```math
\begin{aligned}
  B\le G
  &\le \int_0^1 H(s)\,ds\\
  &\le B/10+\frac{2\eta_2}{1-a_0}\log(164/z)+\eta_1\\
  &\le z\left(\frac{1}{400}+\frac{12\cdot9}{10^6(1-a_0)}
    +\frac{13}{1000}\right)<\frac z{40}.
\end{aligned}
```

We used $`z\log(164/z)\le\log164<6`$. This contradiction proves $`B=0`$. Then $`\eta_1=\eta_2=0`$ and (7) gives $`G=0`$. Every subsequence therefore has the required proximity to the interval.
