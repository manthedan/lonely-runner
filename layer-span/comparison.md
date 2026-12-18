# The coefficient comparison

[Main results and proof index](README.md)

Assume the fixed initial segment of chosen cores has limiting winning mean $`t\le5/9`$. Choose the appropriate [shape certificate](../rank-cutoff/certificates.md#2-the-parameter-gap) for the limiting $`M,t`$. Use its two rows $`P_i`$, multipliers $`\lambda_i`$, common table $`\Psi`$, cap $`c`$ and mean polynomials $`P_i^\circ`$, and put $`\Lambda=\lambda_1+\lambda_2`$.

## 1. The cost of dependent completions

For the vector $`Z`$ of the six counts at the given displacement, write $`x_0,y_0`$ and $`x_1,y_1`$ for the endpoint counts in $`X,T`$ respectively. When both endpoint totals are positive we have

```math
P_i(Z)+(-1)^{i+1}\frac{\Psi(x_0,y_0)+\Psi(x_1,y_1)}2
  \le\frac{\lambda_i}2\big(B_c(x_0)+B_c(x_1)\big). \tag{5}
```

Each $`P_i`$ is the average of a polynomial in falling factorials and its reversal under exchange of endpoints. Write $`a_i`$ for the largest negative magnitude, or zero if none, among coefficients on terms with two $`X`$ slots and one $`T`$ slot before reversal. The [integer check](check_projection.py) gives

```math
a_1+a_2\le11\Lambda
```

in every certificate. Moreover every positive cubic coefficient involves both a departing and an arriving $`X`$ hit.

Each factorial monomial uses one sorted tuple of categories. The monomials with two $`X`$ slots and one $`T`$ slot count disjoint subsets of ordered triples in that order, by assigning the indicated categories to the positions. This applies both before and after reversal. Thus for the vector $`\nu_{i,j}`$ of the six means in approximation $`j`$, by [the unique completion bound (4)](counts.md#3-both-endpoints),

```math
\mathbb E P_i(Z)\ge P_i^\circ(\nu_{i,j})-
  4a_i\rho r_{O,j}.
```

The probability of a zero total at either endpoint tends to zero as $`j\to\infty`$ by almost coverage and the omitted proportions. On this event all positive cubic terms vanish. The left side of (5) is therefore bounded above by a constant times one plus the sum of squares of the two endpoint totals, with integral of this upper bound on the event tending to zero. Indeed in the joint limit the endpoint totals of every approximation are dominated by those in the full lists by inclusion of winning intervals. The full totals have integrable squares. Each approximating total has bounded second moment by the product formulas and bounded mean, and the totals converge almost surely to the full ones by the summable omissions. Apply Fatou.

## 2. The step

Apply these estimates to both displacements and add. The tables still cancel by the common endpoint law in each approximation. The means tend to the vectors used by the shape certificate since the total departure means tend to their prescribed values. Pass to subsequences for the departure means in the chosen cores. In the notation of [the parameter comparison](../rank-cutoff/certificates.md#2-the-parameter-gap) we obtain

```math
U+Q\le\liminf_j\mathbb E B_c(X)+44\rho r_O.
```

Together with [the capped upper bound (3)](counts.md#2-one-endpoint), this gives

```math
c z r_C+4(c+11)\rho r_O+e r_H^2\ge Q+3(2-M)(1-t)r.
```

The original interpolation of the right side in $`0\le r\le1-t`$ uses $`Q>0`$ at $`r=0`$ and the shape certificate at $`r=1-t`$. Hence

```math
c z r_C+4(c+11)\rho r_O+e r_H^2
  >\frac{c G(t)}{k(1-t)}(r_C+r_O+r_H).
```

Here $`c\ge k`$ and $`e r_H\le e(1-t)<G(t)/(1-t)`$ by the same certificate. In addition

```math
4(c+11)\rho\le80/30000<G(t)/(1-t).
```

For the strict inequality the [check](check_projection.py) subtracts $`(80/30000)(1-t)`$ from $`G(t)`$ in the cubic Bernstein basis of each interval. Every coefficient is positive. It follows that $`r_C>0`$ and $`z>G(t)/(k(1-t))`$. This proves (2) in [the main argument](README.md#3-applying-the-lemma).
