# Choice of a common lattice

[Results and notation](README.md)

Until the separate [axis argument](axis.md) assume every row has nonzero first coordinate. Throughout the next five chapters take any event on $`\gg N^3`$ triples with nonzero pair determinants. This can be the low-height event of Theorem 1 or a putative dense exceptional set in Theorem 2. Constants may depend on the lower density and list size bounds.

## 1. A connected part

Restrict the event to a product of sublists maximizing

```math
\frac{\#\{\text{retained triples in the event}\}}
{\sqrt{\prod_i \#\{\text{retained rows in role }i\}}}.
```

Each retained list has size $`\asymp N`$ and $`\gg N^3`$ triples remain. Put uniform probability $`\mu`$ on these triples and write $`\mu_i`$ for the marginals. By maximality any subset of relative size $`u`$ in a single retained list has mass $`\ge1-\sqrt{1-u}\ge u/2`$. Also $`\mu`$ is dominated up to a constant by the uniform product law and therefore by $`\mu_1\otimes\mu_2\otimes\mu_3`$.

For any events in the respective roles, let $`Z`$ be the number occurring. Then

```math
\Pr(0<Z<3)\gg\min(\mathbb E Z,3-\mathbb E Z). \tag{5}
```

For small $`\mathbb E Z`$ use product domination to bound multiple successes, and similarly near three. Otherwise if disagreement tends to zero, all marginal event probabilities converge along a subsequence to some $`r\in(0,1)`$. For limiting relative sizes $`u_i`$ in their lists, maximality applied to the two products of all events or all complements gives

```math
r\le\sqrt{\prod_i u_i},\qquad 1-r\le\sqrt{\prod_i(1-u_i)}.
```

This is impossible since the right sides sum to strictly less than one by the arithmetic-geometric mean inequality.

In particular for any real quantities $`R_i`$ in the respective roles,

```math
\sum_i\mathbb E|R_i-r|\ll\sum_{j<k}\mathbb E|R_j-R_k|, \tag{6}
```

with $`r`$ a median of the evenly mixed marginals. Integrate (5) on the events $`R_i>s`$ over $`s\in\mathbb R`$.

## 2. Thin regions and common factors

A bounded centered parallelogram of area $`V`$ contains $`O(V/B)`$ points of a lattice of covolume $`B`$ if the points span the plane. Indeed triangulate their convex hull using all the points, subdividing at boundary points too. Every triangle has area at least $`B/2`$. In all uses with the original rational rows, the alternative of points on a single line through zero costs at most $`N^{1/2+o(1)}`$ rows, since the nonzero first coordinate determines the row and has size $`O(I)`$ with subpower denominator. The same applies if all rows being counted have denominators or dilations in a specified range of subpower size, allowing a separate line per choice.

Write $`\Delta_i=\operatorname{den}(x_i)`$ and $`r_i=\Delta_i x_i`$. The content of $`r_i`$ is the gcd of its two integer coordinates. Put

```math
D_0=\gcd_{j<k}|\det(r_j,r_k)|.
```

For each fixed $`a>0`$, the probability that $`D_0`$ or any of the three contents exceeds $`N^a`$ is power small.

For a content bound omit the $`O(I N^{o(1)})`$ rows with second coordinate zero. A divisor $`m`$ of the content satisfies $`m\le \Delta_i I`$ and for each $`\Delta_i`$ it leaves at most $`O(\Delta_i^2 IJ/m^2)`$ possibilities by coordinate counting. Sum over $`m>N^a`$ and over the denominators, and use the upper marginal mass $`O(1/N)`$ per row.

For the bound on $`D_0`$, assume $`r_1`$ has content at most $`N^{a/2}`$. Fix $`r_1,r_2`$ and a divisor $`m>N^a`$ of their nonzero determinant. There are subpower many choices of the divisor. The condition $`m\mid\det(r_1,r_3)`$ puts $`r_3`$ in a lattice of index at least $`m/N^{a/2}`$. For fixed $`\Delta_3`$ apply the preceding parallelogram bound to $`\Delta_3[-I,I]\times\Delta_3[-J,J]`$. Either alternative costs a power. Use product domination and sum over the subpower choices. In particular

