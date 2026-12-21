# Proof of the operator estimate

[Statement and notation](README.md) · [Consequences](growth.md)

## 1. A weighted phase inequality

Write $`e(t)=\exp(2\pi i t)`$. Let $`I`$ be an interval of integers of diameter $`D\le X`$ and $`\rho`$ any complex weights on it. We first show

```math
\sum_z w\sum_{m=1}^M
  \left|\sum_{r\in I}\rho_r e(rm j z/x)\right|^2
  \ll (M+H+MHD/X)
  \left(W\|\rho\|_2^2+D_*\|\rho\|_1^2\right).
\tag{5}
```

For each record divide the phases $`r j z/x\bmod1`$ into $`M`$ equal half-open bins. Write $`\alpha_i`$ for the sum of $`|\rho_r|`$ in bin $`i`$, depending on the record. The [rounded relation argument](../phase-collisions/collisions.md#1-a-finite-second-moment) gives

```math
\sum_z w\sum_i\alpha_i^2
  \le (1+HD/X+H/M)
  \left(W\|\rho\|_2^2+D_*\|\rho\|_1^2\right).
\tag{6}
```

Indeed take $`j_r=rj,\ k_r=(j_rY-r)/X,\ l_r=\lfloor j_r z/x\rfloor`$. Within a bin the integers

```math
a j_r+b k_r+c l_r=-br/X-c(j_rz/x-l_r)
```

take at most $`1+HD/X+H/M`$ values. By Cauchy–Schwarz, $`\alpha_i^2`$ is at most this number times the sum of $`|\rho_r\rho_s|`$ over ordered pairs with equal integers in the bin. At equality both $`a X+bY`$ and $`a(j_r-j_s)+b(k_r-k_s)`$ are multiples of $`f`$. The determinant of these coefficient rows is $`s-r`$, and $`(a,b,f)=1`$. Thus $`f\mid r-s`$. Charge $`W`$ on the diagonal and at most $`D_*`$ elsewhere.

For a fixed record the sum of squares over $`m`$ is at most twice the sum over $`|m|<2M`$ with weights $`1-|m|/(2M)`$. Expanding, the resulting Fejér kernel is

```math
\mathcal F_{2M}(t)=\frac1{2M}
  \left|\sum_{v=0}^{2M-1} e(vt)\right|^2.
```

On differences of phases in bins at cyclic distance $`d`$ this is $`O(M/(1+d^2))`$ by the geometric sum. Taking absolute values and using $`2\alpha_i\alpha_k\le\alpha_i^2+\alpha_k^2`$ bounds the sum of squares by $`O(M\sum_i\alpha_i^2)`$. This proves (5).

Suppose now $`X\ge2R`$ and set

```math
L=\lfloor X/(2R)\rfloor,\qquad I=\{r:|r|<L\}.
```

For any $`t_{zm}`$ within $`CR/X`$ of $`m j z/x`$ modulo one, (5) implies

```math
\sum_z w\sum_{m=1}^M
  \left|\sum_{r\in I}\rho_r e(r t_{zm})\right|^2
  \ll_C (M+H)\left(W\|\rho\|_2^2+D_*\|\rho\|_1^2\right).
\tag{7}
```

Indeed $`D\le X/R`$ and $`MH/R=\max(M,H)`$. Write $`t_{zm}=m j z/x+\epsilon_{zm}/L`$ modulo one with $`|\epsilon_{zm}|\le C/2`$. Expand $`e(r\epsilon_{zm}/L)`$ in its power series. For term $`k`$ the new weights $`(r/L)^k\rho_r`$ have both norms no larger. Apply (5) and the triangle inequality in weighted $`\ell^2(z,m)`$, summing with factors at most $`(\pi C)^k/k!`$. This allows a different choice of the error at every step.

## 2. Two supports and a positive kernel

When $`X<2R`$ the estimate (3) follows from Cauchy–Schwarz since $`H/X>1/2`$. Otherwise use $`L,I`$ as above. Assume both supports are nonempty and $`W>0`$. By taking absolute values in the correlations and dualizing their weighted square norm, it suffices to treat

```math
P=\sum_z w\sum_{m=1}^M c_{zm}T_{s_{zm}},
  \qquad c_{zm}\ge0,\qquad\sum_z w\sum_{m=1}^M c_{zm}^2=1.
```

Let $`\lambda`$ be the norm of the rectangular matrix of $`P`$ from the support of $`B`$ to that of $`A`$. We may assume $`\lambda>0`$. Take nonnegative unit left and right singular vectors $`U,V`$ there. They exist by taking absolute values in a maximizing pair. Extended by zero, they satisfy on the whole group

```math
PV\ge\lambda U,\qquad P^*U\ge\lambda V.
\tag{8}
```

For $`r\in I`$ put

```math
p_r=\frac{1-|r|/L}{L},\qquad
F_U(r)=\sum_v U(v)e(r\phi(v)),\qquad
J_U=\sum_r p_r|F_U(r)|^2,
```

and similarly for $`V`$. The kernel

```math
K(t)=\sum_r p_r e(rt)=\mathcal F_L(t)/L
```

is everywhere nonnegative and equals one at zero. Thus $`J_U\ge1`$ by expanding the square. Moreover $`K(t)\ge4/\pi^2`$ when $`\|t\|\le1/(2L)`$, by the sine formula with the limiting value at zero. This includes differences within each covering arc in the definition of $`n`$. Assign each point to one covering arc. The within-arc terms alone show that $`J_U`$ controls the sum of squares of the masses in the arcs. Consequently

```math
\|F_U\|_\infty^2\le\|U\|_1^2
  \le(\pi^2/4)n(\operatorname{supp} A)J_U,
\tag{9}
```

and likewise on the right.

Take $`J=\max(J_U,J_V)`$. By (8) and positivity,

```math
\sum_r p_r\overline{F_U(r)} F_{PV}(r)
  =\sum_{v,v'}U(v)(PV)(v')K(\phi(v'-v))
  \ge\lambda J_U.
```

The middle expression also equals the same kernel pairing of $`P^*U`$ and $`V`$ by translation invariance, so it is at least $`\lambda J_V`$. Divide by $`J`$ and set

```math
\rho_r=p_r\overline{F_U(r)} F_V(r)/J.
```

We obtain $`\|\rho\|_1\le1`$ by Cauchy–Schwarz. Also $`\|\rho\|_2^2\ll n/L`$. Indeed use $`p_r\le1/L`$ on one copy, (9) on the side with the smaller covering number, and the weighted second moment on the other side, leaving $`J_U J_V/J^2\le1`$. Hence by Cauchy–Schwarz in $`z,m`$ and (7),

```math
\lambda^2\le
  \sum_z w\sum_{m=1}^M
  \left|\sum_r \rho_r e(r\phi(s_{zm}))\right|^2
  \ll_C(M+H)(D_*+W n/L).
```

As $`1/L\le4R/X`$ and $`(M+H)R\le2MH`$, this proves (3).
