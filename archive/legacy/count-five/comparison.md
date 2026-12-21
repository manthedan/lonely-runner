# Comparing the lower widths with the upper counts

[Main results and proof index](README.md)

Take any subsequence, discard the $`o(N)`$ outliers at a cost of $`o(1)`$ in missed measure, and pass to a further subsequence with the [limiting profile](../bounded-height/below-two/README.md#3-limiting-quantities) $`F`$. All counts under consideration have limits after division by $`N`$, taking another subsequence if necessary. Put

```math
x=\lim 3G_N/N.
```

This is $`\bar D`$ in the cited work. If $`x=0`$, the argument in [§2](README.md#2-proof) already gives stability. Both templates have $`m_5=N/5+O(1)`$ and $`m_7=N/7+O(1)`$, so all four assertions follow. Assume $`x>0`$. We use $`x<1/5`$ from [the sharpened endpoint estimate](../bounded-height/below-two/widths.md).

## 1. The earlier inequalities in normalized units

Use the notation of [the endpoint count, §1](../bounded-height/below-two/cap.md#1-prices-and-widths), with all real **depths**, integrated masses and prices divided by $`x`$ in the comparisons below. A depth $`s`$ therefore means the real position $`2-xs`$ below two or $`2+xs`$ above two. The normalized cap is $`c=1/(3x)>1`$. Put

```math
W=\frac{24}{35},\quad \gamma=\frac7{13},\quad
r_0=r=\frac8{35},\quad r_5=\frac27,\quad r_7=\frac4{15}.
```

The denominator classes $`i=0,5,7`$ are prime to six and have among five and seven respectively no divisor, just five, or just seven. Write $`U`$ for class zero, the units at $`2,3,5,7`$. A tail mask $`T`$ records prime divisors from eleven up, independently present with probabilities $`1/p`$. Write $`K_T`$ for averaging over speed masks $`S`$ avoiding $`T`$, with all other tail coordinates unchanged in law. Use the original mask distribution for $`\mathbb E`$. In the speed law for $`i,T`$ also avoid the prime $`i`$ if $`i\ne0`$. For this law write

```math
D_{i,T}=\frac{3}{x}\left(1-\int_{\{v\le2\ \mathrm{or}\ (v,6)>1\}} F(v)\,dv\right).
```

Here $`v`$ denotes a label with real position in $`(0,7/3)`$ and all its compact coordinates. The integral uses ordinary real length and the indicated speed probability on the compact part. Write $`D_i=D_{i,\varnothing}`$ for the unconditioned tail and $`D_T^*=D_{0,T}`$. In particular $`D_0=1`$.

Write $`h_{i,T}(z)`$ for the integral through depth $`z`$ of the mean occupation above two at denominator class $`i,T`$. Put $`h_i=\mathbb E h_{i,T}(c)`$ and $`f=h_0`$. Below two let $`g_T`$ be the length of the initial interval with full occupation in $`U`$ at mask $`T`$, capped at one. More precisely take the supremum of lengths in $`[0,1]`$ on which the conditional mean equals one almost everywhere. Write

```math
w=\mathbb E(1-g_T),\qquad w_T=K_T(1-g),\qquad
P_{i,T}=D_{i,T}+r_i(1-w_T),\qquad P_i=D_i+r_i(1-w).
```

We list the upper inputs explicitly. Set $`J_i=\mathbb E(P_i-P_{i,T})_+`$. From [the upper shift and allocation](../bounded-height/below-two/cap.md#1-prices-and-widths),

```math
\begin{aligned}
  h_i+r_i\mathbb E(1-h_{i,T}(1))&\ge P_i+\gamma J_i,\\
  1-h_{i,T}(1)&\le\frac{(1-P_{i,T})_+}{1-r_i}.
\end{aligned} \tag{2}
```

The same argument with the reflected saving omitted, using the price $`D_T^*`$ and identity change of variable, gives

```math
f\ge1+\gamma J,\qquad J=\mathbb E(1-D_T^*)_+. \tag{3}
```

Indeed at an upper gap of depth $`d`$ the basic and tilted laws all give $`d\ge D_\eta`$ in their respective tests, including the cap by approach from above. These are the inputs to [the tail allocation](../bounded-height/below-two/averaging.md#3-a-family-of-shifts) with zero shift.

At a gap of depth $`s<1`$ below two in $`U`$ the [lower width estimate](../bounded-height/below-two/widths.md#1-a-shorter-missing-part-on-the-unit-class) gives

```math
(\tfrac32+\tfrac1{84})s\ge D_T^*+\beta K_T\min(s,g),
  \qquad \beta=\tfrac7{12}. \tag{4}
```

In that estimate we retain only the full initial intervals in the lower integral. The calculation there up to this inequality uses just $`1/3>(8/5)x`$, which follows here from $`x<1/5`$. In particular the temporary assumption $`x\ge1/5`$ in the proof of the endpoint theorem is unnecessary for (4).

## 2. A product bound

Since $`s,g\le1`$ we have $`\min(s,g)\ge sg`$. If $`g_T<1`$, take gaps approaching $`g_T`$ in (4). It follows that

```math
D_T^*\le(\tfrac{13}{14}+\beta w_T)g_T.
```

Define

```math
\lambda(w)=\max(1,\tfrac{13}{14}+\beta w),\qquad
L(w)=1-\lambda(w)(1-w).
```

We claim

```math
\begin{aligned}
  J&\ge L(w)-\beta w/30,\\
  J_0&\ge L(w)-r/30\qquad(0\le w\le 8/15).
\end{aligned} \tag{5}
```

In fact $`R_T=\prod_{p\in T}p/(p-1)`$ satisfies $`\mathbb E(R_T-1)\le1/30`$ by [the elementary product bound](../bounded-height/below-two/averaging.md#4-the-choice-of-shift). Conditioning on an event of probability $`1/R_T`$ gives

```math
-(1-w)(R_T-1)\le w_T-w\le w(R_T-1).
```

For $`g_T<1`$ we therefore have

```math
\begin{aligned}
  1-D_T^*&\ge 1-\lambda(w)g_T-\beta w(R_T-1),\\
  P_0-P_{0,T}&\ge1-\lambda(w)g_T-(\beta g_T-r)(w_T-w)\\
  &\ge 1-\lambda(w)g_T-\max\{(\beta-r)w,r(1-w)\}(R_T-1).
\end{aligned}
```

The first and last right sides are nonpositive when $`g_T=1`$, by the maximum defining $`\lambda`$. Thus both lower bounds hold everywhere for the positive parts on the left. Average and use $`(\beta-r)(8/15)<r`$ to obtain (5).

## 3. The cost of reflection

Using (2) with $`i=0`$, we can bound the loss by

```math
r(1-h_{0,T}(1))\le
  r\min\left(1,\frac{(1-P_{0,T})_+}{1-r}\right)
  \le \frac{r}{P_0-r}(P_0-P_{0,T})_+.
```

For the second inequality $`P_0\ge1`$. As functions of $`P_{0,T}`$ both sides agree at $`r`$, with the left side constant below that point and decreasing at least as fast as the right side up to one. Consequently

```math
f\ge1+r(1-w)+\left(\gamma-\frac{r}{1-rw}\right)J_0. \tag{6}
```

The parenthesis is positive throughout. We show

```math
f\ge\frac{1221}{1000}+\frac18(w-8/15)_+. \tag{7}
```

For $`w\le6/49`$ we have $`L(w)=w`$ and the coefficient of $`J_0`$ in (6) is at least $`3/10`$. Thus

```math
f\ge1+r(1-w)+\tfrac3{10}(w-r/30)>\tfrac{1221}{1000}.
```

For $`6/49\le w\le8/15`$ use the second line of (5) in (6). Subtract $`1221/1000`$ from this lower bound and multiply by $`19110000(1-rw)`$. With $`t=w-1/2`$ the result is

```math
7969+105248t+1582900t^2-1372000t^3.
```

Since $`t\le1/30`$, the quadratic and cubic terms together are at least $`1537000t^2`$. The resulting quadratic has negative discriminant and is positive.

Finally for $`w\ge8/15`$ use (3) and the first line of (5). The quadratic $`1+\gamma(L(w)-\beta w/30)`$ on this interval starts at $`1429/1170>1221/1000`$ and has increasing derivative greater than $`1/8`$. This proves (7).

## 4. Conversion to divisibility counts

Write $`b=h_5`$, $`e=h_7`$ and $`z=b+2e/3`$. The four upper classes prime to six have relative frequencies $`(24,6,4,1)/35`$ according to their divisors at five and seven. Thus

```math
\lim A_N/G_N=Wf,\qquad
Wf+\frac6{35}b+\frac4{35}e\le1,\qquad z\le\frac{35}6-4f.
```

In particular $`b\le z\le356/375<1`$ by (7).

For $`i=5,7`$ use (2) and $`(1-P_{i,T})_+\le(1-P_i)_++(P_i-P_{i,T})_+`$. Since $`\gamma>r_i/(1-r_i)`$ we obtain

```math
h_i\ge P_i-\frac{r_i}{1-r_i}(1-P_i)_+.
```

Inverting the increasing function on the right gives $`P_i\le h_i+r_i(1-h_i)_+`$. Hence

```math
D_5\le\tfrac57 b+\tfrac27w,\qquad
D_7\le\tfrac{11}{15}e+\tfrac4{15}w+\tfrac4{15}(e-1)_+.
```

The first yields $`D_5\le436/525`$. Indeed use $`b\le35/6-4f`$ and (7). The resulting piecewise affine upper bound increases to $`w=8/15`$ and decreases thereafter.

By the definition of $`D_i`$, the limiting value of $`(N/i-|W_N\cap i\mathbb Z|)/G_N`$ is $`1-(1-1/i)D_i`$. This gives the second bound of (1), while the first follows immediately from (7). Restoring the discarded upper speeds can add at most $`(1-Wf+o(1))G_N`$ multiples of five. This gives

```math
\lim\frac{N/5-m_5}{G_N}\ge Wf-\tfrac45 D_5
  \ge \frac{2269}{13125}.
```

For the joint estimate we use the equivalent bound
$`D_7\le e+\tfrac4{15}w-\tfrac4{15}\min(e,1)`$.
The upper speeds restored in the two counts total at most

```math
\left(2(1-Wf)-\tfrac6{35}b-\tfrac4{35}e+o(1)\right)G_N
```

since a speed in just one of the two classes contributes once. Consequently

```math
\begin{aligned}
  \lim\frac{12N/35-m_5-m_7}{G_N}
  &\ge 2Wf-\tfrac{16}{35}w-\tfrac25 b-\tfrac{26}{35}e
    +\tfrac8{35}\min(e,1).
\end{aligned}
```

For $`e\ge1`$ the right side is at least
$`2Wf-\tfrac{16}{35}w-\tfrac{39}{35}z+\tfrac8{35}`$.
For $`e\le1`$ it is at least $`2Wf-\tfrac{16}{35}w-\tfrac{27}{35}z`$. Use $`z\le35/6-4f`$ and (7) in each bound. Both resulting expressions are minimized at $`w=8/15`$ and both are at least $`7894/13125`$.

All four bounds are therefore valid on every such extracted subsequence. This proves (1) by subsequence contradiction.
