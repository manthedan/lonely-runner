# Scores and two moment estimates

[Theorem](README.md) · [Incidence](incidence.md) · [Testing the input](input.md) · [Rows](rows.md)

## 1. Scores

Use the setting of [Incidence](incidence.md), with integer scales
$`B<i\le L`$ and prime blocks

```math
G_i=\{p\in G:i-1<t(p)\le i\}.
```

In particular $`H_i-H_{i-1}\ll1`$. Partition $`I_R`$ into nested equal
intervals at each stage $`i`$, of lengths

```math
\tfrac12 e^{-i}i^{-3}\le d_i\le e^{-i}i^{-3}.
```

One may take dyadic subdivisions of $`I_R`$. Give endpoints to
adjacent intervals consistently. For $`\sigma\in I_R`$ use the centers
$`c_i=c_i(\sigma)`$ of these intervals. Define

```math
S_i=S_i(\sigma)
  =\sum_{p\in G_i} r_p
(e^{ic_i\log p}U_p+e^{-ic_i\log p}U_p^*),
  \qquad r_p=p^{-1/2}. \tag{11}
```

These are commuting self-adjoint operators that commute with $`C`$
and the frequency projections. At frequency $`\tau`$ put
$`\zeta_p=e^{i(c_i-\tau)\log p}`$ and
$`C_i=\sum_{p\in G_i}(\operatorname{Re}\zeta_p)/p`$.
In the norm calculations on sequences (9) gives the local score
$`r_p(\zeta_p Z_p+\bar\zeta_p Z_p^*)`$.

Use a fixed $`0<\lambda<1/2`$, to be chosen small depending on $`K`$.
Take weights

```math
v_i=\min(1,\lambda\exp((i-2B)_+/B)),\qquad
S^{(i)}=\sum_{B<h\le i} v_h S_h.
```

Write

```math
V_i=\sum_{h\le i} v_h(H_h-H_{h-1}),\qquad
W_i=\sum_{h\le i} v_h^2(H_h-H_{h-1}),\qquad
Z^{(i)}=\sum_{h\le i}v_h C_h,
```

always starting after $`B`$. Here $`V_i`$ is a scalar, distinct from
the local spaces $`V_p`$ in Incidence.

For $`i\ge 2B`$ use (8) to obtain

```math
\begin{split}
V_i &\gg_\lambda i,\qquad
V_i/v_i\gg B+(i-i_*)_+,\qquad
i_*=\lceil (2+\log(1/\lambda))B\rceil ,\\
0&\le V_i-W_i\ll_\lambda B.
\end{split} \tag{12}
```

The constant in the second lower bound is **independent** of
$`\lambda`$, for $`B`$ sufficiently large depending on $`\lambda,M`$.
Indeed for $`2B\le i\le i_*+B`$ the last $`B`$ full blocks have weights
at least $`v_i/e`$ and reciprocal mass $`B-O(M\sqrt i+1)`$, by (8).
Past $`i_*+B`$ use all blocks after $`i_*`$, with weight one.

If $`\sigma,\tau`$ belong to the same finest interval,
$`|Z^{(i)}-V_i|\ll B^{-2}`$ since $`|c_h-\tau|\log p\le h^{-3}`$
on $`G_h`$. If $`\tau\in I_L`$, then uniformly in $`\sigma\in I_R`$

```math
|Z^{(i)}|\le M_1\sqrt i \tag{13}
```

