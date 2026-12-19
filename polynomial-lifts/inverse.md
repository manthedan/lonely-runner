# A polynomial inverse

[Main results and proof index](README.md)

## 1. A fixed numerator

Suppose [Theorem 2](README.md#1-the-statements) fails, and retain the dense lift obtained in [the proof of Theorem 1](divisors.md#2-proof-of-theorem-1). Write $`Y_i=p_i/q_i`$ and $`Z_j=r_j/s_j`$ in lowest terms. Then

```math
B_{ij}/C_{ij}=r_j q_i/(s_j p_i).
```

The positive integer $`n_{ij}=|r_j|/\gcd(r_j,p_i)`$ divides $`B_{ij}`$, since $`r_j`$ is prime to $`s_j`$. For a fixed column it is a divisor of $`|r_j|`$, giving $`N^{o(1)}`$ possibilities. If a dense family had $`n_{ij}\ge N^\eta`$ for some fixed $`\eta>0`$, one column and one such divisor would give (3). Thus along a dense restriction we can take $`n_{ij}=N^{o(1)}`$ uniformly, by a slow diagonal choice.

Now $`B_{ij}`$ divides $`n_{ij}q_i`$ up to sign by cancellation of $`\gcd(r_j,p_i)`$. For each fixed row this gives only $`N^{o(1)}`$ possible numerators. Choose a row of degree $`N^{1-o(1)}`$ and within it a fixed numerator $`b`$ attained on $`N^{1-o(1)}`$ columns. The corresponding denominators $`C_j`$ are distinct since the residues $`z_j`$ are distinct and $`b,y_i`$ are units. At these parameters we have, with $`c=y_i b`$ a unit and $`g`$ the signed common factor obtained before the lift,

```math
Q_i(x_j)=g C_j,\qquad F(x_j)C_j\equiv c\pmod M. \tag{6}
```

## 2. Interpolating a congruence

For any bounded-degree integral polynomial $`A(x)`$ vanishing modulo $`M`$ on a dense subset of the digit box, some nonzero integer $`V`$ of absolute value $`N^{o(1)}`$ satisfies $`M\mid V A`$ coefficientwise. Indeed find a subbox with side lengths between $`L`$ and $`2L`$ and at least the same density by partitioning the sides. Take $`L=N^{o(1)}`$ tending to infinity faster than the reciprocal density. The polynomial zero count in this subbox shows that the occupied rows of the matrix of monomials up to the degree bound have full column rank over $`\mathbb Q`$. Choose a nonzero square minor using all columns. Translation to the corner leaves its determinant unchanged by a unitriangular change of columns, so this determinant $`V`$ has absolute value $`N^{o(1)}`$. Use the adjugate to conclude.

Apply this to $`F Q_i-gc`$, choosing integral representatives. Write

```math
M'=M/\gcd(M,V).
```

For every $`p^e\Vert M'`$ the coefficientwise congruence is

```math
F Q_i\equiv gc\pmod{p^e}.
```

Set $`a=\nu_p(g)`$. If $`a<e`$, the minimum valuation of coefficients of $`Q_i`$ equals $`a`$, since $`F`$ is nonzero modulo $`p`$ by (6) and a product of nonzero polynomials modulo $`p`$ is nonzero. Hence $`F`$ times $`P=Q_i/p^a`$ is congruent to a unit constant modulo $`p^{e-a}`$.

## 3. The prime-power estimate

Let $`A,B`$ be integral polynomials whose product is coefficientwise a unit constant modulo $`p^b`$, and let $`D_*\ge1`$ bound the sum of their degrees. Every coefficient of positive degree in either polynomial has valuation at least $`b/D_*`$.

Indeed both constant terms are units. If the claim fails, the minimum $`\theta`$ of the valuation divided by the total degree over all nonzero nonconstant terms of both polynomials satisfies $`\theta<b/D_*`$. In each polynomial retain the terms for which the valuation equals $`\theta`$ times the degree, including the constant term. Divide each retained coefficient by its power of $`p`$ and reduce modulo $`p`$. The resulting two polynomials over the residue field are nonzero, with at least one nonconstant, so their product has some nonzero coefficient of positive total degree $`d`$. In the original product the corresponding coefficient has valuation exactly $`\theta d`$, since every discarded contribution there has strictly larger valuation. This contradicts $`\theta d<b`$.

Apply this estimate to $`F,P`$ from §2, with a uniform degree bound. By (6), all differences $`C_j-C_k`$ are divisible by $`p^{\lceil(e-a)/D_*\rceil}`$ whenever $`e>a`$. Multiplying over primes gives a common divisor of size at least

```math
\left(\frac{M'}{\gcd(M',g)}\right)^{1/D_*}
  \ge N^{(2+\xi-o(1))/D_*}.
```

This is impossible for $`N^{1-o(1)}`$ distinct positive integers at most $`N^{1+o(1)}`$. This proves Theorem 2.
