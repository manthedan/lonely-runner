# Integrating before the strip count

[Main results and proof index](README.md)

This chapter sharpens the conclusion of [Centers §4](centers.md#4-three-positions-at-one-center) to

```math
\beta\le3/2.
```

Assume to the contrary $`\beta>3/2`$ and use all the notation and reductions there. The exclusion of the alternative in [Strips §2](strips.md#2-two-lists-containing-long-sections) applies throughout this range.

We use the conclusions

```math
\int_S E(t)\,dt\gtrsim H/N,\qquad
\gamma_1\le2-\beta,\qquad
\ell\ge\beta-1-\gamma_1. \tag{R1}
```

Indeed the latter two follow from the first part of (C5) and (S1). As there, put $`L=N H^\ell`$. Every time in $`S`$ is within $`N^{o(1)}/(q H L)`$ of a fraction with some denominator $`q`$ in a family of size $`\lesssim H^{\gamma_1}`$. The denominators are polynomially bounded. We will use the product of the three Fourier sums to avoid paying separately for all three covers in (S2).

## 1. Excluding low planes before the bridge

Fix $`0<\epsilon<\min(1/4,3\beta-9/2)`$. In the preparation of the [bridge lemma](bridge.md) we can exclude every coefficient triple $`a,b,c`$ admitting

```math
u a+v b+w c=0,\qquad
0<\max(|u|,|v|,|w|)\le H^{1/2-\epsilon} \tag{R2}
```

with $`u,v,w`$ integers. Impose [subpower coefficient pair gcds](../small-dilates/groups.md#1-preparation) first.

To check the cost, fix two actual labels $`x,y`$ and the two integers $`u,v`$. These integers cannot both vanish. We have

```math
c\mid b(uy-vx).
```

If $`uy=vx`$ then $`u\ne0`$ and also $`uz=wx`$, by $`ax+by+cz=0`$. The vector $`(u,v,w)`$ is then a nonzero integral multiple of the primitive label vector. This is impossible since the primitive label vector has height $`\asymp_* R`$ by the label gcd assumption. Otherwise there are only subpower many choices of $`|c|`$ by the divisor bound and $`(b,c)\lesssim1`$. Each costs $`\lesssim1/H`$ in weight by the opposite divisor bound at $`x,y`$. Summing over the $`O(H^{1-2\epsilon})`$ choices of $`u,v`$ proves that this removal costs a negligible fraction of the weight. Thus use only the surviving normals in the bridge and all subsequent arguments, including (R1).

## 2. Turning the integral into congruences

By (R1) and a union bound we can fix one $`q`$ for which

```math
\int_{\|qt\|\le B/(H L)} E(t)\,dt
\gtrsim H^{1-\gamma_1}/N \tag{R3}
```

for a common subpower $`B\ge1`$. Use $`X,Y,Z`$ for the three lists in their current order. For each signed coefficient triple in the bridge let

```math
D(x,y,z)=ax+by+cz.
```

Here $`D`$ denotes the linear form, independently of the subpower factor in the bridge lemma. Define $`J_D`$ to be the largest size of a subset of $`X\times Y\times Z`$ on which $`D`$ is in one fixed residue modulo $`q`$ and varies by at most $`qHL`$.

At each triple,

```math
\int_{\|qt\|\le B/(H L)}
|F_X(at) F_Y(bt) F_Z(ct)|^2\,dt
  \lesssim \frac{J_D}{N^3 H L}. \tag{R4}
```

Indeed take $`M=\lfloor H L/(4 B)\rfloor`$, which grows by a fixed power by (R1) and $`N>H^2`$. On this set

```math
M^{-2}\left|\sum_{j=1}^M e(jqt)\right|^2\gg1.
```

Multiply the integrand by this factor and integrate over the whole circle. Orthogonality requires the two values of $`D`$ to differ by $`q`$ times an integer of magnitude at most $`M`$, and each such difference has kernel coefficient at most $`1/M`$. At fixed first triple of labels there are at most $`J_D`$ choices of the second, giving (R4).

Sum (R4) over the signed triples in the bridge. At each counted peak the displayed product has magnitude $`\gtrsim1`$, regardless of signs. It follows from (R3) that

```math
\sum_D J_D\gtrsim N^3 H^{2+\ell-\gamma_1}. \tag{R5}
```

## 3. Preserving large labels and small gcds

At each $`D`$ choose one actual solution $`x_0,y_0,z_0`$ amongst the records. We claim that $`\gtrsim J_D`$ different triples

```math
r=(x',y',z')\in(X+X-X)\times(Y+Y-Y)\times(Z+Z-Z)
```

satisfy

```math
\begin{gathered}
q\mid D(r),\qquad |D(r)|\le q H L,\\
\max(|x'|,|y'|,|z'|)\gtrsim R,\qquad
(q,x',y',z')\lesssim1.
\end{gathered} \tag{R6}
```

Use the [prime refinements for strip witnesses](../small-dilates/steps.md#4-witnesses-for-the-strip-and-congruence). Namely start with a set realizing $`J_D`$. For each prime $`p\mid q`$ set $`e=1+\nu_p(x_0)`$ and choose an integer $`m`$ with $`\|m x_0/p^e\|\ge1/3`$. This is possible since the reduced denominator is $`p`$. Refine by the quarter interval of the fractional part of $`m x/p^e`$ in that position, and do the same for $`y,y_0`$. Take a largest part. These refinements cost only subpowers since $`q`$ is polynomial and $`16^{\#\{p:p\mid q\}}`$ is bounded by the fourth power of its divisor count.

In this part fix a member $`r_*`$ minimizing the coordinate corresponding to a largest label of $`(x_0,y_0,z_0)`$. Send every member $`(x,y,z)`$ to

```math
r=(x_0,y_0,z_0)+(x,y,z)-r_*.
```

This preserves or increases that largest coordinate and is injective. The defining condition of $`J_D`$ gives the first line of (R6). The prime refinements give $`\nu_p(x')\le\nu_p(x_0)`$ and similarly for $`y'`$ at each prime dividing $`q`$. Thus the gcd in (R6) divides $`(x_0,y_0)`$, proving the claim.

## 4. Counting at a common witness

By small additive growth the three signed sumsets together have product of sizes $`\lesssim N^3`$. By (R5) some common $`r`$ therefore satisfies (R6) at

```math
\gtrsim H^{2+\ell-\gamma_1} \tag{R7}
```

distinct signed coefficient triples.

If they span three dimensions then [the lattice volume count](../strip-covers/README.md#4-rank-three) gives at most

```math
\lesssim H^3 L/R=H^{3+\ell-\beta}
```

such triples. Indeed the congruence lattice has determinant $`\gtrsim q`$ and the strip in the coefficient cube has volume $`\lesssim H^3 q L/R`$ by (R6). This would give $`\beta\le1+\gamma_1\le3-\beta`$, impossible.

If they span a plane, its primitive integral normal has height greater than $`H^{1/2-\epsilon}`$ by §1. Cross products of independent lattice vectors in the plane are nonzero integral multiples of that normal. Thus the count is $`\lesssim H^{3/2+\epsilon}`$, by triangulating the convex hull of the triples and zero and using this lower bound on twice the area of each triangle. The rank one count is at most two by primitivity of the triples. But

```math
2+\ell-\gamma_1
  \ge 1+\beta-2\gamma_1
  \ge 3\beta-3 >3/2+\epsilon
```

by (R1), contradicting (R7). This proves the sharpened exclusion.
