# Equations on few positions

[Main results and proof index](README.md)

## 1. Gradients and normalized recovery

Here a system consists of boundedly many translation-invariant polynomials of bounded degrees with integer coefficients of size $`N^{O(1)}`$, required to vanish at a column $`y`$. Bounds depend only on fixed parameters. A list supplied from such a system is determined by the system alone. All lists will be bounded, with the same degree and coefficient conventions.

Suppose at a solution a combination of gradients is supported on $`S\cup\{i\}`$ and nonzero at $`i\notin S`$. Here $`S`$ is nonempty since every gradient sums to zero. Fix $`r\in S`$ as reference. There is a polynomial from a list on the differences

```math
Y_b-Y_r,\qquad b\in S\cup\{i\},\ b\ne r
```

that vanishes at the solution with nonzero derivative in the coordinate for $`i`$.

This is [recovery by a gradient](../branches/extra.md#1-recovering-by-a-gradient) with additive normalization. The hypothesis says that the rank of the gradient matrix on the columns outside $`S`$ is greater than that on the columns outside $`S\cup\{i\}`$. This test is unchanged by a common invertible diagonal transformation of the gradients. Translate by the reference to set $`Y_r=0`$, preserving the polynomials and their gradients. Use [elementary elimination](../tangent-rank/local.md#3-a-specialization-fact) over the complex numbers on the equations and the rank test, recording a bounded disjunction of conjunctions of polynomial equalities and nonvanishings on the indicated differences.

With the differences on $`S`$ fixed there are only finitely many possible values of the difference for $`i`$. Otherwise a conjunction would permit all but finitely many, including a value transcendental over the field generated over the rationals by the fixed differences. At a lift differentiate with respect to this transcendental, fixing the other prescribed differences. Extend the derivation to the other variables by adjoining a transcendence basis and using separability in characteristic zero. The derivatives annihilate all gradients, contradicting the prescribed combination. Hence some equality in a satisfied conjunction specializes to a nonzero polynomial in the difference for $`i`$. Differentiate in that variable to one order below the first nonzero derivative at the value. This proves the assertion, including the finite-list requirement.

In particular a gradient combination supported on at most $`d`$ positions gives an **active** equation on at most $`d`$ of them. This means that every variable used has nonzero partial at the solution. Indeed consider the polynomial just obtained as a translation-invariant polynomial in the original variables and among its nonzero derivatives, including order zero, choose one of smallest degree vanishing there. Every partial in a variable used is now nonzero there. An active equation uses at least two slots.

## 2. Testing tangent directions to bounded order

Fix $`d<k`$ and a positive integer $`m`$. For any system on $`k`$ slots we claim there is a list of active-equation candidates on at most $`d`$ slots such that at each solution $`y`$ one of the following holds.

* There is an active equation on the list at $`y`$.
* There is a linear space $`L`$ projecting onto every $`d`$ coordinates, such that for each $`z\in L`$ there is a polynomial arc $`y+t z+O(t^2)`$ on which every original equation vanishes modulo $`t^{m+1}`$.

We give the argument to allow singular solutions. Keep a current system of equations vanishing at $`y`$, starting with the given one. If its gradient span contains a nonzero vector supported on at most $`d`$ positions, apply §1. Otherwise the kernel $`L`$ projects onto every $`d`$ positions. Choose a basis of gradient rows of rank $`r`$ and a nonsingular $`r`$-column minor. The $`r`$ corresponding equations can be solved formally near $`y`$ for the pivot variables in the remaining variables. This follows by solving at each order with the same invertible matrix, including the empty case $`r=0`$.

If every current equation restricted to this formal graph vanishes through degree $`m`$, move the free variables linearly and truncate the pivots at degree $`m`$. This gives the required arcs since the tangent space of the graph is $`L`$.

Otherwise take a restricted equation of first nonzero degree $`j\le m`$. Since all gradients are in the chosen span, $`j\ge2`$. Apply $`j-1`$ differentiations on the graph in free variables so the result vanishes but has nonzero derivative there. These differentiations can be performed before restriction by rational differential operators. For free variable $`Y_i`$ the operator is its partial plus pivot partials multiplied by the entries of the negative inverse pivot Jacobian times the column of $`i`$ in the chosen equations' Jacobian. This is the chain rule on the formal graph. All coefficients are translation-invariant and the only denominators required are powers of the pivot determinant, a unit at $`y`$. Clear these denominators and append the resulting translation-invariant polynomial to the current system. Its restriction has nonzero differential, so the rank increases. This terminates in at most $`k`$ increases. Enumerating the bounded choices on all branches gives the stated lists, since a bounded number of operations with bounded degrees preserves polynomial coefficient height.

## 3. A bound on the derivative cost

Use the good-column system from [the determinant](determinant.md#2-the-column-systems) with $`m=kD/2`$. Suppose §2 gives its second alternative at some good column $`y`$. Write $`l=k-d`$. For the set $`\mathcal A`$ in (1) there we claim

```math
\begin{aligned}
  J&\le D\sum_{e\in\mathcal A} c(e/D),\\
  c(x)&=\min_{\substack{0\le i\le l,\ I\subset\{i+2,\ldots,k\}\\ |I|=l-i}}
    \left(\sum_{a=1}^i x_a+\sum_{b\in I}(1-x_b)\right).
\end{aligned} \tag{1}
```

For any $`P\in\mathcal V_j\setminus\{0\}`$ consider the lowest nonzero homogeneous part $`F`$ of $`P(y+Y)`$. It still belongs to $`\mathcal V`$ since the translation here preserves common-translation invariance. For every $`z\in L`$ and $`|a|<j`$, the derivative $`\partial^a P`$ vanishes through degree $`m`$ on the arc of §2, by the defining equations and linearity. In particular $`\partial^a F(z)=0`$ by taking the coefficient of degree $`\deg F-|a|`$. Thus $`F`$ vanishes to order at least $`j`$ along $`L`$.

Let $`e`$ be the first exponent of $`F`$ in the order of [the additive basis](determinant.md#1-translation-invariant-polynomials). It belongs to $`\mathcal A`$. Fix any $`i,I`$ in (1) and use the complement of $`\{1,\ldots,i\}\cup I`$ as $`d`$ free coordinates on $`L`$. We can use a linear section for this projection so that all other coordinates depend with nonzero coefficient on the first free coordinate, in slot $`i+1`$. Indeed for each other coordinate this is possible by projecting onto that coordinate and the last $`d-1`$ free coordinates. If the resulting vector with these last coordinates zero has first free entry zero, add a vector with first free entry one, using a generic multiple of the former vector. Avoiding finitely many hyperplanes gives the simultaneous choice.

Give slot $`a`$ weight $`b_a=(D+2)^a`$. At the free coordinates take $`\epsilon^{b_a}`$ for real $`\epsilon\downarrow0`$ and use the chosen section for the remaining ones, whose magnitudes are comparable to $`\epsilon^{b_{i+1}}`$. Substitute $`Y_a=\epsilon^{b_a}X_a`$ in $`F`$ and divide by $`\epsilon^{\sum b_a e_a}`$. Only the first monomial survives in the coefficientwise limit. At the points under consideration, $`X_a\to0`$ for $`a\le i`$ and $`|X_a|\to\infty`$ for $`a\in I`$. Invert the variables in $`I`$, multiplying by their $`D`$th powers to keep a polynomial. The vanishing order at the moving points is unchanged. Passing to the limit in the partial derivatives, the resulting monomial has order at least $`j`$ at the point with free coordinates one and others zero. Hence

```math
j\le\sum_{a\le i}e_a+\sum_{b\in I}(D-e_b).
```

This holds at every placement. For each $`j`$ echelonize the translated space $`\mathcal V_j`$, using lowest degree first and then the specified monomial order. This gives $`\dim\mathcal V_j`$ different exponents $`e`$ subject to the bound. Summing in $`j`$ proves (1).

## 4. The thresholds

For an indicated pair $`(d,k)`$ put $`l=k-d`$, and use the threshold $`f`$ in this table.

```math
\begin{array}{c|c|c|c}
  d&k&l&f\\ \hline
  4&6&2&2.953\\
  5&8&3&2.795\\
  6&9&3&2.699
\end{array}
```

If $`x_*>f\alpha`$, take $`\delta<2\alpha/(l+1)`$ sufficiently close to this endpoint. For fixed sufficiently large even $`D`$ the alternative of §3 is impossible. Indeed the [section computation](sections.md) gives, with the notation of the determinant,

```math
\lim_{D\to\infty}\frac{w}{Dn}=W,\qquad
  \lim_{D\to\infty}\frac1n\sum_{e\in\mathcal A} c(e/D)=M,\qquad
  \frac{k-(2+2/(l+1))M}{W-M}< f,\quad M<W.
```

Since $`x_*-2\alpha-\delta>0`$, (1) contradicts [the determinant inequality (4)](determinant.md#3-the-determinant-inequality) by choosing first $`\delta`$, then $`D`$, then taking $`N`$ sufficiently large. Thus at every good column a bounded list gives an active equation on at most $`d`$ slots.
