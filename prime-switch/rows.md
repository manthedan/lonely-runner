# Summing across the input frequencies

[Main result](README.md) · [Matrix symbols and weights](../marked-annuli/symbols.md)

Write $`L=\log\log x`$. Take any sets of primes $`\mathcal B\subset[2,x]`$
with $`\min\mathcal B\to\infty`$ and
$`H=\sum_{p\in\mathcal B}1/p\asymp L`$. No distribution in progressions
or cancellation of exponential sums on $`\mathcal B`$ is assumed.

## 1. Uniform integrability in the separated variable

For every compact $`I\subset\mathbb R\setminus\{0\}`$ and every
$`0<b<2`$ we have

```math
\int_I \exp\big(b C_{\mathcal B}(t)\big)\,dt\ll_{I,b}1,\qquad
C_{\mathcal B}(t)=\sum_{p\in\mathcal B}p^{-1}\cos(t\log p).
\tag{1}
```

Indeed for each integer $`k\ge1`$ the portion with $`\log p\le e^k`$
is at most $`k/2+O_I(1)`$, pointwise on $`I`$. Use
$`\cos u\le (1+\cos u)/2`$, then include all omitted primes in that
range. The [elementary Euler product estimate](../dilation-groups/spectral.md#2-recovering-the-real-frequency)
bounds the cosine sum from above on $`I`$, and the reciprocal sum is
$`k+O(1)`$ by the same calculation at zero, using
$`\zeta(1+e^{-k})=e^k+O(1)`$.

The remaining portion has squared $`L^2(I)`$ norm $`O_I(e^{-k})`$.
To see this use the complex exponential sum in place of the real part
and majorize the sharp integration cutoff by a fixed nonnegative
Schwartz function. For $`j\ge1`$ the reciprocal mass in $`j<\log p\le j+1`$
is $`O(1/j)`$ by the elementary prime upper bound. The resulting
transformed sum of pairs is bounded in absolute value by

```math
O_I\left(\sum_{j,h\ge\lfloor e^k\rfloor}
  \frac{(1+|j-h|)^{-2}}{jh}\right)
  =O_I(e^{-k}),
```

by $`2/(jh)\le j^{-2}+h^{-2}`$. Thus the measure of the set where
$`C_{\mathcal B}>k/2+c_I`$ is $`O_I(e^{-k})`$, with $`c_I`$ a sufficiently
large fixed constant. Summation proves (1), also uniformly for any
subset of $`\mathcal B`$.

## 2. A joint row estimate

Use the [two local matrices, positive weights and contractions](../marked-annuli/symbols.md#1-statement)
with $`a=\sqrt2`$, a fixed $`0<\epsilon<1`$, and fixed disjoint compact
real intervals $`I_L,I_R`$. We replace the bound (2) there by

```math
\|S\|\le O_{\epsilon,I_L,I_R}(H\sqrt{\log x})\,
\exp\big((\sqrt2-2)H\big).
\tag{2}
```

This includes all the perturbations permitted there. We prove the
bound with the same uniformity over multiplicities and the contractions.

As in that calculation, fix a subset $`D`$ on which a single matrix unit
replaces the tensor of the local matrices, initially omitting its
external scalar. The case $`D=\varnothing`$ gives the main sum. Put
$`\mathcal B'=\mathcal B\setminus D`$ and $`H_D=\sum_{p\in D}1/p`$. We can
suppress the factors in $`D`$ by restricting and including one coordinate.

Write $`M_T`$ and $`W_T`$ for the products over $`\mathcal B'`$ with active
set $`T\subseteq\mathcal B'`$, and $`C_T`$ for the corresponding contractions.
Take the first variable $`\tau\in I_L`$ and allow the second to be any
$`z`$ within $`r=1/(H^2\log x)`$ of $`I_R`$. For the operator row with
entries $`M_T(\tau,z)W_T^{-1/2}`$ its norm $`R(\tau,z)`$ satisfies

```math
\begin{split}
R(\tau,z)^2
&\le\prod_{p\in\mathcal B'} K_p(\tau,z)^2\\
&\le O_\epsilon(1)\exp\Big(2(\sqrt2-2)(H-H_D)
  +\sqrt2\, C_{\mathcal B'}(\tau-\operatorname{Re}z)\Big).
\end{split} \tag{3}
```

The first bound is the row identity by multiplying the row with its
adjoint and factoring the sum. For the second use [the local formula
(3)](../marked-annuli/symbols.md#2-the-two-local-weights), including
$`|1+\exp(-i(\tau-z)\log p)|^2=2+2\cos((\tau-\operatorname{Re}z)\log p)+O(H^{-2})`$.
Indeed $`H^{-2}`$ times the reciprocal mass is bounded. No averaging
over primes occurs in this step.

Subdivide $`I_R`$ into consecutive intervals of length $`r`$ except
possibly a shorter last one. Write $`c_j`$ for their centers. For any
fixed angle $`\theta`$ put $`z_j=c_j+r e^{i\theta}`$. Then by (1),

```math
\sup_{\tau\in I_L}\sum_j R(\tau,z_j)^2
  \ll_{\epsilon,I_L,I_R}
r^{-1}\exp\big(2(\sqrt2-2)(H-H_D)\big). \tag{4}
```

Indeed the arguments $`\tau-\operatorname{Re}z_j`$ lie in a fixed compact
interval separated from zero, even when thickened by $`r`$. They are
separated from one another by at least $`r/2`$. Average the exponential
in (3) over disjoint intervals of radius $`r/5`$ about them. This changes
the bound only by a bounded factor since
$`\sup |C_{\mathcal B'}'|\le\sum_{p\le x}(\log p)/p\ll\log x`$.

## 3. Applying the estimate

For a vector $`f`$ on the input interval let $`f_j`$ denote its restriction
to piece $`j`$, extended by zero. Put

```math
g_j(\tau')=\frac{f_j(\tau')}{1-(\tau'-c_j)e^{-i\theta}/r}.
```

The norms satisfy $`\sum_j\|g_j\|^2\le4\|f\|^2`$. By the
[Cauchy formula on each monomial](../marked-annuli/symbols.md#4-restoring-a-continuum-of-input-frequencies),
the required operator at this fixed $`D`$ sends $`f`$ to the angular
average of

```math
\sum_j \sum_T M_T(\tau,z_j)W_T^{-1/2}
\big[(W_T^{1/2}\otimes C_T)g_j\big] (\tau).
```

All matrix factors act on the subset coordinates. Apply the row bound
at each $`\tau`$ and then Cauchy–Schwarz over $`j`$. The squared norm
before angular averaging is at most

```math
\left(\sup_{\tau\in I_L}\sum_j R(\tau,z_j)^2\right)
\sum_{j,T}\|(W_T^{1/2}\otimes C_T)g_j\|^2
\ \le\
4\|f\|^2\,\sup_{\tau\in I_L}\sum_j R(\tau,z_j)^2.
```

Here $`\sum_T W_T=1`$ and each $`C_T`$ is a contraction. This order
of summation retains the integral gain from (1), with no regularity
of the operators in frequency.

Use (4) and average. The bound for this operator is the right side of
(2) times $`\exp((2-\sqrt2)H_D)`$. Restoring the scalars and summing all
choices of $`D`$ costs at most

```math
\prod_{p\in\mathcal B}\left(1+C^2p^{-3/2}
  \exp((2-\sqrt2)/p)\right)=1+o(1)
```

for the fixed perturbation constant $`C`$. This proves (2). The
[rough estimate for tails](../marked-annuli/symbols.md#5-a-rough-bound-for-tails)
also remains available, with $`\exp(O_\epsilon(L))`$ for every
subcollection, since it uses just $`|1+Z|\le2+O(H^{-2})`$ and the mesh
of the original block.
