# One lattice and four translates

[Statement](README.md) · [Maps](maps.md) · [The lists](lists.md)

## 1. The lattice

Write an adèlic point of rank two as $`(x,y;z,\beta)\in\mathbb R^2\times F^2`$. The physical coordinates are $`x,z`$ and the hidden ones are $`y,\beta`$. Use the lattice

```math
\Gamma=\{(n g_\infty,n g_f): n\in\mathbb Q^2\}
```

for rational rows $`n`$. The real basis $`g_\infty`$ is a measurable representative of a Haar random unimodular real lattice and $`g_f`$ is independently Haar on $`SL_2(K)`$. The law does not depend on the representative by invariance under integer changes of basis of determinant one. The lattice has covolume one by the rational diagonal fundamental domain $`[0,1)^2\times K^2`$ before the basis changes.

We give details of the distributional facts used here. On taking both finite coordinates integral, one gets exactly the integer rows. Thus for nonnegative Borel $`H`$ supported in $`\mathbb R^2\times K^2`$ we have

```math
\mathbb E\sum_{v\in\Gamma\setminus0}H(v)
  =\int H. \tag{3}
```

This is the [primitive mean value calculation](../prime-branches/README.md#2-a-marked-lattice). The contribution from positive integer multiples $`d`$ of primitive rows has real density $`1/(\zeta(2)d^2)`$ and the finite coordinates are uniform on $`d`$ times the primitive vectors in $`K^2`$. Those sets have these same volumes and partition up to a null set. Since multiplying a lattice by a nonzero rational preserves it and preserves volume on the combined space, (3) extends to unrestricted finite coordinates by exhaustion.

The lattice law is unchanged by multiplying both physical coordinates by a positive rational $`q`$, leaving the hidden coordinates fixed. It suffices to use $`q=1/p`$ at a prime. As in [the projection calculation](../prime-branches/README.md#4-projection-at-a-prime-outside-e), let $`B`$ be a basis matrix of positive determinant $`p`$ of the integer rows whose first finite coordinate is divisible by $`p`$. The resulting real and finite matrices are

```math
B g_\infty\operatorname{diag}(1/p,1),\qquad
B g_f\operatorname{diag}(1/p,1)
```

and belong to $`SL_2(\mathbb R),SL_2(K)`$ respectively. The rational rows still index the whole lattice. The law of these data modulo simultaneous left $`SL_2(\mathbb Z)`$ is invariant under the right real special linear group since the transformation intertwines this action with its conjugate. The uniqueness of this invariant probability follows by reducing the finite frames modulo each integer. Each reduction gives a single homogeneous space by surjectivity of integer reduction, as shown in the cited calculation. This verifies the asserted invariance.

## 2. The translates

Conditionally on $`\Gamma`$, take three independent uniform points $`\tau_A,\tau_B,\tau_C`$ of the compact group $`(\mathbb R^2\times F^2)/\Gamma`$. Use also

```math
\tau_D=\tau_A+\tau_B-\tau_C.
```

Every three are conditionally independent uniform. Take the two [random maps](maps.md) independently of all this data. For each $`i=A,B,C,D`$ start with the points of the corresponding coset and keep just

```math
-w_i/2<y<w_i/2,\qquad \beta\in K. \tag{4}
```

Record the following observed coordinates, using the same map each time it occurs.

```math
\begin{array}{c|cc}
  &\text{time}&\text{finite label}\\ \hline
  A       &x& J_f(z)\\
  B       &J(x)& z\\
  C       &x& z\\
  D       &J(x)& J_f(z)
\end{array} \tag{5}
```

Conditional on the maps and lattice, a uniform translate has mean equal to Haar volume before applying (4)–(5), by integrating over a fundamental domain. This gives the intensity $`w_i\,dg`$ for each observed list conditionally on the same data. In particular the maps are used only at admissible inputs, and the union is locally finite. For the same translate the factorial pair formula before restriction follows after averaging also the lattice, by integrating first over the translated position of the initial point and then applying (3) to the nonzero differences. As the maps preserve volume, (4)–(5) give the product pair formula within each list. Across different lists it follows already from conditional independence of the two phases and the first intensities. Thus the model is simple with the claimed pair laws.

Since the phase of $`D`$ remains uniform given any two of the other phases and the maps and lattice, the two conditional intensity assertions of (1) follow for these lists.

## 3. Symmetries

For translation by $`(-s,-a)\in G`$, put $`b=J^{-1}(s)`$ and $`d=J_f^{-1}(a)`$. Use the recentered maps in [(2)](maps.md#1-on-the-line) and its finite version. Subtract the following physical shifts from the original cosets, without changing their hidden coordinates.

```math
A:(s,d),\qquad B:(b,a),\qquad C:(s,a),\qquad D:(b,d).
```

The first two shifts sum to the sum of the last two, preserving the relation among phases. Conditional on the lattice and both original maps the three shifted phases are still independent uniform, hence independent of the new maps given the lattice. The formulas (5) now yield exactly the required translation. The recentering identities modulo null sets suffice since the shifted positions have absolutely continuous first intensities even conditional on all the original map data.

For dilation by a positive rational $`q`$ multiply both physical coordinates by $`q`$ on the lattice and on the translates. Use the conjugated maps $`t\mapsto qJ(t/q)`$ and $`z\mapsto qJ_f(z/q)`$. The phase relation and conditional uniform laws hold by the induced group isomorphism. The lattice and map laws are preserved by §1 and (2), proving the assertion. In particular on restricting to the ordinary cell one may retain any prescribed prime residue of the finite labels, subtract the residue and divide both coordinates by the prime. This gives the same ordinary law.
