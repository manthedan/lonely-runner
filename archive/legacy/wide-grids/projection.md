# Arithmetic and low Fourier frequencies together

[Main results and proof index](README.md)

Take a finite set $`V`$ of positive integer speeds, an integer $`N\ge1`$ and a fixed $`C>0`$. At each real center $`m/v`$, $`v\in V`$, give the interval $`m/v+I_v`$ a weight $`f_v(m)\ge0`$ depending only on $`v`$ and $`\gcd(m,v)`$. Assume $`I_v\subseteq[-C/(Nv),C/(Nv)]`$. Let $`X`$ be the sum of the resulting weighted indicators and define

```math
\bar f_v=\frac1v\sum_{m\bmod v}f_v(m),\qquad
r=\frac1N\sum_{v\in V}\bar f_v.
```

This $`r`$ records the retained mass. When all the weights are at most one, $`r\le |V|/N`$.

Let $`Q\ge1`$ be an integer and write

```math
a_v=\frac{v}{\gcd(v,Q)},\qquad b_v=\frac{Q}{\gcd(v,Q)},\qquad
Y(y)=\mathbb E[X(t)\mid Qt=y]
```

for uniform $`t`$ modulo one. All real translates are counted, also when an interval wraps multiple times. By [counting the lifts](../center-frequency/adic-frequency.md#1-counting-the-lifts),

```math
\begin{aligned}
  Y(y)&=\sum_{v\in V}\sum_{h\in\mathbb Z}
    \gamma_v(h)\,1_{QI_v}(y-h/a_v),\\
  \gamma_v(h)&=\frac1{b_v}
    \mathbb E_{m\bmod v:\ b_vm\equiv h\bmod a_v} f_v(m).
\end{aligned} \tag{1}
```

Indeed with $`t=(y+k)/Q`$ the relation $`h=b_vm-a_vk`$ selects one class of $`k`$ modulo $`b_v`$ and uses each indicated $`m\bmod v`$ once as $`0\le k<Q`$ runs over that class. Thus $`\gamma_v`$ depends only on $`\gcd(h,a_v)`$ by lifting units. Also

```math
\sum_{h\bmod a_v}\gamma_v(h)=\frac{a_v}{b_v}\bar f_v.
```

For integer $`q\mid a_v`$ put $`\gamma_v[q]=\gamma_v(a_v/q)`$ and put $`\gamma_v[q]=0`$ otherwise. These are the weights at the primitive centers of denominator $`q`$.

## 1. Two bounds for the projected weights

Let $`w`$ bound $`\sum_v\gamma_v[q]`$ for every $`q`$. In particular, when each original real center has total weight at most one we can take

```math
w=\tau=\Pr_{j\bmod Q}(\exists v\in V:\ b_v\mid j). \tag{2}
```

At a projected center $`c/q`$ in lowest terms the lifted hits require $`b_v\mid qk+c`$ with $`\gcd(q,b_v)=1`$. For a given lift all original centers used there agree. As $`k`$ runs uniformly modulo $`Q`$, $`qk+c`$ is uniform modulo the lcm of the participating $`b_v`$. This proves (2) by [the CRT argument](../center-frequency/support.md).

Write

```math
\Gamma_i(q)=\sum_{2^i\le v<2^{i+1}}\gamma_v[q],\qquad
J=\sum_{i\ge0}\frac{Q}{2N 2^i}\sum_q\phi(q)\Gamma_i(q)^2.
```

This is the [average over projected centers](../center-frequency/support.md#4-an-average-over-projected-centers). From (1) and $`a_v/b_v=v/Q`$,

```math
J\le r\sup_{i,q}\Gamma_i(q)\le rw.
```

## 2. The combined estimate

Suppose $`v\ge B>0`$ on $`V`$ and let $`K\ge1`$. Put $`\lambda=\min(1,KQ/(NB))`$. For $`0<\epsilon<1`$ we have

```math
\sum_{0<|k|\le K}|\widehat X(Qk)|^2
  \ll_{C,\epsilon}\lambda J+r^{2\epsilon}(\lambda J)^{1-\epsilon}
  \le \lambda wr+r^{1+\epsilon}(\lambda w)^{1-\epsilon}. \tag{3}
```

In particular $`K\to\infty`$ gives the corresponding variance bound for $`Y`$, since $`\widehat Y(k)=\widehat X(Qk)`$.

To prove (3) put $`s_v=CQ/(Nv)`$ and

```math
R_q(t)=\sum_v \gamma_v[q]1_{[0,s_v]}(t).
```

By (1) the radius sum in [the variance estimate](variance.md) is $`Cr`$. For each $`q`$,

```math
\int_0^\infty R_q(t)^2\,dt
  \le\frac{CQ}{N}\sum_{i,j}\Gamma_i(q)\Gamma_j(q)2^{-\max(i,j)}
  \ll\frac{CQ}{N}\sum_i\Gamma_i(q)^2 2^{-i}.
```

Use Cauchy at each shift $`j-i`$, leaving the summable kernel $`2^{-|j-i|/2}`$. Thus the weighted square sum $`J_*`$ is $`O_C(J)`$. This proves (3) for $`\lambda=1`$.

For $`\lambda<1`$ convolve $`Y`$ with the periodization of $`2K1_{[-1/(4K),1/(4K)]}`$. The Fourier multiplier has magnitude at least $`2/\pi`$ for $`|k|\le K`$. Each interval $`QI_v`$ is replaced by an average of translates of $`[-1/(4K),1/(4K)]`$ by points of $`QI_v`$, with its weight multiplied by $`2K|QI_v|\le4K s_v`$. The new profile at each $`q`$ is bounded by

```math
4K1_{[0,(C+1)/K]}(t)\int_0^\infty R_q(u)\,du.
```

The square of the integral is at most $`CQ/(NB)`$ times $`\int R_q(u)^2\,du`$ by Cauchy. Thus the new square sum is $`\ll_C\lambda J`$ and the radius sum is $`\ll_C r`$, uniformly over choices of translates. Apply the variance estimate and Jensen's inequality to average these choices, proving (3).

## 3. The square sum as a second moment

If $`I_v=[-C/(Nv),C/(Nv)]`$, the reverse bound $`J_*\gg_C J`$ holds by taking the same-band terms only. Hence [the centered-profile estimate](variance.md) gives

```math
\mathbb E Y^2\asymp_C r^2+J. \tag{4}
```

For example when $`C=1`$ and we keep the widest interval at each original center with unit weight, $`2r`$ is the actual sum of the retained lengths. Formula (4) then controls the second moment after projecting, with no restriction on the number of retained representatives sharing a projected center.
