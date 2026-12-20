# The last relation is impossible

[Main results and proof index](README.md)

Use the polynomially many rows supporting [(9)](determinants.md#4-a-relation-with-six-terms). In this chapter a polynomially large count means at least $`N^\tau`$ for some fixed $`\tau>0`$. The two coordinates $`b_1,b_2`$ are each distinct across rows.

## 1. The role of the moduli

There cannot be a polynomially large set of rows on which

```math
U_2=P(U_1),\qquad \deg P\le2 \tag{10}
```

for a rational polynomial of polynomial height. This includes a line. The same holds with the positions exchanged.

In fact $`P(0)=0`$. Clear the coefficients by a common positive denominator of polynomial size. Since $`x`$ divides both $`U_1,U_2`$, the distinct $`x`$ all divide the resulting constant coefficient, so it vanishes by the divisor bound.

Substituting $`U_i=r_i+y_i b_i`$ gives

```math
b_2=f(b_1)/q,\qquad
f\in\mathbb Z[t],\quad q\ge1,\quad \deg f\le2,
```

with $`q`$ and the coefficients polynomially bounded and having no common factor. Since this polynomial sends $`-r_1/y_1`$ to $`-r_2/y_2`$, we have

```math
y_2/(y_2,y_1^2)\mid q r_2.
```

Thus $`(r_2,y_2)\lesssim1`$ and (4) give $`K(q)\gtrsim H`$. Indeed $`y_2/(y_2,y_1^2)`$ divides $`q(r_2,y_2)`$ and $`K`$ is submultiplicative.

For each $`p^e\parallel q`$ there are at most two different classes of the $`b_1`$ modulo $`p^{\lceil e/2\rceil}`$. Otherwise take three representatives $`t_i`$ in different classes. In

```math
f(t)=\sum_{i=1}^3 f(t_i)
\prod_{j\ne i}\frac{t-t_j}{t_i-t_j}
```

the two denominator factors together have $`p`$-valuation at most $`2(\lceil e/2\rceil-1)<e`$, while $`p^e\mid f(t_i)`$. Hence every coefficient of $`f`$ is divisible by $`p`$, a contradiction. By the Chinese remainder theorem the number of possible residue classes modulo $`K(q)`$ is at most the divisor count of $`q`$. Since $`|b_1|\lesssim H`$, this permits only subpower many rows. This proves the assertion.

## 2. Eliminating the conic

Suppose first that $`A C\ne0`$ in (9). At each row write $`U_1=g u,\ U_2=g v`$ with $`(u,v)=1`$. Divide (9) by $`g^2`$ and reduce modulo $`u`$ and $`v`$. This gives $`u\mid C`$ and $`v\mid A`$. Only subpower many ratios occur, so on a polynomially large set of rows $`U_2`$ is a fixed rational multiple of $`U_1`$, contrary to §1.

Otherwise suppose by symmetry that $`A=0`$. Divide (9) by the nonzero $`U_2`$. We have

```math
L(U_1) U_2=J(U_1)
```

with integral polynomials of degrees at most two and polynomial height, not both zero. The $`U_1`$ are all distinct, so $`L`$ cannot vanish identically. Discard its at most two roots. Cancel common factors to make the polynomials relatively prime over the rationals, still of polynomial height after clearing denominators. This size bound follows from the Euclidean algorithm in bounded degree, which uses only a bounded number of rational operations.

If $`L`$ is nonconstant, the Euclidean algorithm and clearing denominators give $`L L_0+J J_0=M_0`$ with integer polynomials $`L_0,J_0`$ and a nonzero integer $`M_0`$ of polynomial size. Thus $`L(U_1)\mid M_0`$, allowing only subpower many different $`U_1`$. If $`L`$ is constant we have (10), already excluded. This finishes Theorem 1.
