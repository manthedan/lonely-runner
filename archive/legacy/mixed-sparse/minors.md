# Rank at two places

[Main results and proof index](README.md)

Here is the extension of [the two-matrix determinant](../dense-endpoint/minors.md) used in the sparse comparison. Put $`R=ls`$ with integers $`l\ge s\ge1`$, $`l+s=7`$. Let $`B,C`$ be $`R`$ by $`R`$ integer matrices of ranks $`l,s`$ respectively, over the rationals. Assume all entries are nonzero with magnitudes $`X^{p+o(1)}`$ and $`X^{q+o(1)}`$ respectively, and the entrywise product $`B\odot C`$ is nonsingular. Suppose there are units $`y_i,z_j`$ at a positive integer modulus $`M`$ with

```math
y_i B_{ij}\equiv C_{ij} z_j\bmod M.
```

Suppose also that either $`L=1`$, or $`L\to\infty`$ and there are positive reals $`y'_i,z'_j`$ with

```math
y'_i B_{ij}/(C_{ij} z'_j)=1+O(1/L).
```

Then

```math
(ML)^{s(l-1)}\le X^{(p+q)R+o(1)}. \tag{1}
```

In fact the determinant is divisible by $`M^{s(l-1)}`$ by [prime-power reduction](../dense-endpoint/minors.md#2-prime-powers). For $`L=1`$ use the direct upper bound. Otherwise put

```math
A_{ij}=X^{-q}y'_i B_{ij}/z'_j,\qquad H_{ij}=X^{-q}C_{ij}.
```

These matrices have norms at most $`X^{o(1)}`$ and differ in norm by at most $`X^{o(1)}/L`$. Their entrywise determinant differs from that of $`B\odot C`$ by a factor of magnitude $`X^{-(p+q)R+o(1)}`$, since all ratios $`y'_i/z'_j`$ have exponent $`q-p+o(1)`$.

Write their positive singular values in decreasing order as $`a_i`$ and $`b_j`$, $`i\le l`$, $`j\le s`$. We have $`a_i\le X^{o(1)}/L`$ for $`i>s`$ by approximation by $`H`$. Take orthonormal bases $`U,V`$ of the column and row spaces of $`A`$ and take $`P,Q`$ the left and right singular frames of $`H`$ in order. As in [the tensor factorization](../dense-endpoint/minors.md#1-integral-factorizations), the absolute determinant of $`A\odot H`$ equals

```math
|\det(U\star P)|\,|\det(V\star Q)|
  \left(\prod_{i=1}^l a_i\right)^s
  \left(\prod_{j=1}^s b_j\right)^l,
```

where the columns of $`U\star P`$ are $`U_i\odot P_j`$ and similarly for the second factor. The absolute determinants are invariant under orthogonal changes of $`U`$ and $`V`$.

Put $`e_j=\min(1,X^{o(1)}/(Lb_j))`$, using the same numerator for all $`j`$ to bound $`L\|A-H\|`$. Then $`e_j`$ is nondecreasing. The distance of $`P_j`$ to the column space of $`A`$ is at most $`e_j`$ since $`H Q_j=b_j P_j`$. We can arrange

```math
\|U_j-P_j\|\ll e_j\qquad(j\le s).
```

For the initial segment with $`e_j`$ sufficiently small, apply Gram–Schmidt to the projections of $`P_j`$ onto the column space of $`A`$. At each step the projected vector differs from $`P_j`$ by at most $`e_j`$, and subtracting components on previous vectors costs $`O(e_j)`$ by induction and orthogonality of the $`P_i`$. The remaining vectors can be completed arbitrarily. The analogous estimate holds for $`V_j,Q_j`$.

In $`U\star P`$ replace each column $`(i,j)`$ with $`i<j\le s`$ by its difference from column $`(j,i)`$. Its norm is now $`O(e_j)`$. Apply the same operations to $`V\star Q`$. These replacements save the factor $`\prod_j e_j^{2(j-1)}`$ up to a constant. As $`2(j-1)\le l`$, we have

```math
b_j^l e_j^{2(j-1)}
  \le X^{o(1)}L^{-2(j-1)}.
```

Including the $`l-s`$ small singular values of $`A`$ now saves the exponent $`s(l-s)+s(s-1)=s(l-1)`$ of $`L`$, giving (1).

In particular if $`p,q\le1`$ and $`ML\ge X^{2.70}`$ no such block exists, since $`2l/(l-1)\le8/3`$. Interchanging matrices is permitted by inverting the units and the positive real keys.
