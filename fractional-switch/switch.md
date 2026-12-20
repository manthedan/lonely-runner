# Simultaneous hits using a fractional displacement

[Main results and proof index](README.md)

Use the [paired extensions satisfying (11)](state.md#4-new-congruences). The two records have exactly the same predicted rough divisor $`B`$. Their coefficients $`b_i,b_j`$ need not coincide.

## 1. The new numerator vector

Take positive displacements

```math
J'=\frac{S D L_i L_j r}{B},\qquad
\lambda W/4<J'<\lambda W/2, \tag{13}
```

where $`r`$ is a prime not dividing the labels $`x,y,z_i,z_j`$. By the geometric mean of the two last scale bounds on $`W B/(S D L^2)`$ from (6) for $`i,j`$,

```math
W B/(S D L_i L_j)\ge N^{3\delta/4}.
```

By the prime number theorem on this fixed ratio interval we have $`\gg W B/(S D L_i L_j\log N)`$ choices. Here and below constants may depend on the fixed exponents. In particular $`r>N^{\epsilon_0}`$.

Put $`U'=D L_i L_j r`$. First realize the **integer** displacement $`S U'`$ by taking

```math
\bar l\equiv U'l_0\bmod g,\qquad
\bar n_x=P S U'+X\bar l,\qquad
\bar n_y=Q S U'+Y\bar l.
```

Both third numerators $`\bar n_{z_i}=-(a_i\bar n_x+b_i\bar n_y)/c_i`$ and its counterpart at $`j`$ are integral. Indeed put

```math
A_i=a_i P+b_i Q,\qquad D_i=a_i X+b_i Y.
```

Then $`D_i g=-c_i z_i`$. For an original input with $`J=S U`$ the numerator condition yields

```math
c_i\mid U(A_i S+D_i l_0).
```

Since $`m_i=D L_i`$ is the entire part of $`c_{*,i}`$ supported above $`N^{\epsilon_0}`$ and $`(U,x)=1`$, we have $`(U,c_i/m_i)=1`$. Thus $`c_i/m_i\mid A_i S+D_i l_0`$. Now $`m_i\mid U'`$ and similarly $`m_j\mid U'`$. This proves both claims.

Choose $`\bar l`$ in the specified class modulo $`g`$ so that $`B\mid \bar n_x`$. This is possible and unique modulo $`gB`$ since $`(B,x)=1`$ and a step $`g`$ changes $`\bar n_x`$ by $`x`$. Every prime dividing $`B`$ divides $`b_i,b_j`$ but neither $`c_i`$ nor $`c_j`$. Indeed a common prime factor of $`b_i,c_i`$ divides $`x`$ by primitivity, and likewise for $`j`$. We obtain integers

```math
n'_x=\bar n_x/B,\qquad n'_{z_i}=\bar n_{z_i}/B,\qquad
n'_{z_j}=\bar n_{z_j}/B.
```

We use $`n'_y=\bar n_y/B`$ only as a rational number. Changing the chosen $`\bar l`$ by $`gB`$ adds the respective labels to the four numerators.

## 2. The hits and the extra prime factors

Keep the same $`v`$ and define the new time $`t'`$ by

```math
N(x t'-n'_x)=(J'/W)v.
```

This is well defined modulo one. The linear error formulas from (4) still hold with the formal rational $`n'_y`$. Thus both extensions pass the original error tests at the new time, since $`J'`$ is smaller than the absolute displacement in either input. We have three actual hits at $`x,z_i,z_j`$, with

```math
\begin{aligned}
  c_i(x n'_{z_i}-z_i n'_x)&=-b_i g J',\\
  c_j(x n'_{z_j}-z_j n'_x)&=-b_j g J',\\
  c_i c_j(z_i n'_{z_j}-z_j n'_{z_i})&=\Delta g J'.
\end{aligned} \tag{14}
```

These follow by substitution. The determinants are nonzero by (11), so the new centers are distinct, also modulo one for large $`N`$.

As in [the surplus estimate](../prime-gap/surplus.md#2-the-inherited-primes), at least $`h-3H^{9/10}`$ primes from $`\mathcal Q`$ divide $`S`$ and are coprime to $`z_i z_j c_i c_j`$. Indeed this follows from (8) at the two inputs, since $`\omega(S)=\omega(J)`$ in each. All of these primes divide $`D'_{z_i z_j}`$ by (14), because $`B`$ has no factors in $`\mathcal Q`$. The $`M_{ij}`$ additional primes counted in (11) do not divide $`S`$ and also divide that displacement. Thus

```math
\omega(D'_{z_i z_j})\ge 7h/5 \tag{15}
```

on every output for large $`N`$.

## 3. Rank and the assigned weights

For each $`V\in\mathcal V_i(s)`$ the input has $`U=D L_i V`$. At the first two labels the numerator vectors $`(\bar n_x,\bar n_y)`$ and $`(n_x,n_y)`$ are calculated from the corresponding integer displacements with the same $`l_0`$. As $`V U'=L_j r U`$, their difference after these multiplications is an integral multiple of $`(x,y)`$ given by

```math
V(\bar n_x,\bar n_y)-L_j r(n_x,n_y)=k(x,y).
```

Indeed $`V\bar l-L_j r l`$ is a multiple of $`g`$, giving its quotient $`k`$. Apply the relation at $`i`$ to obtain the same identity at $`z_i`$. In particular

```math
B V n'_w\equiv L_j r n_w\pmod w
  \qquad(w=x,z_i). \tag{16}
```

By (6), (11) and the exclusions on $`r`$, the multipliers in both congruences are units modulo the respective labels. Their ranks are therefore unchanged and at most $`K`$.

At each output assign the weight $`w_i(s)w_j(s)/B`$, adding all contributions. The new time element is $`N^2\,dt'=(J'/W)\,dv/(g W)`$ from the defining equation. Summing over $`r`$ gives

```math
N^2\sum_r dt'\gg
  \frac{B}{L_i L_j}\,d\sigma.
```

All changes of continuous variables have constant nonzero derivative for fixed discrete data. We may ignore null sets. By (12) we have

```math
\int\sum_{\mathrm{outputs}}
  \frac{w_i w_j}{B} M_{ij}\,dt'
  \gg h/J_{\mathrm{list}}. \tag{17}
```
