# Adding the lower interval on the seven-only class

[Main results and proof index](README.md)

We sharpen the [endpoint count](cap.md). The result is

```math
\boxed{\quad
  \bar D<\tfrac15,\qquad
  \limsup_{N\to\infty}G_N/N<\tfrac1{15}.
  \quad} \tag{1}
```

No further potential tables are needed. We keep the notation of that count, including $`x=\bar D`$, $`r=8/35`$, $`\sigma=18/125`$ and $`\epsilon=1/30`$. Assume for contradiction that $`x\ge1/5`$. Then

```math
\tfrac85x<c\le\tfrac53 x
```

by the endpoint count. The first inequality will allow a stronger use of primitive partners below two.

## 1. A shorter missing part on the unit class

At a lower gap in $`U`$ of depth $`s<x`$ we have $`t=\min(s,2c-2s)=s`$. Use [the partner estimate (4)](partners.md#3-comparing-an-upper-gap-at-the-same-mask) with $`a=s/6`$ in the ordinary speed law $`K_T`$. Throughout $`0<u<a`$ we have

```math
c-2u>c-x/3>19x/15.
```

Here and below $`T`$ is the mask at primes from eleven up. By [the support estimate (6)](partners.md#4-a-bound-independent-of-the-chosen-speed-law) in the case without an active prime and by $`\bar H(c)\le x`$,

```math
b_\eta(c-2u)
  \le\sum_i\frac{\mu_i}{1+100(19\rho_i/15-1)_+}
  =\frac{189061}{1362445}<\frac17.
```

In order empty, five only, seven only, both, the mask probabilities $`\mu_i`$ are $`(24,6,4,1)/35`$ and the avoidance probabilities $`\rho_i`$ are $`1,4/5,6/7,24/35`$. Thus $`W_d(a)\le s/84`$ for any allowed $`d`$.

Since $`W-L(t,a)/(70t)=7/12`$, the partner estimate gives

```math
(3/2+1/84)s\ge D_{0,T}+\beta B_{0,\eta}(s),
  \qquad \beta=7/12.
```

Recall $`a_T`$ is the initial full lower width on mask $`T`$ in $`U`$, $`g(T)=\min(x,a_T)`$ and $`t_T=x-g(T)`$. Write $`w=\mathbb E t_T`$ and $`w_T=K_Tt`$. For $`s<x`$ we have $`B_{0,\eta}(s)\ge s-w_T`$. At $`a_T<x`$ take gaps approaching $`a_T`$. We obtain

```math
(1-\delta)a_T\ge D_{0,T}-\beta w_T,
  \qquad\delta=1/14.
```

Using $`P_{0,T}=D_{0,T}+r(x-w_T)`$ and $`P_0=x+r(x-w)`$ this implies, for every $`a_T`$ up to null sets,

```math
(1-\delta)t_T\le
  \big(P_0-P_{0,T}+r w+(\beta-r)w_T-\delta x\big)_+.
```

Now $`w_T\le R_Tw`$ with $`R_T\ge1`$ and $`\mathbb E(R_T-1)\le\epsilon`$ by [the global count](averaging.md#4-the-choice-of-shift). Split off the nonnegative terms $`(P_0-P_{0,T})_+`$ and $`(\beta-r)(R_T-1)w`$ before averaging. By the [endpoint bound on price differences](cap.md#2-controlling-the-shortfall-below-two),

```math
(1-\delta)w
  \le (\beta w-\delta x)_+
  +(\beta-r)\epsilon w+\sigma\big((5/3-1-r)x+rw\big).
```

If the positive part is positive this would give $`w/x\le-2628/94657`$, impossible. Otherwise $`w/x\le19872/278407`$. In particular

```math
w\le\tfrac3{40}x,\quad
P_0\ge\tfrac{212}{175}x,\quad
P_7\ge P_0-\tfrac34(c-P_0)\ge\tfrac{87}{100}x. \tag{2}
```

The last comparison uses [the endpoint law at seven](cap.md#3-endpoint-laws-at-five-and-seven).

## 2. An interval in the seven-only class

Let $`a_{7,T}`$ be the initial full lower width among denominators in $`U_6`$ divisible by seven and prime to five with mask $`T`$ at primes from eleven up. Put

```math
g_7(T)=\min(x/2,a_{7,T}),\quad
u_T=x/2-g_7(T).
```

At an ordinary lower gap on this class with $`s<x/2`$, use the [first partner estimate](partners.md#1-two-basic-tests). It retains at least half of $`B(s)`$. The speed law avoids seven, so the fraction of these unit speeds prime to both five and seven is $`4/5`$. Hence $`B(s)\ge(4/5)(s-w_T)`$ and

```math
\frac{11}{10}s\ge D_{7,T}-\frac25w_T
  =P_{7,T}-\frac4{15}x-\frac2{15}w_T.
```

By (2), $`(11/20+4/15)x<P_7`$. Approaching any first gap below $`x/2`$ gives

```math
\frac{11}{10}u_T\le (P_7-P_{7,T})_+
  +\frac2{15}w_T.
```

The price comparison $`J_7\le\sigma(c-P_7)`$ holds just as for $`J_0`$ in [the endpoint argument](cap.md#2-controlling-the-shortfall-below-two). The same tail primes are available while the speed law avoids seven throughout. Therefore

```math
\frac{\mathbb E u_T}{x}
  \le\frac{10}{11}\left(\sigma(5/3-87/100)+\frac2{15}(1+\epsilon)\frac3{40}\right)
  =\frac{9379}{82500}<\frac18,
  \qquad \mathbb E g_7\ge\frac38x. \tag{3}
```

## 3. Reflecting the two intervals together

Use the same upper denominator classes $`i=0,5,7`$ as in [the endpoint count](cap.md#1-prices-and-widths). Add to the speed price $`g_7(S)/3`$ times the indicator of being divisible by seven and prime to five. The new prices for the three classes are

```math
\begin{aligned}
  P'_{i,T}&=P_{i,T}+v_i K_Tg_7,\qquad P'_i=P'_{i,\varnothing},\\
  v_0&=4/105,\qquad v_5=1/21,\qquad v_7=0.
\end{aligned}
```

These coefficients are one third of the conditional probabilities of the seven-only speed class. At the endpoint both lower intervals are available since $`x<c`$. Thus [the two endpoint laws](cap.md#3-endpoint-laws-at-five-and-seven) apply to these prices as well, by linearity. Using (2) and (3) we obtain

```math
P'_0\ge\frac{429}{350}x,\qquad
P'_5\ge\frac{79}{140}x,\qquad
P'_7\ge\frac{179}{200}x. \tag{4}
```

For the allocation take the increasing function on the real line

```math
\phi_i(d)=d+r_i(x-d)_++v_i(x/2-d)_+.
```

At a gap the saving from the second class uses the interval of length $`\min(d,g_7(S))`$. Its loss against $`g_7(S)`$ is at most $`(x/2-d)_+`$. Thus the gap and endpoint comparisons with these $`\phi_i`$ hold for the ordinary law and at every upper rate. As in [the proof of the allocation](averaging.md#3-a-family-of-shifts), extend the upper occupancy by one below $`\phi_i(0)`$ and by zero above $`\phi_i(c)`$ in the new variable. Changing variables gives

```math
\begin{aligned}
  \mathbb E\big[h_{i,T}(c)
  &+r_i(x-h_{i,T}(x))+v_i(x/2-h_{i,T}(x/2))\big]\\
  &\ge P'_i+\gamma\,\mathbb E(P'_i-P'_{i,T})_+.
\end{aligned}
```

Here $`h_{i,T}(b)`$ is the upper occupied length through depth $`b`$ on this denominator class and $`h_i=\mathbb E h_{i,T}(c)`$.

The ordinary gap comparison forces full occupancy up to depth $`\phi_i^{-1}(P'_{i,T})`$ if this depth is positive. It is at most $`c`$ by the endpoint comparison. Thus the two correction terms on the left are together at most

```math
\Theta_i(P'_{i,T}),\qquad
\Theta_i(y)=y-\phi_i^{-1}(y).
```

This bound holds also at negative inverse depths. Since $`r_i+v_i\le1/3`$, $`\Theta_i`$ is nonincreasing and $`1/2`$-Lipschitz. Consequently

```math
\mathbb E\Theta_i(P'_{i,T})
  \le\Theta_i(P'_i)+\tfrac12\mathbb E(P'_i-P'_{i,T})_+.
```

With $`\gamma=7/13>1/2`$ we conclude $`h_i\ge\phi_i^{-1}(P'_i)`$.

Substitution of (4) now gives

```math
h_0\ge\frac{429}{350}x,\qquad
h_5\ge\frac{107}{280}x,\qquad
h_7\ge\frac{377}{440}x.
```

Yet $`x\ge\bar H(c)\ge W(h_0+h_5/4+h_7/6)`$. The right hand side is at least

```math
\frac{24}{35}
  \left(\frac{429}{350}+\frac14\frac{107}{280}
  +\frac16\frac{377}{440}\right)x
  =\frac{38651}{38500}x>x.
```

This contradiction proves (1). [The arithmetic checker](check_constants.py) verifies the fractions.