```math
\mathbb E\log D_0=o(\log N). \tag{7}
```

## 3. Local optimization

At each prime $`p`$ consider all full lattices $`\Lambda`$ in $`\mathbb Q_p^2`$. Put $`\Lambda_0=\mathbb Z_p^2`$, write $`p^m`$ for the covolume relative to $`\Lambda_0`$, and let $`e_i`$ be the least nonnegative integer with $`p^{e_i}x_i\in\Lambda`$. Thus $`e_i^0=\nu_p(\Delta_i)`$ at $`\Lambda_0`$. Minimize

```math
-\tfrac9{10}m+\sum_i\mathbb E e_i.
```

Write $`b=\sum_i\mathbb E e_i^0`$. It suffices to consider candidates with objective at most $`b`$. Intersecting such a lattice with $`\Lambda_0`$ changes each $`e_i`$ to $`\max(e_i,e_i^0)`$. In searching for a minimum require that this intersection cannot strictly lower the objective, replacing by the intersection whenever necessary. Thus for $`n=\log_p[\Lambda:\Lambda\cap\Lambda_0]`$,

```math
.9 n\le b.
```

Since $`p^{e_i}r_i\in\Lambda`$, determinants give

```math
\mathbb E\nu_p(D_0)\ge m-\sum_i\mathbb E e_i\ge .1m-b.
```

These bounds control the two indices $`p^n,p^{m+n}`$ of the intersection, so only finitely many lattices need be searched. At primes where $`b=\mathbb E\nu_p(D_0)=0`$ take $`\Lambda_0`$. By (7) and the denominator bounds the sum of $`(2n+m)\log p`$ over all primes is $`o(\log N)`$.

The minimizing local lattices define a rational lattice $`\Gamma`$ of covolume $`B=\prod_p p^m=N^{o(1)}`$ in the ordinary coordinates. Indeed intersect their conditions on $`\mathbb Q^2`$, or clear the common denominator $`\prod p^n`$ and apply CRT to the resulting finite-index restrictions on $`\mathbb Z^2`$. Thus for some $`B_0=N^{o(1)}`$ integral,

```math
B_0\mathbb Z^2\subset\Gamma\subset B_0^{-1}\mathbb Z^2.
```

Now set $`d_i=\prod p^{e_i}`$ and $`u_i=d_i x_i\in\Gamma`$. We have $`d_i\mid B_0\Delta_i`$. Fix a basis of $`\Gamma`$. At a prime let $`c_i`$ be the valuation of the content of $`u_i`$ in this basis. Then $`e_i c_i=0`$. The full content divides $`B_0 d_i\operatorname{content}(r_i)`$ because $`B_0\Gamma\subseteq\mathbb Z^2`$ and $`\Delta_i B_0 u_i=B_0d_i r_i`$.

Test the minimum against $`p^{-1}\Lambda`$, $`p\Lambda`$ and each index-$`p`$ sublattice of $`\Lambda`$. Respectively these changes decrease $`e_i`$ by one when positive, increase it by one when $`c_i=0`$, or increase it by one when $`u_i\bmod p`$ lies off the chosen line in the basis of $`\Gamma`$. The unit factors in $`d_i/p^{e_i}`$ do not affect the line. We obtain

```math
\begin{split}
\sum_i\Pr(e_i>0)&\le1.8,\\
\sum_i\Pr(c_i>0)&\le1.2,\\
\sum_i\Pr(u_i\bmod p\in l)&\le2.1
  \qquad\text{for every line }l\text{ through zero}.
\end{split} \tag{8}
```

The last line includes the zero vector. These tests make the savings for the [finite places](finite.md) uniform.