for fixed $`M_1`$ independent of $`B,\lambda`$. Indeed one can replace
$`c_h`$ by $`\sigma`$ at bounded total cost. At the separated frequency
$`\sigma-\tau`$ the full partial cosine sums with weights $`1/p`$ are
uniformly bounded in absolute value by
[the prime estimate](../prime-prefixes/rows.md#2-two-consequences-of-the-mesh).
The nondecreasing weights $`v_h\le1`$ preserve this bound by partial
summation. Use (1) and the extra omission of reciprocal mass at most
one for the primes outside $`G`$ above $`R`$.


## 2. Triangular factors

Use the sequence spaces with arbitrary outside coordinates. In the
active blocks suppose the input uses the local spans $`V_p`$ and has
at most $`Kh`$ positive indices at primes through stage $`h`$, at every
$`h`$ in use. This condition will be called the support bound. Lowering
any indices preserves it.

Here are the estimates required from
[the local factorization](../prime-prefixes/scores.md#2-triangular-factors).
For real $`|\alpha_h|\le1`$, the local compression $`A_p`$ of the
exponential of $`\alpha_h`$ times the score at $`p\in G_h`$ has

```math
\begin{split}
\log a_p^0&=(\alpha_h^2+2\alpha_h\operatorname{Re}\zeta_p)/p
  +O(|\alpha_h|r_p^3),\\
A_p/a_p^0&=(I+B_p)^*\mathcal D_p(I+B_p),\\
B_p&=\alpha_h r_p\bar\zeta_p L_p+B'_p,\qquad B'_p=B'_pQ_p,\qquad
\|B'_p\|\ll |\alpha_h|r_p^2.
\end{split} \tag{14}
```

Here $`a_p^0`$ is the entry on $`h_0`$, $`B_p`$ maps positive indices
to $`h_0`$ and kills $`h_0`$, and $`\mathcal D_p`$ fixes $`h_0`$ and
is $`I+O(|\alpha_h|r_p)`$ on the positive indices. The indicated
extra $`|\alpha_h|`$ on each error follows also directly by Taylor
expansion, since the exponential is the identity at zero and
the local score has norm at most $`2r_p`$.

For $`A=\sup_h|\alpha_h|`$, on the stated support we have

```math
\left\|\prod_p\mathcal D_p-I\right\|\ll_K A/R^{1/3},\qquad
  \left\|\sum_p B'_p\right\|\ll_K A/R^{1/3}. \tag{15}
```

Indeed on each pattern of positive indices sum the middle errors
over the active sites, costing
$`O(A\sum_{h>B}Kh\exp(-e^{h-1}/2))`$. For the second estimate sum
over $`h`$, using Cauchy within a block at cost
$`O(A(Kh\sum_{p\in G_h}p^{-2})^{1/2})`$. Both bounds are uniform in
the final stage. The triangular product is the exponential of its
sum because the terms commute and square to zero.

## 3. A small parameter on the input

In addition suppose $`\|F\|_1,\|F\|_\infty\le K'`$ with $`K'`$ fixed.
There exists $`a=a(K)>0`$ such that for $`A\le a`$,

```math
\begin{split}
  \left\langle e^{\sum_h\alpha_h S_h} F,F\right\rangle
&=\exp\!\left(\sum_h
  \big(\alpha_h^2(H_h-H_{h-1})+2\alpha_h C_h\big)\right)
\big(\|F\|^2+O_{K,K'}(A)\big).
\end{split} \tag{16}
```

The bound holds uniformly for arbitrary phases $`\zeta_p`$ of
modulus one, with $`B`$ sufficiently large in terms of the fixed
bounds. We give details because $`L`$ increases at **fixed** $`B`$.


Apply [the ordered product argument](../prime-counts/products.md#2-counting-the-competing-products)
to $`\prod_p(I+\alpha_h r_p\bar\zeta_p L_p)F`$.
For products $`d,d'`$ each of $`k\ge1`$ primes, order them so $`d\ge d'`$.
In the squared norm of the degree $`k`$ term their integrand is
bounded by

```math
O_{K'}(A^{2k}/d)\,|F|\prod_{p\mid d}1_{\{\nu_p(a_p)=-1\}}.
```

Indeed the lowering $`r_p L_p`$ has supremum norm at most one,
and its adjoint has supremum norm at most $`1/\sqrt{p(p-1)}`$
with output on the first shell. The extra product of
$`(1-1/p)^{-1/2}`$ is bounded by the support assumption on $`F`$,
by summing $`Kh\exp(-e^{h-1})`$ as in (15).

When $`m\le\log\log d<m+1`$, at an input point in this support
the number of possible $`d`$ is at most
$`\binom{\lfloor K(m+1)\rfloor}k`$. For each such $`d`$ use (9) of
the ordered product argument to count $`d'`$. Thus at fixed $`m`$
the squared norm contribution after integration is at most

```math
O_{K'}\!\left(
  k e^{-m} A^{2k}\binom{\lfloor K(m+1)\rfloor}k
  \frac{(m+C)^{k-1}}{(k-1)!}\right)
  \ll_{K,K'} k A^2 e^{-m/2}.
```

Here $`C`$ is absolute. For the inequality use $`A^{2k}\le (A/a)^2a^{2k}`$ and the corresponding terms of
$`(1+4a^2)^{K(m+1)}`$ and $`\exp((m+C)/4)`$, with $`a`$ small enough.
Sum first over $`m\ge \max(B,k/K-1)`$ and then sum the square roots
over $`k`$. This gives a change in norm of the input vector of
$`O_{K,K'}(A)`$. Formula (16) follows from (14)–(15), since the
remaining exponential of $`\sum B_p'`$ preserves the support
bound and differs from the identity by $`O_K(A)`$ there.

## 4. Compensating the first row

For a complex variable $`w`$ and output frequency $`\tau`$ define

```math
J_i(w)=\prod_{p\in G_i}
(I-v_i r_p e^{i(\tau-w)\log p} L_p),
  \qquad J_{\le i}(w)=\prod_{B<h\le i}J_h(w).
```

Take $`\sigma`$ in an interval at stage $`i`$ with center $`c_i`$.
If $`|w-c_i|\le d_i`$, then

```math
\|e^{S^{(i)}/2} J_{\le i}(w)F\|^2
  \ll_K e^{W_i+2Z^{(i)}}\|F\|^2. \tag{17}
```

This requires only the support bound through $`i`$. Indeed in (14)
use $`\alpha_h=v_h`$. The right triangular product acts directly
on $`J_{\le i}(w)`$. Since $`B_p L_p=0`$, apart from the error $`B'_p`$
the new local triangular term has coefficient

```math
v_h r_p(e^{i(\tau-c_h)\log p}-e^{i(\tau-w)\log p})
  \ll r_p h^{-3}.
```

Here nested intervals and $`|w-c_i|\le d_i`$ give
$`|w-c_h|\log p\ll h^{-3}`$. Summing these lowering terms on
block $`h`$ in operator norm on the allowed support costs
$`O(h^{-3}\sqrt{Kh(H_h-H_{h-1})})`$ by Cauchy. The sum is bounded,
so exponentiating and using (15) proves (17). The same argument
works through stage $`i-1`$ for these $`w`$.
