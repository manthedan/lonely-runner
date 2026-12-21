# A grid estimate for pairs with independent congruences

[Main results and proof index](README.md)

## 1. A fourth moment for different dilations

Let $`B`$ be a set of $`m\ge1`$ distinct integers and $`S_B(x)=\sum_{v\in B} e^{2\pi i v x}`$. Take nonnegative coefficients $`c_h`$ supported on nonzero integers $`|h|\le Y`$. Then

```math
\int_0^1\left(\sum_h c_h |S_B(hx)|^2\right)^2 dx
  \le m^2\left(\sum_h c_h\right)^2+
  O\left(m^3\sqrt{\log(2m)}\,
\max_{1\le j\le Y^2}\sqrt{\tau(j)}\sum_h c_h^2\right),\tag{1}
```

where $`\tau`$ counts positive divisors. No size restriction on the integers in $`B`$ is needed.

Combine opposite signs using $`|S_B(-x)|=|S_B(x)|`$, at cost at most two in the sum of squares. For each positive rational $`\lambda`$ let $`P_\lambda`$ be the number of ordered pairs of distinct points of $`B\times B`$ on a common line of slope $`\lambda`$. For positive $`h,h'`$ the integral of $`|S_B(hx)S_B(h'x)|^2`$ is $`m^2+P_{h/h'}`$, by orthogonality.

We give an elementary count of the lines. For $`2\le r\le m`$, partition the ordered elements of $`B`$ into consecutive blocks of size at most $`\lceil8m/r\rceil`$, filling all but the last. There are at most $`\lceil r/8\rceil`$ blocks. The grid points on a positive-slope line meet at most $`2\lceil r/8\rceil-1\le r/2`$ resulting boxes, by monotonicity in both coordinates. Therefore a line with at least $`r`$ points supplies at least $`r/2`$ consecutive pairs lying in individual boxes. Each such pair determines its line, and at most $`m^2\lceil8m/r\rceil^2`$ pairs lie in common boxes over the whole grid. Thus at most $`O(m^4/r^3)`$ lines have at least $`r`$ points.

Write $`l_L`$ for the number of grid points on a line $`L`$. For a fixed slope the sum of $`l_L`$ is $`m^2`$. Cauchy and the preceding bound summed over dyadic $`r`$ give

```math
\sum_\lambda P_\lambda^2
  \le m^2\sum_{L:l_L\ge2}l_L(l_L-1)^2
  \ll m^6\log(2m),
```

summing over the positive-slope lines only. On the coefficient side put $`C_\lambda=\sum_{h/h'=\lambda}c_h c_{h'}`$. Then

```math
\sum_\lambda C_\lambda^2
  =\sum_{j\le Y^2}\left(\sum_{hh'=j}c_h c_{h'}\right)^2
  \le\max_{1\le j\le Y^2}\tau(j)\left(\sum_h c_h^2\right)^2.
```

The equality follows by cross multiplication. Cauchy on $`\sum_\lambda C_\lambda P_\lambda`$ proves (1).

## 2. A sum over residue classes

Take two lists of at most $`N`$ distinct integers each. Index their classes modulo $`g`$ by $`r,s`$, respectively. Take bands with first class sizes in $`[m,2m)`$ and second class sizes in $`[n,2n)`$, and put

```math
U=N/m,\quad V=N/n,\quad T=\max(U,V).
```

For each such pair of classes retain some coefficient pairs

```math
0<|a|,|b|\le Y,\qquad ar\equiv bs\pmod g.
```

Each retained pair of coefficients applies to all labels of these classes. Write $`F(k)`$ for the number of resulting tuples $`(v,w,a,b)`$ with

```math
av-bw=kg.
```

Suppose each class pair has at most $`L`$ coefficient pairs, and at fixed $`r,a`$ there are at most $`V J`$ possibilities for $`(s,b)`$. At fixed $`s,b`$ assume similarly at most $`U J`$ possibilities for $`(r,a)`$. If $`L\le J\min(m,n)`$, then

```math
\sum_{k\in\mathbb Z}F(k)^2\ll
N^3\sqrt{UV}\,LJ\,\sqrt{\log(2N)}
\max_{1\le j\le Y^2}\sqrt{\tau(j)}.\tag{2}
```

Indeed let $`B_r,C_s`$ be the two sets of integer labels in the respective classes, and sum below over all retained $`(r,s,a,b)`$. By orthogonality the left side is

```math
\int_0^1\left|\sum S_{B_r}(ax)\overline{S_{C_s}(bx)}\right|^2 dx.
```

By Cauchy on the indices and then in $`x`$, this is at most the geometric mean of

```math
\int_0^1\left(\sum |S_{B_r}(ax)|^2\right)^2 dx
```

and its second-side analogue. For the former use Cauchy over at most $`U`$ classes. In each apply (1) with $`c_a`$ the number of occurrences at that $`r`$. We have $`\sum c_a\le V L`$ and $`\sum c_a^2\le V^2 L J`$. The condition $`L\le mJ`$ allows the first term of (1) to be absorbed in the upper bound

```math
O\left(m^3 V^2 LJ\,\sqrt{\log(2N)}
\max_{1\le j\le Y^2}\sqrt{\tau(j)}\right).
```

Thus the first integral costs at most $`U^2`$ times this bound. Using the reverse estimate on the other side proves (2).

## 3. Two independent solutions

Let $`1\le K=N^{o(1)}`$, $`\xi>0`$ fixed, $`Y=KN`$, and write $`d_r=g/\gcd(g,r)`$, $`m_r=|B_r|`$, and similarly on the second side. Suppose

```math
d_r>N^{2+\xi}/m_r,\qquad d_s>N^{2+\xi}/|C_s|.
```

Keep the class pairs admitting two independent coefficient vectors in the box, using all their solutions. At these pairs,

```math
\sum_k F(k)^2\le N^{4-\xi+o(1)}.\tag{3}
```

For a given class pair the coefficient vectors lie in the lattice $`ar\equiv bs\bmod g`$. Any two have determinant divisible by $`D=\operatorname{lcm}(d_r,d_s)`$ on eliminating $`a`$ and $`b`$. Let $`l`$ be the length of a shortest nonzero lattice vector. Parallel lines in this direction meeting the lattice are separated by at least $`D/l`$, and points on one line by at least $`l`$. Thus the box has $`O((1+Yl/D)(1+Y/l))`$ lattice points. Since there are two independent solutions, $`l\ll Y`$ and $`D\ll Yl`$, giving $`O(Y^2/D)`$ points. Both orders exceed $`2Y`$ for large $`N`$, so at fixed $`r,s,a`$ at most one $`b`$ occurs and conversely.

Hence in a pair of size bands we may take $`J=1`$ and $`L\ll K^2 N^{1-\xi}/T`$. This uses $`\max(d_r,d_s)>N^{1+\xi}T/2`$. In particular $`L\le\min(m,n)`$ for large $`N`$. By (2), $`\sqrt{UV}\le T`$ and the divisor bound we get (3) within the bands. Cauchy over the logarithmically many bands on each side proves (3) in total.
