# Removing the dependence on the second label

[Main results and proof index](README.md)

Assume

```math
c+3t+2D-e>4/3.
```

Then

```math
2\rho>4/3+c-t+e\ge4/3\ge1+t. \tag{4}
```

## 1. The supplied values

Apply [Rational Assignments, Branches §§1–3](../rational-tags/branches.md#1-the-unrestricted-graph-twice). We spell out why those steps work under the hypothesis above. The exponent $`l`$ in that chapter is at least $`2/3`$, so its four-step exponent is

```math
3l+3t+c+2D-e-k>10/3-k.
```

This gives $`\omega=2/3`$ as an upper exponent in the candidate count. The comparison $`H_i>\omega`$ in §2 holds since $`H_i\ge \rho>2/3`$ by (4). These are the two uses of the numerical hypotheses there. Thus we have

```math
\gtrsim R P^{2-D+\rho}
  =K\ell P^{1+c} \tag{5}
```

records $`(v,p,y)`$ up to subpower factors. For $`v=(z,a_1,a_2)`$ with $`a_i=(r_i,b_i)`$ a record uses two original edges $`(x_i,p,b_i)`$ witnessing the common unrestricted neighbor $`(p,y)`$. In particular $`\|r_i x_i-y\|\lesssim1/Y`$.

Use representatives in $`[0,1)`$ and write the nearest integers as follows, suppressing the index $`i`$:

```math
\begin{aligned}
  p x-b &= I+O(P^{o(1)}/Y),&
  r x-y &= K_{xr}+O(P^{o(1)}/Y),\\
  r b-z &= L_a+O(P^{o(1)}/Q),&
  p y-z &= J+O(P^{o(1)}/Q).
\end{aligned}
```

The notation $`K_{xr}`$ also allows dependence on the chosen $`y`$. In either position of the record there is a rational $`f`$ at $`b`$ and the **same** rational $`g`$ at $`z`$ for both positions such that

```math
f\equiv-I\bmod p,\qquad g=r f-L_a. \tag{6}
```

All heights in (6) are at most $`P^{20}`$, and congruences require unit denominators. This is (6) in the cited proof. Moreover $`r I+L_a=pK_{xr}+J`$ exactly, since both sides are within $`\lesssim1/Q`$ of $`rp x-z`$.

For each $`b`$ make a list of all the values $`f`$ used there. The bound [Rational Assignments, Budget (7)](../rational-tags/budget.md#1-a-graph-of-rational-values) gives $`\lesssim P^{1+t-\rho}`$ such values per bin. In detail, a class at $`f`$ consists of all original edges there satisfying (6)'s congruence, and has size $`\gtrsim P^\rho`$ as all matches at the corresponding $`v`$ use the same values. A fixed original edge there leaves subpower choices of $`y`$ at fixed $`r`$. Each class has subpower multiplicity at one prime and any two classes intersect on subpower many edges by a nonzero cross determinant. Hence Cauchy–Schwarz gives the class count and the number of edges at the bin in two or more classes is $`\lesssim P^{2+2t-2\rho}`$, saving a power against $`P^{1+t}`$ by (4).

Delete from (5) records using such an edge in either position. This saves a power in cost since any original edge occurs in $`\lesssim P^{1+c}`$ records at either position. Indeed $`r`$ leaves subpower choices of $`y,z`$ and the other vertex at fixed $`z,p,y`$ has $`\lesssim P^c`$ choices. Consequently every original edge still in use has just one assigned value $`f`$ across all its occurrences. Write

```math
u_{x,p}=(f+I)/p. \tag{7}
```

The edge is fixed by $`x,p`$, and (6) ensures the denominator of $`u_{x,p}`$ is that of $`f`$ and is a unit modulo $`p`$.

## 2. One value at each auxiliary bin and label

A link $`(x,r,y)`$ means that $`\|r x-y\|\lesssim1/Y`$. At fixed $`r,y`$ the number of links can be restricted to $`\lesssim1`$ preserving (5). Indeed the sum of squares of these counts is $`\lesssim KP`$ by [Dense Completion (2)](../dense-completion/completion.md#1-a-centered-estimate) at resolution $`X`$, since $`KP/X\lesssim1`$. Auxiliary bins within a cell at resolution $`Y`$ have subpower multiplicity by spacing. Use a sufficiently large subpower cutoff and the bound $`\lesssim\ell P^c`$ records per link. This gives the restriction on either position simultaneously.

For fixed $`p,y`$ a record permits subpower choices of $`z`$ by spacing. At fixed $`p,y,z`$ group the possible witnesses $`(x,r)`$ by their $`g`$ in (6). Call their counts $`n_g`$. Each witness occurs in just one group by (7), since the edge and $`L_a`$ are fixed. Thus

```math
\sum_g n_g\lesssim P^c,\qquad
\#\{\text{records here}\}\lesssim\sum_g n_g^2. \tag{8}
```

For the first bound use the adjacency cap at $`p,y,z`$ and the choice of one witness per adjacency. For the second, both witnesses in a record have the same $`g`$, and specify the record. Across all $`p,y,z`$, the sum of all $`n_g`$ is $`\lesssim KP\ell`$ by counting links first.

Thus we can keep (5) on keys $`p,y,z`$ with some $`n_g\gtrsim P^c`$, by a sufficiently small subpower cutoff. There are $`\gtrsim KP\ell P^{-c}`$ such keys by (8). At each $`p,y`$ in use take just one such $`z,g`$, costing at most subpowers in the key count. Put

```math
v_{y,p}=(g+J)/p.
```

The chosen witnesses supply $`\gtrsim KP\ell`$ incidences $`(x,r,y,p)`$ with

```math
r u_{x,p}-v_{y,p}=K_{xr}. \tag{9}
```

Indeed this follows from (6), (7) and the exact branch equality. Both rationals have height $`\le P^{30}`$.

Let $`J_y`$ denote the set of $`p`$ retained at $`y`$. With $`M(y)`$ as in the hypotheses,

```math
|J_y|\lesssim\ell P^{-c} M(y),\qquad
\sum_y |J_y|^2\lesssim KP\ell^2 P^{c'-2c}. \tag{10}
```

The first bound counts at least $`P^c`$ witnesses per label up to subpowers, and each link supports at most $`\lesssim\ell`$ labels. Use $`M(y)\lesssim P^{c'}`$ and $`\sum M(y)\lesssim KP`$ for the second.

## 3. Alternating primes

On a link let $`s`$ count the labels in (9). There are $`\lesssim KP`$ links so

```math
\sum s^2\gtrsim KP\ell^2.
```

Suppose ordered pairs of labels on the link giving **different** values in (7) account for $`\gtrsim KP\ell^2`$ of this count on some subsequence.

Form a bipartite graph with vertices $`(x,p,p')`$ and $`(y,p,p')`$ joined by an edge labeled $`r`$ for each such pair. The left vertex count is $`\lesssim K\ell^2`$ and the right count $`\lesssim KP\ell^2P^{c'-2c}`$ by (10). Delete low degrees on both sides, down to sufficiently small subpower fractions of $`P`$ and $`P^{2c-c'}`$ respectively. At most half the edges need be lost by the vertex bounds. Both surviving degrees grow by a power since

```math
2c-c'\ge c+t-1/3\ge1/6.
```

At a vertex the multiplicity for fixed $`r`$ is subpower by spacing on the left and the link restriction in §2 on the right.

Label each vertex by a rational difference $`\Delta`$, using $`u_{x,p}-u_{x,p'}`$ and $`v_{y,p}-v_{y,p'}`$ respectively. Then (9) gives

```math
\Delta_{\mathrm{right}}=r\Delta_{\mathrm{left}}.
```

All these values are nonzero with numerator and denominator bounded by $`2P^{60}`$ in absolute value in lowest terms. Start on the left and take a path of $`300`$ edges with distinct labels $`r_i`$, possible by the degrees and the multiplicity bounds. Write $`\Delta_0=A/B`$, $`\Delta_{300}=C/D_0`$ in lowest terms. We have

```math
A D_0\prod_{i\ {\mathrm{odd}}} r_i
  =B C\prod_{i\ {\mathrm{even}}} r_i.
```

The odd product divides $`BC`$ by distinct primality. Its size is $`P^{150+o(1)}`$, impossible since $`0<|BC|\le4P^{120}`$.

It follows that pairs with equal values account for $`\gtrsim KP\ell^2`$. At a row $`x`$ let $`m_x`$ be the maximum number of its retained labels with a common value (7), taking zero for an unused row. On each link at $`x`$ the equal-value pairs number $`\lesssim \ell m_x`$, and $`x`$ has $`\lesssim P`$ links. Thus $`\sum_x m_x\gtrsim K\ell`$. Take a maximizing value as $`f_x`$ at each row in use and keep those edges. This proves Proposition 2.
