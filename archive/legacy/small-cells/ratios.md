# Counting reduced ratios

[Theorem](README.md) · [Lifted contacts](contacts.md) · [Harmonic estimate](estimate.md)

In the notation of [the theorem](README.md#1-the-result) put $`L_{\min}=\min L_i`$. Choose once and for all

```math
0<a<\min(\epsilon/100,1/1000).
```

## 1. Incidences between cells

Let $`Z`$ be $`M`$ points in $`\mathbb T^2`$ with a bounded number in each box of sides $`1/L_i`$. Use $`U\ge2`$ with $`L_{\min}\ge U^3`$. Count ordered choices

```math
z,z'\in Z,\quad m,n\asymp U,\quad (m,n)=1,\quad
\|L(mz-nz')\|\le C_0 U.
```

Call the count $`E_U`$. For $`\alpha=1/200`$ we claim

```math
M\le U^{2+\alpha}
  \quad\Longrightarrow\quad E_U\ll M U^{3-\alpha}. \tag{2}
```

All comparison constants are fixed. We may take $`U`$ sufficiently large. Pairs $`z,z'`$ with at most $`U^{3-\alpha}/M`$ choices suffice by summing. For a pair with more choices use real lifts and take the vectors $`(m,n,k_1,k_2)`$ where $`k`$ is the nearest integer vector to $`mz-nz'`$. These have rank at least two since the primitive pairs are distinct. At rank at least three project to $`(m,n,k_i)`$ with rank three. The count is $`O(U^3/L_i)`$ by the volume bound, which is too small since the threshold is at least $`U^{1-2\alpha}`$.

Here and below we use the elementary bound by a constant times volume divided by lattice determinant when the points in a symmetric convex body centered at zero span the space. Indeed triangulate their convex hull using all its points, and bound each simplex volume below by the lattice determinant divided by the dimension factorial. Each projected vector in the preceding count lifts uniquely because $`U/L_{\min}`$ tends to zero.

At rank two write $`k=m z_0-n z'_0`$ for rational vectors $`z_0,z'_0`$. Their classes generate a group of order $`q`$, the index of the kernel of this map modulo one on $`\mathbb Z^2`$. This group is cyclic since the kernel contains a primitive vector. Put $`\Delta_i=L_i(z_i-z_{0i})`$, and similarly $`\Delta'`$, using the indicated lifts. In a dyadic band $`R\asymp 1+|\Delta|+|\Delta'|`$ we have

```math
m\Delta-n\Delta'=O(U),\qquad
1+|\Delta|\asymp 1+|\Delta'|\asymp R.
```

The region of possible $`(m,n)`$ has area $`O(U^2/R)`$ by using one coordinate attaining the largest absolute error, or the whole box when $`R`$ is bounded. Since the pairs span, their number is $`O(U^2/(qR))`$. Hence

```math
qR\ll B,\qquad B=M U^{-1+\alpha}\le U^{1+2\alpha}.
```

For fixed $`z,R`$ there is at most one possible $`z_0`$ by spacing $`\gg R^2/B^2`$ between distinct candidates in some coordinate and $`R/L_{\min}=o(R^2/B^2)`$. Let its order be $`d`$. For $`q`$ divisible by $`d`$ there are $`\ll U^{o(1)}q^2/d`$ possibilities for $`z'_0`$ modulo one. Indeed a generator $`y`$ satisfies $`z_0=(q/d)b y`$ for some unit $`b\bmod d`$. In the $`q`$-torsion grid this gives at most $`d(q/d)^2`$ choices for $`y`$. Divide by $`\varphi(q)`$ generators per group and count at most $`q`$ choices of $`z'_0`$ in it. The same bound holds at $`d=1`$. For each choice of $`z'_0`$, there are $`O(R)`$ possible $`z'`$ since $`\Delta'`$ lies in a bounded neighborhood of the segment of bounded multiples of $`\Delta`$. The nearby lifts are unique for large $`U`$.

The row at $`z`$ therefore costs at most

```math
U^{2+o(1)}\sum_{\substack{q\ll B/R\\d\mid q}}
  \frac{q^2}{d}\, R\,\frac1{qR}
  \ll U^{2+o(1)}\frac{B^2}{R^2d^2}.
```

There are $`O(\min(M,J^3 R^2))`$ possible $`z`$ at orders $`d\asymp J`$. Sum over dyadic $`J`$ by

```math
\sum_J\frac{\min(M,J^3 R^2)}{J^2}
  \ll M^{1/3} R^{4/3}
```

and then over dyadic $`R`$. The total from these pairs is at most $`U^{2+o(1)}B^2 M^{1/3}=U^{2\alpha+o(1)} M^{7/3}`$, sufficient for (2) by the choice of $`\alpha`$.

## 2. Two absolute estimates

On cells of the grid in Theorem 1 use nonnegative heights $`A_z`$ with $`\sum_z A_z^2\ll1`$. Cells may be enlarged by constant factors. At $`v`$ write $`G(v)`$ for the sum of these heights over cells containing $`v`$. We need two estimates.

1. For $`h\le H^{5a}`$ and $`\max A_z\le H^{-\xi}`$, there is $`c_0>0`$ with

```math
\Pr\bigg\{\sum_{m\asymp h} G(mv)>H^{-c_0}\bigg\}
  \ll(h/N)H^{-c_0}. \tag{3}
```

2. For $`h\le H^{1+o(1)}`$ and at most $`O(H^{2\xi})`$ nonzero heights, with $`\xi<a/4`$, for any fixed $`0<b<a`$ we have

```math
\Pr\bigg\{\sum_{m\asymp h} G(mv)>H^b\bigg\}
  \ll(h/N)H^{-b}. \tag{4}
```

Use positive integers in both sums. For uniform Haar measure on the torus, if there are $`\ell`$ or more indices in a set of $`M`$ cells, consider pairs with $`U\asymp h/(m,n)`$. Writing $`m=g r,\ n=g r'`$ with $`g=(m,n)`$, the occupied cells must satisfy the incidence condition with $`r',r`$ in place of $`m,n`$. For each such incidence and each $`g`$ the measure is $`O(1/(N U^2))`$. In each coordinate the branches have at most one compatible pair modulo $`r,r'`$ by coprimality and $`U/L_{\min}=o(1)`$, and each compatible intersection has length $`O(1/(U L_i))`$ in $`g v_i`$. Thus if at least a constant times $`\ell^2`$ ordered pairs are required in a range of dyadic $`U`$, the probability is

```math
\ll \frac h{N\ell^2}\sum_U E_U/U^3. \tag{5}
```

For (3), discard heights below $`H^{-2}`$, at negligible cost pointwise. For some dyadic amplitude $`A`$ we require $`\ell=H^{-2c_0}/A`$ hits in $`M\ll A^{-2}`$ cells. Keep $`U\gg\ell H^{-c_0}`$, since for each fixed $`m`$ there are only $`\lesssim\ell H^{-c_0}`$ choices for all omitted $`n`$, by listing divisors of $`m`$. Here $`U\gg H^{\xi-3c_0}`$ and $`M\ll U^2 H^{6c_0}`$. Taking $`c_0<\min(\xi\alpha/100,1/100)`$ gives (2), since $`U\ll H^{5a}`$. Substitute in (5). The sum after dividing by $`\ell^2`$ is $`\lesssim H^{4c_0-\alpha(\xi-3c_0)}`$, leaving room for the dyadic amplitudes.

For (4) we may first suppose $`\max A_z\le1`$ by scaling and absorbing a constant in the next lower threshold. Use $`\ell=H^{b/2}/A`$, keep $`U\gg H^{b/3}/A`$ by the same divisor count and use $`M\ll\min(H^{2\xi},A^{-2})`$. For $`U\le H^{5a}`$ use (2). For $`U>H^{5a}`$ even $`E_U\ll M^2 U^2`$ gives (2). The extra power in (2) absorbs all logarithmic losses in (5) since $`M/\ell^2\ll H^{-b}`$ and $`U\gg H^{b/3}`$.

Both estimates apply to $`v=st`$ as well. Add independent uniform noise of radius $`1/(H L_i)`$ to one coordinate $`i`$ for which the other coordinate $`k`$ satisfies $`|s_k|L_k\asymp NH`$. Conditional on the other coordinate, the unperturbed one is uniform on $`|s_k|`$ equally spaced points. Thus the perturbed law has bounded density, and at $`h\le H`$ all contacts persist on enlarged cells. For $`H<h\le H^{1+o(1)}`$ use radius $`1/(hL_i)`$, costing a subpower in density which is absorbed by the slack in (4).

## 3. Choice of the heights

For our $`F`$, the sum over cells of the squared suprema of $`F`$ and its first scaled derivatives is bounded, also on fixed enlargements. Apply the interval Sobolev inequality in both coordinates and Parseval on the torus. The scaled derivatives multiply the coefficients by bounded factors, and the unscaled integral of each square is $`O(1/N)`$. In particular $`\chi`$ uses $`O(H^{2\xi})`$ cells by the definition in [Theorem 1](README.md#1-the-result).

For $`F_-`$ take its supremum per cell, bounded by $`H^{-\xi}`$, in (3). For the scaled derivatives of $`F_+`$ take the bounds just proved on enlarged cells of $`\chi`$, using also the scaled derivative bounds on the partition and bounded overlap. These are supported on $`O(H^{2\xi})`$ cells as required in (4).
