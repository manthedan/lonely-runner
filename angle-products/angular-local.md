# Local costs for three rational vectors

[Main results and proof index](README.md)

This chapter treats one prime $`p`$. For a nonzero rational column $`x_i`$ write $`x_i=q_i/z_i`$ with $`z_i>0`$ integral and $`q_i`$ an integral two-vector primitive together with $`z_i`$. Put

```math
e_i=\nu_p(z_i),\qquad t_i=\min_j\nu_p(q_{ij}),\qquad r_i=t_i-e_i.
```

Thus $`e_it_i=0`$. Write $`d_{ij}`$ for the congruence depth of the directions, the valuation of the determinant of $`p^{-t_i}q_i,p^{-t_j}q_j`$. At depth $`h\ge1`$ the directions agree if they define the same point of the projective line modulo $`p^h`$, equivalently $`d_{ij}\ge h`$. Depths can be infinite for equal directions. For triples of distinct directions put

```math
D=\min_{\{i,j,k\}=\{1,2,3\}}(e_k+t_i+t_j+d_{ij}).
```

It is the valuation of the gcd of the three cross products $`z_k\det(q_i,q_j)`$.

## 1. The target comparisons

Use three marginal laws and take their equal-weight mixture. Assume

```math
\begin{split}
&\Pr(t>0)\le1/3,\quad \Pr(e>0)\le2/3,\\
&\Pr(t>0\ \text{or first direction digit }=\ell)\le2/3,\qquad
\Pr(e>0,\ \text{first direction digit }=\ell)\le1/3
\end{split} \tag{1}
```

for every first digit $`\ell`$. For the moment use independent draws, one from each marginal. We will give majorants for $`D`$ which can also be used on dependent triples. The budgets below are written as sums over the three positions, without dividing by three. They use the one-position probabilities

```math
u_i(n)=\Pr(t_i\ge n),\qquad v_i(n)=\Pr(e_i\ge n),\qquad
c_{i,\ell}(h)=\Pr(\text{direction of }i\text{ in cell }\ell\text{ at depth }h).
```

Use one linearly ordered collection of positive integer levels per budget. The budgets at individual levels are

```math
T_n=\sum_i(u_i(n)+u_i(n)^2),\qquad E_n=\sum_i v_i(n),\qquad
A_h=\sum_{i,\ell} c_{i,\ell}(h)^2.
```

The three matching majorants contribute in expectation at most $`.99/3`$ times the respective budgets. In particular the comparisons leave an absolute margin even when the three marginal laws differ.

## 2. A deterministic allocation

Put $`s_n=\sum_i u_i(n)`$ and

```math
\psi(s)=.68-.30s\qquad(0\le s\le 1).
```

Use the following assignments for every triple of distinct directions.

* First take $`\sum_i t_i-\max_i t_i`$, charged to $`T_n`$ by counting at each level one less than the number with $`t_i\ge n`$, with a floor of zero. Take also $`\min_i e_i`$, charged one unit to $`E_n`$ through this minimum.
* Take $`\min_{i<j}d_{ij}`$, charged one unit to $`A_h`$ at each common depth.
* Choose $`k`$ maximizing $`r_k`$, and let $`i,j`$ be the other two positions. The remaining charge is

```math
\min\left(d_{ij}-\min_{a<b}d_{ab},\
  r_k-\max(r_i,r_j)\right).
```

Indeed $`D=\sum t_i+\min_k(d_{ij}-r_k)`$, and the two least directional depths agree. The second argument counts all levels of the two types

```math
\max(t_i,t_j)<n\le t_k,\qquad
e_k<n\le\min(e_i,e_j).
```

Match as many as possible to distinct depths $`h`$ with the directions $`i,j`$ equal there but $`k`$ different. A match of the second type costs one on the $`E_n`$ side only. A match of the first type costs $`1-\psi(s_n)`$ on the $`T_n`$ side and $`\psi(s_n)`$ on the $`A_h`$ side.

In upper bounds we may ignore the matching and use the separate tests at any one level. For scalar charges we need only that the two named directions have a common first digit. For each directional depth $`h`$ the extra charge needs two directions in the same cell and $`k`$ outside it with $`t_k>0`$. Its size is at most $`\psi(s_{t_k})`$, since $`n\le t_k`$. These majorants also make sense for draws of equal directions, at each finite depth.

## 3. The two scalar comparisons

For nonnegative arrays $`(x_\ell,y_\ell,z_\ell)`$ with sums $`x,y,z`$ and $`x_\ell+y_\ell+z_\ell\le c`$, one has

