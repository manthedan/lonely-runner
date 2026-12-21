# Three and four steps

[Main results and proof index](README.md)

We prove (2), using (8) and (9) of [Two lower bounds](lower.md).

## 1. Endpoint counting

We use paths in either graph of (3), keeping $`p`$ fixed in the auxiliary graph using the second equation. In the original graph take vertices $`x`$ and $`(b,f)`$ with label $`p`$. In the auxiliary graph take vertices $`(x,p)`$ and $`(y,p)`$ with label $`r`$. An edge in either graph preserves the reduced denominator, by [Assigned edges §2](edges.md#2-the-scale-of-the-fractions). The multiplicity at either end with label fixed is subpower in each graph.

Fix a starting vertex on the left with denominator $`d`$. Consider paths of length $`j=3`$ or $`4`$ with all labels distinct. At fixed endpoint their number is

```math
\lesssim 1+P^j/W. \tag{13}
```

Indeed at a vertex write $`F`$ for its rational value and $`U`$ for the displacement, the actual representative minus $`F`$, multiplied by the local resolution $`X`$ on the left and $`Y`$ on the right. Along any edge of label $`r_0`$ we have

```math
r_0 F_{\mathrm{left}}-F_{\mathrm{right}}\in\mathbb Z,\qquad
U_{\mathrm{right}}=(r_0/P)U_{\mathrm{left}}+O(P^{o(1)})
```

by (3). Thus at bounded distance $`\max(1,|U|)\asymp_*V`$. Use subscripts $`0,j`$ for the endpoints. The odd and even label products $`A,B`$ satisfy

```math
\begin{aligned}
  &AF_0-BF_j\in\mathbb Z,\qquad
    \left|\frac{A}{P^{\lceil j/2\rceil}}U_0
    -\frac{B}{P^{\lfloor j/2\rfloor}}U_j\right|\lesssim 1,\\
  &(A,B)=1,\quad 1\le A\lesssim P^{\lceil j/2\rceil},
    \quad 1\le B\lesssim P^{\lfloor j/2\rfloor}.
\end{aligned}
```

The congruence has index $`d`$. Intersecting the symmetric product box with the displacement strip gives area $`\lesssim P^j/V`$, using $`U_0`$ when $`V`$ has positive exponent and the box itself otherwise. At rank two, triangulate with all lattice points and the origin, each triangle having area at least $`d/2`$. At lower rank use coprimality. This gives (13), since the products prescribe the labels up to bounded multiplicity and the path then has only subpower choices.

## 2. The original graph

Prune the original graph to degrees $`\gtrsim\ell`$ at the rows and $`\gtrsim P^u`$ at the classes. This keeps $`\gtrsim K\ell`$ edges by the vertex bounds in (6), removing low degrees with sufficiently small subpower factors. Fix one remaining row. It supplies $`\gtrsim P^{2-2t+u}`$ paths of length three with all labels distinct, and the number of endpoints is $`\lesssim P^{s+1-t-u}`$ by the bound at this denominator after (6).

If $`k<2+u`$ then $`s\le k-H<1-t+2u`$. Thus the constant term in (13) is negligible and

```math
P^{2-2t+u}\lesssim P^{s+1-t-u+3}/W,
  \qquad \lambda\le2+t-2u.
```

Combining with (8) gives $`u\le1/3+t`$, impossible by $`u\ge\rho>2/3`$ and $`t\le1/3`$. We have proved $`k\ge2+u\ge2+\rho`$.

## 3. The auxiliary graph

Here the edge count is $`\gtrsim KP\ell`$. Prune separately to degrees $`\gtrsim P`$ on the left and $`\gtrsim P^c`$ on the right, using vertex counts $`\lesssim K\ell`$ and $`\lesssim KP\ell P^{-c}`$, respectively. Fix a remaining left vertex. The paths of four edges with distinct labels number $`\gtrsim P^{2+2c}`$. By (5) and its choice of band the endpoints with this **same** $`p,d`$ number at most $`\lesssim P^{s-\gamma}`$. By (6), (7) and (9),

```math
s-\gamma\le k-H-(2u-1-t)=k-u<2+2c
```

since $`k\le3`$, $`u>2/3`$ and $`c\ge1/4`$. Thus (13) gives

```math
P^{2+2c}\lesssim P^{s-\gamma+4}/W,
  \qquad \lambda\le2-2c-\gamma\le3+t-2u-2c.
```

Together with (8), this implies $`4c+u\le7/3+t`$. Use $`u\ge t+c+D`$ to conclude $`5c+D\le7/3`$, finishing the proof.
