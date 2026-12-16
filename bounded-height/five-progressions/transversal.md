# Which first-class occupancies guarantee the eight progressions?

Let $`G=\mathbb Z/(5n)`$ for a power $`n`$ of five. Write $`f_i`$ for the fraction of class $`i\bmod5`$ omitted by $`E`$, and put $`x=|E|/|G|`$. Assume $`E`$ meets all five classes. Each of the following conditions separately implies the law of mass $`4/15`$ on multiples of five in the [finite test](../README.md#a-finite-question).

1. $`x>17/25`$.
2. $`x>16/25`$ and all $`f_i<3/5`$.
3. $`x>78/125`$, the digits $`a_i=\lfloor5 f_i\rfloor`$ have sum at most eight and their word $`a_0a_1a_2a_3a_4`$ is outside the orbits of the following eight words under multiplication of indices by units.

```math
01223,\quad01331,\quad10133,\quad10322,\quad
20213,\quad20231,\quad30122,\quad30311.
```

4. All $`f_i<2/5`$.

All four alternatives here assume that every first class is represented. For the separate result using only units see [the unit configuration](unit-history.md).

## A common test

For any finite set $`C`$ of integer offsets, let $`m_i`$ count the offsets with residue $`i`$. Given $`q_0`$ modulo five and a nonzero $`u`$ modulo five we can find $`q\equiv q_0`$, $`h\equiv u`$ with $`q+C h\subseteq E`$ provided that

```math
\prod_{i=0}^4 (X+iY)^{\,m_{(i-q_0)/u} n f_i}
\notin(X^n,Y^n) \tag{1}
```

over $`\mathbb F_5`$.

Indeed $`n=1`$ is immediate. For $`n>1`$ write $`q=q_0+5a`$, $`h=u+5b`$ with integer representatives for the low labels. If no such pair works, the full grid in $`a,b`$ is covered by forbidden values of $`a+c b`$ for $`c\in C`$, with $`n f_{q_0+uc}`$ forbidden values $`H_c`$ for each $`c`$. For a primitive $`n`$th root of unity $`\zeta`$,

```math
\prod_{c\in C}\prod_{t\in H_c}(UV^{c'}-\zeta^t)
```

vanishes on the grid of $`n`$th roots, where $`c'`$ is a nonnegative representative modulo $`n`$. Its remainder after monic divisions by $`U^n-1,V^n-1`$ is zero by interpolation. The coefficients remain in $`\mathbb Z[\zeta]`$, so send $`\zeta`$ to 1 in $`\mathbb F_5`$, using $`\Phi_n(1)=5`$. Substitute $`U=1+X,V=1+Y`$ and take the lowest homogeneous part. Frobenius gives

```math
\prod_{c\in C}(X+cY)^{n f_{q_0+uc}}
\in(X^n,Y^n).
```

Replacing $`X,Y`$ by $`X+q_0Y,uY`$ preserves this ideal and contradicts (1).

For $`C=[-2,2]\cap\mathbb Z`$, all $`m_i=1`$, so a single polynomial test ensures every prescribed orientation, in particular the eight progressions of the [history argument](history.md).

## Descent

Assume $`\prod_i(X+iY)^{b_i}\in(X^n,Y^n)`$, $`0\le b_i<n`$. The following descent is the one from the [five-sum covering argument at seven](../seven-powers/#2-finding-five-unit-sums-in-progression). At some power $`R\ge5`$ dividing $`n`$ the exponents $`t_i=\lfloor R b_i/n\rfloor`$ satisfy

```math
\prod_i (X+iY)^{t_i}\in (X^R,Y^R),\qquad
R=5\quad\text{or}\quad \sum t_i\ge 2R-3. \tag{2}
```

To see this, at a current scale $`R>5`$ and total degree $`S\le2R-4`$ set

```math
P(Y)=\prod_{i=1}^4(1+iY)^{t_i}=J+Y^R K,\qquad \deg J<R.
```

Homogeneity gives $`\deg J\le S-R\le R-4`$. Write $`V=\prod_{i=1}^4(1+iY)`$ and $`W=\sum_{i=1}^4 it_i V/(1+iY)`$. The identity $`VP'=WP`$ implies $`VJ'-WJ`$ is divisible by $`Y^R`$ and of degree below $`R`$, hence is zero. For each $`i\ne0`$ whose exponent is not a multiple of five, substitution of $`-1/i`$ shows $`1+iY`$ divides $`J`$, hence also divides $`K`$. Removing that factor preserves the homogeneous containment. Continue until $`t_1,\ldots,t_4`$ are multiples of five. The remaining product is $`X^{t_0\bmod5}`$ times the fifth power of the product using all five original floors after division by five. Containment descends since no monomial of exponents below $`R/5`$ in both variables could have mapped into $`(X^R,Y^R)`$. This proves (2).

Apply this with $`b_i=n f_i`$. For $`x>78/125`$ we have $`\sum f_i<2-3/25`$, so $`R\ge25`$ is impossible. At $`R=5`$, direct multiplication shows that among the 1,007 exponent vectors of degree at most eight with entries in $`\{0,1,2,3,4\}`$ the only obstructions are the eight displayed orbits. Each has total eight and contains a three. Run the [integer check](check_transversal.py) with `python3 -IB check_transversal.py`. This proves the third statement. The first two follow since $`x>17/25`$ gives degree at most seven and $`x>16/25`$ gives degree at most eight.

For the fourth statement assume $`n=5M`$ and pad every exponent to $`2M-1`$. Then

```math
\prod_{i=0}^4(X+iY)^{2M-1}=(X^5-XY^4)^{2M-1}.
```

Choosing $`j=(5M-1)/4`$ copies of the second term gives exponents $`5M-4,5M-1`$. The coefficient is nonzero since $`M\le j\le2M-1`$ and $`(1+T)^{2M-1}=(1+T^M)^2/(1+T)`$ over $`\mathbb F_5`$. Thus (1) holds even after padding.
