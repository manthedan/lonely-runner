# A correlation estimate on the remaining lattice

[Main results and proof index](README.md)

We use ordinary linear observations with all their levels. Write $`q=a/b>0`$ in lowest terms and $`J_q=\operatorname{diag}(1,\ldots,1,q)`$ in dimension $`n\ge2`$. Multiplication of time by $`q`$ acts on the infinite-level lattice by this real transformation, with the rational change of integral module and of orientation described in [the change of time](incidence.md). In this chapter fix a finite principal level $`M`$ and assume $`\gcd(ab,M)=1`$.

## 1. The linear action

On the ordinary $`\mathrm{SL}_n`$ lattice with its levels the correlation of two level-$`M`$ tests with zero means and $`L^2`$ norms at most one is

```math
O_{n,M}((ab)^{-\delta}) \tag{5}
```

for some $`\delta>0`$.

Here is a proof which needs an estimate only for determinant-one rational matrices. Condition on the source at level $`M`$. At the primes dividing $`ab`$ the source orientation is Haar and independent. Thus in a source basis the target lattice before applying $`J_q`$ is given by the following random module $`L`$.

* For $`p^k\parallel a`$, adjoin $`p^{-k}`$ times a uniform primitive vector modulo $`p^k`$. This gives a cyclic superlattice of index $`p^k`$.
* For $`p^k\parallel b`$, impose one congruence modulo $`p^k`$ by a uniform primitive row, giving a sublattice of index $`p^k`$.
* Elsewhere the module is unchanged.

The choices are independent across these primes. In fact the local integrality test on a rational column $`c`$ with finite orientation $`\Gamma`$ is $`J_q\Gamma c\in\mathbb Z_p^n`$. The distinguished column of $`\Gamma^{-1}`$ in the first case and row of $`\Gamma`$ in the second are uniform primitive vectors, by the transitivity of the special linear group. In a rational basis $`C`$ of $`L`$ of determinant $`b/a`$, the target has frame $`J_q B C`$ for source frame $`B`$, with level obtained from $`J_q\Gamma C`$. At primes dividing $`M`$ this uses only the old level. Different choices of $`C`$ give the same target.

Take two conditionally independent targets $`T_1,T_2`$ from this source. For any mean-zero target function $`F`$, the squared norm of its conditional expectation is $`\mathbb E[F(T_1)\overline{F(T_2)}]`$. Each pair law is invariant under simultaneous left $`\mathrm{SL}_n(\mathbb R)`$, since the source law is invariant and the real transformation intertwines the actions by conjugation. Moreover the two frames at level $`M`$ differ on the right by an element $`R\in\mathrm{SL}_n(\mathbb Q)`$, because the common left factor cancels. Their joint law is therefore a mixture of the invariant probabilities on the countably many such diagonal orbits, one for each double coset by the principal group. Indeed each orbit has finite volume since the group and its rational conjugate are commensurable. Its projection to either coordinate is a finite cover with uniform conditional law. Its contribution to this expectation for $`\|F\|_2\le1`$ is bounded in absolute value by the mean-zero norm of the normalized Hecke operator for $`R`$ or its inverse.