```math
\begin{aligned}
  \sum x_\ell y_\ell&\le c xy/(x+y),\\
  \sum x_\ell(y_\ell+z_\ell)&\le c x(y+z)/(x+y+z),\\
  \sum (x_\ell y_\ell+y_\ell z_\ell+z_\ell x_\ell)
  &\le c (xy+yz+zx)/(x+y+z).
\end{aligned} \tag{2}
```

Use zero at a vanishing denominator. The first estimate follows from the concavity and homogeneity of $`xy/(x+y)`$, also immediate by subtracting $`(x-y)^2/(4(x+y))`$ from $`(x+y)/4`$. The second follows by grouping and the third by writing the quotient as half the sum less half the sum of squares divided by the sum.

At a $`T_n`$ level put $`a\le b\le c`$ equal to the ordered $`u_i(n)`$, let $`s=a+b+c\le1`$ and put $`A=1-a,B=1-b,C=1-c`$. Let $`A_\ell,B_\ell,C_\ell`$ count the corresponding probabilities with $`t_i<n`$ split by first direction digit. By (1) their sum at each digit is at most $`2-s`$, since $`t_i\ge n`$ or membership in that digit implies $`t_i>0`$ or membership in that digit. The base charge has expectation $`ab+bc+ca-abc`$. For the extra charge divided by $`1-\psi(s)`$ use

```math
a\sum_{\ell}(A_\ell B_\ell+B_\ell C_\ell+C_\ell A_\ell)
  +(b-a)\sum_\ell A_\ell(B_\ell+C_\ell)+(c-b)\sum_\ell A_\ell B_\ell.
```

Indeed these are exactly the coefficients $`a,b,c`$ at the respective opposite pairs. Applying (2) gives

```math
ab+bc+ca-abc+
  (1-\psi(s))(2-s)
  \left(\frac{a(AB+BC+CA)+(b-a)A(B+C)}{3-s}
  +\frac{(c-b)AB}{A+B}\right)
  \le \frac{.99}3(s+a^2+b^2+c^2). \tag{3}
```

At an $`E_n`$ level put $`a\le b\le c`$ equal to the ordered $`v_i(n)`$ and $`s=a+b+c\le2`$. Split these by first digit, so their sum at a digit is at most one. The base charge has expectation $`abc`$. The extra coefficients are $`1-a,1-b,1-c`$ on the respective opposite pairs. In particular for $`s\le1/2`$ the charge is at most $`ab+bc+ca-2abc\le s^2/3`$. For $`s\ge1/2`$ apply (2) as above to obtain

```math
abc+\frac{(1-c)(ab+bc+ca)+(c-b)c(a+b)}s+
  \frac{(b-a)bc}{b+c}
  \le \frac{.99}3 s. \tag{4}
```

## 4. Directional comparison

At an $`A_h`$ level, consider one cell $`\ell`$. Let $`a\ge b\ge c`$ be its three ordered probabilities. The base charge for that cell is at most $`abc`$. The three parts of the extra charge are bounded in sum by

```math
ab\sum_k\mathbb E\left[1_{\{t_k>0,\ k\ \text{outside }\ell\}}
  \psi(s_{t_k})\right].
```

The measures in this sum have total mass at most $`u=\min(1,2-a-b-c)`$ by (1). Also for each $`r`$ the total mass at $`s_{t_k}\le r`$ is at most $`r`$, by the definition of $`s_n`$ as a tail sum. Since $`\psi`$ is decreasing and positive the expression is bounded by $`ab\int_0^u\psi(s)\,ds`$. We have

```math
ab(c+.68u-.15u^2)\le\frac{.99}3(a^2+b^2+c^2). \tag{5}
```

Indeed at fixed sum $`a+b`$ and fixed $`c`$ it suffices to set $`a=b`$, and for $`2a+c\le1`$ the ratio on the two sides is nondecreasing in $`a`$ at fixed $`c`$. Summing (5) proves the desired comparison.

## 5. Exact checks

[The check](check_angular.py) proves the numerical inequalities (3)–(5) by Bernstein coefficients. It clears positive denominators in (3) and (4) and uses

```math
a=sx/3,\qquad b=a+(s-3a)y/2,\qquad c=s-a-b,
  \qquad 0\le x,y\le1.
```

Take $`s`$ on $`[0,1]`$ and $`[1/2,2]`$ respectively. In (5) at $`b=a`$ take $`s=2a+c\in[1,2]`$ and $`c=sv/3`$ with $`0\le v\le1`$. These substitutions cover the required ranges. The polynomial differences have degree at most $`7,6,5`$ respectively in each variable by inspection of the displayed formulas after clearing. The script obtains the Bernstein coefficients by inversion on the corresponding equally spaced grids. Nonnegative coefficients certify the inequality on the box. Bisection, where used, takes the successive adjacent averages of each coefficient row, with a common power of two removed or added without changing signs. Three boxes for (3), one for (4) and three for (5) suffice.
