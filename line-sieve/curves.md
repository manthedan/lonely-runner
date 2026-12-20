# Counting the points on nonlinear components

[Main result](README.md#1-the-result) · [Use of this estimate](selection.md#4-lines)

In the setting of Theorem 1 fix $`\epsilon>0`$. We show that on all the nonlinear irreducible components over $`\mathbb C`$ of any nonzero homogeneous polynomial of degree $`D\ge1`$, the total number of points of $`\mathcal X`$ is

```math
\lesssim D^3 P^\epsilon+D P^{1-\eta}. \tag{3}
```

For large component degree we use a real determinant argument. For bounded degree we use the prescribed lines. We give the details so no uniform estimate for rational points on curves is required.

## 1. Intersection counts

We recall elementary polynomial facts used below. Two relatively prime nonconstant polynomials in two complex variables of degrees $`d_1,d_2`$ have at most $`2d_1d_2`$ common zeros. Indeed after a generic choice of coordinates they have full degree in the second variable. The Sylvester matrix in that variable has nonzero determinant since the polynomials are relatively prime over the fraction field in the first variable. This follows by cancelling common factors in a putative polynomial relation with multiplier degrees smaller than those of the opposite polynomials. The determinant has degree at most $`2d_1d_2`$, and projection of every common zero gives a root. This first proves finiteness, since neither polynomial vanishes identically on a vertical fiber in those coordinates. A further generic projection separates the finitely many points.

Using affine charts gives the same bound up to an absolute constant for homogeneous relatively prime polynomials in three variables. We also need an observation in fixed affine coordinates $`u,v`$. Suppose $`F(u,v)`$ is irreducible of degree $`d\ge2`$ and depends on $`v`$. Every vertical fiber has a nonzero polynomial $`F(u_0,v)`$ since there is no vertical component. At its roots of multiplicity $`j\ge2`$ count $`j-1`$ for each root. Summed over **all** $`u_0`$, these contributions are $`O(d^2)`$.

To see this, use the Sylvester determinant of $`F,F_v`$ in $`v`$ with their actual degrees in $`v`$. It is nonzero and has degree $`O(d^2)`$ in $`u`$. At $`u_0`$ its defining linear map takes values in polynomials divisible by the product of $`(v-v_0)^{j-1}`$ over those roots. Its image therefore has codimension at least their total contribution. The determinant vanishes to at least that order, by making that many rows zero at $`u_0`$ by constant row operations. This argument permits a drop of leading degree on a fiber.

## 2. Large component degree

Fix a sufficiently large positive integer $`k=k(C,\epsilon)`$ and an irreducible homogeneous factor of degree $`d_0>k`$. If it is not proportional to its complex conjugate, §1 gives $`O(d_0^2)`$ real points. Otherwise take real coefficients. By normalizing a largest coordinate to one, use at most three affine charts with both coordinates bounded by one. In one such chart let $`F(u,v)`$ be the defining polynomial, of degree $`d_0`$ and irreducible. Neither variable can be absent.

For fixed $`J=\binom{k+2}{2}`$ we cover the real curve in this square by $`O_k(d_0^2)`$ individual points and at most $`O_k(d_0^2)`$ smooth graph arcs, exchanging the two axes if needed. On each arc $`v=f(u)`$ the derivatives through order $`J`$ have constant weak signs.

Here is a verification. Remove the boundary points and the points with $`F_v=0`$. These are $`O(d_0^2)`$ by §1, and the remaining curve is locally a graph. Continue a local graph as far as possible with the parameter $`u`$ increasing or decreasing. At either finite endpoint it tends to a single point since the cluster set is connected and lies on a finite vertical fiber. That limiting point must be one of the removed points, by the implicit function theorem. At a removed point of multiplicity $`j`$ as a root on its vertical fiber, at most $`j`$ such graph arcs can approach from a given side. Otherwise the nearby fibers would have more than $`j`$ distinct roots tending to that point, contrary to Rolle's theorem applied $`j`$ times. The count of arcs follows from §1 and the $`O(d_0)`$ boundary points.

Each derivative of order $`i\le J`$ of the implicit graph has numerator of degree $`O_i(d_0)`$ over $`F_v^{2i-1}`$ by implicit differentiation. Unless the numerator vanishes identically on the curve we may cut at all its zeros, adding only $`O_k(d_0^2)`$ pieces by §1. This gives the asserted signs.

For a graph arc on an open interval, use dyadic lengths $`\Delta`$ for distance to the nearer endpoint. On such a piece we have

```math
|f^{(i)}(u)|\ll_k\Delta^{-i},
  \qquad 0\le i<J.
```

For $`i\ge1`$ the derivative has fixed sign and is monotone. Take the $`i`$th finite difference on a segment of length $`\Delta/2`$ in the direction where the absolute derivative is no smaller. The difference is bounded in terms of $`i`$ since $`|f|\le1`$, and the iterated mean value theorem gives the bound.

Within $`P^{-3C}`$ of each endpoint there is at most one rational $`u`$ from the points, by denominator separation, hence at most one point on the graph there. It remains to consider $`O_C(\log P)`$ distance scales. Subdivide each distance piece into $`O(P^{\epsilon/2})`$ intervals of length at most $`\Delta P^{-\epsilon/2}`$. On each interval evaluate all monomials $`u^a f(u)^b`$ of total degree at most $`k`$ on any $`J`$ of the selected points. The absolute determinant is

```math
\ll_k P^{-\epsilon J(J-1)/4}.
```

Indeed replacing values by successive divided differences of orders $`0,\ldots,J-1`$ divides the determinant by the Vandermonde product of the parameters. Each entry of order $`i`$ is $`O_k(\Delta^{-i})`$ by the derivative bounds and Rolle's theorem.

A nonzero determinant is at least $`P^{-CkJ}`$ in absolute value, since both coordinates have a common denominator at most $`P^C`$ in each row. Choose $`k`$ so large that $`\epsilon(J-1)>4Ck`$. Then all the points in the interval lie on a nonzero polynomial of degree at most $`k`$, by rank. This includes intervals with fewer than $`J`$ points. Since $`k<d_0`$, §1 bounds their number by $`O_k(d_0)`$. Multiplying by the number of pieces gives $`O_{C,\epsilon}(d_0^3 P^\epsilon)`$ points on this component.

## 3. Bounded component degree

Suppose a homogeneous factor $`F`$ is irreducible over $`\mathbb C`$ with $`2\le d_0\le k`$. We may assume the number of points of $`\mathcal X`$ on it exceeds a sufficiently large constant depending only on $`k`$. The degree-$`d_0`$ evaluation matrix on those primitive points has a one-dimensional kernel by §1, since any independent second polynomial would give too few intersections. Thus by minors we may take $`F`$ with integer coefficients of height at most $`P^{O_{C,k}(1)}`$.

We claim that outside the prime divisors of some nonzero integer of size at most $`P^{O_{C,k}(1)}`$ the reduction of $`F`$ contains no line. For a putative line $`X=r Y+s Z`$, use the coefficients $`G_j(r,s)`$ of

```math
F(rY+sZ,Y,Z).
```

These have no common complex zero. Among them the two endpoint coefficients $`A(r)=F(r,1,0)`$ and $`B(s)=F(s,0,1)`$ are nonzero polynomials since no coordinate line is a component. If one is a nonzero constant, exclude its prime divisors and we are done in this chart.

Otherwise work in the finite-dimensional quotient by $`A(r),B(s)`$ over $`\mathbb C`$. The $`G_j`$ generate the whole quotient as an ideal. Indeed a proper ideal is contained in a maximal one, giving a quotient field finite over $`\mathbb C`$, hence equal to $`\mathbb C`$ and giving a common zero. In the basis of monomials with separate degrees below those of $`A,B`$, we can therefore express one as a linear combination of the products of those monomials by the $`G_j`$, reduced modulo $`A,B`$. All entries are rational of height $`P^{O_{C,k}(1)}`$ by boundedly many polynomial divisions. Solve using a nonsingular minor and clear denominators, including those in all divisions. This gives a nonzero integer of the same height bound in the ideal generated by the $`G_j`$ over the integers. Exclude its prime divisors. Permuting coordinates proves the claim.

By the divisor bound the excluded primes allow only $`\lesssim1`$ possibilities for the excluded part of any squarefree modulus. Discard the $`\lesssim1`$ moduli supported entirely on these primes. For each remaining $`p`$ there are at most $`k^2`$ possibilities for the joint residue directions of matching points at the nonexcluded prime factors. Indeed each prescribed line meets $`F=0`$ in at most $`d_0`$ points there by restricting to the line. Split the matches at $`p`$ into classes by this tuple of directions.

Two distinct rational points occur in the same class for $`\lesssim1`$ moduli. The entire nonexcluded part must divide a fixed nonzero two by two minor of the representatives and the excluded part has only subpower many possibilities. If the number of points on $`F`$ is $`n`$ and the remaining match count $`U`$, Cauchy–Schwarz over classes gives

```math
U^2\lesssim P(U+n^2),\qquad U\gtrsim nP^\eta.
```

Since $`\eta\ge .6`$, we have $`n\lesssim P^{1-\eta}`$.

Summing the two component estimates over the irreducible factors gives (3).
