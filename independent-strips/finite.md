# A derivative argument over a prime field

[Main results and proof index](README.md)

Let $`p`$ be prime and $`d\ge2`$. Take $`k\ge d`$ linear forms $`L_i`$ in $`d`$ variables over $`\mathbb F_p`$, every $`d`$ of them independent. For subsets $`A_i\subseteq\mathbb F_p`$ define

```math
h_i=|A_i|,\qquad h_*=\max_i h_i,\qquad h=\sum_i h_i,
  \qquad \Omega=\{x:L_i(x)\notin A_i\text{ for all }i\}.
```

Put

```math
m=\max\left(0,\left\lceil
  \min\left\{p-h_*,\frac{dp-k+2-h}{k-d+1}\right\}
\right\rceil\right).
```

Then

```math
|\Omega|\ \ge\ \binom{d+m-1}{d}. \tag{1}
```

In particular a cover by proper strips needs $`h\ge dp-k+2`$. In dimension two the [plane estimate](../line-blocking/finite.md) gives a stronger quantitative bound.

## 1. The threshold

Let $`S=\mathbb F_p[X_1,\ldots,X_d]`$ and $`I=(X_1^p,\ldots,X_d^p)`$. For any powers $`0\le h_i<p`$ we claim

```math
F=\prod_i L_i^{h_i}\in I
  \quad\Longrightarrow\quad h\ge dp-k+2. \tag{2}
```

Assume $`F\in I`$ and decrease the exponents, preserving membership, until no one positive exponent can be decreased by one. Use just the $`k'`$ forms of positive exponent, writing $`h'`$ for the new total and continuing to use $`F,h_i`$ for the reduced product and exponents. We must have $`k'>d`$, since at most $`d`$ forms could be taken as coordinates. The ideal $`I`$ is invariant under invertible linear substitutions by the Frobenius identity.

Fix a remaining index $`j`$. For each $`(d-1)`$-set $`B`$ of other remaining indices take $`v_B\ne0`$ annihilated by all the forms in $`B`$. Every other remaining form is nonzero there. Put

```math
P_B=\prod_{i\notin B\cup\{j\}} L_i
```

using the remaining forms. The ideal $`I`$ is stable under differentiation. Differentiate $`F`$ in the direction $`v_B`$ and multiply by $`P_B`$. The terms indexed by $`B`$ vanish and the terms indexed outside $`B\cup\{j\}`$ are multiples of $`F`$. We get

```math
h_j L_j(v_B) P_B\, F/L_j\in I.
```

The scalar is nonzero in the field.

The $`P_B`$ span all homogeneous polynomials of degree $`k'-d`$. Indeed $`P_B(v_B)\ne0`$ and $`P_B(v_{B'})=0`$ for $`B'\ne B`$. The number of polynomials is $`\binom{k'-1}{d-1}`$, exactly the dimension. Thus every homogeneous multiplier of degree $`k'-d`$ kills $`F/L_j`$ modulo $`I`$.

By minimality $`F/L_j`$ survives modulo $`I`$, so some monomial in it has every exponent at most $`p-1`$. Multiply this monomial up to $`\prod_{\ell=1}^d X_\ell^{p-1}`$ by complementary exponents. This multiplier of degree $`d(p-1)-(h'-1)`$ does not kill $`F/L_j`$. Thus

```math
d(p-1)-h'+1<k'-d,
  \qquad h'\ge dp-k'+2.
```

This proves (2).

## 2. A range of injectivity

Return to the original $`k`$ forms and powers. Take a nonzero homogeneous $`R`$ of degree $`e<m`$. Suppose $`RF\in I`$. Let $`u_1,\ldots,u_d`$ be the dual basis to $`L_1,\ldots,L_d`$. For each $`\ell`$ the set $`J_\ell`$ of indices with $`L_i(u_\ell)\ne0`$ consists of $`\ell`$ and the indices above $`d`$.

Given a product $`G`$ of powers of the $`L_i`$ and a polynomial $`Q`$ with $`Q G\in I`$, differentiation gives

```math
(\partial_{u_\ell}Q)\,G
\prod_{i\in J_\ell}L_i\in I. \tag{3}
```

Indeed after multiplication the terms from differentiating $`G`$ are all multiples of $`QG`$. Since $`e<p`$, one can differentiate $`R`$ exactly $`e`$ times in these basis directions to get a nonzero constant. Select a monomial with nonzero coefficient in the coordinates $`L_1,\ldots,L_d`$ and take its indicated derivatives.

Applying (3) at every step yields a product of powers in $`I`$ with exponents at most $`h_*+e<p`$ and total

```math
h+(k-d+1)e<dp-k+2.
```

This contradicts (2). Thus multiplication by $`F`$ is injective from every homogeneous degree below $`m`$ modulo $`I`$.

## 3. Missed points

As in [the rank on functions](../line-blocking/finite.md#3-the-rank-on-functions), multiplication by

```math
Q=\prod_{i=1}^k\prod_{a\in A_i}(L_i-a)
```

on $`\mathbb F_p`$-valued functions on $`\mathbb F_p^d`$ has rank $`|\Omega|`$. Use the monomials of degree below $`m`$ as inputs. Their images are independent. Indeed a nontrivial relation would give a nonzero input with highest homogeneous part $`R`$ of degree $`e<m`$. Reduction by $`X_i^p=X_i`$ lowers degree at every changed monomial. Thus the part of degree $`h+e`$ in the reduced product is $`R F`$ modulo $`I`$, nonzero by §2. The reduced polynomial cannot vanish identically on the grid by interpolation. Counting the input monomials gives (1).
