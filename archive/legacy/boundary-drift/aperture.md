# A transverse window with parity

[Main results and proof index](README.md)

Let $`A_N`$ have at most $`N`$ distinct positive integers. Assume tightness on the scale $`N`$ and almost coverage at radius $`1/N`$, as in [direct replacements](../half-interval/direct.md). We use its §1 limiting pattern law with

```math
f(s,\alpha)\in[0,1],\qquad
F(s)=\int f(s,\alpha)\,d\alpha,\qquad B=\int_1^\infty F,\qquad
\psi(\alpha)=\prod_{p\mid\alpha}(1-1/p).
```

Here $`\alpha`$ is the original horizontal index in $`\widehat{\mathbb Z}`$ with additive Haar probability, and $`s`$ is horizontal position in units of $`N`$. In particular $`\psi>0`$ almost surely. Call $`(s,\alpha)`$ deficient if $`f(s,\alpha)<1`$.

**Proposition.** Suppose $`0<B\le1/20`$, and put $`z=20B`$. Then

```math
\int_0^{1/2}(1-F(s))\,ds\le\frac{61}{100000}z^2. \tag{1}
```

For almost every deficient $`(s,\alpha)`$ with $`1/2<s<1`$,

```math
1-\frac1{2s}\ \ge\ \frac{11}{20}
  -\frac{14}{100\psi(\alpha)}. \tag{2}
```

## 1. Counting allowed offsets

