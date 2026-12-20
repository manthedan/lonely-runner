# Rational centers in the cubic integral

[Main results and proof index](README.md)

We continue after [the reduction](reduction.md) with (4)–(6) in force. Assume the power saving (6) in one role, and recall the absence of translated progressions from that reduction. Fix $`0<\theta<\alpha/20`$ and choose

```math
0<\epsilon<\min(\alpha/20,\xi/20).
```

## 1. Pruning highly populated grids

Write

```math
Q_i=h_i N^{-\epsilon},\qquad
\mu_{i,q}=\frac1N\#\{v\in V_i:q\mid v\}.
```

For each role delete all labels divisible by any $`q\ge Q_i`$ with $`M_i\mu_{i,q}>N^{2\epsilon}`$. We claim the total record weight deleted is negligible.

The number of such $`q`$ per role is at most $`M N^{-2\epsilon+o(1)}`$ since $`\sum_q\mu_{i,q}\lesssim1`$ by the divisor bound. For a fixed one, call the two other labels $`y,z`$ with coefficients $`m,n`$, ordered so that $`[y]=\mu`$. We have

```math
|m|,|n|\le M,\qquad q\mid m y+n z,\qquad
0<|m y+n z|\le M Y_i. \tag{8}
```

The points satisfying the congruence form a lattice of determinant $`q/(q,y,z)\gtrsim q`$ by (5). The real bounds, allowing zero, define a centered symmetric convex set of area

```math
\lesssim M^2 Y_i/Y.
```

Indeed for each $`n`$ the length in $`m`$ is at most $`2M Y_i/y`$.

If the lattice points in this set contain two independent ones, triangulation gives

```math
\#\text{ points }\lesssim
  \frac{M^2 Y_i}{Y q}\lesssim N^\epsilon
```

by (1). Indeed triangulate their convex hull with all points as vertices. Each nondegenerate triangle has area at least half the lattice determinant. If they are collinear then (4) bounds the possible nonzero $`(m,n)`$ by a subpower, as they lie on one line through zero. For each pair of coefficients the value $`m y+n z`$ is nonzero and polynomially bounded, hence has subpower many divisors. Thus (8) gives at most $`N^{\epsilon+o(1)}`$ records at each fixed pair $`y,z`$ and $`q`$. Each has weight at most $`N^{-\alpha+o(1)}`$ by (2) with $`d=|a_i|`$. Summing proves that the deletion costs at most $`N^{2-\epsilon+o(1)}`$.

Use $`V_i,\mu_{i,q}`$ henceforth for the lists and fractions after deletion. We still have a large family and have gained

```math
M_i\mu_{i,q}\le N^{2\epsilon}\qquad(q\ge Q_i). \tag{9}
```

## 2. Expanding the integral

Take an even nonnegative smooth function $`\psi`$ supported on $`1/4\le |u|\le2`$ and at least one on $`1/2\le |u|\le1`$. Write $`e(t)=\exp(2\pi i t)`$ and use

```math
G_i(t)=\frac1N\sum_{v\in V_i}
\sum_{m\in\mathbb Z}\psi(m/M_i)e(m v t).
```

By expansion and orthogonality,

```math
\int G_1 G_2 G_3\gtrsim M/N. \tag{10}
```

Indeed each surviving record contributes at least $`N^{-3}`$ without its weight, which is at most $`N^{-\alpha+o(1)}`$. All other terms contribute nonnegatively after integration.

For any reduced fraction $`a/q`$ modulo one with $`1\le q\le h_i M_i N^\theta`$, take the arc

```math
|t-a/q|\le N^\theta/(Y_i M_i).
```

On this arc let $`Z_{i,a/q}`$ consist of the terms in $`G_i`$ with $`q\mid v`$, extended by zero outside the arc. For $`t=a/q+u/(Y_i M_i)`$,

```math
|Z_{i,a/q}(t)|\ll_j M_i\mu_{i,q}(1+|u|)^{-j} \tag{11}
```

