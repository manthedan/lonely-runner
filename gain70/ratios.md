# A discount depending on the ratio of the speeds

[Statement and proof map](README.md)

Continue with Section 1 of [the high-speed calculation](high.md). The position of an integer $`u`$ after normalization is $`x=u/N`$. For two positive positions $`x,x'`$ put

```math
X=\max(x,x'),\qquad t=\min(x,x')/X.
```

Use the largest discount in this table for which **both** conditions hold, taking zero if none do.

```math
\begin{array}{c|rc}
  \Delta_*(x,x') &\text{ratio condition}&\text{size condition}\\ \hline
  0.013&t<0.30 &X\ge48\\
  0.028&t<0.25 &X\ge48\\
  0.041&t<0.11 &X\ge48\\
  0.050&t<0.095&X\ge128
\end{array}
```


## 1. Pointwise estimates

For the main symmetric kernel use $`y=X/g,v=ty`$, where $`g`$ is the gcd. Then

```math
\begin{aligned}
  K(v,y)+\Delta_*(x,x')&\le1.0004,\\
  K(v,y)+\Delta_*(x,x')&\le0.57
  &&\text{if }y\le0.74\text{ or }y\ge128,\\
  K(v,y)&\le0.742 &&\text{if }y\ge2.
\end{aligned} \tag{R1}
```

If $`g=1`$ and both positions are high, so $`v>4/3`$, we also have

```math
K(v,y)+\Delta_*(x,x')\le0.57\qquad\text{for }y\ge16. \tag{R2}
```


The main test in [profiles.cpp](profiles.cpp), mode 3, follows Section 9 of gain55.md, replacing the two restrictions $`y\le2/3`$ and $`y\ge1.9`$ on symmetric costs by $`y\le0.74`$ and $`y\ge2`$, with caps $`0.57,0.742`$. Its tail calculation for $`K\le0.627`$ is unchanged. For $`0<v\le y\le2`$ mode 5 adds the four ratio lines. In the order of the table, regardless of $`X`$, it verifies

```math
K(v,y)\le0.9874,\ 0.9724,\ 0.9594,\ 0.9504
```

respectively when $`t`$ is at most the indicated threshold. It also verifies $`K(v,y)\le0.52`$ if $`y\le0.74`$ and $`t\le0.30`$. Together with $`K\le1.0004`$ from (6), this handles the first and third lines of (R1) and its small-$`y`$ case.

For (R2) below $`48`$ use (H1). At $`y\ge48`$ use the integral comparison of (H1) again. In the same order of the four ratio ranges, [profiles.py](profiles.py) bounds the corresponding integral means by

```math
0.528,\quad0.525,\quad0.514,\quad0.512.
```

For the first three add at most $`0.87148/64`$, since $`v\ge4/3`$. For the fourth $`y=X\ge128`$ is required and the error is at most $`0.87148/(128\cdot4/3)`$. These bounds prove (R2).

If $`y\ge128`$ and $`v\ge4/3`$, this argument still works for arbitrary $`g`$ as $`X\ge y`$. If $`y\ge128`$ and $`v<4/3`$, use (36),

```math
2K(v,y)\le1+\frac{(4/3)\cdot0.588+1+2.48592}{128}
  <1.04.
```

This completes (R1).

## 2. Averaging over reference positions

For the selected set $`S`$ of [the high-speed calculation](high.md), let $`x_u=u/N`$. Put

```math
\xi=\frac1N\sum_{u\ {\mathrm{high}}}\delta_{x_u},\qquad
\sigma=\frac1N\sum_{u\in S}w_u\delta_{x_u},\qquad
\Xi_{\mathrm{raw}}=\frac1\kappa\iint\Delta_*(x,y)\,d\xi(x)d\xi(y).
```

The measures have masses $`h,s`$, respectively, and $`\sigma\le\xi`$. Put $`\rho=(\xi-\sigma)/(h-s)`$ if $`s<h`$, and use any probability on $`[4/3,\infty)`$ if $`s=h`$. By symmetry and nonnegativity,

```math
\Xi_{\mathrm{raw}}\ge\frac1\kappa\iint\Delta_*(x,y)
\,d\sigma(x)\big(d\sigma(y)+2(h-s)\,d\rho(y)\big).
```


