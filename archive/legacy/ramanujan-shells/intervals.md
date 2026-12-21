# Interval profiles on reduced rational centers

[The Ramanujan large sieve](README.md) · [Moving coefficients](variation.md)

For each $`q\ge1`$ write $`\mathcal A_q=\{a\bmod q:(a,q)=1\}`$, including the single residue at $`q=1`$. Let $`f_{q,j}`$ be finitely many complex functions of bounded variation on the line, supported in $`[-2^{-j},2^{-j}]`$, with $`j\ge0`$. Fix $`\delta>0`$ and assume

```math
f_{q,j}=0\qquad\text{unless}\qquad 2^j\ge q^{1+\delta}.
```

Write $`w_{q,j}`$ for their total variations on the line, counting any jumps at the support endpoints. Define on the circle

```math
F(t)=\sum_{q,j}\sum_{a\in\mathcal A_q}
\sum_{\ell\in\mathbb Z} f_{q,j}(t-a/q-\ell).
```

Then

```math
\boxed{\qquad
  \operatorname{Var}F\ll_\delta
  \sum_{q,j}\varphi(q)\,2^{-j}\,w_{q,j}^2.
  \qquad} \tag{1}
```

Here variance means the integral of the squared distance from the circle mean. The functions may be discontinuous and their shapes, phases and widths may all depend on the denominator. In particular an interval in the stated support with scalar weight $`u`$ has variation at most $`2|u|`$.

## Proof

Write $`F_j`$ for the contribution with the given $`j`$ and $`s=2^{-j}`$. For the Fourier transform on the line with phase $`-2\pi i t\xi`$, the estimates

```math
|\widehat f_{q,j}(\xi)| \ll w_{q,j}\min(s,1/|\xi|),\qquad
|\widehat f_{q,j}'(\xi)| \ll s w_{q,j}\min(s,1/|\xi|)
```

follow by integration against the variation measures of $`f_{q,j}`$ and $`t f_{q,j}(t)`$, or by the support bound when $`|\xi|s\le1`$. In particular the second variation is $`O(s w_{q,j})`$ by the product rule. The Fourier coefficient on the circle is

```math
\widehat F_j(h)=\sum_{q\le 2^{j/(1+\delta)}}c_q(h)\widehat f_{q,j}(h).
```

Set $`\xi_0=(1+\delta/2)/(1+\delta)<1`$. Consider the band $`2^k\le |h|<2^{k+1}`$ for $`k\ge0`$ and put $`H=\max(2^{k+1},2^{\xi_0 j})`$. The denominators are at most $`H^{1/(1+\delta/2)}`$. In the case $`k\le j`$, apply [the moving coefficient estimate](variation.md) at $`B=2`$ to $`b_q(x)=\widehat f_{q,j}(\pm H x)`$, noting $`H s\le2`$. The squared norm on the band is at most

```math
\ll_\delta H s^2\sum_q\varphi(q)w_{q,j}^2
  \ll_\delta 2^{-(1-\xi_0)(j-k)}\sum_q\varphi(q)s w_{q,j}^2.
```

For $`k>j`$, take $`H=2^{k+1}`$, $`B=H s`$, $`\eta=1/2`$ and

```math
b_q(x)=\chi(x)\widehat f_{q,j}(\pm H x),
```

where $`\chi`$ is zero on $`[0,1/4]`$, one on $`[1/2,1]`$ and linear in between. The value and the derivative divided by $`B`$ are $`O(w_{q,j}/H)`$. The squared norm is bounded by

```math
\ll_\delta H B^{1/2}\sum_q\varphi(q)(w_{q,j}/H)^2
  \ll_\delta 2^{-(k-j)/2}\sum_q\varphi(q)s w_{q,j}^2.
```

Thus if $`a_j^2=\sum_q\varphi(q)2^{-j}w_{q,j}^2`$, the norm of the full coefficient sequence on band $`k`$ is at most $`C_\delta\sum_j 2^{-c_\delta|k-j|}a_j`$ for some $`c_\delta>0`$. Squaring and summing in $`k`$ costs $`O_\delta(\sum a_j^2)`$ by Cauchy–Schwarz with the same geometric weights. Parseval proves (1).

## A consequence for polynomial speed lists

Suppose $`v\le N^C`$, with $`C>0`$ fixed, and at most one speed owns each reduced denominator $`q\mid v`$. Around every fraction of an owned denominator place a profile supported in $`[-1/(Nv),1/(Nv)]`$, the same for all fractions at this denominator, with total variation at most $`w_v`$. For $`N`$ large we can take $`j=\lfloor \log_2(Nv)\rfloor`$ and $`\delta=1/(2C)`$, since $`2^j\ge Nv/2\ge q^{1+\delta}`$. Hence

```math
\operatorname{Var} F\ll_C
\sum_v \frac{w_v^2}{Nv}\sum_{q\ {\mathrm{owned\ by}}\ v}\varphi(q)
  \le \frac{C_1(C)}N\sum_v w_v^2.
```

This applies to arbitrary disjoint allocations of reduced denominators, in particular the smallest speed at each center. It needs no assumption on the typical pair of speeds or the number of speeds. Signed changes on an $`\ell^2`$ scale $`o(\sqrt N)`$ now give $`o(1)`$ centered $`L^2`$ error even at additional, arbitrarily allocated polynomial denominators.
