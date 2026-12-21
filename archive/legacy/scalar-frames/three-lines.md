# Stability from three and five vertical levels

[Main results and proof index](README.md)

Use [the hypotheses and notation](README.md#1-setting-and-profiles) with divisibility condition (1). In particular the unit average of the horizontal density $`f(x,J)`$ is $`F(x)`$ for almost every $`(x,J)`$.

**Theorem.** If

```math
\limsup_N |A_N\setminus[1,N]|/N\le1/4,
```

then $`|A_N\triangle\{1,\ldots,N-1\}|=o(N)`$.

This also applies after omitting $`o(N)`$ arbitrary speeds and dividing the others by a common positive integer. In that case it gives proximity in symmetric difference to the corresponding dilation. One may then apply [sharp template stability](../template-stability/README.md) on the original lists.

Take any limiting profile along a subsequence. We have $`0\le F\le1`$, $`\int_0^\infty F\le1`$ and by tightness

```math
B=\int_1^\infty F\le1/4.
```

The proof uses two families of frames, with respectively three and five possible vertical levels in the limiting sample.

## 1. Frames near a horizontal vector

For $`k=1,2`$, almost every $`0<s<1`$ and almost every $`k<Y<k+1`$ we have

```math
\sum_{m=1}^k F(ms)<1
  \quad\Longrightarrow\quad
\sum_{d\ge1}\sum_{e=-k}^{k} F(dY+es)\ge1. \tag{1}
```

Use [the one-line and two-line laws](../grid-lines/pairs.md#1-horizontal-profiles) on the grid of step one. For almost every ordinary lattice with levels there is a hit almost surely, by tightness, almost coverage and the bound of $`2/N`$ for the hit probability of each omitted speed. Here we can first restrict to compact horizontal windows away from zero, whose boundaries are null for the lattice law.

Use the basis of determinant $`-1`$

```math
p=(s,1/Y),\qquad q=(Y(1+s u),u)
```

and take the line of $`p`$. Such frames are absolutely continuous in real Haar measure for independent uniform $`s\in(0,1)`$, $`Y\in(k,k+1)`$ and $`0<u<\epsilon`$, since these parameters can be read back from the basis entries. One may sign the second column for the oriented convention. A point $`ep+dq`$ has

```math
z=e/Y+du,\qquad x=es+dY(1+su)=Y(d+sz).
```

When $`|z|\le1`$ and $`x>0`$, the case $`d=0`$ gives exactly $`p,\ldots,kp`$. Every $`d\ne0`$ then satisfies $`d\ge1`$, and conversely every $`d\ge1`$ with $`|z|\le1`$ gives $`x>0`$.

### Averaging the original horizontal indices

Given the ordinary lattice and all original congruences, write $`(\alpha,\beta)`$ for the original horizontal indices of the basis. In each real chart their joint law is Haar conditioned to be primitive at every prime. The conditional probability of missing all $`k`$ central positions has the form $`H(s,\alpha)`$, by the one-line law applied to their joint pattern. By the two-line law, for each candidate $`ep+dq`$ with $`d\ge1`$ the conditional probability of this miss together with a hit there is

```math
H(s,\alpha) f(x,e\alpha+d\beta).
```

Also $`H(s,\alpha)\ge1-\sum_{m=1}^k f(ms,m\alpha)`$.

Fix an integer $`D\ge1`$. At primes $`\ell\le D`$, independently take $`\alpha_\ell`$ uniform on $`\ell^{A_\ell}\mathbb Z_\ell`$ with $`A_\ell>\max_{1\le d\le D}v_\ell(d)`$, and $`\beta_\ell`$ uniform on the units. At other primes keep the original primitive law. This is an absolutely continuous change on the ordinary data preserving the conditional formulas. The laws of $`\alpha`$, $`m\alpha`$ and every $`e\alpha+d\beta`$ for $`d\ge1`$ are absolutely continuous and invariant under all units. Thus $`h_D(s)=\mathbb E H(s,\alpha)`$ satisfies

```math
h_D(s)\ge1-\sum_{m=1}^k F(ms).
```

For $`1\le d\le D`$, even **given** $`\alpha`$, the law of $`e\alpha+d\beta`$ is absolutely continuous and invariant under all units, for almost every $`\alpha`$. At $`\ell\le D`$, adding $`e\alpha_\ell/d`$ preserves the unit law of $`\beta_\ell`$ since the added value is divisible by $`\ell`$. At $`\ell>D`$ the number $`d`$ is a unit. If $`\alpha_\ell`$ is a unit, $`\beta_\ell`$ has additive Haar law. Otherwise $`\beta_\ell`$ is a uniform unit and $`e\alpha_\ell`$ is divisible by $`\ell`$. These conditional laws are independent across primes. Absolute continuity holds also on the infinite product, since $`\sum_{\ell\mid\alpha}1/\ell<\infty`$ almost surely by absolute continuity of $`\alpha`$ and the additive Haar expectation. Hence the condition of being a unit on the indicated primes beyond $`D`$ has positive Haar probability.

On a central miss at least one off-line candidate hits. Use the joint formula through $`D`$ and just the off-line hit for larger $`d`$. Applying the [unit average](README.md#1-setting-and-profiles) conditionally in the first range and unconditionally in the second gives

```math
h_D(s)\le h_D(s)\sum_{1\le d\le D}\sum_{e:\,|z|\le1} F(x)
  +\sum_{d>D}\sum_{e:\,|z|\le1} F(x).
```

This holds simultaneously for all $`D`$ for almost every real frame in these parameters, by absolute continuity in the horizontal position and countability. Where $`\sum_{m=1}^k F(ms)<1`$, the lower bound for $`h_D(s)`$ is positive uniformly in $`D`$. Letting $`D\to\infty`$ gives an off-line sum of at least one. Indeed this is automatic for a divergent sum, and for a convergent sum the last tail vanishes even after dividing by $`h_D(s)`$.

### Passing to zero tilt

Let $`\epsilon\downarrow0`$. For fixed $`d,e`$ the vertical test converges off a null set, and for $`d\ge1`$ the horizontal evaluation converges in mean by continuous approximation since $`\partial_Y x=d(1+su)\ge d`$. To check the tail, set $`u\le1`$. At a fixed $`s,u,x`$ the indices with $`d\ge2`$ must have $`d\asymp x`$ and

```math
|e+ux|=Y(1+su)|z|\le 6.
```

Thus only boundedly many $`e`$ occur for each $`d`$ after the substitution from $`Y`$ to $`x`$. Integrating in $`Y`$ gives a uniform bound

```math
O\left(\int_{x>T/2}F(x)
\sum_{d\asymp x}1/d\,dx\right)=o(1)
```

on the contribution from $`d>T`$ as $`T\to\infty`$. Consequently the off-line sum converges in mean to the sum in (1). The on-line sum does not vary with $`u`$, proving (1).

## 2. A uniform count of intervals

For $`0<s<1`$ set

```math
W_s(x)=\sum_{d\ge1}\frac1d\sum_{e=-1}^1
\mathbf1_{\{(1+s)d+es<x<2d+es\}}.
```

Write $`W_s^*`$ for the same sum with $`d\ge2`$. The $`d=1`$ part and $`W_s^*`$ have disjoint supports, since the former ends at $`2+s`$ where the latter starts.

For almost every $`x>0`$ the following upper bounds hold.

```math
\begin{array}{c|cccc}
  s\text{ at least} &0&1/4&1/2&3/4\\ \hline
  W_s^*(x)\text{ at most}&3&11/6&1&5/6.
\end{array} \tag{2}
```

Indeed, for $`s\ge s_0`$,

```math
W_s^*(x)\le W_{s_0}^*(x-s+s_0),
```

since the slope $`d+e`$ of each lower endpoint is at least one and that of each upper endpoint at most one. At $`s_0=0`$ the harmonic sum over $`x/2<d<x`$ is at most one by comparing the number of terms with the smallest index.

For the other three endpoints $`s_0=u/4`$ with $`u=1,2,3`$ the finite sum on $`0<x<50`$ is constant on the open cells $`j<4x<j+1`$. The maxima over $`j=0,\ldots,199`$ are respectively $`11/6,1,5/6`$. To reproduce them, sum $`1/d`$ over $`2\le d\le40`$ and $`-1\le e\le1`$ satisfying

```math
(4+u)d+eu\le j<8d+eu.
```

All larger $`d`$ have lower endpoint at least $`51`$. For $`x\ge50`$, putting $`r=2/(1+s_0)`$, integral comparison after the first term for each $`e`$ gives

```math
W_{s_0}^*(x)\le3\log r+\frac6{x-s_0}
  \le\frac32(r-1/r)+\frac6{50-s_0}.
```

This is less than the corresponding bound in (2). The logarithm comparison follows by convexity of $`1/t`$ on $`[1,r]`$. The [short exact calculation](check_three_lines.py) verifies these rational inequalities and finite maxima.

## 3. Locating the gaps

Whenever $`0<s<1`$ and $`F(s)<1`$, outside a null set, integrate (1) for $`k=1`$ over $`1+s<Y<2`$. All the resulting horizontal coordinates exceed one. This gives

```math
1-s\le\int_1^\infty W_s(x) F(x)\,dx. \tag{3}
```

We first prove $`F=1`$ almost everywhere below $`1/2`$. If $`s<1/4`$, the right side of (3) is at most $`3B\le3/4`$, impossible. For $`1/4<s<1/3`$, (2) bounds the right side by $`2B+(1-3s)`$, since the only excess above two comes from the common intersection of the three $`d=1`$ intervals, of length $`1-3s`$. We used $`F\le1`$. This gives $`B\ge s`$, again impossible. For $`1/3<s<1/2`$ the bound is $`2B\le1/2`$, since the triple intersection is now empty.

For $`1/2<s<1`$ the three $`d=1`$ intervals are disjoint. By (2) the right side of (3) is at most $`B`$, proving $`F=1`$ almost everywhere below $`1-B`$. Since $`\int F\le1`$ we also have $`F=0`$ almost everywhere in $`(1-B,1)`$.

Suppose $`B>0`$. Take a sequence $`s\downarrow1-B`$ with $`F(s)=0`$ satisfying (3). The weight is at most one, and converges pointwise almost everywhere to $`W_{1-B}`$. Hence

```math
B=\int_1^\infty W_{1-B}(x) F(x)\,dx.
```

As $`1-B\ge3/4`$, the final bound of (2) shows that the tail of $`F`$ is supported up to null sets in

```math
(1,1+B),\quad(2-B,2),\quad(3-2B,3-B).
```

Finally take $`s`$ just above $`1-B`$ and $`Y`$ just below $`3`$. The values $`s,2s`$ lie in gaps of $`F`$. All the values $`dY+es`$ with $`d\ge1`$, $`|e|\le2`$ also lie in gaps. Indeed at $`s=1-B`$ and $`Y=3`$ the first three are $`1+2B,2+B,3`$, strictly outside the three closed intervals above, and all others exceed $`3`$. These inequalities persist for sufficiently small changes. Each linear form avoids the null exceptions almost surely. This contradicts (1) at $`k=2`$.

Thus $`B=0`$ and $`F=1_{(0,1)}`$ almost everywhere. Every subsequential limit gives this same answer, proving the theorem.