We apply [Clozel, Oh and Ullmo, Theorem 1.1](https://ullmo.ihes.fr/publications/COU-Invent.pdf#page=3) to $`\mathrm{SL}_n`$ and the principal congruence subgroup of level $`M`$. The group is split, simply connected and almost simple of positive rational rank, with noncompact real group. Use the single root giving the largest spread of elementary divisor exponents in the positive chamber. For

```math
h_p=\max\{0,-\nu_p(R_{ij}):1\le i,j\le n\}
```

the spread $`k_p`$ is at least $`h_p`$ and the same for the inverse. The explicit rank-one spherical function on page two of that paper gives a bound by a constant times

```math
\prod_p (1+k_p)\,p^{-k_p/4}
  \ll \prod_p p^{-h_p/8}. \tag{6}
```

Indeed the square root loss of the rank-one bound is allowed at every prime, and the extra factors are absorbed for all large primes, with a fixed constant at the others.

In the two-target construction $`R`$ differs from $`C_1^{-1}C_2`$ only by integral changes on both sides, so $`h_p`$ is the least $`h\ge0`$ with $`p^h L_2\subseteq L_1`$ locally. If $`p^k\parallel ab`$, the chance that $`h_p\le h`$ for $`0\le h\le k`$ is $`O_n(p^{-(k-h)})`$. For superlattices, fix the first primitive line as the first coordinate line. The second vector must then have all transverse entries divisible by $`p^{k-h}`$. For sublattices fix the second defining row as the first coordinate covector. The first row must have all remaining entries divisible by $`p^{k-h}`$, by testing the inclusion on the other standard columns. Uniform primitive vectors give the stated estimates. Thus $`\mathbb E p^{-h_p/8}\ll_n p^{-k/8}`$ by a geometric sum, with independence across the primes. Averaging (6) gives $`O_{n,M}((ab)^{-1/16})`$ since fixed factors per prime can again be absorbed. Taking square roots and applying Cauchy–Schwarz proves (5).

This argument permits any fixed real matrix of determinant $`q`$ in place of $`J_q`$ at infinity. The local changes may also be written in arbitrary integral frames, with extra fixed transformations of the old level. All that is needed is the stated module distribution at primes dividing $`ab`$, common real left action and equivariance at the other levels.

## 2. A torus of shears

On the incidence of one fixed primitive homogeneous column in dimension $`n+1`$, remove its span and use a basis starting with that column. At fixed prescribed real and finite column, the remaining lattice has the form

```math
\begin{pmatrix}1&t\\0&B\end{pmatrix},\qquad
B\in\mathrm{SL}_n(\mathbb R),\quad
t\in\mathbb R^{1\times n},
```

with invariant law modulo the integral principal stabilizer. Thus $`t`$ is uniform modulo $`M`$ in a chosen level-$`M`$ frame of the lower lattice. This is [the linear fiber calculation](../pair-incidence/fiber.md#3-the-linear-fiber). The real frame choices can depend on the marked column. In the application the action on the real fiber is by the block matrix $`\operatorname{diag}(1,J_q)`$ between those choices. At primes dividing $`ab`$ the action in the prescribed finite frames is also $`\operatorname{diag}(1,J_q)`$, as checked in [the incidence calculation](incidence.md).

For functions independent of $`t`$, centering on the fiber is just centering on the linear lattice in §1. It suffices for the rest to consider bounded functions supported in fixed lower frame charts, with a single Fourier character $`e^{2\pi i t m/M}`$ for a fixed nonzero integral column $`m`$. Take arbitrary such modes in the two tests. We claim the correlation is $`O_{m}(1/b)`$ times the product of the suprema.

In fact condition on the finer orientation, keeping the prescribed column, at any fixed level divisible by $`Mab`$. In source lower charts one may average the shear uniformly over a cell of this finer level. This follows either from the same stabilizer description there or by representing the finer fiber using the old real lower basis and the remaining finite orientation. More explicitly, start with $`t`$ uniform modulo $`M`$ and an independent Haar lift of the orientation in the old frame. Add $`M h`$ to $`t`$ with $`h`$ chosen independently and uniformly modulo $`ab`$, and right-multiply the finite orientation by the same integral shear. This represents the original point. Haar invariance of the lifts leaves the new orientation independent of the new $`t`$, which now runs over a cell of side $`Mab`$. At the target the row is

```math
t'=t C+c
```

in its lower chart, where $`C`$ is a basis of the new quotient module and $`c`$ is a rational row. Both are determined by the linear data and the finite orientation, independently of $`t`$. Indeed rational column lifts are chosen before evaluating the real frame. They have denominators dividing $`a`$ by the integrality test, and the first frame column stays fixed. Consequently the character pairing integrates to zero unless $`m=C m'`$ for the target frequency $`m'`$ in its chart. This requires $`m\in L`$. At every $`p^k\parallel b`$ the uniform row defining $`L`$ must annihilate $`m`$ modulo $`p^k`$. The probability is at most

```math
\frac{p^{\min(k,\nu_p(\gcd_i m_i))}}
{p^k(1-p^{-n})}. \tag{7}
```

The product is $`O_m(1/b)`$ since $`n\ge2`$. If just one of the tests has zero mode and the other nonzero the correlation is zero. This proves the claim. On ratios $`q`$ in a fixed compact subset of $`(0,\infty)`$, $`1/b\ll h(q)^{-1}`$.

Thus all centered fiber tests from the dense family of bounded local tests with finite Fourier expansions have power decay on every fixed compact interval of positive ratios. These estimates include any other independent ordinary linear factors by products and §1, using that a centered product decomposition has at least one centered factor.
