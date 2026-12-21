# Choosing one short normal through each point

[Theorems](README.md) · [Planar bound](planar.md) · [Plane incidences](incidence.md)

## 1. A first absolute moment

Use the box of [Theorem 2](README.md#1-results) and for this chapter suppose

```math
W\ge P^{2+100\kappa},\qquad A_3\ge P^\kappa,\qquad A_1\le P^{1+5\kappa}.
```

Let $`\mathcal X^\times`$ consist of the primitive points in the box with all three coordinates nonzero. Take arbitrary complex $`f_p`$ of mean zero on $`\mathcal D_{p,3}`$, normalized by $`\sum_p\|f_p\|_2^2=1`$. We prove

```math
\sum_{x\in\mathcal X^\times}\left|\sum_p f_p(x)\right|
  \ll_\kappa W P^{-1/2-\kappa/2}. \tag{5}
```

Set

```math
Z=\sqrt W,\quad L=Z/P,\quad C_i=Z/A_i,\qquad
\sigma(x)=\max_i |x_i|/A_i,\quad \rho(n)=\max_i|n_i|/C_i.
```

Here $`L\ge P^{50\kappa}`$, $`C_1 C_2 C_3=Z`$ and $`C_i\ge P^{45\kappa}`$. Each $`x\in\mathcal X^\times`$ has an integral normal $`n`$ with $`n\cdot x=0`$, $`n`$ primitive and $`\rho(n)\le10`$. Indeed $`n\cdot x`$ for integer $`0\le n_i\le10 C_i`$ has at most $`60Z+1`$ values for at least $`1000Z`$ choices. Take a difference and divide by the gcd. Such $`n`$ has at least two nonzero coordinates. Use $`\mathcal N`$ for all primitive vectors with this support property and $`\rho(n)\le10`$. Assign each $`x`$ to one of its normals in $`\mathcal N`$.

For a box of radii $`T_i`$ and a plane with primitive integer normal $`w`$, the reciprocal covolume of the plane lattice after scaling the box to unit size is comparable to

```math
\frac{T_1 T_2 T_3}{\max_i T_i |w_i|}.
```

Indeed the cross product of a lattice basis is $`\pm w`$ since the basis can be extended by a vector with dot product one with $`w`$. Scale the two vectors to obtain the formula. When the points span the plane, the count in the box is bounded by a constant times this quantity by [the lattice bound](planar.md#1-one-prime). For a sublattice of index $`p`$ divide the bound by $`p`$ if its points span. Reduction of the plane lattice onto the plane modulo $`p`$ is surjective by the same basis extension.

Thus $`n\in\mathcal N`$ has at most $`O(Z/\rho(n))`$ eligible points, also in rank at most one by primitivity. The count of normals with $`\rho(n)\le t`$ is $`O(Z t^3+A_1 t^2)`$, by counting nonzero coordinates and using $`C_2 C_3=A_1`$. Dyadic summation gives

```math
\sum_{n\in\mathcal N}(Z/\rho(n))^2\ll Z^3\log(2P). \tag{6}
```

There are only $`O(\log(2P))`$ scales since $`A_i,C_i`$ are bounded by fixed powers of $`P`$.

## 2. Directions in many planes

For $`v\in\mathcal D_{p,3}`$ let $`m_p(v)`$ count the members of $`\mathcal N`$ perpendicular to $`v`$ modulo $`p`$. Call $`v`$ exceptional if $`m_p(v)>L P^\kappa`$. We work for sufficiently large $`P`$ at fixed $`\kappa`$, since the claim for bounded $`P`$ follows by the triangle inequality.

* If these normals span three real dimensions, the count is $`O(Z/p)`$ by the index $`p`$ condition. Rank one gives at most two.
* At rank two the normals share a primitive integral normal $`x_0`$. If $`v`$ differs from the reduction of $`x_0`$, the modular constraint on this plane is of index $`p`$, so $`m_p(v)\ll 1/(p\sigma(x_0))\le A_1/p\le P^{5\kappa}`$.
* Otherwise $`m_p(v)\ll1/\sigma(x_0)`$. An exceptional direction therefore has a representative with $`\sigma(x_0)\ll 1/(L P^\kappa)`$.

Allowing also the six primitive axis points and the three coordinate planes, the number of exceptional directions per prime is

```math
\ll 1+\frac W{(L P^\kappa)^3}
  +\frac{A_1 A_2}{(L P^\kappa)^2}
  \ll P^{2-3\kappa}. \tag{7}
```

The last inequality uses $`A_3\ge P^\kappa`$ and $`Z=P L`$.

Let $`r_p(v)`$ count $`x\in\mathcal X^\times`$ reducing to $`v`$. We claim

```math
\sum_p\sum_{v\ {\mathrm{exceptional}}} r_p(v)^2
  \ll_\kappa W^2 P^{-1-2\kappa}. \tag{8}
```

When the points span three dimensions $`r_p(v)\ll W/P^2`$ by the index $`p^2`$ lattice bound. This estimate also holds for rank at most one, and suffices by (7). When the points span a plane, let its primitive normal be $`n`$. It has at least two nonzero coordinates since the points have all coordinates nonzero. In its plane lattice the modular direction condition has index $`p`$, so $`r_p(v)\ll Z/(P\rho(n))`$. This suffices as before if $`\rho(n)>10`$, since $`Z/P\le W/P^2`$. For each $`n\in\mathcal N`$ the number of possible directions in that plane modulo $`p`$ is $`p+1`$. Summing this last squared bound over primes and directions, even without exceptionality, costs $`O(Z^3\log(2P))`$ by (6). This gives (8) since $`L\ge P^{50\kappa}`$.

Set each $`f_p`$ to zero on its exceptional directions, writing $`f'_p`$ for the result. By (8) and Cauchy this costs $`O_\kappa(WP^{-1/2-\kappa})`$ in (5). The new means $`\mu_p`$ on $`\mathcal D_{p,3}`$ satisfy

```math
\sum_p |\mu_p|\ll P^{-1/2-3\kappa/2},
```

by (7), Cauchy and the zero mean before deletion.

## 3. Using the planar estimate

For each $`n\in\mathcal N`$ restrict $`f'_p`$ to the projective line of directions perpendicular to $`n`$ modulo $`p`$ and subtract its mean there. The sum of the squared counting norms of all these tests over $`n,p`$ is at most $`L P^\kappa`$, by the multiplicity cutoff.

Use an integer basis of the plane lattice. The primitive $`x`$ in the plane have primitive plane coordinates and the basis identifies the modular line with $`\mathcal D_{p,2}`$. The box section is contained in an ellipse of area in these coordinates

```math
\ll Z/\rho(n)\le A_1 A_2\le P^{2+10\kappa}
```

by the covolume formula, using a circumscribed ball in the scaled picture. Apply (1) on each plane. On summing over the assigned points we obtain a sum of squares for the centered contributions at most

```math
\ll P^{1+10\kappa} L P^\kappa= Z P^{11\kappa}.
```

This suffices in (5) by Cauchy with $`|\mathcal X^\times|\ll W`$, since $`W/P=Z L`$.

## 4. The means on the planes

Put $`g_p=f'_p-\mu_p`$ and for $`u\in\mathcal D_{p,3}`$ put

```math
h_p(u)=p^{-1/2}\sum_{v\perp u}g_p(v).
```

Then $`\|h_p\|_2=\|g_p\|_2`$. Indeed each direction occurs on $`p+1`$ lines, two different directions have exactly one common line, and $`g_p`$ sums to zero. The means in §3 are $`\mu_p+\sqrt p\,h_p(n)/(p+1)`$. The $`\mu_p`$ part is already bounded.

Each direction of $`n`$ modulo $`p`$ has at most

```math
O(1+Z/p^2+A_1/p)\ll P^{5\kappa}
```

representatives in $`\mathcal N`$. Use the index $`p^2`$ bound in rank three, the plane bound with index $`p`$ and $`C_2 C_3=A_1`$ in rank two, and primitivity in rank one. Here $`Z\le P^{3(1+5\kappa)/2}`$. Therefore

```math
\sum_{n\in\mathcal N}\left(\sum_p |h_p(n)|/\sqrt p\right)^2
  \ll P^{5\kappa}
```

by Cauchy and $`\sum_p\|h_p\|_2^2\le1`$. Multiply each inner sum by $`O(Z/\rho(n))`$ for the assigned points, and use (6) with Cauchy. The cost $`O(\sqrt{Z^3 P^{5\kappa}\log(2P)})`$ suffices in (5). This completes the proof.
