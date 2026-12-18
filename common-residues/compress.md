# Compressing the set of lift errors

[Main results and proof index](README.md)

Fix $`1/3<\alpha<1`$, $`H=N^\alpha`$, $`T=N/H`$ and a fixed $`\beta>0`$. Write $`A\asymp_* B`$ if their ratio is $`N^{o(1)}`$, allowing either sign of the exponent. In particular $`T`$ grows by a fixed power. Let $`q,r\asymp_* H`$ be coprime integers, $`Q=q r`$. Consider a set of $`\asymp_* N H`$ incidences $`(n,h)`$, with at most $`N^{1+o(1)}`$ distinct $`n`$, such that

```math
1\le n\le N^\beta,\quad h\asymp_* H
\text{ integral},\qquad (n h,Q)=1.
```

Assume for integer functions $`F,G`$ and a fixed nonzero integer multiplier $`M`$ that

```math
M n h=F(n h\bmod q)+G(n h\bmod r)+Q u,\qquad u\in U, \tag{1}
```

where $`U\subset\mathbb Z`$ with $`|U-U|,|U+U|\le T N^{o(1)}`$. All fixed data may vary with $`N`$.

**Proposition.** After changing $`F`$ by a constant, there exists a positive integer $`L`$ such that at $`\asymp_* NH`$ of the incidences (1) holds with

```math
u=M L z,\qquad z\in\mathbb Z,\quad |z|\le T N^{o(1)}.
```

## 1. Reversing the multipliers

Make vertices $`(n_i,h_i)`$ in the Cartesian product of the participating labels and multipliers. Join $`i,j`$ when the crossed pairs $`(n_i,h_j),(n_j,h_i)`$ are incidences with distinct products congruent modulo $`Q`$. Thus

```math
d_{ij}=(n_i h_j-n_j h_i)/Q \in \Delta,\qquad
\Delta=\{d\in\mathbb Z\setminus\{0\}: M d\in U-U\}. \tag{2}
```

The set $`\Delta`$ has size at most $`T N^{o(1)}`$. Each occurring $`d_{ij}`$ has magnitude at most $`N^{\beta-\alpha+o(1)}`$. There are at least $`N^{2-o(1)}`$ ordered edges by Cauchy in the $`Q`$ product classes. Equal products cost only $`N H N^{o(1)}`$ by the divisor bound.

For each vertex of an edge,

```math
(n_i,h_i)\mid |d_{ij}|,\qquad (h_i,h_j)\mid |d_{ij}|
```

by the unit assumptions. We may retain $`N^{2-o(1)}`$ edges where $`(h_i,d_{ij})`$ and $`(h_j,d_{ij})`$ are both subpower. Indeed for fixed $`d=d_{ij}`$ and fixed $`h_i`$ there are at most $`N^{1+o(1)}`$ edges, by specifying $`n_j`$ and factoring $`n_j h_i+Qd=n_i h_j`$. For any fixed $`\delta>0`$ the number of multipliers $`h_i`$ in range with $`(h_i,d)>N^\delta`$ is at most $`H N^{-\delta+o(1)}`$ by the divisor bound. Summing over $`d\in\Delta`$ and then decreasing $`\delta`$ slowly gives the claim.

Fix $`g=(h_i,h_j)=N^{o(1)}`$ by pigeonholing. Assign the primes independently to two disjoint parts with probability $`1/2`$ each. Keep ordered edges from a left class of vertices with all primes of $`h_i/g`$ in the first part, to a right class with all primes of $`h_j/g`$ in the second part. The probability of keeping each edge is $`N^{-o(1)}`$, since the numbers are coprime and each polynomially bounded integer has $`o(\log N)`$ distinct prime factors by the divisor bound. Use a choice retaining $`N^{2-o(1)}`$ ordered edges. Restrict to participating vertices. Every left-right pair now has $`(h_i,h_j)=g`$, whether it is an edge or not.

Edges are inside the classes of $`n_i/h_i\bmod Q`$. If the respective left and right sizes are $`a_j,b_j`$, then $`\sum_j a_j b_j\le N^{2+o(1)}`$. Indeed at fixed $`n_i,n_j`$ the underlying congruence allows at most $`N^{o(1)}`$ different ratios $`h_i/h_j`$. Order them in an interval of length $`N^{o(1)}`$. The cross determinant of two choices is divisible by $`Q`$, giving separation at least $`N^{-o(1)}`$ between different ratios. Their fixed gcd now determines the actual multipliers. Also each ordinary rational ratio $`n_i/h_i`$ has at most subpower multiplicity among the vertices, by $`(n_i,h_i)=N^{o(1)}`$.

For each remaining vertex $`i`$ and specified $`d_{ij}`$, there are only $`N^{o(1)}`$ choices for $`j`$, by reducing (2) modulo $`h_i`$, using $`(n_i,h_i)=N^{o(1)}`$, solving for $`h_j`$, then using the equality to find $`n_j`$. Thus maximum degree is at most $`T N^{o(1)}`$.

