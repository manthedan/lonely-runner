# Cyclic prime powers with many test rows

[Main results and proof index](README.md)

Let $`q=p^a`$, $`a\ge1`$, and take any finite family of integral linear forms $`L_i`$ in $`d\ge2`$ variables, with sets $`A_i\subseteq\mathbb Z/q`$. Write $`\Omega`$ for the points of $`(\mathbb Z/q)^d`$ avoiding $`A_i`$ at $`L_i`$ for every $`i`$. If a form is zero modulo $`q`$, require $`0\notin A_i`$ and omit the row.

## 1. Effective degrees

For each remaining row divide all coefficients by their largest common power $`p^{s_i}`$, so $`0\le s_i<a`$, and write $`\ell_i`$ for the resulting nonzero form over $`\mathbb F_p`$. Rows in the same projective direction $`\lambda`$ over $`\mathbb F_p`$ contribute to a single degree

```math
h_\lambda=\sum_{i:\,[\ell_i]=\lambda}
p^{s_i}|A_i\cap p^{s_i}(\mathbb Z/q)|.
```

Use one representative $`\ell_\lambda`$ of each such direction and set

```math
F=\prod_\lambda\ell_\lambda^{h_\lambda},\qquad
I_q=(X_1^q,\ldots,X_d^q)\subseteq\mathbb F_p[X_1,\ldots,X_d].
```

Then $`|\Omega|`$ is at least the rank of multiplication by $`F`$ modulo $`I_q`$.

To prove this choose a primitive complex $`q`$-th root $`\zeta`$. Over $`\mathbb Z[\zeta]`$ use the algebra

```math
\mathcal T=\mathbb Z[\zeta][X_1,\ldots,X_d]/
((1+X_1)^q-1,\ldots,(1+X_d)^q-1).
```

It is free in the monomials with individual exponents below $`q`$. Write the coefficients $`l_{ij}`$ of $`L_i`$ in $`[0,q)`$. Consider multiplication by

```math
Q=\prod_i\prod_{b\in A_i\cap p^{s_i}(\mathbb Z/q)}
  \left(\prod_j(1+X_j)^{l_{ij}}-\zeta^b\right).
```

No omission of an unreachable residue changes the missed points. Over $`\mathbb C`$, evaluation at $`X_j=\zeta^{x_j}-1`$ identifies this algebra with the algebra of functions, and the rank is $`|\Omega|`$.

Reduce modulo $`\zeta-1`$, with residue field $`\mathbb F_p`$ since the $`q`$-th cyclotomic polynomial has value $`p`$ at one. The rank can only decrease by minors. We have the truncated polynomial ring modulo $`I_q`$ by Frobenius. Each test factor before truncation now has **lowest** homogeneous part $`\ell_i^{p^{s_i}}`$, again by Frobenius. Thus the part of the product in the sum of these degrees is $`F`$ up to nonzero scalar. It follows that multiplication by the reduced $`Q`$ has at least the rank of multiplication by $`F`$. As in [the prime calculation](finite.md#3-missed-points), take in each degree homogeneous inputs with independent images under $`F`$, now examining the lowest degree in any putative dependence among their products by the reduced $`Q`$.

The grouping of directions is only in this homogeneous polynomial. Forms that agree modulo $`p`$ can still act quite differently on $`\mathbb Z/q`$.

## 2. A small correction for many light directions

Suppose any at most $`d`$ of the distinct projective directions are independent over $`\mathbb F_p`$. Assume $`h_\lambda<q`$ for all $`\lambda`$. We claim

```math
F\in I_q\quad\Longrightarrow\quad
\sum_\lambda\frac{h_\lambda}{q}
  +\sum_\lambda\min\left\{\frac{h_\lambda}{q},\frac1p\right\}
  \ge d. \tag{1}
```

Trim powers minimally while keeping the product in $`I_q`$. Let the resulting positive powers be $`p^b n_\lambda`$ on a set $`J`$, where $`0\le b<a`$ is chosen so at least one $`n_\lambda`$ is prime to $`p`$. Put $`Q_0=q/p^b`$. Then

```math
\prod_{\lambda\in J}\ell_\lambda^{n_\lambda}
\in I_{Q_0}
```

by comparing monomials under Frobenius. No positive power can be decreased by one, or we could have decreased the corresponding trimmed exponent by $`p^b`$. The proof of [the prime threshold](finite.md#1-the-threshold) applies verbatim at $`Q_0`$, taking the distinguished exponent prime to $`p`$. Indeed the ideal is still stable under linear substitution and differentiation, the support must have more than $`d`$ directions, and the top monomial has degree $`d(Q_0-1)`$. Thus

```math
\sum_{\lambda\in J}n_\lambda\ge d Q_0-|J|+2.
```

For every $`\lambda\in J`$ we have $`h_\lambda/q\ge1/Q_0`$, and $`1/p\ge1/Q_0`$. Dividing by $`Q_0`$ therefore gives (1).

## 3. A uniform rank bound at a fixed prime

Suppose in addition the number of different projective directions is at most $`p+1`$. For $`0<\delta<1`$, assume

```math
\max_\lambda h_\lambda/q\le1-\delta,\qquad
\sum_\lambda\left(\frac{h_\lambda}{q}
  +\min\left\{\frac{h_\lambda}{q},\frac1p\right\}\right)
  \le d-\delta.
```

Then independently of $`a`$ and of the number of original test rows,

```math
\frac{|\Omega|}{q^d}\ge
  \frac1{d!}\left(\frac{\delta}{3(p+1)}\right)^d. \tag{2}
```

It suffices to prove injectivity on each homogeneous degree $`e<\delta q/(3(p+1))`$, since the number of monomials in these degrees is at least $`(\delta q/(3(p+1)))^d/d!`$. Suppose a nonzero homogeneous $`R`$ of this degree satisfies $`R F\in I_q`$. Work with an indeterminate vector $`v`$. Substitution $`X\mapsto X+t v`$ preserves membership modulo $`(I_q,t^{e+1})`$ since $`e<q`$ and $`(X_j+t v_j)^q=X_j^q+t^q v_j^q`$.

Multiply the substituted product by

```math
\prod_\lambda
\ell_\lambda(X)^e
  \left(1+t\,\frac{\ell_\lambda(v)}{\ell_\lambda(X)}
\right)^{-h_\lambda}
\pmod {t^{e+1}}.
```

Every coefficient through degree $`e`$ is polynomial in $`X,v`$ because of the prefactors. In the polynomial identity before reduction modulo $`I_q`$, the inverse series cancel the shifts in $`F`$, leaving through degree $`e`$

```math
R(X+t v)\, F(X)\prod_\lambda \ell_\lambda(X)^e.
```

The coefficient of $`t^e`$ uses $`R(v)`$, so by taking a nonzero coefficient in $`v`$ we obtain

```math
\prod_\lambda \ell_\lambda^{h_\lambda+e}\in I_q.
```

The maximum normalized exponent has increased by $`e/q`$ and the left side of (1) by at most $`2(p+1)e/q`$. Both changes are strictly below $`\delta`$, contradicting (1). It is essential that only the **combined** directions enter this last step.
