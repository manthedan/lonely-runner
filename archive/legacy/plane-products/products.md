# Weighted inequalities and products of groups

[Main results and proof index](README.md)

For $`w\in[0,1]^k`$, $`k\ge1`$, write

```math
s=\sum_i w_i,\qquad w_*=\max_i w_i,\qquad
b_*=\max(s/2,w_*),\qquad
\Phi(w)=(1-b_*)_+(1-s+b_*)_+.
```

A useful equivalent formula is

```math
\Phi(w)=(1-s/2)_+^2-(w_*-s/2)_+^2. \tag{1}
```

Indeed if $`s\ge2`$ both positive parts vanish, while in the dominant case $`w_*>s/2`$ we use the difference of two squares.

## 1. A finite abelian $`p`$-group

Let $`q=p^a`$ with $`p`$ prime and $`a\ge1`$. On an abelian group $`G`$ of order $`q`$ take integral linear forms $`L_i(x,y)=m_i x+n_i y`$ with reductions modulo $`p`$ nonzero and pairwise nonproportional. Let $`x,y`$ be independent uniform elements of $`G`$, and let $`f_i:G\to[0,1]`$ have means $`w_i`$. Then

```math
\mathbb E\,\Phi((f_i(L_i(x,y)))_i)
\ \ge\ (1-s/2)_+^2-
  \max\left\{(w_*-s/2)_+^2,\ \frac{(k-2)_+^2}{4p^2}\right\}
\ \ge\ \Phi(w)-\frac{(k-2)_+^2}{4p^2}. \tag{2}
```

First take all $`f_i=h_i/M`$ with $`M=p^b`$, $`b\ge0`$ an integer and $`h_i`$ integer valued. Put $`Q=qM`$, $`H_i=\sum_{r\in G}h_i(r)=Q w_i`$. Apply [the comparison of ranks](formal.md) and then [the rank bound](rank.md). The left side of (2) dominates the rank in characteristic $`p`$ divided by $`Q^2`$, which gives exactly its middle expression. Approximate arbitrary $`f_i`$ uniformly by such functions with $`b\to\infty`$ and use continuity.

The error in the last inequality can also be avoided whenever $`w_*\ge s/2`$. More generally for pairwise independent $`[0,1]`$-valued variables $`U_i`$ with means $`w_i`$, one always has

```math
\mathbb E\Phi(U)\ge(1-w_*)(1-s+w_*)_+. \tag{3}
```

Indeed $`\Phi(U)\ge(1-U_j)(1-\sum_{i\ne j}U_i)`$ for every $`j`$. If no entry dominates, use (1) and the difference of squares when the right side is positive. Otherwise the dominant index gives the largest nonnegative such product since its distance from half the sum is minimal. Take expectations at a fixed $`j`$ of largest mean and use nonnegativity. The evaluations above are pairwise independent since each two-row determinant is a unit modulo $`q`$ and multiplication by $`q`$ kills the whole group.

## 2. A rule for products

Write the desired inequality on a compact abelian group as

```math
\mathbb E\,\Phi((f_i(L_i(x,y)))_i)\ge\Phi(w)-\epsilon, \tag{4}
```

using Haar probability, independent $`x,y`$ and measurable functions to $`[0,1]`$. Suppose it holds on two groups for every such list of functions, with respective errors $`\epsilon_1,\epsilon_2`$. Then it holds on their product, with forms acting componentwise and error $`\epsilon_1+\epsilon_2`$.

To see this fix the second coordinates. Apply (4) in the first coordinates. The new functions on the second group are simply the first-coordinate averages, so another application proves the assertion. This is why the weighted expression on the left of (4) matters. When the forms have Haar marginals in every coordinate, the same rule holds for a countable product with summable errors. Test first functions depending on finitely many coordinates, then approximate in $`L^1`$ with the same bounds on values, using uniform continuity of $`\Phi`$ and the Haar marginals.

Thus on a finite abelian group $`G`$ of order $`n`$ with reductions as in §1 at every $`p\mid n`$, the decomposition into primary components gives the error

```math
\frac{(k-2)_+^2}{4}\sum_{p\mid n}\frac1{p^2}. \tag{5}
```

A factor $`\mathbb Z_p`$ with its Haar probability is also allowed, using the same error as for a single power of $`p`$. Approximate there by functions at finite levels, which is legitimate by surjectivity of the forms. In these statements one may choose the coefficients separately at each prime, using $`p`$-adic integers on $`\mathbb Z_p`$.

## 3. Compact abelian groups

For a compact abelian group $`G`$ let $`\mathcal P(G)`$ consist of the primes $`p`$ for which $`G`$ has a continuous character of order $`p`$. Take integral forms nonzero and pairwise nonproportional over $`\mathbb Q`$, with these conditions also holding modulo every $`p\in\mathcal P(G)`$. Then (4) holds with error $`\tfrac14(k-2)_+^2\sum_{p\in\mathcal P(G)}p^{-2}`$.

First consider functions on a torus. Each form and each pair of forms has Haar marginals by the rational rank conditions. For continuous functions use the finite subgroups of points killed by a prime $`p\to\infty`$. All sufficiently large primes meet the conditions for §1, and the error there tends to zero independently of the dimension. The averages converge to the torus integrals by Riemann sums. This proves (4) with zero error on tori. Use (5) and the product rule for a product of a torus and a finite abelian group.

In general approximate by functions of finitely many continuous characters. Here are the details. Continuous characters separate points by Pontryagin duality, so their span is uniformly dense in the continuous functions by Stone–Weierstrass. The joint image of any finite list of them is a closed subgroup of a torus, hence a product of a torus and a finite abelian group. Indeed it is the common kernel of its annihilator in the integer character lattice, and one can apply Smith normal form to that subgroup. Every prime dividing the order of the finite part belongs to $`\mathcal P(G)`$ by pullback. The result for continuous functions now follows by applying the previous paragraph on a common such image and taking uniform approximations, clipping values to $`[0,1]`$.

The Haar marginals for each form and each pair on $`G`$ follow likewise by testing on each such image. Thus approximation in Haar $`L^1`$ by continuous functions, with values clipped to the same interval, proves the measurable assertion both here and on tori.
