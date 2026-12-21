# Two lower bounds

[Main results and proof index](README.md)

Keep the [regularized data](edges.md#3-regularizing) and write

```math
W\asymp_*P^{s+\lambda}.
```

## 1. The original bins

We claim

```math
\lambda\ge 1/3-t+\tfrac32 H. \tag{8}
```

Take the list of distinct denominators after the regularizations. At each of the $`\gtrsim R`$ bins with $`\gtrsim P^H`$ classes, every time within $`1/Y`$ of $`b`$ has $`\gtrsim P^H`$ hits with speeds from this list at a common radius $`\asymp_*W/Y`$. Indeed use the fractions $`f`$ of (3), with slack for the error in the first equation. All their centers are distinct since the denominators are distinct and the fractions reduced. The same assertion holds for this count after removing any one center, since $`H\ge t>0`$. By spacing the union of the time intervals has measure at least

```math
\gtrsim R/Y\asymp_*P^{-2/3-2t}.
```

The sum of the radii is $`\lesssim P^{k-s}W/Y\lesssim P^{\lambda-2/3}`$. If $`\lambda-2/3\ge H`$ then (8) holds since $`H\le1+t-\rho<1/3+t`$. Otherwise apply [Raw Center Tail, Theorem 1](../raw-center-tail/tail.md#1-statement). The number of speeds and the reciprocal of the mean are polynomially bounded. Using a sufficiently small subpower factor at the lower threshold and letting the arbitrary loss tend to zero gives

```math
-2/3-2t\le2(\lambda-2/3)-3H,
```

as claimed.

## 2. Product bins

We claim

```math
\gamma\ge 2u-1-t. \tag{9}
```

Keep $`\gtrsim K`$ rows with $`\gtrsim\ell`$ original edges each. Use [Rational Assignments, Closure](../rational-tags/closure.md#1-a-new-family) through (14), choosing pairs again from these edges. All the required properties hold by (3), including the height and unit conditions. To recall the argument, take $`\gtrsim RP^2`$ pairs of distinct labels $`p,q`$ from such a row, each giving vertices

```math
a=(q,b),\qquad a'=(p,b')
```

at a fresh product bin $`z`$ containing $`pqx`$ modulo one. Here $`b,b'`$ belong to the edges of labels $`p,q`$ respectively. With $`L_a`$ the nearest integer to $`qb-z`$, and similarly for $`a'`$, their values agree:

```math
g=q f-L_a=p f'-L_{a'},\qquad
g\equiv -L_a\bmod q,\quad
g\equiv -L_{a'}\bmod p. \tag{10}
```

Indeed $`p,q`$ are both units at the common denominator for that row.

Write $`A_z`$ for the number of all possible vertices $`(r,b)`$ at $`z`$, with enough slack in $`\|r b-z\|\lesssim1/Q`$. By (13) there,

```math
\sum_z A_z\lesssim RP,\qquad
\sum_z A_z^2\lesssim RP^2. \tag{11}
```

At each $`z`$ group the vertices by $`g`$ from (10), counting both positions. Two different classes intersect on subpower many vertices. Two vertices fix a pair up to subpowers. The pair selection ensures that each first membership $`(z,a,g)`$ accounts for at most $`P^{1-\xi}`$ selected pairs for some fixed $`\xi>0`$, since it specifies $`f,b,q`$.

Let $`M_z`$ count the memberships of vertices in classes at $`z`$. We have

```math
M_z\lesssim A_z P^H,\qquad
\sum_z M_z\lesssim RP^{H+1-t+\gamma}. \tag{12}
```

For the first bound, any fixed vertex has at most $`\lesssim P^H`$ memberships because the number of $`(b,f)`$ **at that bin** in the last dyadic band is at most $`\lesssim P^{1+t-u}`$ by the original degree cap. For the second, each such $`(b,f)`$ has a fixed denominator $`d`$. The second label $`q`$ at a row using this class must be in the list for $`d`$ in (5). Each such $`q`$ gives only subpower choices of $`z`$, and then (10) fixes $`g`$. Apply this also with the positions exchanged.

For fixed $`\delta>0`$, classes larger than $`P^\delta\sqrt{A_z}`$ have total membership $`\lesssim A_z`$ at $`z`$ by the intersection bound as in [Closure §2](../rational-tags/closure.md#2-counting-classes-of-product-bins). Hence by (11) they account for a negligible number of pairs. The other classes account for at most

```math
\begin{aligned}
  P^\delta\sum_z \sqrt{A_z}M_z
  &\lesssim P^\delta\left(\sum_z M_z\sum_z A_z M_z\right)^{1/2}\\
  &\lesssim RP^{\delta+H+(3-t+\gamma)/2}
\end{aligned}
```

pairs up to subpower factors, by (11)–(12). Thus $`H+(3-t+\gamma)/2\ge2`$ on letting $`\delta`$ tend to zero. Substitution of (6) proves (9).
