# Short products along paths of reduced fractions

[Main results and proof index](README.md)

We need to count coincidences in the product of a residue ring and a real interval. The main estimate gives a simultaneous family of inequalities indexed by all fixed path lengths. All sizes are bounded by fixed powers of $`H\to\infty`$, and all comparisons $`\asymp`$ may use fixed positive constants. Write $`\lesssim`$ for losses $`H^{o(1)}`$.

## Statement

Let $`D=sU`$, $`s`$ a positive integer, $`U\ge1`$, and let $`M`$ points $`(u_i,t_i)`$ have $`u_i\in(\mathbb Z/s)^\times`$ and $`t_i\asymp 1`$. Points with the same residue have real separation $`\gg1/U`$. Bounded multiplicity at this separation is also allowed. Given $`L\gg1`$, count

```math
J=\#\{(i,j,x,y): x,y\asymp L,\quad x u_i=y u_j\bmod s,
  \quad U|x t_i-y t_j|\ll L H^{o(1)}\}.
```

The multipliers are positive integers and the tolerance can be enlarged by any fixed subpower as indicated. Suppose along a sequence that

```math
\log_H (D,L,M)\to (C,l,m),\qquad J/(LM)\ge H^{a-o(1)},\qquad a>0.
```

Then there exists $`a\le r\le l`$ such that for **every fixed integer** $`n\ge1`$,

```math
m\ \ge\ n a + \min(nr,C-nr). \tag{1}
```

In particular, if $`C\ge 3l_0`$ for some $`l_0>0`$ and $`a\ge p+\max(0,l-l_0)`$ with $`p>0`$, then

```math
m\ge C/2-l_0/2+2p. \tag{2}
```

Indeed choose $`n`$ nearest to $`C/(2\min(r,l_0))`$ with ties resolved upward. It is at least two and its rounding costs at most $`l_0/2`$. Replacing $`r`$ there by the actual $`r`$ costs at most $`n\max(0,l-l_0)`$ in the minimum of (1).

## Reducing the edges

By enlarging tests assume the count symmetric in the two endpoints. For $`d=(x,y)`$ let $`h=(d,s)`$. Split dyadically according to $`x/d,y/d\asymp Q`$ and exactly according to $`h\mid s`$. There are subpower many parts and $`1\ll Q\ll L`$. For fixed $`(i,j,x/d,y/d)`$ there are $`O(L/(Qh))`$ choices of $`d`$, since $`h\mid d`$. The reduced equation is modulo $`s_0=s/h`$ and both reduced multipliers are units there, by their coprimality. Thus one obtains an oriented multigraph, with edges paired with their reversals, of size at least

```math
M Q h H^{a-o(1)}. \tag{3}
```

Its edges $`i\to j`$ have labels $`x,y\asymp Q`$, now renamed after division by $`d`$, satisfying

```math
(x,y)=1,\quad x u_i=y u_j\bmod s_0,\quad
|x t_i-y t_j|\le Q H^{o(1)}/U.
```

Retain just one edge for each ordered tuple $`(i,j,x,y)`$. For fixed $`i,x,y`$ there are $`\lesssim h`$ possible $`j`$ by the congruence and separation.

Pass to a bipartite graph by using one copy of the vertices as sources and another as targets. An edge of this graph can be traversed in either direction, interchanging $`x,y`$ as needed. The two multipliers on an edge as viewed from a vertex will always be called $`x,y`$ in that order, so that the first multiplier multiplies the current residue.

## Separating frequent divisors at vertices

We give the details because requiring coprimality of freely chosen multipliers at successive steps would be unjustified. At a vertex $`v`$ of degree $`d_v`$, let the frequency of $`(b,c)`$ be the proportion of its incident edges with $`b\mid x`$, $`c\mid y`$ as viewed from $`v`$. The sum of the frequencies is $`H^{o(1)}`$ by the divisor bound. The following argument first takes a small fixed $`\epsilon>0`$. Write $`B\ge 1`$ for a fixed bound with $`x,y\le H^B`$. Take an integer $`K>8B/\epsilon`$, and $`0<\tau_1<\cdots<\tau_{K+1}=\epsilon`$ in geometric progression of ratio $`100`$.

For each incidence and each $`i`$ take a pair $`(b,c)`$ dividing its labels with frequency at least $`H^{-\tau_i}`$ at that vertex, maximizing $`bc`$ with a fixed tie rule. The maximal products are nondecreasing and at most $`H^{2B}`$. For each edge there exists $`i\le K`$ such that **at both ends** the maximal product increases by a factor at most $`H^\epsilon`$ from $`i`$ to $`i+1`$. Keep one common $`i`$ on a fraction at least $`1/K`$ of the edges. Write $`\tau=\tau_i`$ and use the maximizing pair $`(b_v,c_v)`$ at threshold $`i`$ at each incidence. Only $`H^{\tau+o(1)}`$ pairs are used per vertex. For any one pair, among its chosen incidences, the number where a given $`z>H^\epsilon`$ divides $`x/b_v`$ is at most

