# Approximating a common eigenvector

[Overview](README.md) · [Pair bound](pairs.md)

## 1. Height and separation

Fix $`r\ge2`$ and a place $`v`$ of $`\mathbb Q`$. Work in a completed algebraic closure of $`\mathbb Q_v`$ with $`|p|_p=p^{-1}`$. For a rational number in lowest terms use the larger of the numerator and denominator in absolute value as its height. For algebraic numbers use

```math
H(z)=\prod_w\max(1,|z|_w)^{[F_w:\mathbb Q_{w_0}]/[F:\mathbb Q]}
```

over a number field $`F`$ containing $`z`$, with $`w_0`$ below $`w`$. This is independent of the field, invariant on conjugates and under inversion by the product formula, submultiplicative and satisfies $`H(x+y)\le2H(x)H(y)`$. Nonzero $`z`$ of degree at most $`D`$ has $`|z|_v\ge H(z)^{-D}`$. Distinct numbers of degree $`\le D`$ and height $`\le T`$ thus have separation $`\ge(2T)^{-O_D(1)}`$ at every place. There are only finitely many numbers of bounded degree and bounded height, by these same estimates on the coefficients of their monic minimal polynomials.

## 2. Simultaneous approximation

**Lemma 3.** Let $`T\ge2`$. Let $`B_i`$ be a finite nonempty family of rational $`r\times r`$ matrices of entry heights at most $`T`$. Suppose $`z`$ is a row over $`\mathbb Q_v`$ of sup norm one with

```math
\|zB_i-\sigma_i z\|_v\le\eta\quad\text{for every }i,\qquad
0<\eta<T^{-C_r},
```

for local scalars $`\sigma_i`$, with $`C_r`$ sufficiently large. There are algebraic numbers $`\alpha_i`$ in one number field of degree bounded only by $`r`$ with

```math
|\alpha_i-\sigma_i|_v\le\eta^{1/(2r)},\qquad
H(\alpha_i)\le T^{O_r(1)},
```

for which the common left eigenspace is nonzero. If it is one-dimensional, in a chart setting a maximal coordinate of $`z`$ equal to one, that line lies within $`\eta^{1/(3r)}`$ of the line of $`z`$ coordinatewise, and its coordinates have heights $`T^{O_r(1)}`$ in the same field. The column version uses right eigenvectors.

For the row version, each $`\sigma_i`$ is bounded locally by $`O_r(T)`$. Replacing the row of $`B_i-\sigma_i I`$ at a maximal coordinate by $`z(B_i-\sigma_i I)`$ gives

```math
|\det(B_i-\sigma_i I)|_v\le T^{O_r(1)}\eta.
```

Choose a root $`\alpha_i`$ of the characteristic polynomial nearest $`\sigma_i`$. Factoring the determinant proves the asserted accuracy. Its height bound follows from the characteristic coefficients by the monic root estimate at each place. At a nonarchimedean place use the maximum of one and the absolute values of the coefficients, and at infinity use twice this maximum.

Concatenate all matrices $`B_i-\alpha_i I`$. Any $`r`$-rowed square minor belongs to a field of degree $`\le r^r`$, using only the eigenvalues occurring in that minor, and has height $`T^{O_r(1)}`$. At $`v`$ the row replacement now makes its magnitude at most $`T^{O_r(1)}\eta^{1/(2r)}`$. Thus all those minors vanish by §1. Choose a basis of the column span from the concatenated matrix. It uses at most $`r-1`$ eigenvalues, so lives over a field of degree at most $`r^{r-1}`$. The left kernel has a nonzero vector over that field, and evaluation at a nonzero coordinate shows that every $`\alpha_i`$ lies there as well.

If the rank is $`r-1`$, append the coordinate column of a maximal entry of $`z`$ to these basic columns. In case of singularity the appended column is their linear combination with coefficients bounded locally by $`T^{O_r(1)}`$, by solving a nonsingular subsystem and using §1. Evaluation by $`z`$ gives a contradiction. In the nonsingular case the inverse matrix has the same bounds on heights and local magnitudes. Multiplying by this inverse proves the chart assertion. Transposing proves the other convention.

## 3. A count for units

For a fixed finite set $`S`$ of places containing infinity, the number of distinct $`S`$-units of height $`\le T`$ in one number field of degree at most $`D`$ is

```math
O_{S,D}((1+\log T)^{D|S|}).
```

Indeed the logarithms of the absolute values above $`S`$ lie between $`-D\log T`$ and $`D\log T`$. In each unit cube of these logarithms all ratios have bounded height and degree and so take only boundedly many values, uniformly even if the field varies. The count applies to eigenvalues of matrices in $`SL_r(\mathbb Z[S_f^{-1}])`$ lying in one such field, since both matrices and inverses are integral away from $`S`$.
