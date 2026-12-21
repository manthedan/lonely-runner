# A second projection

[Main results and proof index](README.md)

We prove [Corollary 3](README.md#3-two-levels).

## 1. Initial cover exclusion

No family of arcs centered at fractions with denominators $`d`$ and radii $`U/Y`$, $`U\ge1`$, with $`\sum d U\lesssim R`$ can cover $`\gtrsim R`$ bins $`b`$ used by the links. We adapt [the return to rows in Full Branches](../full-branches/products.md#2-returning-to-the-original-rows).

Indeed restrict to one dyadic band $`d\asymp D_0,\ U\asymp U_0`$, with $`\gtrsim R`$ bins covered, and at most $`\lesssim R/(D_0 U_0)`$ denominators. These bins have $`\gtrsim RP^{1+t}\asymp_* K\ell`$ incoming edges. By the row degree bound, $`\gtrsim K`$ rows each have $`\gtrsim\ell`$ distinct primes $`p`$ with

```math
\|p x-a/d\|\lesssim U_0/Y
```

for some fraction from this band. These bounds persist on intervals of radius $`1/X`$ about the rows.

Use all distinct integers $`pd`$ from the common prime and denominator lists with common radius $`\asymp_*D_0 U_0/Y`$ taken sufficiently large. Their mean hit count is $`\lesssim PR/Y=\mu`$, which saves a power. On the intervals we have $`\gtrsim\ell`$ hits from the original edges, as product multiplicity is subpower. Apply [Raw Center Tail](../raw-center-tail/tail.md#1-statement) to the hits remaining after deleting a most populated center, at half this lower threshold. The exceptional measure is at most

```math
\lesssim\mu^2/\ell^3=P^{2\beta-t-3+o(1)}=o(K/X).
```

The last comparison uses $`\beta-t<1`$. Thus for $`\gtrsim K`$ rows some point of the corresponding interval has a single center receiving hits from $`\gtrsim\ell`$ original primes. Its reduced denominator divides each respective product $`pd`$ and is polynomially bounded, so some such prime does not divide it. The center is then a fraction with the corresponding denominator $`d`$.

Each of those rows is within $`\lesssim U_0/X`$ of such a fraction by the hit and the width of the row interval. This covers them at cost $`\lesssim R`$, contradicting spacing since $`R=K P^{-2t+o(1)}`$.

## 2. Applying the energy estimate

At a given $`(b,r)`$ there are subpower choices for $`z`$ by spacing. Retain only one, preserving the exponent of the total link count. Each $`b`$ and each $`z`$ now has degree $`\lesssim P`$, using the multiplicity hypothesis on $`(r,z)`$. Trim low degrees at both sides to keep $`\gtrsim RP`$ links and degrees $`\gtrsim P`$.

Apply [Theorem 2](README.md#2-fourier-energy) with these $`b`$ as rows, these $`z`$ as bins and

```math
\begin{gathered}
K'=R,\quad k'=k-2t,\quad Y'=Q,\quad X'=Y,\quad
t'=0,\quad\beta'=1+\beta-2t .\\
0<\beta'<1,\qquad \beta'<k'<3+\beta'.
\end{gathered}
```

Section 1 gives the requisite exclusion for $`t'=0`$. The new $`\alpha'`$ equals $`\mu`$ and $`P^{-\eta'}=P^{\beta'-1}\asymp_*\mu`$.

For each fixed slack $`P^\epsilon`$ in (2), the deletion in [Energy §3](energy.md#3-uniform-deletion) removes fewer than $`R`$ rows by a power, hence a power-saving fraction of the links. Use a threshold for the degrees at $`z`$ equal to half the common lower bound after trimming. The bins still meeting it carry $`\gtrsim RP`$ links in all and hence number $`\gtrsim R`$. Let $`\epsilon`$ decrease slowly, preserving this count, to obtain (12).

For the stated parameter range in [Finer Rows, Graphs §1](../finer-rows/graphs.md#1-two-sets-of-neighbors), take for the links the vertices $`(r,b)`$ at each $`z`$ remaining after the first selected-neighbor restrictions. At $`\sigma=0`$ the counts, original degrees at $`b`$, and the multiplicity at fixed $`(r,z)`$ give precisely the hypotheses. The argument also applies with the limiting exponents indicated in [the statement](README.md#3-two-levels).