for every fixed $`j`$, by Poisson summation. The argument uses $`\psi`$ fixed and $`v/Y_i`$ bounded above and bounded away from zero. An arc with $`q\le Q_i`$ will be called low. These arcs are disjoint within each role since $`Q_i^2 N^\theta/(Y_i M_i)\le N^{\theta-\alpha+o(1)}`$. On a low arc where $`|Z_{i,a/q}|\ge N^{-\theta}`$ set $`Z_i=Z_{i,a/q}`$. Elsewhere choose $`Z_i`$ among zero and all available terms $`Z_{i,a/q}`$ so as to minimize $`|R_i|`$, where $`R_i=G_i-Z_i`$. Break ties in any fixed order.

We record an overlap estimate which also applies within one list, before any choice of $`Z_i`$. The sum over **unequal** reduced fractions in the two roles satisfies

```math
\sum_{a/q\ne b/r}\int |Z_{i,a/q} Z_{j,b/r}|
  \lesssim N^{4\theta} M^2/N^2. \tag{12}
```

Indeed put $`\Delta_i=N^\theta/(Y_i M_i)`$, and similarly for $`j`$. For fixed $`q,r`$ the number of fraction pairs with overlapping arcs and unequal centers is $`O(qr(\Delta_i+\Delta_j))`$. One may allow all residues. The difference homomorphism has equal fibers onto a cyclic subgroup, in which the fraction in a neighborhood of zero **excluding zero** is at most twice the radius. Each intersection has length at most $`2\min(\Delta_i,\Delta_j)`$. In fact (12) also holds with the constant majorants $`O(M_i\mu_{i,q})`$ on these arcs in place of (11). Use these bounds and

```math
M_i\Delta_i\sum_{q\le h_i M_i N^\theta}q\mu_{i,q}
  \lesssim N^{2\theta} M/N
```

to prove (12).

For $`i\ne j`$ equal fractions with both terms nonzero have $`q\lesssim1`$ by (5). At least one of $`Y_i,Y_j`$ has exponent $`\mu`$. Thus (11) gives a total for equal fractions at most $`N^{o(1)}M/Y`$, using the shorter width and integrating the rapid decay. Since all sums have magnitude $`O(M)`$, terms in a cubic integral containing two $`Z_i`$ from different roles cost at most

```math
N^{4\theta+o(1)} M^3/N^2+N^{o(1)}M^2/Y,
```

saving a fixed power over $`M/N`$ since $`\alpha<1/4`$ and $`\mu\ge1+2\alpha`$. The same estimate holds with either $`Z_i`$ restricted to low arcs or their complement.

## 3. A single low denominator

Write $`Z_i^-`$ for the low part of $`Z_i`$. We estimate the **signed** integral $`\int Z_i^- G_j G_k`$ with $`i,j,k`$ distinct. We can take the full $`Z_{i,a/q}`$ on each low arc at a pointwise cost at most $`N^{-\theta}`$. This costs $`N^{-\theta+o(1)}M/N`$ in the integral by Cauchy and $`\int |G_j|^2,\int|G_k|^2\lesssim M/N`$, immediate by Parseval and the divisor bound on nonzero frequencies. Fix $`q\le Q_i`$ and sum over the full set of numerators of the low arcs. Denote labels from the other roles by $`y,z`$ with $`[y]=\mu`$, and their multipliers by $`m,n`$. Use $`u`$ as in (11). The rational phases from $`Z_i^-`$ are one, so the sum over numerators gives

```math
c_q(my+nz)=\sum_{a\bmod q,\ (a,q)=1}e(a(my+nz)/q).
```

The remaining integral in $`u`$ is bounded by $`O(M_i\mu_{i,q})`$. Moreover for $`|my+nz|>10M Y_i`$ it is negligible to every power of $`N`$. To see this, insert a smooth cutoff equal to one through $`|u|\le N^\theta/2`$ and zero outside $`|u|\le N^\theta`$, at negligible cost by (11). On expansion the remaining frequencies in $`u`$ have absolute value at least one, since the contribution of the first role before normalization by $`Y_i M_i`$ is at most $`2M Y_i`$. Repeated integration by parts proves the claim. All ranges have polynomial size.

For each fixed pair $`y,z`$ we have

```math
\sum_{\substack{|m|,|n|\le 2M\\ |my+nz|\le10M Y_i}}
|c_q(my+nz)|
  \lesssim M^2 Y_i/Y+q M. \tag{13}
```