```math
d_v H^{-100\tau}. \tag{4}
```

Otherwise $`(b_v z,c_v)`$ would have been eligible at $`i+1`$, contradicting slow increase. The same holds for $`y/c_v`$.

On each edge $`v\to w`$, the divisor $`b_v`$ and the divisor $`c_w`$ both divide $`x`$. Shorten them if necessary so the product of their shortened forms is $`\operatorname{lcm}(b_v,c_w)`$. Do the same for $`c_v,b_w`$ in $`y`$. For definiteness keep the divisor at the left vertex intact and divide the one at the right by the common gcd. Denote the shortened pair at $`v`$ by $`(B_v,C_v)`$, so the edge has representation

```math
x=B_v C_w X,\qquad y=C_v B_w Y. \tag{5}
```

The residual multipliers $`X,Y`$ are coprime. By the least common multiple convention, $`X`$ divides $`x/b_v`$ and $`Y`$ divides $`y/c_v`$. In particular (4) controls both residual multipliers from either end. Make a copy of each original vertex for each used pair and its shortening, keeping the full information $`(b_v,c_v,B_v,C_v)`$ on this copy. There are still at most $`H^{\tau+o(1)}`$ copies per vertex. Each edge has a unique pair of copies.

Restrict to common dyadic sizes for the four shortened integers $`B_v,C_v`$ on the two sides, losing only logarithmic factors. Write $`R_A,R_B`$ for the sizes of $`B_v C_v`$ on the two sides, so

```math
R=Q/(R_A R_B)^{1/2}\gg1.
```

The product of the dyadic sizes of $`X,Y`$ in either direction is comparable to $`R^2`$. The size of each residual multiplier is comparable to a fixed value given the direction.

Prune iteratively any vertex copy whose current degree is below either

```math
H^{-3\tau}d_v,\qquad Qh H^{a-3\tau}. \tag{6}
```

Here $`d_v`$ is the original degree in the bipartite graph before the first restrictions. This leaves a nonempty graph for large $`H`$, since summing the first cutoff over copies costs at most $`H^{-2\tau+o(1)}`$ times twice the original edge count, and the second cutoff costs the same by (3). These estimates apply before iterating and bound the total deletion since each copy is removed at most once.

From a fixed surviving copy with shortened divisors of product comparable to $`R_I`$, the number of possible label pairs $`x,y`$ is $`O(Q^2/R_I)`$. Each permits at most $`H^{\tau+o(1)}h`$ choices of next copy by separation. Thus (6) implies

```math
R\ge H^{a-4\tau-o(1)}. \tag{7}
```

## Counting paths

Take any fixed integer $`n\ge1`$. Start at a surviving copy on the side with larger $`R_I`$. For each step, require both residual labels $`X,Y`$ to have gcd at most $`H^\epsilon`$ with the product of all residual labels on the preceding steps. For each fixed prefix this excludes at most $`d_v H^{-100\tau+o(1)}`$ choices by (4), since the prefix product has $`H^{o(1)}`$ divisors. By the first part of (6) at least half the choices survive. The second part gives at least

```math
(Qh)^n H^{n(a-3\tau)-o(1)} \tag{8}
```

paths. For their residual products $`P=\prod X`$, $`Z=\prod Y`$ we have

```math
(P,Z)\le H^{2n\epsilon}.
```

Indeed at each step the residual multipliers are relatively prime to one another, so the gcd increases by at most the product of their two gcds with the prefix. There are scales $`P_0,Z_0`$ fixed by the starting side and $`n`$ with $`P\asymp_n P_0`$, $`Z\asymp_n Z_0`$ and $`P_0 Z_0\asymp_n R^{2n}`$.

Fix a terminal copy $`w`$, with starting copy $`v`$. The factors at every interior vertex cancel between numerator and denominator by (5). They are units modulo $`s_0`$. Therefore

```math
P B_v C_w u_v=Z C_v B_w u_w\bmod s_0,\qquad
  \left|P B_v C_w t_v-Z C_v B_w t_w\right|
  \le P_0 B_v C_w H^{o(1)}/U. \tag{9}
```

For the real statement, iterate $`t_j=(x/y)t_i+O(H^{o(1)}/U)`$, using that the ratios are bounded above and below and the path length is fixed. Also $`P_0 B_v C_w\asymp_n Z_0 C_v B_w`$ by the sizes in (5) or the bounded ratios.

The congruence lattice on $`(P,Z)`$ has determinant $`s_0`$. Any two nonproportional solutions have nonzero determinant divisible by $`s_0`$, so the slopes $`P/Z`$ of the solutions are spaced by $`\gg_n s_0/Z_0^2`$. By (9) they lie in an interval of length $`\ll_n P_0 H^{o(1)}/(Z_0 U)`$. At each slope the gcd bound allows at most $`H^{2n\epsilon}`$ solutions. Thus for the fixed endpoint there are at most

