# Slopes at every place

[Statement and proof index](README.md)

## 1. The affine lattice

Use [the lattice in Four Cosets](../four-cosets/model.md#1-the-lattice) with coordinates written as $`(s,h)\in G^2`$. Thus

```math
\Gamma=\{(n g_\infty,n g_f):n\in\mathbb Q^2\}
```

in real and finite blocks, with $`g_\infty`$ a measurable basis of a Haar unimodular lattice in the plane and $`g_f`$ independently Haar in $`SL_2(K)`$. Take a uniform translate $`\mathcal L=\Gamma+\tau`$ conditional on $`\Gamma`$. The first and ordered factorial pair intensities of $`\mathcal L`$ are Haar and product Haar. Indeed integration over the translate unfolds the first point. For pairs the other point differs by a nonzero lattice vector, whose summed intensity averaged over $`\Gamma`$ is Haar by (3) of the cited construction.

Keep the rows with $`h\in W=(1,2)\times K`$. Give a row position $`x=s/U(h)`$ and mark $`h`$. At every finite place $`p`$, $`U(h)_p=1+p h_p`$ is a unit. At the real place $`U(h)_\infty=h_\infty`$. The intensity and the ordered factorial pair intensity therefore transform into

```math
dx\,\alpha(dh),\qquad (dx\,\alpha(dh))^{\otimes 2},
  \qquad \alpha(dh)=1_W(h) h_\infty\,dh.
```

This gives local finiteness and simplicity. In fact any two points have different positions at **each** place. The same is true of their marks by atomlessness in every projection.

## 2. Symmetries

Multiplication of $`s`$ by any positive rational, leaving $`h`$ fixed, preserves the lattice law by [Four Cosets §1](../four-cosets/model.md#1-the-lattice) and carries uniform translates to uniform translates. This gives the required dilation.

To translate the output by $`a\in G`$ add $`a U(h)`$ to $`s`$. The linear part is a shear with coefficients $`a_\infty`$ at infinity and $`p a_p`$ at each finite $`p`$. The constant part is zero at infinity and $`a_p`$ elsewhere. For integral finite shear coefficients the linear transformation preserves the lattice law by right invariance, since the real change of basis can be absorbed by an integral basis change on the finite matrix after returning to the chosen real representative. The same holds at arbitrary finite coefficients by conjugating with the rational dilation of $`s`$, clearing their finitely many denominators. The linear map carries the uniform translate to a uniform translate, and adding the constant part still preserves that law. This proves stationarity, keeping the marks unchanged.


## 3. Recovering the entire line

Write $`s_x,h_x`$ for the two coordinates of the row giving $`x`$. When the two lattice differences from $`x`$ to $`y,z`$ are rationally proportional, say

```math
(s_z,h_z)=(1-\lambda)(s_x,h_x)+\lambda(s_y,h_y),
```

the affine dependence of $`U`$ gives

```math
U(h_z)(z-x)=\lambda U(h_y)(y-x).
```

This gives (1), and conversely each indicated $`\lambda`$ gives a row in the translate since $`\Gamma`$ is rationally linear. Its ratio is an adèle.

For independent rational row differences $`m,n\in\mathbb Q^2`$ consider primes where their matrix belongs to $`GL_2(\mathbb Z_p)`$, excluding at most finitely many primes. The probability that the first coordinate of $`m g_p`$ vanishes modulo $`p`$ is $`1/(p+1)`$. Indeed the first column of the reduction of $`g_p`$ is uniform among the nonzero vectors. On this event the first coordinate of $`n g_p`$ cannot vanish modulo $`p`$. The events are independent across primes and their probabilities have divergent sum. Almost surely infinitely many occur, simultaneously for every such pair of rational rows by countability. For any three retained rows with those differences the $`s`$ coordinates are integral at all but finitely many primes, and $`x_p\equiv s_{x,p}\pmod p`$ there since $`U(h_x)_p\equiv1\bmod p`$. Thus the ratio has infinitely many poles, which excludes membership on the line.

Finally, for every two marks $`h_x,h_y`$ in the process we have $`h_{x,p}\equiv h_{y,p}\bmod p`$ at infinitely many primes almost surely. This follows from the product pair intensity, independence across primes in the mark law and $`\sum_p 1/p=\infty`$, using a compact exhaustion in position. For each such $`p`$ use $`\lambda=1/p`$ in (1). It satisfies the window restriction at every place. This gives infinitely many distinct points.

## 4. Long configurations in a single cell

At any retained row with $`x_f\in K`$ both finite coordinates of the row are integral. Given any positive integer $`k`$, choose a nonzero integer row $`m`$ for which the second coordinate of $`m g_\infty`$ has absolute value less than $`\operatorname{dist}(h_{x,\infty},\{1,2\})/k`$. Such rows exist by the pigeonhole principle applied to bounded integer combinations of two reals, allowing an exact zero. Then adding $`j(mg_\infty,mg_f)`$ for $`0\le j\le k`$ keeps the row in the window with both finite coordinates integral. The resulting points are distinct, in the same cell and collinear by §3.
