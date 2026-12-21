# Pairing at a common product

[Main results and proof index](README.md)

Use [Theorem 1](README.md#1-a-bound-using-two-lists). Restrict to records contributing to $`W`$ and merge duplicates. The coefficient $`a`$ is nonzero, since otherwise (1) gives $`b\mid cZ`$, impossible by (2).

## 1. The ratio of two products

Fix $`z,c,G`$, and write $`q=cZ`$. Pair two records over a common $`y`$. Use indices $`1,2`$ for the variables at the two records. They satisfy

```math
a_i X_i+b_i Y=-q,\qquad
a_1 b_2 X_1-a_2 b_1 X_2=(b_1-b_2)q.
```

Fix also the ordered endpoints $`x_1,x_2`$. We claim that the number of such ordered pairs of records with $`b_1\ne b_2`$ is

```math
\lesssim 1+N^{\beta+2\alpha-\mu}. \tag{5}
```

Write

```math
\begin{gathered}
A=(a_1,a_2),\qquad B=(b_1,b_2),\qquad
r_i=a_i/A,\qquad s_i=b_i/B,\\
P=r_1s_2,\qquad Q=r_2s_1,\qquad
A(PX_1-QX_2)=(s_1-s_2)q.
\end{gathered} \tag{6}
```

The common factors $`A,B`$ may be large. But $`(a_i,b_i)\mid q`$, so $`(a_i,b_i)\lesssim1`$ by $`(b_i,q)\lesssim1`$. Together with $`(r_1,r_2)=(s_1,s_2)=1`$ this gives $`(P,Q)\lesssim1`$.

Each value of $`P/Q`$ determines the pair of records up to subpower choices. First recover the signed products up to their common factor and then $`r_i,s_i`$ by factoring them. As $`b_1\ne b_2`$, equation (6) fixes $`A`$. Now $`B`$ divides the fixed nonzero integer $`q+a_1 X_1`$. This gives subpower possibilities for $`B`$ and hence for $`Y`$ and the two records.

## 2. Rational spacing and real width

Take dyadic scales $`K_i\asymp |a_i|`$, $`A_0\asymp A`$ and $`B_0\asymp B`$, with lower endpoints at least one. Restrict also to a fixed $`g=(A,q)`$, possible up to subpower choices by the divisor bound on $`q`$. All possible ratios satisfy

```math
P X_1\equiv Q X_2\pmod{|q|/g},
  \qquad |Q|\lesssim \frac{K_2 H}{A_0 B_0}.
```

Consequently two distinct ratios are separated by

```math
\gtrsim \frac{|q|}{g}
  \frac{A_0^2 B_0^2}{K_2^2 H^2}.
```

Indeed the cross determinant multiplied by $`X_1`$ is divisible by the indicated modulus, and $`(X_1,q)\lesssim1`$.

Besides $`|P/Q|\lesssim K_1/K_2`$ we have a real restriction

```math
\left|\frac P Q-\frac{X_2}{X_1}\right|
  =\frac{|b_1-b_2||q|}{|a_2 b_1|X_1}
  \lesssim\frac{|q|}{K_2 X_1}. \tag{7}
```

Using the smaller of the two widths and $`g\le 2 A_0`$, the number of values in this group is

```math
\lesssim 1+\min\left(\frac{K_1 K_2 H^2}{|q|},
  \frac{K_2 H^2}{X_1}\right).
```

If $`Z\gtrsim N^\mu`$, the first quotient is $`\lesssim N^{\beta+2\alpha-\mu}`$ since $`|q|\asymp_* H Z`$ and $`K_1\lesssim H`$. If $`X_1\gtrsim N^\mu`$, the second quotient gives the same bound. This proves (5), including the cases of small $`Z`$ and unequal coefficient scales.

## 3. The weight estimate

Still at fixed $`z,c,G`$, use $`W_{z,c,G}`$ for the sum of weights, $`n_x,n_y`$ for the numbers of distinct labels $`x,y`$ and $`W_y`$ for the part at each $`y`$. If $`n_y>0`$ then

```math
\frac{W_{z,c,G}^2}{n_y}
  \le \sum_y W_y^2
  \lesssim W_{z,c,G}/H + n_x^2 N^{-1-\rho}.
```

For equal $`b_i`$, given one record there are only subpower many second records since $`a_2 X_2=a_1 X_1\ne0`$. Use the individual weight bound there. For unequal $`b_i`$, use (5) at the $`n_x^2`$ ordered endpoints and the bound $`\lesssim H^{-2}`$ on each product of weights, noting

```math
H^{-2}(1+N^{\beta+2\alpha-\mu})
  \ll N^{-1-\rho}.
```

Thus in all cases

```math
W_{z,c,G}\lesssim n_y/H
  + n_x\sqrt{n_y/N}\, N^{-\rho/2}. \tag{8}
```

The sums of $`n_x,n_y`$ over $`z,c,G`$ are at most $`\lesssim U,\lesssim V`$, respectively, since $`G\mid z`$ has only subpower many possibilities. Sum (8) using $`n_y\le N`$ to obtain (3).