We can also require that each residue $`n_i\bmod h_i`$ contains at most $`T N^{o(1)}`$ labels at that multiplier. Indeed summing the squared residue counts over all these multipliers gives at most $`N^{2+o(1)}`$, by counting divisors of differences for distinct ordinary labels and using the trivial diagonal bound. The number of vertices in classes of size above $`T N^\eta`$ is thus at most $`N^{2-\eta+o(1)}/T`$ for fixed $`\eta>0`$. By the degree bound the edges they meet are negligible. Decrease $`\eta`$ slowly.

## 2. Four determinants

Keep edges with $`|d_{ij}|`$ in one common dyadic interval, retaining at least $`N^{2-o(1)}`$ ordered edges. There are at least

```math
N^{2-o(1)}T^2 \tag{3}
```

ordered cycles with four distinct ordinary rational ratios, with edges $`12,13,24,34`$.

Here are details for the count. Discard inverse residue classes with either side below a slowly vanishing power times $`T`$, since $`\sum (a_j+b_j)\le NH N^{o(1)}`$. Also discard classes with internal edge density below a sufficiently slowly vanishing power by the bound on $`\sum a_j b_j`$. These choices keep at least $`N^{2-o(1)}`$ ordered edges. In each retained class, Cauchy twice on common neighbors yields $`(a_j b_j)^2 N^{-o(1)}`$ ordered cycles. Repetition of rational ratios costs at most $`(a_j b_j)^2 N^{o(1)}/\min(a_j,b_j)`$, negligible since $`T`$ grows by a fixed power. Summing now gives (3).

Suppose the four signed edge determinants in (2) are fixed. The other two determinants divided by $`Q`$ are also integral by the inverse residue class and nonzero by the distinct rational ratios. The identity

```math
d_{14} d_{23}=d_{13}d_{24}-d_{12}d_{34}
```

gives subpower choices of $`d_{14},d_{23}`$ by the divisor bound. The multipliers $`h_1,h_2`$ satisfy

```math
h_1 d_{23}\equiv h_2 d_{13}\pmod {|d_{12}|}.
```

This congruence has lattice index

```math
m=|d_{12}|/\gcd(d_{12},d_{13},d_{23}).
```

It allows at most $`(1+H^2/m)N^{o(1)}`$ pairs with our fixed gcd $`g`$. Indeed if the lattice vectors in the box of radius $`H N^{o(1)}`$ span the plane, the determinant estimate gives $`H^2 N^{o(1)}/m`$ by counting with two independent short vectors. Otherwise the gcd and signs specify at most four vectors on the common line.

With $`h_1,h_2`$ fixed the equation at $`12`$ fixes $`n_1\bmod h_1`$ up to subpower choices since $`(h_1,h_2)=g=N^{o(1)}`$. The residue bound of §1 leaves at most $`T N^{o(1)}`$ choices. Then $`n_2`$ is fixed. All remaining vectors are determined by their two determinants against vectors one and two, which are linearly independent. Summing over the at most $`T^4 N^{o(1)}`$ possible signed edge determinant tuples, the number of cycles with $`m>T N^\eta`$ for fixed $`0<\eta<3\alpha-1`$ is at most, since $`H^2>T N^\eta`$,

```math
T^4 N^{o(1)}\, H^2 T/(T N^\eta)
  = N^{2-\eta+o(1)} T^2.
```

Thus in (3) we may require $`m\le T N^{o(1)}`$.

## 3. Recovering one divisor

For given $`d_{12},d_{13}`$ there are at most $`N^{2+o(1)}`$ cycles. To see this, choose the product $`n_1 h_2`$ in at most $`NH N^{o(1)}`$ ways. This fixes $`n_2 h_1`$, leaving at most subpower choices for the first two vertices by factoring both products. At vertex one the determinant $`d_{13}`$ permits only subpower choices for vertex three. Vertex four is a neighbor of vertex two, costing at most $`T N^{o(1)}`$. This proves the bound.

Consequently (3) with the restriction on $`m`$ supplies $`\asymp_* T^2`$ pairs $`d_{12},d_{13}`$. Fix $`d_{12}`$ retaining $`\asymp_* T`$ values of $`d_{13}`$. Fix also $`L=\gcd(d_{12},d_{13},d_{23})`$ by choosing one witness per $`d_{13}`$ and using the divisor bound on $`d_{12}`$. Every remaining $`d_{13}`$ is a multiple of $`L`$ of magnitude at most $`2|d_{12}|\le L T N^{o(1)}`$.

We therefore have a subset $`E\subset U-U`$ of size $`\asymp_* T`$ contained in $`M L`$ times an interval of integers of length at most $`T N^{o(1)}`$. Since $`|U|\le T N^{o(1)}`$ and $`|U-U|\asymp_* T`$, we justify that $`|U|\asymp_* T`$ as needed for covering. Indeed the original incidences have at least $`NH N^{-o(1)}`$ distinct products by the divisor bound, and each pair of residues allows at most $`|U|`$ products in (1). As there are only $`Q`$ residue pairs, this gives the lower bound. By [Plünnecke's inequality](tools.md#2-small-sumsets) $`|U+E|\le |2U-U|\le T N^{o(1)}`$. A maximal disjoint collection of translates $`u+E`$ for $`u\in U`$ thus has subpower size. Their centers plus $`E-E`$ cover $`U`$. Retain incidences using one of these translates of $`E-E`$ and absorb $`Q`$ times its center into $`F`$. This proves the proposition.
