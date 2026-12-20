# Entropy of projected sums

[Main results and proof index](README.md)

## 1. A sequence of angles

Keep [the choices in setup §3](setup.md#3-fixing-the-parameters). In particular $`A`$ is fixed among the three sets, with exponent at least $`s_*`$. Let $`U,V`$ be independent uniform labels in $`A`$. At stage $`i`$, $`1\le i\le d`$, we choose $`t_i\in\Omega`$ and put

```math
D_i(v)=\lfloor X\{t_i v\}\rfloor,\qquad
E_i(v)=\lfloor X^2\{t_i v\}\rfloor,
```

where braces mean fractional part. Use subscripts $`<i`$ and $`\le i`$ for the corresponding vectors.

Given the earlier choices consider the fibers of $`E_{<i}`$ on $`A`$. The union of those of size less than $`NX^{-3i}`$ has probability at most

```math
X^{2(i-1)}NX^{-3i}/|A|=o(1).
```

Choose $`t_i`$ so that on each remaining fiber, for every $`1\le m\le X`$, the distribution of $`m t_i V`$ modulo one has mass at most $`X^{-\kappa/i}`$ on every arc of length $`1/X`$. In fact, by [the arc bound (13)](arcs.md#1-statement) and preservation of Haar measure by multiplication by $`m`$, the union of the excluded sets of angles has measure at most

```math
X^{2i-1} N^{-1} X^{-10i-10}=o(|\Omega|).
```

Thus we can make all the choices in sequence. They are fixed before any labels or dilation factors are sampled.

## 2. Bins and Fourier coefficients

For a probability measure $`\rho`$ on the circle put

```math
B_j=[j/X,(j+1)/X),\qquad
C(\rho)=\sum_{j=0}^{X-1}\rho(B_j)^2.
```

For integers $`T\ge X`$ we have

```math
\sum_{1\le m\le T} |\widehat\rho(m)|^2 \ll T C(\rho).
\tag{24}
```

Indeed integrate the Fejér kernel $`F_{2T}(x-y)`$ against $`\rho(x)\rho(y)`$, where

```math
F_n(t)=n^{-1}\bigg|\sum_{0\le j<n}e^{2\pi i j t}\bigg|^2.
```

The Fourier coefficients are at least $`1/2`$ up to frequency $`T`$ and nonnegative elsewhere. At circular bin distance $`k`$ the kernel is at most a constant times $`T/(1+k)^2`$ by the geometric sum bound. At each such distance the sum of products of bin masses is at most $`2 C(\rho)`$ by Cauchy. In the other direction

```math
C(\rho)\ll X^{-1}\bigg(1+\sum_{1\le m\le X}|\widehat\rho(m)|^2\bigg)
\tag{25}
```

since $`F_{\lfloor X/2\rfloor}`$ is bounded below by a positive constant times $`X`$ on distances at most $`1/X`$.

Apply (24) with $`T=L`$ from [setup §2](setup.md#2-a-variable-power) to $`t_i U`$ modulo one. By (5) at least $`X^{s_*-o(1)}`$ frequencies have magnitude at least $`X^{-o(1)}`$. Hence some bin has probability at least $`X^{-1+s_*-o(1)}`$ since this lower bound holds for $`C`$.

For any subcollection of $`j`$ of the projections $`D_1,\ldots,D_d`$, let $`K`$ be the number of joint cells it occupies on $`A`$. Each cell has at most $`2^j |A-A|/K`$ labels. Indeed from each of $`K`$ representatives subtract all the labels in that cell. Given the difference and the fixed cell, in each projection the representative can be in at most two bins. Once its cell is known both labels are determined. Using (3), first with just $`D_i`$, then with all $`D_{\le i}`$, we obtain

```math
\# D_i(A)\le X^{1-s_*+o(1)},\qquad
\Pr(D_{\le i}(U)=u)\le X^{o(1)}/K_i,\quad K_i=\#D_{\le i}(A).
\tag{26}
```

## 3. Gain on a fiber

Fix any nonempty fiber $`D_{<i}(U)=u`$ of probability $`p`$, and a fiber $`E_{<i}(V)=v`$ of size at least $`NX^{-3i}`$. Denote the conditional distributions of $`t_iU,t_iV`$ modulo one by $`\mu,\nu`$, respectively. They are independent under this conditioning. By (26),

```math
X^{-1+s_*-o(1)}\le C(\mu)\le X^{o(1)}/(K_i p).
\tag{27}
```

The lower bound uses Cauchy on the occupied bins and the upper bound uses the maximal probability of a bin.

For each integer $`1\le q\le X`$ put $`Z_q=U+qV`$. Denote by $`q\cdot\nu`$ the pushforward by multiplication by $`q`$ and by $`\mathbb E_q`$ the uniform average over these integers. For $`1\le m\le X`$ we have

```math
\mathbb E_q |\widehat\nu(qm)|^2
  \ll C(m\cdot\nu)\le X^{-\kappa/i}
```

by (24) and the choice in §1. Consequently (25) gives

```math
\begin{aligned}
  \mathbb E_q C(\mu*(q\cdot\nu))
  &\ll X^{-1}\bigg(1+\sum_{1\le m\le X}
    |\widehat\mu(m)|^2 \mathbb E_q|\widehat\nu(qm)|^2\bigg)\\
  &\ll X^{-1}+ X^{-\kappa/i} C(\mu)
    \ll X^{-\kappa/i} C(\mu).
\end{aligned}
```

Here we used (24) also for $`\mu`$, then (27) with $`\kappa<s_*`$. The convolution is the conditional law of $`t_i Z_q`$ modulo one.

Shannon entropy dominates the negative logarithm of the collision probability by Jensen. Jensen again for the average over $`q`$, followed by (27), gives

```math
\mathbb E_q H(D_i(Z_q)\mid D_{<i}(U)=u,E_{<i}(V)=v)
  \ge \log K_i+\log p+(\kappa/i-o(1))\log X.
```

Average over the old fibers. The omitted small fibers of $`V`$ cost $`o(\log X)`$ since their total probability is $`o(1)`$ and for each $`u`$ the right side is at most $`\log X`$ by the bound for a large fiber. The distribution of $`u`$ is independent of that of $`v`$. We conclude that

```math
\mathbb E_q H(D_i(Z_q)\mid D_{<i}(U),E_{<i}(V))
  \ge \log K_i-H(D_{<i}(U))+(\kappa/i-o(1))\log X.
\tag{28}
```

## 4. Summation

Given $`q`$ and the conditioning in (28), each earlier coordinate of $`D_{<i}(Z_q)`$ has at most three possibilities. The sum of the widths in that coordinate is $`1/X+q/X^2\le 2/X`$ before binning. Hence

```math
H(D_i(Z_q)\mid D_{<i}(Z_q))\ge
  H(D_i(Z_q)\mid D_{<i}(U),E_{<i}(V))-(i-1)\log 3
```

by the chain rule and conditioning. Use (28) and $`\log K_i\ge H(D_{\le i}(U))`$, and sum over $`i`$. Since $`d`$ is fixed we have

```math
\mathbb E_q H(D_{\le d}(Z_q))-H(D_{\le d}(U))
  \ge\bigg(\sum_{i=1}^{d}\frac{\kappa}{i}-o(1)\bigg)\log X.
```

For each fixed $`q`$, knowing $`V`$ and $`D_{\le d}(U)`$ leaves at most $`2^d`$ possibilities for $`D_{\le d}(Z_q)`$. Thus

```math
\begin{aligned}
  H(Z_q)-H(U)&=I(Z_q;V)\ge I(D_{\le d}(Z_q);V)\\
  &\ge H(D_{\le d}(Z_q))-H(D_{\le d}(U))-d\log 2.
\end{aligned}
```

But by (3) and (7) the left side is at most $`(C_*+o(1))\log X`$ for every $`q`$. Averaging contradicts (8), completing the proof of Theorem 1.