```math
H^{2n\epsilon+o(1)}(1+ h R^{2n}/D) \tag{10}
```

choices.

For a fixed pair of residual products the sequences of residual labels have $`H^{o(1)}`$ choices by the divisor bound. Give the two shortened positive integers at every interior vertex. The possibilities cost at most $`O_n(1)`$ times the product of the corresponding $`R_I`$, at most

```math
(R_A R_B)^{(n-1)/2}
```

by the starting side convention. With this information every $`x,y`$ is determined by (5). At each of the $`n-1`$ interior steps there are at most $`h H^{\tau+o(1)}`$ possibilities for the next copy. The terminal copy is already fixed. There is at most one edge for each pair of copies and prescribed full labels. Multiply this bound and (10) by $`M H^{\tau+o(1)}`$ possible terminal copies and compare to (8) to obtain

```math
M \ge \frac{h(R_A R_B)^{1/2}R^n H^{n a-4n\tau-2n\epsilon-o(1)}}
{1+h R^{2n}/D}
  \gg \frac{R^n H^{n a-6n\epsilon-o(1)}}{1+R^{2n}/D}. \tag{11}
```

All preceding constructions of the pruned graph were independent of $`n`$. Take a subsequential limit of $`\log_H R`$ for each fixed $`\epsilon`$, then a limit of these numbers as $`\epsilon\downarrow0`$. By (7) and $`R\ll L`$ the result $`r`$ belongs to $`[a,l]`$. From (11) it satisfies (1) for every fixed $`n`$. This proves the statement.

## Consequences for the interval count

First record two general consequences of (1). Here $`m_*`$ denotes the exponent of the number of points, $`\ell`$ that of the multiplier length (previously $`l`$), and $`C`$ that of $`D`$. For a positive lower exponent $`a`$ of $`J/(LM)`$,

```math
a\le\max\big((3m_*-C)/4,\ \ell+m_*-C\big).
\tag{A}
```

If $`r\le C/3`$, rounding $`C/(2r)`$ to the nearest integer with ties upward gives $`m_*\ge 2a+C/3`$. If $`C/3<r\le C/2`$, twice the $`n=1`$ inequality plus the $`n=2`$ inequality gives $`3m_*\ge4a+C`$. For $`r>C/2`$ just take $`n=1`$. In addition,

```math
m_*<C,\quad \ell>0\qquad\Longrightarrow\qquad a=\ell\ \text{is impossible}.
\tag{B}
```

Indeed $`r=\ell=a`$ in this case, and any fixed $`n`$ with $`2nr\ge C`$ would force $`m_*\ge C`$. Both statements apply to a limiting exponent via subsequences. To apply an upper bound such as (A) to an unrestricted count, include $`0`$ in its maximum.

**Relaxed real widths.** Let $`X\ll Y`$ be the multiplier size and the real tolerance numerator, so $`U|x t_i-y t_j|\ll Y H^{o(1)}`$. Put $`d=\lim\log_H(Y/X)\ge0`$, $`W=\max(1,UX/Y)`$ and $`R=\min(M,\lceil\max(1,Y/X)\rceil)`$. Sort the points by residue, then real coordinate, and assign them cyclically to $`R`$ classes in this order. A class has size at most $`\lceil M/R\rceil`$. In each residue it has separation $`\gg 1/W`$, with bounded multiplicity allowed. Indeed two indices $`R`$ apart in a fixed residue span length $`\gg R/U`$ once $`R`$ exceeds a fixed multiplicity constant, and $`R=M`$ gives singletons.

Bin the products by residue and by real coordinate in intervals of the tolerance width. The neighboring-bin bound (a match requires equal or adjacent real bins) and Cauchy over the classes show

```math
J_X^{\mathrm{relaxed}}\ll R\sum_{b=1}^R J_X(b,W).
\tag{C}
```

The right side uses the ordinary tolerance at $`W`$ with a subpower enlargement. When $`W=1`$, the fixed compact range of $`t_i`$ suffices. It follows that $`J_X^{\mathrm{relaxed}}/(YM)`$ is bounded by a constant times the maximum of $`J_X(b,W)/(X M_b)`$ over nonempty classes since $`RX\ll Y`$. The class exponents satisfy

```math
m_b=(m_*-d)_+,\qquad C_b=\lim\log_H(sW)\ge C-d.
```

This argument also covers $`Y/X`$ of subpower size.

For $`X\ll Y\ll D`$ the estimate (C) followed by (A) gives

```math
\frac{J_X^{\mathrm{relaxed}}}{YM}
  \lesssim 1+(M^3/D)^{1/4}+YM/D.
\tag{E}
```

In fact if $`d\le m_*`$, then $`3m_b-C_b\le3m_*-C-2d`$ and $`\log_H X+m_b-C_b\le\log_H Y+m_*-C+o(1)`$. If $`d>m_*`$ the classes are singletons in exponent and $`\log_H X-C_b\le\log_H Y-C+o(1)\le o(1)`$. These exponent comparisons on every subsequence establish (E).
