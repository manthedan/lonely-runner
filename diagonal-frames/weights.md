# Rational weights for diagonal frames

[Main results and proof index](README.md)

[Main statement and diagonal inequality](diagonal.md)

## 1. The cost of a weight

Let $`f(t)`$ be a nonnegative step function supported in $`[1,\infty)`$ with bounded support. Multiply [the diagonal inequality (4)](diagonal.md#2-diagonal-inequality) by $`f(1/s)`$ and integrate over $`0<s<1`$. The resulting lower bound is

```math
D=\int_1^\infty f(t)\min(13,\lfloor t\rfloor)
  \frac{dt}{t^2}.
```

Without congruences its upper side is $`\int F(x)W(x)\,dx`$, where

```math
W(y)=\sum_{r\ge1} \frac{f(r/y)}r.
```

This follows by $`x=rs`$ and Tonelli. With congruences at $`p`$ the upper side is

```math
\int F(x,a)W_p(x/p^{v_p(a)})\,dx\,da,\quad
W_p(y)=\frac p{p-1}\sum_{p\nmid r}\frac{f(r/y)}r.
```

Indeed for $`m=p^e r`$ with $`p\nmid r`$ the law of $`m\alpha`$ has density $`p^e p/(p-1)`$ on $`v_p(a)=e`$, cancelling $`p^e`$ in $`1/m`$ from $`x=ms`$.

Thus to lower bound the mass of $`F`$ by $`D`$, it suffices to choose a weight with $`W_p\le1`$. For $`p\ge11`$ one may use any weight with $`W\le1`$ and multiply it by $`10/11`$. Without congruences use also $`F\le1`$, giving a lower bound

```math
D-\int_0^\infty (W(y)-1)_+\,dy.
```

## 2. Checking the weights

The [checker](check_profiles.py) gives the weights explicitly in its table of cases. A row with parameters $`(p,R,d,w)`$ uses $`f=w_i/d`$ on $`[1+i/R,1+(i+1)/R)`$ for $`0\le i<|w|`$, zero outside these bins. The two rows coded $`p=0`$ use $`W`$. The first of these is for $`p\ge11`$ with the scaling above and the second is for the case without congruences.

For $`0<y\le100`$ sweep the breakpoints of the relevant sum. Each term changes immediately to the right of $`y=Rr/(R+j)`$ by the jump

```math
\frac{w_{j-1}-w_j}{rd}
```

times the normalizing factor, using zero outside the array. Only $`r\le100(R+j)/R`$ occur. The sweep uses common integral denominators separately for the breakpoints and the values. It accumulates the positive excess on each interval before applying the next jump.

For $`y>100`$ write $`g(t)=f(t)/t`$. The sum is the average at $`r/y`$ with weights $`1/y`$, using all integers $`r\ge1`$ or the normalized ones coprime to $`p`$. Their cumulative discrepancy before scaling is at most one. Indeed at an integer $`q`$, the normalized excess over $`q`$ is $`(q\bmod p)/(p-1)`$ and it decreases with slope one up to the next integer. Thus by summation by parts the sum is bounded by

```math
\int g(t)\,dt+\operatorname{Var}(g)/100,
```

where the total variation includes both endpoint jumps. The integral is bounded above by trapezoidal sums on 16 equal pieces per bin by convexity within each bin. The demand $`D`$ is exact by integration on each bin because the integer cuts are bin boundaries.

The following numbers are rounded down. Only the last row uses an excess deduction.

| Congruence input | Mass lower bound |
|---|---:|
| $`p=2`$ | 0.801056 |
| $`p=3`$ | 0.808843 |
| $`p=5`$ | 0.827930 |
| $`p=7`$ | 0.811240 |
| $`p\ge11`$ | 0.811170 |
| None | 0.912211 |

All comparisons use integers and rational numbers. The decimals printed by the checker are for orientation.
