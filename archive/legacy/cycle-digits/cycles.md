# Choosing cycles in the lifted graph

[Main results and proof index](README.md)

## 1. Parameters and paths

Use the [paired systems of Active Lifts](../active-lifts/systems.md#1-the-vertices) with ordered primes $`(r,p)`$, writing $`u`$ for a lifted row and $`v`$ for a right vertex. The first position in $`u`$ is $`x`$ with label $`r`$, and the second position $`x'`$ with label $`p`$, leading to a common original bin. Thus a lifted row gives an original leg. Each system has left and right resolutions $`T,X`$. The label at an edge $`u,v`$ is a prime $`q`$ distinct from $`r,p`$, with both ordered pairs $`(r,q)`$ at $`x`$ and $`(p,q)`$ at $`x'`$ selected. Its integer branch $`I`$ satisfies

```math
q u-v=I+O(P^{o(1)}/X).
```

We record the consequences of [Path Sections](../path-sections/README.md#2-the-high-degree-case) at our exponents. We have $`t\le1/8`$, $`k\ge8/3+2t`$. Put

```math
j=1-2t,\qquad \rho=2/3+2t,\qquad
J=j+\rho=5/3,\qquad g=10/3-k.
```

Thus $`1/3\le g<2/3`$. Use [the regularized systems there](../path-sections/right.md#3-keeping-the-ordinary-sizes), with the exponents just given. Indeed the left count exponent is at most $`k`$, the left and right degree exponents at least $`j,\rho`$ respectively. Since the four-step exponent in (8) there is at most $`g=2J-k`$, all three bounds are attained. Thus there are $`\asymp_*P^2`$ systems, each with $`\asymp_*K`$ lifted rows with degrees $`\asymp_*P^j`$ and with all right degrees $`\asymp_*P^\rho`$.

A lifted leg has two distinct edge labels through a common right vertex. Call two successive lifted legs with all four labels distinct a path, with endpoints $`u_0,u_2`$. With each path associate its primitive integer record $`(A,B,C)`$, as in [Candidates §1](../active-lifts/candidates.md#1-the-records). Here $`A,B`$ are the products of the two odd and the two even labels of the path, and

```math
|A u_0-B u_2-C|\lesssim P^2/T. \tag{2}
```

The integer $`C`$ follows by eliminating the branches, with sign fixed by (2).

Use [the cuts in Count §2](../path-sections/count.md#2-one-scale-of-records). We obtain $`\gtrsim P^{2+2k}`$ ordered endpoint pairs including their systems, each supporting $`\asymp_*P^g`$ records, with at most one thousandth of them in any real linear plane. Indeed (11) there gives path exponent $`k+16/3=2+2k+g`$, and both endpoints of the record exponent range are $`g`$. At the projected endpoints $`x_0,x_2`$ in the first position there are

```math
\lesssim P^{4-k} \tag{3}
```

original paths in the initial graph, using the bound on $`N(x_0,x_2)`$ there. We impose no such requirement on the second projection. At fixed lifted endpoints keep one path per record. They are pairwise nonproportional by coprimality and positivity.

## 2. Two records

**Lemma 2.** For each retained endpoint pair there are $`\gtrsim P^{2g}`$ ordered choices of two paths whose eight labels are distinct. Writing $`y_1=(A,B,C)`$ and $`y_2=(A',B',C')`$ for their records, we can require

```math
\begin{gathered}
D=|AB'-A'B|\asymp_*P^4,\qquad (rp,D)=1,\\
\gcd\big((y_1\times y_2)_i:1\le i\le3\big)
  \lesssim1.
\end{gathered} \tag{4}
```

**Proof.** Use the centered body given by the bounds $`|A|,|B|\lesssim P^2`$ and (2), with fixed common slack large enough, of volume $`\lesssim P^6/T\lesssim P^g`$. Since it contains three independent points, the number of integer points in any fixed dilate is $`\lesssim P^g`$ by triangulation. In a sublattice of index $`\asymp_*P`$ there cannot be three independent points in the body, since $`g<1`$.

For each first path, the labels to be avoided in the second give eight possible divisibility tests, on $`A'`$ and on $`B'`$ for each of four primes. Each test takes at most a thousandth of the records by the preceding observation and the plane bound. Neither $`p`$ nor $`r`$ divides $`AB`$. Thus each of $`p\mid D`$ and $`r\mid D`$ also costs at most a thousandth, by the same index argument. For any fixed $`\delta>0`$, the added test $`D<P^{4-\delta}`$ cuts the body for the second vector to volume $`\lesssim P^{g-\delta}`$ since $`A\asymp_*P^2`$. The restricted body either has only $`\lesssim P^{g-\delta}`$ integer points by triangulation or lies on a real plane as far as integer points are concerned, again costing at most a thousandth.

For the gcd use the real projective plane of directions, with all directions of integer points in a fixed sufficiently large dilate of the body. If that gcd is $`m`$, there are $`\gg m`$ such directions on the line through the two records. To see this, put the body into unit cube coordinates. The records span a sublattice of index $`m`$ in the induced plane lattice, since the cross product divided by $`m`$ in the original coordinates is the primitive normal. Equivalently, complete a basis of the integer plane lattice to a basis of $`\mathbb Z^3`$ before changing coordinates. Thus in cube coordinates the covolume in the plane is $`O(1/m)`$.

Let $`v_1,v_2`$ realize the two successive Euclidean minima of that lattice. Both lengths are $`O(1)`$ by the two records and their product is $`O(1/m)`$ by Minkowski's second theorem. Take the sums $`i v_1+j v_2`$ with positive coprime coefficients up to $`\lfloor C_0/|v_1|\rfloor,\lfloor C_0/|v_2|\rfloor`$ respectively, with a sufficiently large absolute $`C_0`$. A fixed positive fraction of all coefficients are coprime by $`\sum_{n\ge2}1/n^2<1`$. They yield distinct directions within the fixed dilate, as asserted.

Take any $`0<\delta<g/2`$. On each dyadic scale $`P^\delta\ll b\le P^{.9g}`$ of numbers of directions, there are $`\lesssim P^{2g}/b^3+P^g/b`$ lines, by [Szemerédi–Trotter](../common-residues/tools.md) in an affine chart containing the finite list. Their cost in ordered pairs of records is therefore power-saving against $`P^{2g}`$.

There are $`\lesssim P^{.1g}`$ lines with more directions. By pairwise intersections, the sum of the numbers of actual records on these lines is at most the total record count plus $`\lesssim P^{.2g}`$. No line contains more than a thousandth of the records. Thus at most a fraction $`.001+o(1)`$ of ordered pairs of records is lost on these lines. These estimates exclude gcd larger than $`P^\delta`$ with plenty of choices left. Taking $`\delta`$ to zero slowly, with uniform subpower factors over the retained pairs, proves Lemma 2.

Read the two paths in order, reversing the second path. We have $`\asymp_* P^{26/3}`$ lifted cycles. In this notation the count has exponent $`2+2k+2g=26/3`$, with starting endpoint, order, system and edge choices included.
