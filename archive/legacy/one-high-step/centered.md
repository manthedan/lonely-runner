# Centered intervals and one large divisor

Use [Theorem 1](README.md#2-centered-intervals). We write $`\lesssim`$ for bounds up to a factor $`N^{o(1)}`$. All divisor counts of positive integers bounded by fixed powers of $`N`$ are subpower. Throughout the first two sections a pointwise pair load $`N^{o(1)}`$ is sufficient.

## 1. Central levels

Put

```math
G=\gcd(x,y,z),\qquad D=\max(x,y,z)/G.
```

We may discard triples with $`D<N^{2+\delta/2}`$ at total cost $`o(1)`$. Indeed for fixed $`x`$ and choices of $`c`$ and $`G\mid x`$ we have

```math
\frac c{\gcd(c,G)}\mid\frac zG,\qquad
  \frac c{\gcd(c,G)}=\frac c{\gcd(c,x,y)}\ge N^{1+\delta}
```

by (1) and $`c\mid z`$. Thus $`z/G<N^{2+\delta/2}`$ gives at most $`N^{1-\delta/2}`$ choices. Summing over the subpower choices and using the pair cap proves the claim, since two labels hit at distinct centers with probability $`O_K(N^{-2})`$ by [the displacement count](../triangle-lifts/hits.md#1-preparations-and-a-pair-bound).

Choose one primitive shortest integer relation

```math
a x+b y+d z=0,\qquad
h=\max(|a|,|b|,|d|)
```

per triple, using the maximum norm and allowing zero entries at this stage.

Use [the two individual charges](../central-unbounded/charge.md#1-two-charges-on-individual-triples). At any small fixed $`\sigma>0`$, all the score on $`h>L_\sigma N`$, and the score on

```math
h\le L_\sigma N,\qquad
a n_x+b n_y+d n_z\ne0,
```

cost at most the corresponding product mass plus $`O_K(\sigma)+o(1)`$ in total. Here the first bound follows from the Fourier majorant there. The second uses [the slice bound](../triple-heights/central.md#1-a-slice-estimate), with error $`O_{K,\sigma}(1/(ND))`$ per triple. Although the cited application uses larger $`D`$, the error sums to $`o(1)`$ already at $`D\ge N^{2+\delta/2}`$. The main term is bounded by the volume divided by $`N^3`$ since parallel section areas of the centered box decrease with distance from the central section.

It remains to show negligible mass on the **central** level

```math
a n_x+b n_y+d n_z=0,\qquad h\le L_\sigma N. \tag{1}
```

Here $`abd\ne0`$ by distinct centers. Each triple costs

```math
\ll_K 1/(N^2 h). \tag{2}
```

Indeed $`(x,y,z)/G`$ crossed with the numerator vector is a nonzero integer multiple of the primitive relation. Its coordinates have magnitude $`O_K(D/N)`$, giving $`O_K(D/(Nh))`$ possible multiples. For each, the numerator vectors differ by integer multiples of $`(x,y,z)/G`$, giving $`G`$ classes modulo the full speed vector, and each class costs at most $`2K/(N D G)`$ from the largest speed.

## 2. Only subpower coefficients remain

For each $`x,y,c`$ use the lattice

```math
\Lambda=\{(a,b)\in\mathbb Z^2:a x+b y\equiv0\bmod c\},
  \qquad \det\Lambda=c/\gcd(c,x,y)\ge N^{1+\delta}. \tag{3}
```

The determinant follows from the size of the image of the congruence map. At dyadic $`T/2<h\le T\le 2L_\sigma N`$, suppose $`\Lambda\cap[-T,T]^2`$ spans the plane. Its cardinality is $`O(T^2/\det\Lambda)`$. One proof triangulates the convex hull with all these lattice points as vertices, using at least the cardinality minus two triangles of area at least $`\det\Lambda/2`$.

For each $`(a,b)`$ in the square, $`d z=-a x-b y`$ must be nonzero, giving subpower many possibilities by factorization. Thus (2) on all the spanning pieces, after summing the $`O(N^2)`$ choices of $`x,y`$, costs

```math
\lesssim\sum_{T\le 2L_\sigma N}\frac{T}{N^{1+\delta}}
  \lesssim N^{-\delta}
```

over the dyadic $`T`$, including all choices of $`c`$.

On the remaining pieces all nonzero vectors for each $`x,y,c`$ lie on the same line, since the squares are nested. Write

```math
(a,b)=r(a_0,b_0),\qquad
r=\gcd(a,b)>0,\qquad \gcd(a_0,b_0)=1.
```

There are at most two choices of the signed primitive direction on this line. It need not itself belong to the lattice.

Primitivity gives $`\gcd(r,d)=1`$, so

```math
r\mid z,\qquad r\mid n_z. \tag{4}
```

At the pair $`x,z`$ a prescribed divisor $`r`$ of $`z`$ satisfying (4) costs $`O_K(1/(rN^2))`$ in probability. Indeed count hits of $`z/r`$ at radius $`K/(rN)`$ in phase and of $`x`$ at radius $`K/N`$. Their centers must be different. The nonzero determinant with labels $`x,z/r`$ is bounded by $`K(x+z)/(rN)`$, and the common gcd cancels against the number of lifts. Each intersection has length at most $`2K/(N\max(x,z))`$. By the pair cap and divisor bound we may therefore discard all $`r>B`$ for some $`B=N^{o(1)}`$ sufficiently large.

There are now only subpower choices of $`a,b`$ at each $`x,y,c`$. Thus only $`N^{2+o(1)}`$ triples in total can occur, since $`z d=-a x-b y`$. By (2), after negligible loss we may restrict to $`h=N^{o(1)}`$. Explicitly take an upper bound $`N^2 B'`$ on their number with $`B'\to\infty`$ subpower and retain just $`h\le(B')^2`$.

## 3. Remaining central mass

For each pair put $`u_z=\gcd(x,y)/G`$ and similarly with the remaining labels. We have $`u_z\mid d`$ and similarly in the other positions by the equation divided by $`G`$. Also $`\max(x,y,z)\le2h\max(x,y)`$ by the equation. Thus

```math
H(x,y)\ge D/(2h^2)\ge N^{2+\delta/3}
```

for large $`N`$, and the same holds at both other pairs.

For this section take fixed pointwise pair caps. Normalize $`N^2`$ times each integrated central score by a sufficiently small positive constant to get weights $`w\le1/h`$. They have bounded sums at each pair by the distinct-center probability bound. At the pair $`x,y`$ we also have

```math
\sum_{z:\ l\mid d/u_z}w\ll_K 1/l \tag{5}
```

for every positive $`l`$, absorbing the fixed cap into the constant. Indeed the nonzero displacement

```math
(x n_y-y n_x)/\gcd(x,y)
```

is a multiple of $`d/u_z`$ by the cross product in §1. Its magnitude is at most $`2K H(x,y)/N`$ and each value has probability $`O_K(1/(N H(x,y)))`$. The required restriction on the displacement is independent of the completion in the sum. The other two estimates follow by permuting.

Apply [paths of short relations](../freeze/README.md#1-the-setting) with $`\nu=\delta/3`$ to the range $`(\log N)^{1/3000}\le\log h=o(\log N)`$. Its two pair bounds and all three normalized divisor bounds were just verified. Thus this range costs $`o(1)`$. In the remaining range with $`h`$ tending to infinity use [the smaller relation estimate](../rescaled-triples/README.md#1-statement) on the central scores. For this last estimate use $`N'=\lfloor N/\max(K,1)\rfloor`$ and split each list into boundedly many parts of size at most $`N'`$. All hits are within radius $`1/N'`$ and $`(\log N)^{1/3000}\le(\log N')^{1/2000}`$ for large $`N`$. The normalization and pointwise bounds allow fixed factors.

Each fixed relation has $`o(N^2)`$ solutions by the energy assumption. Indeed by permuting suppose $`X`$ is sparse. Cauchy against $`Z`$ bounds the count by $`\sqrt N`$ times the square root of the additive energy between $`aX`$ and $`bY`$, which is at most $`\sqrt{E(X)E(Y)}`$ by Cauchy on their difference counts. Hence bounded coefficients cost $`o(1)`$ by (2). One may increase the fixed cutoff sufficiently slowly and apply the preceding estimates above it. This proves the required central estimate. Let $`\sigma`$ in §1 decrease to zero, proving Theorem 1.

## 4. Scores with one discarded hit

Here is a version with the usual restoration scores from [the capped cubic](../short-relations/README.md#3-restoring-the-discarded-hits). Use one sparse list $`W`$ in all three positions, with centered radii $`1`$ in scaled error and unit marks. Suppose each label wins at least a fixed positive fraction of its centers in the election of the least speed at each center in $`W`$. Let $`X_*`$ be the number of winners hitting at time $`t`$. At triples with different centers, use scores

```math
\begin{cases}
  \min(1,k/(X_*-2)) &\text{for three winners},\\
  \min(1,2/(X_*-2)) &\text{for one discarded hit and two winners},\\
  0 &\text{otherwise},
\end{cases}
```

where $`k`$ is fixed and positive, and take zero scores for $`X_*<3`$. Theorem 1 holds on the same family satisfying (1) of [the setting](README.md#1-setting), even after further score restrictions.

Indeed [the discarded-hit cutoff](../long-paths/reduction.md#1-a-score-with-small-pair-loads) allows us to remove scores with discarded numerator gcd larger than $`K_*=\lceil\exp((\log\log N)^3)\rceil`$, at cost $`o(1)`$. Every pair now has pointwise load $`O_k(K_*)`$, so §§1–2 apply to the entire restricted score.

For §3 split only the surviving central contributions by the four possible retention patterns. With one discarded position the two pairs containing it have constant caps. Thus the two required constant pair bounds persist, and all three bounds like (5) hold with $`O_k(K_*/l)`$, as allowed in the paths estimate. For the smaller growing coefficients use [the one-discarded estimate](../mixed-triples/README.md#1-result) with the discarded position first. At the other two labels the sum over completion centers of the maximum score at each is at most two, since there are at most $`X_*-2`$ other centers and each costs at most $`2/(X_*-2)`$. The retention hypothesis gives the remaining requirement. The bounded equations are unchanged. This proves the assertion.