In fact by Möbius inversion $`|c_q(s)|\le\sum_{d\mid(q,s)}d`$. For each $`d\mid q`$ use the lattice estimate in §1 with $`d`$ in place of $`q`$. In the collinear case there are at most $`O(M)`$ points even with no primitive restriction. The other case costs $`O(N^{o(1)}M^2Y_i/(Yd))`$. The divisor bound proves (13).

There are at most $`N^2`$ label pairs and the two other sums each carry normalization $`1/N`$. The substitution to $`u`$ has Jacobian $`1/(Y_i M_i)`$ for $`dt`$. Thus

```math
\left|\int Z_i^- G_j G_k\right|
  \lesssim \frac1{Y_i}\sum_{q\le Q_i}\mu_{i,q}
(M^2 Y_i/Y+q M)
  \lesssim M^2/Y+N^{-\epsilon}M/N.
```

This too saves a fixed power. We may replace $`G_j G_k`$ by $`R_j R_k`$ by §2.

## 4. A single high denominator

Apply [the Fourier estimates](fourier.md#1-the-estimate) to the remaining lists. All obey

```math
\int|Z_i|^2+\int|R_i|^2+\int|R_i|^3\lesssim M/N,
```

and in at least one role $`\int|R_i|^3`$ saves a fixed power by (6). Thus $`\int R_1R_2R_3`$ saves a fixed power by Hölder.
By (10) and §§2–3, for at least one position $`i`$ we consequently have

```math
\int |Z_i^+ R_j R_k|\gtrsim M/N,
```

where $`Z_i^+=Z_i-Z_i^-`$. This conclusion holds for each fixed $`\epsilon`$ as in §1. Take a diagonal sequence with $`\epsilon\downarrow0`$ sufficiently slowly, preserving this lower bound and (9), and fix the positions by a subsequence. In particular $`|Z_i^+|\lesssim1`$ everywhere.

We may place $`j`$ at exponent $`\mu`$. On a set of measure $`\gtrsim M/N`$ we have

```math
|Z_i^+|,\ |R_j|,\ |R_k|\asymp_*1,\qquad |G_j|\gtrsim1.
```

Indeed for any fixed $`\lambda>0`$, where $`|R_j|>N^\lambda`$ its square integral saves $`N^\lambda`$ up to subpowers by the cube bound. This part is negligible by Cauchy and the pointwise bound on $`Z_i^+`$. The same holds for $`k`$. If any of the three factors is less than $`N^{-\lambda}`$ use Cauchy on the other two. Let $`\lambda`$ decrease sufficiently slowly. Finally if $`|G_j|<|R_j|/2`$ then $`|Z_j|\gtrsim1`$, negligible here by the two-center bounds of §2.

Use the high fraction $`a/q`$ selected for $`Z_i^+`$ at each such point. By (9) and (11) we have

```math
t=a/q+u_i/(Y_i M_i),\quad |u_i|\lesssim1,\quad
M_i\mu_{i,q}\gtrsim1.
```

There are at most $`\lesssim M`$ possible denominators by the divisor bound, all $`q\lesssim h_i M`$. Retain a dyadic band $`q\asymp Q`$ preserving measure $`\gtrsim M/N`$. Necessarily

```math
Q\asymp_* h_i M,
```

since the total measure in this band is at most $`\lesssim M Q/(Y_i M_i)`$.

Reexpress the same assignment in the scale $`X=Y_j M_j`$ of the $`j`$th role. Its offsets $`u_j`$ have $`|u_j|\lesssim Y_j/Y_i`$. Choose a dyadic band or a bounded band, giving an offset parameter $`1\le U\lesssim Y_j/Y_i`$. Then

```math
Q U\lesssim h_j M_j,\qquad
\#\{q\}\lesssim M\lesssim h_j M_j^2/(Q U).
```

The assigned denominator divides a label in role $`i`$, and its size grows by a fixed power. Thus no label in role $`j`$ is divisible by it, by (5). The lower bound on $`|G_j|`$ therefore also holds after omitting all such multiples. This contradicts [the assignment lemma](projection.md#1-statement) since there is no translated progression of length $`\lesssim N`$ containing $`\gtrsim N`$ labels of role $`j`$. This excludes (6), completing the proof of Theorem 1.
