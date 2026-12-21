# A height bound for shared centers

[Main results and proof index](README.md)

Use $`G,B,H,b_v`$ as in [Theorem 2](README.md), without its assumptions on masses or coverage. Write $`v/G=a_v/b_v`$ in lowest terms. Thus $`a_v\mid v`$. For $`X\ge2`$ suppose

```math
v\le B,\quad b_v\le\sqrt X\quad(v\in S),\qquad
b_w\ge X\quad(w\in R).
```

There is no upper bound on the $`w`$. Then for an absolute $`c>0`$,

```math
C(S,R)\ll\exp\left(-\frac{c\log X}{\log\log(e^e H X)}\right). \tag{7}
```

## 1. The numerator forced at an overlap

At each shared center $`z`$ take the smallest label from each side there, denoted by $`v,w`$. The centers with $`w/v<X^{-1/4}`$ or $`w/v>X^{1/4}`$ contribute in total at most $`2X^{-1/4}`$, since the shorter length is at most $`X^{-1/4}`$ times the longer, and all lengths sum to at most two.

In the remaining case $`w\le X^{1/4}B`$. At the common center the reduced denominator of $`Gz`$ satisfies

```math
\frac{a_w}{\gcd(n_w,a_w)}=\frac{a_v}{\gcd(n_v,a_v)},\qquad n_u=uz.
```

Indeed $`Gz=n_u b_u/a_u`$ for either $`u`$. As in [the coincident-center argument](../retained-returns/remainder.md#4-coincident-centers-in-the-replacement), this implies

```math
\gcd(n_w,a_w)\ge \frac{a_w}{a_v}
  =\frac{w}{v}\frac{b_w}{b_v}
  \ge X^{-3/4}b_w\ge b_w^{1/4}.
```

Charge each such overlap to the entire interval of $`w`$ at that center, once. This gives

```math
C(S,R)\le 2X^{-1/4}
  +\frac2N\sum_{\substack{w\in R\\ w\le X^{1/4}B}}
\Pr_{n\bmod w}\left(\gcd(n,a_w)\ge b_w^{1/4}\right). \tag{8}
```

The calculation counts each center only once regardless of the number of prime factors witnessing a defect.

## 2. Summing over denominators

Use the [numerator moment bound](../projection-cuts/window.md#2-a-moment-bound-on-the-original-numerators) on the displayed range of $`w`$. For $`D=X^{2^i}`$, $`i=0,1,\ldots`$, put

```math
k=\log(e^8 H X^{1/4}D^4),\qquad \beta=\frac1{4\log k}.
```

For these labels $`a_w\le NH X^{1/4}D^2`$ when $`D\le b_w<D^2`$, and each $`a_w`$ occurs at most $`D^2`$ times. Thus the cited bound gives

```math
\frac1N\sum_{D\le b_w<D^2}
\mathbb E_{n\bmod w}\gcd(n,a_w)^\beta\ll1
```

on the restricted list. Equivalently one can use the proposition there with upper speed parameter $`NGHX^{1/4}`$. Markov bounds the corresponding contribution to (8) by $`\ll\exp(-(\log D)/(16\log k))`$.

Write $`u=(\log X)/\log\log(e^e H X)`$. Since $`\log k\ll(i+1)\log\log(e^e H X)`$, the last bound is $`\ll\exp(-c_0\,2^{i/2}u)`$ with an absolute $`c_0>0`$. Summing for $`u\ge1`$ gives (7), after decreasing the constant in the exponent. For $`u<1`$ use $`C(S,R)\le2`$.
