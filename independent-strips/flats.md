# Allowing arbitrary additional directions

[Main results and proof index](README.md)

In a cyclic table modulo $`q=p^a`$ we isolate a fixed set of important rows. An arbitrary number of other rows may have dependencies modulo $`p`$, including dependencies involving the important rows. We show that if their combined load is sufficiently small then the table still has a positive missed fraction independent of $`a`$. The proof uses a dilation on a subspace of the polynomial variables. At each step a product of external factors clears the losses in its coefficients through order $`q/p`$.

## 1. Dilation along a subspace

Use the ring

```math
R_q=\mathbb F_p[X_1,\ldots,X_d]/(X_1^q,\ldots,X_d^q)
```

and one nonzero representative $`L_\lambda`$ of each projective direction of linear forms. Write $`A=\prod_\lambda L_\lambda^{a_\lambda}\ne0`$ in $`R_q`$ and let $`W`$ be a space of linear forms of dimension $`r\ge1`$, all annihilating $`A`$. An index in $`W`$ means $`L_\lambda\in W`$. Put

```math
a(W)=\sum_{\lambda\in W}a_\lambda,\qquad
C_W=\prod_{\lambda\notin W} L_\lambda^{\min(a_\lambda,q/p)}.
```

Then

```math
A C_W\ne0 \quad\Longrightarrow\quad
q\mid a(W)+r. \tag{1}
```

Indeed take coordinates with $`W`$ spanned by the first $`r`$ variables. This is allowed by Frobenius. As $`X_j A=0`$ for each of those variables, every monomial remaining in $`A`$ has exponent $`q-1`$ in them. Substituting $`(1+t)X_j`$ for those $`X_j`$ in $`R_q[t]`$ gives $`(1+t)^{r(q-1)}A`$.

Expand the same substitution in the product, through degree $`q/p`$ in $`t`$. Each external form becomes $`L_\lambda+t B_\lambda`$ with $`B_\lambda\in W`$. Whenever an external $`B_\lambda`$ is used, multiplication by $`C_W`$ restores every lost external factor, since at most $`\min(a_\lambda,q/p)`$ can be lost for a given $`\lambda`$. The restored product is divisible by $`A`$ and the extra $`B_\lambda`$ annihilates it. We obtain

```math
(1+t)^{r(q-1)} A C_W\equiv (1+t)^{a(W)} A C_W
\pmod{t^{q/p+1}}.
```

If $`A C_W\ne0`$, the exponents agree modulo $`q`$. Otherwise their positive difference in absolute value has $`p`$-part $`p^b\le q/p`$, and the first nonconstant term for that difference occurs in degree $`p^b`$ with nonzero coefficient. This proves (1).

If $`A C_W=0`$, multiply $`A`$ by a maximal subproduct of the displayed factors of $`C_W`$ that keeps the result nonzero, using individual copies. At least one unused form now annihilates it. Thus we may enlarge $`W`$ by one dimension while increasing the total degree by at most

```math
\sum_\lambda\min(a_\lambda,q/p). \tag{2}
```

All old annihilators persist. Repetition reaches (1) within at most $`d-r`$ enlargements since at dimension $`d`$ the additional product is empty.

## 2. A positive fraction independent of the power

Use the [cyclic strips and their combined degrees](powers.md#1-effective-degrees) $`h_\lambda`$. Give degree zero to unused directions. Assume any constant row is inactive. Let $`K\ge d`$ distinct directions $`\lambda_1,\ldots,\lambda_K`$ over $`\mathbb F_p`$ have every $`d`$ independent. Give them weights $`y_i\ge0`$ with

```math
\max_i y_i\le1-10\delta,\qquad \sum_i y_i\le d-10\delta,
  \qquad
  \left|\sum_{i\in I} y_i-n\right|\ge10\delta
  \quad(|I|\le d-1,\ n\in\mathbb Z_{\ge1}) \tag{3}
```

for some $`\delta>0`$. Set

```math
b_{\lambda_i}=(q/p)\lceil p y_i\rceil,\qquad
b_\lambda=0\quad\text{elsewhere},\qquad
\epsilon=\delta/2^{d+3},\qquad D=(p^d-1)/(p-1).
```

If

```math
K/p\le\epsilon,\qquad
q^{-1}\sum_\lambda (h_\lambda-b_\lambda)_+\le\epsilon,
\tag{4}
```

the missed fraction is at least $`(\epsilon/D)^d/d!`$.

First the product of powers $`b`$ survives modulo $`I_q`$. At the prime level $`\lceil p y_i\rceil<p`$ and their sum is at most $`p(d-10\delta)+K<dp-K+2`$. Use [the prime threshold](finite.md#1-the-threshold) and raise to the power $`q/p`$, comparing monomials under Frobenius.

In fact every product with exponents $`a_\lambda\ge b_\lambda`$ and

```math
u(a)=q^{-1}\sum_\lambda(a_\lambda-b_\lambda)
  \le 2\epsilon
```

survives. If this fails, start at $`b`$ and add individual factors until the first failure. Immediately before the failure the product is nonzero and annihilated by a linear form, with $`u\le2\epsilon`$. Start §1 with $`W`$ the span of this form. At any enlargement (2) gives

```math
u_{\mathrm{new}}\le 2 u_{\mathrm{old}}+K/p
```

by charging at most $`1/p`$ on each distinguished direction and using $`u_{\mathrm{old}}`$ on the rest. Consequently (1) is reached with $`u\le3\cdot 2^{d-1}\epsilon`$. At that stage

```math
0\le\frac{a(W)+r}{q}-\sum_{i:\lambda_i\in W} y_i
  \le u+K/p+d/q<\delta.
```

For $`r<d`$ at most $`d-1`$ distinguished directions lie in $`W`$, contradicting (3) because $`(a(W)+r)/q`$ is a positive integer. For $`r=d`$ the stronger identity $`a(W)=d(q-1)`$ holds by the monomial description of §1. This gives $`(a(W)+r)/q=d`$, again impossible.

Finally multiplication by $`F=\prod_\lambda L_\lambda^{h_\lambda}`$ modulo $`I_q`$ is injective on homogeneous inputs of each degree $`e<\epsilon q/D`$. A failure gives

```math
\prod_\lambda L_\lambda^{h_\lambda+e}=0
  \quad\text{in }R_q
```

by the [cleared shift in degree $`e`$](powers.md#3-a-uniform-rank-bound-at-a-fixed-prime), now over all $`D`$ projective directions. This is impossible, since $`a_\lambda=\max(h_\lambda+e,b_\lambda)`$ has $`u(a)\le2\epsilon`$. Counting low-degree monomials and using the rank lower bound of [the cyclic calculation](powers.md#1-effective-degrees) proves the claim.
