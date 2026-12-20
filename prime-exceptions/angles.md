# Summing the intervals

[Exponential moments](moments.md) · [Theorems](README.md)

## 1. A bound for the adjoint row

Work on one retained piece of [the projection decomposition](blocks.md),
using (17), (18) and the modifications of
[the preceding chapter](moments.md#3-restrictions-on-each-side).
Cauchy–Schwarz over $`j`$ bounds the modified pairing in absolute
value by

```math
\|F_R\|
  \left(\sum_j\sum_{T\text{ satisfying (17)}}
  \left\| D_jP_T(c_j)P_T(\tau)F_{L,T}\right\|^2\right)^{1/2}. \tag{19}
```

Indeed the first column has entries $`C F_j`$ with total squared norm
at most $`\|F_R\|^2`$. The adjoint of each transferred right restriction
acts on the left vector as shown. There is no real frequency projection
on the transferred side for interval $`j`$.

For fixed $`T,\tau`$ and $`j`$ put

```math
t_p=\frac{1+\cos((\tau-c_j)\log p)}2.
```

The squared entries of the two-dimensional change of basis from the
directions (10) and their orthogonal complements at $`\tau,c_j`$ are
$`t_p`$ on the diagonal and $`1-t_p`$ off the diagonal. Bound the squared
operator norm of $`P_T(c_j)P_T(\tau)`$ on the orientation coordinates
by its squared Hilbert–Schmidt norm there. This gives the sum over
subsets $`U,V\subseteq T`$ with $`|U|,|V|\le\delta L`$ of

```math
\prod_{p\in U\triangle V}(1-t_p)
\prod_{p\in T\setminus(U\triangle V)} t_p.
```

Each such product is at most
$`\delta^{-2\delta L}\prod_{p\in T}(t_p+\delta)`$, including when
some $`t_p`$ vanish. The number of choices for each of $`U,V`$ is at
most $`\delta^{-\delta L}(1+\delta)^{3L}`$. Thus, using the lower
bound in (17),

```math
\begin{split}
\|P_T(c_j)P_T(\tau)\|^2
&\le \exp\big(-2(\log 2)H_b+O(\delta\log(2/\delta))L\big)
\prod_{p\in T}u_p,\\
u_p &= 1+\cos((\tau-c_j)\log p)+2\delta.
\end{split} \tag{20}
```

All absolute constants here and below in the coefficient of
$`\delta\log(2/\delta)`$ are independent of the bands, the piece and
the hypotheses of Theorem 2.


## 2. The common cosine sum

Use (20) on the vector $`D_j F_{L,T}`$, since the good-prime operators
commute with the orientation projections and with $`\tau`$.
Bound $`D_j`$ by $`\exp(S(c_j)-2H_g+\delta L)`$ in the positive operator
order, and include all $`T`$ in the resulting upper bound. Apply (16)
with $`t=1`$ and the weights from (20), which are positive and at most
five.

For each $`j`$ and with $`F_L`$ restricted to any subinterval $`I'`$ of
$`I_L`$, the inner sum in (19) is therefore at most

```math
e^{-H_g-2(\log 2)H_b+
  (\epsilon_\eta+O(\delta\log(2/\delta)))L+O(1)}
  \sup_{\tau\in I'} e^{2 C_{G\cup B}(\tau-c_j)}
\ \|1_{I'} F_L\|^2. \tag{21}
```

In fact (14) gives the exponent $`2C_G`$ and (15) gives $`2C_B+4\delta H_b`$.
The two cosine sums enter with the same coefficient.

In the full sum of squares we may first sum over $`j`$ and **then**
take the supremum over $`\tau\in I_L`$. To see this, partition $`I_L`$
into arbitrarily small subintervals, using (21) within each one.
Subintervals contribute orthogonally since all the operations on the
left in (19) commute with real frequency projections. For fixed $`x`$
the sum is finite and the cosine functions continuous, so the sum of
the local suprema differs from the local supremum of the sum by a
quantity tending uniformly to zero with the mesh.

By [joint integration, (24)](../prime-levels/separation.md#3-joint-integration),

```math
\sup_{\tau\in I_L}\sum_j e^{2 C_{G\cup B}(\tau-c_j)}
  \ll_{I_L,I_R} (1+L)/r. \tag{22}
```

Indeed the arguments stay in a compact interval separated from zero,
have spacing at least $`r/2`$, and the derivative of the exponent is
$`O(\log x)`$. Integrate over disjoint intervals of radius $`r/5`$ to
obtain (22).

Since $`\log(1/r)=L+2\log L`$, (8) bounds the logarithm of the
resulting coefficient of $`\|F_L\|^2`$ by

```math
(-\nu/2+\epsilon_\eta+O(\delta\log(2/\delta)))L
  +O_{I_L,I_R}(\log L).
```

Choose $`\delta`$ sufficiently small in terms of $`\nu`$ and then
$`\eta`$ as above. This tends to minus infinity, uniformly over the
retained pieces. Returning to (19) and including the preceding norm
costs gives $`o(1)\|F_L\|\|F_R\|`$ on each piece. Sum by Cauchy–Schwarz
over the orthogonal pieces, and then include the $`o(1)`$ omissions
from [the choice of block](blocks.md#1-lower-valuations-and-the-choice-of-block).
This proves (5).
