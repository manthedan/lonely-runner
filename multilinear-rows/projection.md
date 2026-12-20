# Free coordinates for the partition

[The theorem](README.md) · [Choosing rows](rows.md)

We need to partition points that may lie on a curve or other proper algebraic set. A projection to some of their coordinates suffices. The following argument only uses the collection of polynomials to be tested and a bound on their degrees.

## 1. Statement

Use a list of $`\asymp_* P^u`$ points $`z\in\mathbb R^s`$ with $`s`$ fixed, allowing repetitions and counting with multiplicities. Suppose that no one point has more than $`P^{u-\xi}`$ occurrences, for a fixed $`\xi>0`$. Let $`\mathcal F`$ be any collection of real polynomials of bounded degree on these coordinates. It can vary with $`P`$. Suppose for some fixed $`\eta>0`$ every $`F\in\mathcal F`$ vanishes at most $`P^{u-\eta}`$ times.

**Lemma 2.** On a subsequence we can restrict to $`\asymp_* P^u`$ points and choose $`a\ge1`$ coordinates $`x`$ among the original $`s`$ with the following properties.

1. For some fixed $`\lambda>0`$, any nonzero polynomial of degree at most $`P^\lambda`$ in $`x`$ vanishes on at most $`P^{u-\lambda}`$ of the retained points.
2. For each $`F\in\mathcal F`$ there is a nonzero polynomial $`A_F(x)`$ of degree $`\lesssim1`$ such that $`F(z)=0`$ implies $`A_F(x)=0`$ on the retained points. The subpower degree bound is uniform, including when $`\mathcal F`$ is infinite.

Here a bound $`\lesssim1`$ means $`P^{o(1)}`$. All later restrictions to subsets of the retained list inherit both properties.

## 2. Selecting coordinates

Process the coordinates one at a time, starting with an empty list of free coordinates. Keep property 1 for the free coordinates and a point count $`\asymp_*P^u`$. If adding the next coordinate preserves property 1 with some fixed positive exponent, add it. Otherwise on a subsequence some nonzero polynomial $`f(x,y)`$ of degree $`P^{o(1)}`$ in the free coordinates and this next coordinate $`y`$ vanishes on $`\gtrsim P^u`$ points. This follows by testing possible exponents tending to zero. Restrict to those points.


By property 1 this polynomial must have positive degree in $`y`$. Discard the points where its leading coefficient in $`y`$ vanishes, a power saving in number. Record the polynomial and leave $`y`$ out of the free coordinates. The earlier properties persist at each of the finitely many steps.

At the end each coordinate $`y_i`$ outside the final list $`x`$ satisfies a relation $`f_i(x,y_i)=0`$ of subpower degree, with leading coefficient nonzero throughout the retained list. Thus the number of possible full points above one value of $`x`$ is at most a product of these degrees, again subpower. In particular $`x`$ has at least one coordinate by the multiplicity hypothesis.

## 3. Removing identically vanishing branches

For $`F\in\mathcal F`$ we want to eliminate the $`y_i`$ from $`F=0`$. A relation $`f_i`$ could have factors on which $`F`$ vanishes identically. We handle all such cases at once.

Use the algebra over $`\mathbb R(x)`$ obtained by adjoining variables $`Y_i`$ with the separate relations $`f_i(x,Y_i)=0`$. It has basis the monomials with exponent below $`\deg_{Y_i}f_i`$ in each variable. Its dimension is $`P^{o(1)}`$. Take the characteristic polynomial of multiplication by $`F(x,Y)`$ in this basis and clear denominators using only powers of the leading coefficients. The result has the form

```math
t^{e_F} Q_F(x,t),\qquad Q_F(x,0)=A_F(x)\ne0
  \quad\text{as a polynomial}.
```

All degrees are $`P^{o(1)}`$, uniformly. Indeed reduction of a basis monomial times $`F`$ uses only boundedly many successive reductions of the highest powers per variable, since $`F`$ has bounded degree. The matrix then has a common denominator of subpower degree with numerators of subpower degree. Taking its characteristic polynomial and clearing denominators multiplies these bounds by at most a subpower factor.


Cayley–Hamilton gives

```math
F(z)^{e_F}Q_F(x,F(z))=0
```

at every retained point. This follows also by specializing the matrix first, since none of the denominators used can vanish there and the coordinate tuple satisfies the defining relations.

The polynomials $`Q_F(x,F(z))`$ in the original $`s`$ coordinates span a real space of dimension $`P^{o(1)}`$, by the uniform degree bound. Select a basis among them and discard the points with $`F(z)=0`$ for any of the corresponding $`F`$. This costs at most $`P^{u-\eta+o(1)}`$ points. Now all basis polynomials vanish throughout the retained list by the last display. Consequently $`Q_F(x,F(z))=0`$ there for **every** $`F\in\mathcal F`$, even at its zeros. At those zeros this gives $`A_F(x)=0`$, proving property 2.

## 4. Open cells

Take $`R=\lfloor P^\rho\rfloor`$ for a fixed $`0<\rho<\lambda`$. Use [polynomial partitioning, Theorem 0.1 in Guth](https://arxiv.org/pdf/1410.8871#page=1) on the projected list in $`\mathbb R^a`$. We obtain a nonzero polynomial of degree at most $`R`$ with at most $`\lesssim P^u/R^a`$ occurrences in each open component of the complement of its zero set. Multiplicities are allowed by [the perturbation argument](../clique-rows/rows.md#2-the-polynomial-partition). The boundary costs at most $`P^{u-\lambda}`$ points.


For each $`F`$, property 2 and [Barone and Basu, Theorem 1.1](https://arxiv.org/pdf/1104.0636#page=3) imply that its zeros among the retained points project into at most

```math
\lesssim R^{a-1} \tag{5}
```

open components. Indeed the zero set of $`A_F`$ has real dimension $`a'\le a-1`$ when nonempty. Use one sign test given by the partitioning polynomial, and $`E=\max(1,\deg A_F)`$ with $`2E\le R`$ eventually. Each open component met contains a component of a strict sign condition on the zero set. Their count is $`O_a(E^{a-a'}R^{a'})`$, giving (5).