Fix almost any deficient $`(s,\alpha)`$ with $`0<s<1`$. As in [the transverse window](../half-interval/direct.md#1-patterns-and-a-transverse-window), take a basis

```math
(s,a),\quad (v,(av-1)/s),\qquad 1/2<a<1
```

with original indices $`\alpha,\beta`$. Given $`\alpha`$, use additive Haar $`\beta`$ restricted to $`(\alpha,\beta)=1`$, of density $`1/\psi(\alpha)`$ on this event. The marginal of $`\alpha`$ for a primitive pair is equivalent to additive Haar. The central line contains only one candidate. Conditional independence of each other line from the central line and the positive chance of a central miss force

```math
1\le\sum_{\substack{x=l s+qv>0\\ |ax-q|\le s}}
f(x,l\alpha+q\beta),
  \qquad l\in\mathbb Z,\quad q\ge1
```

with the indicated range for the summation, almost everywhere in $`a,v,\beta`$.

Write

```math
L_t(a)=\min(1,(1/t-1)(1/a-1)).
```

For $`s\le t<1`$ restrict $`1<v<1+sL_t(a)`$. All terms then have $`x>1`$. This is automatic for $`q\ge2`$, and for $`q=1`$ any $`x\le1`$ satisfies $`x\le v-s<(1-s)/a`$.

Integrate in $`dv`$ and the conditional probability of $`\beta`$. In a fixed summand substitute $`x=l s+qv`$, $`J=l\alpha+q\beta`$. The real density $`1/q`$ cancels the factor $`q`$ from the additive Haar substitution. Write $`d=(J,\alpha)`$, finite almost surely. A nonzero contribution requires

```math
(q,\alpha)=d,\qquad J\equiv l\alpha\bmod q.
```

Thus $`d\mid q`$ and $`l`$ is determined modulo $`q/d`$ in an open interval of length $`qL_t(a)`$. There are at most $`\lceil d L_t(a)\rceil`$ choices.

If $`4\nmid\alpha`$ and $`d`$ is even, then $`\alpha`$ is exactly divisible by two and $`\beta`$ must be odd. Consecutive choices for $`l`$ change $`\beta`$ by $`-\alpha/d`$, which is odd. We may replace the count by $`\lceil dL_t(a)/2\rceil`$ in this case. Define $`\chi_d(a)`$ as the first count, optionally using this improvement whenever permitted. We obtain

```math
s\psi(\alpha)L_t(a)
  \le\int_{x>1}\!\int f(x,J)\,\chi_d(a)
\sum_{k\ge1}1_{\{|ax-dk|\le t\}}\,dJ\,dx. \tag{3}
```

The right side includes all $`q=dk`$, dropping any further restrictions.

## 2. Angular integration

On a cell $`l/S\le s\le h/S=t`$ with $`S=1000`$ use a nonnegative step function $`w`$ on $`[1/2,1]`$. It suffices that

```math
K_d(x):=\int_{1/2}^1 w(a)\chi_d(a)
\sum_{k\ge1}1_{\{|ax-dk|\le t\}}\,da
  \le2t\qquad (x>1,\ d\ge1). \tag{4}
```

Indeed by (3)

```math
B\ge c\,\psi(\alpha),\qquad
c=\frac l{2h}\int_{1/2}^1w(a)L_t(a)\,da. \tag{5}
```

The [weights](boundary_prices.txt) are integer rows beginning with $`l,h,r`$, where $`r=1`$ uses the parity improvement for even $`d`$ and requires $`4\nmid\alpha`$. Otherwise $`r=0`$. Put $`A=60000`$, $`W=10^6`$. Use the increasing list of distinct knots $`j/A`$ in $`[1/2,1]`$, with

```math
j=30000,31000,\ldots,60000
  \quad\text{or}\quad
j=\left\lceil\frac{A d(S-h)}{d(S-h)+kh}\right\rceil,
  \qquad 1\le k\le d\le9.
```

The remaining entries are $`Ww`$ on the successive intervals. The kink $`1-t`$ of $`L_t`$ is a knot whenever internal, as checked in [the script](check_aperture.py). Each branch is convex, so midpoint evaluation gives a lower bound on $`c`$.

For $`500\le l<h\le848`$ the rows cover the range without gaps using $`r=0`$ and certify

```math
\frac{11}{20}-\left(1-\frac{500}l\right)
  \le\frac{14}5 c.
```

By (5), $`c\le B/\psi(\alpha)\le1/(20\psi(\alpha))`$. This proves (2) there. For $`s\ge848/1000`$ the conclusion follows already from $`\psi\le1`$.

## 3. Verifying all frequencies

Here are the details of (4). Fix $`D=20`$, $`R=36`$, $`T=8`$. For $`d\ge D`$ the script checks

```math
a\,w(a)(L_t(a)+1/D)\le1-(t/D)^2
```

at both ends of each piece, enough by linearity. Use $`\chi_d\le d(L_t+1/D)`$ and substitute $`y=ax/d`$. With $`b=t/d<1/3`$, [the dyadic estimate](../half-interval/direct.md#the-dyadic-estimate) bounds the sum integrated in $`da/a`$ by

```math
\log\frac{1+b}{1-b}\le\frac{2b}{1-b^2}.
```

This proves (4) for these $`d`$.

For $`1\le d<D`$, replace $`\chi_d`$ by its value at the left endpoint on each knot interval and write $`Z`$ for $`w`$ times this step upper bound. Let $`I=\int Z`$. The total positive variation of $`w`$, including its initial jump from zero, is at most $`T`$ by the script. Hence that of $`Z`$ is at most $`dT`$ by monotonicity of $`\chi_d`$. Equivalently $`Z`$ can be expressed as a positive sum of interval indicators with total weight at most $`dT`$, by starting an interval on each increase and ending the required parts on decreases.

For $`d\ge2`$ enlarge the sum to all integer $`k`$. As a function of $`ax`$ this periodic count has mean $`2t/d`$ and its integral on any interval exceeds the mean contribution by at most $`2t`$, by removing complete periods. Hence (4) holds for $`x\ge Rd`$ by

```math
K_d(x)\le 2t(I/d+dT/x),\qquad I/d+T/R\le1
```

with the latter inequality checked directly. For $`d=1`$ and $`2t\le1`$ use the count bound one almost everywhere and the checked $`I\le2t`$ at every $`x`$. For $`d=1`$ and $`2t>1`$ the enlarged count has mean $`2t`$ and excess at most $`2t-1`$ on any interval, since it is one plus a periodic indicator. For $`x\ge2R`$ it suffices to check

```math
I+\frac{(2t-1)T}{4tR}\le1.
```

On the remaining bounded range, let $`K^+_d`$ be computed with $`Z`$. The continuous piecewise linear function

```math
W x(K^+_d(x)-2t)=-2Wt x+
  \sum_{j,k}\Delta_j
\big[(j x/A-dk+t)_+-(j x/A-dk-t)_+\big]
```

uses $`\Delta_j`$ equal to the drop of $`WZ`$ at $`j/A`$, with zero extension. The formula follows by integrating each indicator. Only positive $`k`$ through the upper cutoff for $`x`$ divided by $`d`$ need be used, since the cutoff is a multiple of $`d`$ and $`t<d`$. Starting at zero, maintain $`P x/A+Q/S`$ for the current linear piece. At a breakpoint $`x=A v/(Sj)`$ with $`v=S d k\pm h`$, test $`P v+Q j\le0`$, then add the corresponding signed multiple of $`jx/A-v/S`$. Distinct ratios $`v/j`$ differ by at least $`1/A^2`$, so sorting by $`\lfloor A^2v/j\rfloor`$ is exact. Ties may be processed in any order by continuity. Testing also the upper endpoint completes (4).

## 4. The lower half

Divide $`0<s<1/2`$ into 100 equal cells with upper endpoints $`t`$. For each we can also use

```math
c_*(t)=\frac{
\log(2(1-t))+\frac{1-t}t
  \left(\frac1{1-t}-1-\log\frac1{1-t}\right)}
{3\log 2}
```

in $`B\ge c_*(t)\psi(\alpha)`$. Indeed integrate [the unrestricted offset bound (2)](../half-interval/direct.md#1-patterns-and-a-transverse-window) with $`m=2`$ against $`da/a`$ and divide by $`s`$. The left side is at least $`\int_{1/2}^1 L_t(a)\,da/a`$, the displayed numerator, and the right side is at most $`3(\log2) B/\psi(\alpha)`$ as there. The checker bounds each logarithm using the first twelve terms of $`2\sum_{j\ge0}u^{2j+1}/(2j+1)`$, $`u=(x-1)/(x+1)`$, and an upper tail $`2u^{25}/(25(1-u^2))`$ for $`x\ge1`$.

For the last forty cells the script uses the larger of this bound and (5), for each $`r=0,1`$. Denote the certified constants by $`c_r`$, identical for the first sixty cells. An index of a deficient position must satisfy

```math
\prod_{p>2,\ p\mid\alpha}(1-1/p)\le \frac{z}{20 e c_r}.
```

For odd $`\alpha`$ use $`(e,r)=(1,1)`$ with probability $`1/2`$, for $`\alpha`$ exactly divisible by two use $`(1/2,1)`$ with probability $`1/4`$, and for $`4\mid\alpha`$ use $`(1/2,0)`$ with probability $`1/4`$. The odd primes are independent of these choices.

Compute an upper bound for the probability as follows.

* Put $`K=8192`$, $`P=2000`$. Starting at $`k=K`$ process each odd prime $`p\le P`$. With probability $`1/p`$ replace $`k`$ by $`\lfloor k(p-1)/p\rfloor`$, keeping $`k`$ otherwise. Thus $`k/K`$ is a lower bound on the partial product. Round each transferred mass up to a multiple of $`10^{-30}`$. The checker confirms no mass at zero.
* Round $`e c_r`$ down to a multiple of $`10^{-6}`$ and write $`y`$ for the reciprocal of twenty times this rounded quantity. At $`k\le Ky`$ take $`j=2`$, and otherwise take $`j=600`$. By Markov's inequality and $`z^j\le z^2`$, the conditional probability is at most

```math
z^2 y^j(K/k)^j\frac{P-j}{P-2j}.
```

Indeed the log of the inverse-product moment on the remaining primes is at most $`\sum_{n>P}j/(n(n-j))\le j/(P-j)`$ by Bernoulli's inequality and integral comparison. Now use $`\exp v\le1/(1-v)`$.
* The script rounds each $`(K/k)^j`$ upward to precision $`10^{-30}`$, sums against the upper mass, and rounds the resulting coefficient of $`z^2`$ upward at the same precision after combining the two ranges. Weighting the three parity cases and the cell lengths gives a total coefficient below $`61/100000`$.

Since $`1-f`$ is bounded by the deficiency indicator, this proves (1).
