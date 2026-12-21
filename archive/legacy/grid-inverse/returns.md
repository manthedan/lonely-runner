# Return times and short integer relations

[Main results and proof index](README.md)

## 1. Quantitative bounds for simultaneous returns

Let $`V`$ be any set of at most $`N`$ distinct positive integers. Write $`\|s\|`$ for distance to the nearest integer and set

```math
X_T(t)=\#\{v\in V:\ \|vt\|\le1/T\},\qquad t\in\mathbb R/\mathbb Z
```

with normalized Lebesgue measure. Each speed counts separately, even at coincident centers. Fix $`\lambda>0`$ and $`T=N^{\lambda+o(1)}`$ a positive integer. Use $`M=2TN`$ and the signed product multiplicity $`r`$ of the [energy theorem](energy.md) with unit weights on $`V`$.

Take $`0<\theta\le\min(\lambda,1/2)`$ and $`\epsilon=\theta^3/256`$. Suppose that for all sufficiently large $`N`$ we have

```math
|V\cap g\{1,\ldots,\lfloor N^{1+0.8\theta}\rfloor\}|<N^{1-0.3\theta^2}
  \qquad\text{for every integer }g\ge1 .\tag{1}
```

The energy theorem applied on any contrary subsequence gives $`E(r)\le M^3N^{-\epsilon}`$ eventually. Then

```math
\Pr\big(X_T\ge N^{1-\epsilon/8}\big)
\ \le\ (NT)^{-1}N^{-\epsilon/2+o(1)} ,\tag{2}
```

and for any fixed real $`p>2`$,

```math
\mathbb E X_T^p\ll_p
(N/T)^p+\frac{N^{p-1}}{T}\,N^{-\epsilon\min(1,(p-2)/2)+o(1)} .\tag{3}
```

In particular at $`T=N`$ the third moment is at most $`N^{1-\theta^3/512+o(1)}`$ under (1). Without (1) we always have (3) with $`\epsilon=0`$ and

```math
\Pr\big(X_T\ge N^{1-o(1)}\big)\le (NT)^{-1}N^{o(1)}.\tag{4}
```

To prove these bounds, take $`J=\lfloor T/2\rfloor`$ and use the Fejér kernel

```math
F_J(s)=\frac1J\left|\sum_{a=0}^{J-1}e^{2\pi ias}\right|^2
  =1+2\operatorname{Re}\sum_{a=1}^{J-1}(1-a/J)e^{2\pi ias}.
```

It is nonnegative and for $`\|s\|\le1/T`$ it is at least $`4J/\pi^2`$, by the sine quotient. Summing over $`s=vt`$ gives for an absolute $`C`$ and large $`N`$

```math
X_T(t)\le C\left(\frac NT+\frac{|D(t)|}{T}\right),\qquad
D(t)=\sum_{v\in V}\sum_{a=1}^{J-1}(1-a/J)e^{2\pi iavt}.
```

The Fourier coefficients of $`D`$ are nonnegative and bounded by $`r`$. By orthogonality and [the product estimates](energy.md),

```math
\int |D|^2\le MN^{o(1)},\qquad \int |D|^4\le E(r),\qquad
  \sup |D|\le NT.
```

For $`X_T\ge N^{1-\epsilon/8}`$ we have $`|D|\gg TX_T`$ since $`\epsilon/8<\lambda`$. The fourth moment proves (2), and the second moment likewise gives (4) at the indicated thresholds. For $`2<p<4`$ interpolate the second and fourth moments of $`D`$ using Hölder. For $`p\ge4`$ use the fourth moment and the supremum bound. This gives (3) with either the improved or the universal energy estimate.

## 2. A quantitative bound for tuples with a short relation

Let $`k\ge3`$ be a fixed integer. We also use (1) with weighted nonzero integers $`H`$ as in the [energy theorem](energy.md), replacing its left side by

```math
\sum_{\substack{h\in H,\ g\mid h\\ |h|\le gN^{1+0.8\theta}}} w_h.
```

Suppose this weighted form holds for $`0<\theta\le1/(k-1)`$, still with $`\epsilon=\theta^3/256`$. Set

```math
\lambda=\frac{1+\epsilon/4}{k-1},\qquad T=\lfloor N^\lambda\rfloor.
```

Then the total product weight of ordered $`k`$-tuples $`(h_1,\ldots,h_k)\in H^k`$ admitting a nonzero integer relation

```math
\sum_{i=1}^k a_i h_i=0,\qquad \max_i |a_i|\le T
```

is at most $`N^{k-\epsilon/4+o(1)}`$. Repetitions of the $`h_i`$ are allowed and some coefficients may vanish.

In fact for a general fixed $`\lambda>0`$ use the signed multiplicity $`r`$ on $`H`$ with $`T=\lfloor N^\lambda\rfloor`$. If the support of the relation is a fixed set of size $`j`$, we may count all realizations on it by the convolution $`r^{*j}(0)`$. A support has size at least two. For $`2\le j<k`$ we have

```math
\|r^{*j}\|_\infty\le \|r\|_1^{j-2}\sum_x r(x)^2\le M^{j-1}N^{o(1)}.
```

Including the other positions, all proper supports cost at most $`N^{k-1+(k-2)\lambda+o(1)}`$ in product weight. For full support Cauchy gives

```math
\|r^{*3}\|_\infty\le \left(E(r)\sum_xr(x)^2\right)^{1/2},\qquad
\|r^{*k}\|_\infty\le \|r\|_1^{k-4}E(r)\quad(k\ge4).
```

The last inequality follows by splitting the last four terms into two pairs. Here $`\|r\|_1\le MN^{o(1)}`$ and $`M=2TN`$.

At the stated $`\lambda`$ we have $`\lambda\ge\theta`$, so (1) gives $`E(r)\le M^3N^{-\epsilon}`$ eventually in the weighted setting. Full support costs at most $`M^{k-1}N^{-\epsilon/2+o(1)}=N^{k-\epsilon/4+o(1)}`$. Proper supports satisfy the same bound since $`1-(k-2)\lambda\ge\epsilon/4`$.

## 3. A stronger divisor criterion at polynomial heights

Suppose instead that $`|h|=N^{2+o(1)}`$ uniformly on the positive-weight elements of $`H`$ and

```math
\sum_{D\mid h}w_h\le N^{1-1/12+o(1)}\qquad(D\ge N^{2/3})
```

uniformly in positive integers $`D`$. By part (3) of the energy theorem, the preceding proof for every $`k\ge3`$ applies without any grid assumption, since $`\epsilon<1/12`$. For $`k\ge4`$ we can moreover use

```math
\eta_k=\frac{1}{256(k-1)^3},\qquad
\lambda_k=\frac{1+\eta_k}{k-1},\qquad T=\lfloor N^{\lambda_k}\rfloor.
```

With $`\theta=\lambda_k<1/2`$ we have $`\theta^3/256>\eta_k`$. The same convolution bounds with the full saving for $`k\ge4`$ give total product weight at most $`N^{k-\delta_k+o(1)}`$ for tuples with a relation of size at most $`T`$, where

```math
\delta_k=\min\{1-(k-2)\lambda_k,\ \lambda_k^3/256-\eta_k\}>0.
```