Let $`b_0`$ be a lower bound on $`b=m^2-\lambda m-\mathcal D/\kappa`$. We may replace $`h-s`$ on the right by $`(H-s)_+`$ at a cost at most $`0.1 s(H-h)_+/\kappa`$, since $`\Delta_*\le0.05`$. Choose $`H`$ such that $`b-b_0`$ covers this cost, up to $`o(1)`$, as specified in [Section 2 of the final calculation](entropy.md#2-rectangles-and-the-admissible-interval). Using $`H=0`$ amounts to keeping just the selected pairs, which we do when $`\ell_1>0.16`$.

Take a subsequence with $`s\to s_*>0`$. Put

```math
q_*=\max(s_*,2H-s_*),\qquad u_*=s_*/q_*,\qquad
\mathcal A=u_*\sigma/s+(1-u_*)\rho.
```

The last measure is a probability, and

```math
b+\Xi_{\mathrm{raw}}
  \ge b_0+\frac{q_*}{\kappa}\iint\Delta_*(x,y)\,d\sigma(x)d\mathcal A(y)-o(1).
```

Indeed $`q_*u_*=s_*`$ and $`q_*(1-u_*)=2(H-s_*)_+`$, and changing $`s`$ to $`s_*`$ in the coefficients incurs only $`o(1)`$.

For the density $`W(x)Y_*(x)`$ in [the entropy argument](entropy.md) we seek $`Z>0`$ and a step function $`0<a(x)\le1`$ with finitely many values, satisfying

```math
\int_{4/3}^\infty a(x)^{u_*}\exp(-q_*T\Delta_*(x,y)/\kappa)
W(x)Y_*(x)\,dx \le Z a(y)
  \qquad(y\ge4/3). \tag{R3}
```

The exponent $`u_*`$ ensures that

```math
s\int\log a\,d\mathcal A\le u_*\int\log a\,d\sigma
```

as $`\log a\le0`$. This is why we can use all high positions, even ones outside $`S`$, as references in (R3).

## 3. Upper bounds by positive vectors

Use finitely many consecutive cells $`[b_i,c_i)`$ covering $`[4/3,\infty)`$, indexed in increasing order, with $`c_i`$ infinite for the last cell. Let $`z_i`$ bound the integral of $`W Y_*`$ on the cell. For reference cell $`j`$ and variable cell $`i`$, give a discount from the table with ratio threshold $`r`$ and size threshold $`L`$ if

```math
b_j\ge L,\quad c_i\le r b_j,\qquad\text{or}\qquad
b_i\ge\max(L,c_j/r).
```

In either case the discount holds on the entire product of cells by the strict upper endpoints. Use the largest valid discount, or zero, and denote it by $`d_{ij}`$. Use lower bounds $`q\le q_*`$ and $`0\le u\le u_*`$. For a vector $`v`$ with entries in $`(0,1]`$, define

```math
(A v)_j=\sum_i z_i (1-u(1-v_i)) \exp(-qT d_{ij}/\kappa).
```

Since $`v_i^{u_*}\le v_i^u\le1-u(1-v_i)`$ by concavity, every such vector gives a certificate for (R3) by taking $`a=v_j`$ on cell $`j`$, with $`Z\ge\max_j(A v)_j/v_j`$.

The [program](ratios.py) starts from all ones and performs six iterations. Each time it obtains an upper product vector, takes an upper bound on the maximum ratio, and normalizes the upper product vector by its largest entry, rounding up. All entries stay in $`(0,1]`$. Only the last ratio is needed for the certificate. For efficiency use the total $`\sum_i z_i(1-u(1-v_i))`$ minus the discounts, grouped by successive levels $`d`$. For each level the cells with discount at least $`d`$ form two disjoint end intervals given by the two tests, so two partial sums suffice. The coefficient subtracted is

```math
e^{-qT d'/\kappa}-e^{-qT d/\kappa},
```

with $`d'`$ the preceding level, starting at zero. Each coefficient is rounded down with negative results replaced by zero. The vector entries and the bounds on ratios are stored in units $`10^{-14}`$.

For $`s_*`$ in an interval $`[l,r]`$ with $`l>0`$, use

```math
q=\max(l,H,2H-r),\qquad
u=l/\max(l,2H-l),
```

rounded down. The first bound uses $`\max(s_*,2H-s_*)\ge H`$. The second follows from monotonicity.

When $`H=0`$ we can instead certify only at both endpoints. In this case $`q_*=s_*`$ and $`u_*=1`$. For $`s_*=(1-t)l+tr`$, $`0\le t\le1`$, use the pointwise geometric mean $`a_l^{1-t}a_r^t`$. Hölder's inequality in (R3) then gives $`Z_l^{1-t}Z_r^t\le(1-t)Z_l+tZ_r`$. A certificate at any one $`s_*`$ works unchanged for all larger values by monotonicity of the integrand at fixed $`a`$.
