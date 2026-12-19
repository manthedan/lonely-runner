# A lattice for each direction

[Overview](README.md) · [Pair estimate](pairs.md)

## 1. Component data

Use [the process and weights](README.md#1-result). As in [marking several classes](../prime-lattices/classes.md#1-marking-a-tuple) fix a number of classes and give a color to each member of an ordered tuple above a fixed positive threshold of weight. Weight by summing over all such tuples on each sample, and normalize to probability when possible. Condition on their speed intensity measures. We retain the simultaneous projection laws and the factorial product law for any one color, including its Haar finite marks. In a real ergodic component the speed measures are the prescribed ones for these colors and their complement. Fix one color, of rate $`c>0`$.

We recall the conclusions from [frequency support](../prime-lattices/support.md) and [the direction space](../prime-lattices/drift.md), through the exclusion of dimension one. They apply in all dimensions. Use the displacement frequencies $`a(h)`$ of this color in the marked ergodic component, normalized by $`c`$, with $`a(0)=1`$. Given $`0<\zeta<1/4`$ we can work on the invariant condition $`\nu([0,\delta])<\zeta`$ for their limiting frequency distribution $`\nu`$, using fixed small $`\delta>0`$. These conditions exhaust almost all the components as $`\delta\downarrow0`$. Write

```math
H=\{h:a(h)\ge\delta\},\qquad D=\langle H\rangle,\quad
V=D\otimes_{\mathbb Z}\mathbb Q,\qquad n=\dim V.
```

Then $`D`$ is finitely generated and torsion free. The group $`V`$ is embedded in $`\mathbb R\times\mathbb A_f`$ with physical real coordinate $`L`$ and finite coordinates $`\lambda`$. All real spans below use abstract extension of scalars.
There is a direction $`u\in V_{\mathbb R}`$, $`L(u)=1`$, such that with $`P(v)=v-L(v)u`$ the body and ratio

```math
B=\overline{\operatorname{conv}}P(H),\qquad
M=\frac{\operatorname{vol}_{n-1}(B)}
{\operatorname{covol}_n\{(L(v),P(v)):v\in D\}}
```

have $`B`$ compact, symmetric with relative interior in $`\ker L`$, and $`0<M<\infty`$. Let $`U\subset V`$ be the smallest rational subspace with $`u\in U_{\mathbb R}`$. Set $`r=\dim U\ge2`$, $`D_U=D\cap U`$ and $`B_U=B\cap U_{\mathbb R}`$. Thus $`u`$ has rationally independent entries in any rational basis of $`U`$. In the projection to residue zero modulo $`d`$ one has

```math
V'=V,\qquad u'=u,\qquad dB'=B,\qquad
dD'=D\cap\lambda^{-1}(dK),\qquad [D_U:dD'_U]=d,
  \quad\overline{\lambda(D_U)}=K. \tag{3}
```

In particular $`n,r,M`$ are unchanged. Work on a positive-probability restriction by such invariant conditions for the selected colors with $`n,r`$ fixed and $`M`$ bounded above. We will impose finitely many more invariant conditions, always retaining positive probability. Probabilities for pair events after any fixed restriction are bounded by a constant times their probabilities before it.

## 2. Real and finite coordinates

Use the joint [stationary extension](../prime-lattices/lattices.md#1-the-two-sided-system-of-projections) to components $`\xi_q`$ at positive rational indices, with $`\xi_{q/d}`$ the projection of $`\xi_q`$ modulo $`d`$ at zero. The spaces $`V,U`$ and the direction agree across all positions, with $`B(\xi_q)=q B(\xi_1)`$.

In a basis of $`D_U(\xi_1)`$ use column coordinates $`v\in\mathbb Q^r`$. At infinity extend the physical row $`L`$ to a matrix of determinant one by rows $`\rho_\infty`$ annihilating $`u`$. Choose these rows so that the covariance of $`\rho_\infty v`$ for normalized volume on $`B_U`$ is a scalar multiple of the identity. This is possible by the interior condition, a linear normalization and a common scaling. With fixed basis all choices differ by $`SO(r-1)`$ on the left in the second block. Use uniform choice, randomizing also the orientation of the basis with equal probabilities. The inradius of $`\rho_\infty B_U`$ is positive and independent of the choices.

Write $`D(q)=q^{-1}D_U(\xi_q)`$ in the original basis. As in [the recovery of the finite coordinates](../prime-lattices/lattices.md#2-recovering-the-second-finite-coordinate), one has

```math
D(q/d)=D(q)\cap\{v:q\lambda(v)\in dK\},\qquad
[D(q):D(q/d)]=d.
```

At a prime $`p`$ the physical row $`\lambda_p`$ takes $`\mathbb Z_p^r`$ onto $`\mathbb Z_p`$. Its integral kernel $`E_p`$ is a direct summand of rank $`r-1`$. The span $`M_j`$ of $`D(p^j)`$ over $`\mathbb Z_p`$ contains $`\mathbb Z_p^r`$ with index $`p^j`$ and maps onto $`p^{-j}\mathbb Z_p`$ by $`\lambda_p`$. Thus its kernel for this map is still $`E_p`$.
For $`y_j\in M_j`$ with $`\lambda_p y_j=p^{-j}`$, the vectors $`p^j y_j`$ are compatible modulo $`p^j E_p`$ since $`p y_{j+1}-y_j\in E_p`$. Their limit is the unique $`u_p`$ giving

```math
\lambda_p u_p=1,\qquad
M_j=E_p+p^{-j}\mathbb Z_p u_p\quad(j\ge0).
```

Complete $`\lambda_p`$ to a determinant-one integral matrix by rows $`\rho_p`$ killing $`u_p`$, using the uniform choice under $`SL_{r-1}(\mathbb Z_p)`$ on the second block. Use independent choices at every place and for each selected color, conditional on the data and orientations.

For arbitrary $`q`$ the local span of $`D(q)`$ is $`E_p+q^{-1}\mathbb Z_p u_p`$. Indeed for integers this follows by the index, and for fractions by imposing the extra conditions on the physical row, which act separately at the finitely many relevant places by CRT. Rational lattice membership can be tested on all the local spans. Hence

```math
D(q)=\{v\in\mathbb Q^r:q\lambda(v)\in K,\ \rho_f(v)\in K^{r-1}\},
  \qquad \rho_f=(\rho_p)_p. \tag{4}
```

All choices may be made measurably. Use countable generators and rational relations for bases, limits of finite congruence lifts at each prime and ordinary positive definite matrix operations for the covariance.

## 3. The action

Use $`g`$ for the transpose of the resulting matrix of forms, a point of $`SL_r(\mathbb A)`$ where $`\mathbb A=\mathbb R\times\mathbb A_f`$. Thus $`v^{\mathsf T}g`$ is a vector in its row lattice. We take the left quotient by $`SL_r(\mathbb Q)`$. A vector is called ordinary when all its finite coordinates are integral. The ordinary vectors correspond to $`D_U(\xi_1)`$ by (4).

After multiplying all indices of the extension by $`q`$ use the columns of $`q C`$ as the new basis, with $`C`$ a basis matrix of $`D(q)`$ of positive determinant $`1/q`$, given by the index formula. The new matrix is distributed by the rule

```math
g'=C^{\mathsf T}g\operatorname{diag}(q,1,\ldots,1).
\tag{5}
```

Indeed the physical form is correct, and the new real auxiliary rows are $`\rho_\infty C`$, which still kill the drift and have the same normalized shape since $`B'_U=q B_U`$. In particular the inradius above is invariant, so take a common strictly positive lower bound in a further positive-probability restriction. At each prime the rows $`\rho_p C`$ also have the correct normalization by determinant one and (4), since the new modules are $`C^{-1}D(qs)`$ at index $`s`$. These choices intertwine all the compact rotations used above and preserve orientations. At $`q=1`$ this proves independence of the initial basis in a fixed orientation, and uniform orientation is preserved by transport.

For $`q=t^r`$ with $`t\in\mathbb Q_{>0}`$ we have $`t C\in SL_r(\mathbb Q)`$, so (5) shows that the quotient law is invariant under right multiplication by

```math
a_r(t)=\operatorname{diag}(t^{r-1},t^{-1},\ldots,t^{-1}).
```

For several colors take $`R`$ a common multiple of their ranks $`r_i`$. The joint law is invariant by the simultaneous actions $`a_{r_i}(t^{R/r_i})`$. Each individual law still has the full invariance just stated.
