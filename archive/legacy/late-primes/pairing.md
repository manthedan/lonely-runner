# Pairing and changing the real window

[Main results and proof index](README.md)

Use [the matched state](state.md) at the fixed narrow radius $`s/N`$. In estimates below write $`H^{O(1)}`$ for a fixed polynomial bound, uniform in the choices of scales and labels. Recall $`H=\log\log P`$ and $`\log\log Y\le64H`$.

## 1. Independent extensions

Use the reference measure

```math
d\sigma=\frac{dv}{\gamma S\log Y}
```

summed over $`l_0\bmod\gamma`$ and positive integers $`S`$ on

```math
1\le W_s/S\le Y^{10}/\lambda_0,\qquad
|v|\le 1/\lambda_0.
```

This covers all inputs by (4) and (7), since $`|U|\le Y^9`$ and $`|J|/W_s\in[\lambda_0,2]`$. Its mass is bounded per pair by the harmonic sum on this range.

Write $`w_i/p_i`$ for the density of the selected inputs of index $`i`$ with respect to $`\sigma`$ at fixed $`x,y`$, using the normalization $`N^2 d\nu_s`$. It exists by (7) and (9), summing over $`U`$. Then at every relevant state

```math
\sum_{i:p_i=p_0} w_i\ll H^{O(1)},\qquad
F=\sum_i w_i/p_i\ll H^{O(1)}. \tag{11}
```

Indeed for each fixed prime $`p_0`$ the number of choices $`U=\pm p_0 R`$ is

```math
\ll H^{O(1)} Z/\log Y,\qquad
Z=2W_s/(S p_0).
```

For a nonempty group of the second type in [scales §1](scales.md#1-simultaneous-estimates), use $`R\le Z`$ prime and $`Z\ge Y`$. In the first type $`Y=P`$, $`Z\ge P`$, $`\log Z\ll\log P`$, and $`R`$ has no prime divisor at most $`B=P^{1/H^{10}}`$. Use [the rough count](../prime-gap/transfer.md#1-admissibility-and-densities). Factoring out one prime from each $`R`$ gives the upper bound

```math
\ll\frac{Z}{\log B}\prod_{B<q\le Z,\ q\ {\mathrm{prime}}}(1-1/q)^{-1}
  \ll H^{20} Z/\log P
```

by the prime counting bound and Mertens' estimate. For each $`U`$ the residue $`l`$ and time are fixed and the selection was unique. The density cost per $`U`$ is $`O(S\log Y/W_s)`$ by (7), proving the first bound of (11). Sum over $`p_0`$ against $`1/p_0`$ on $`\mathcal I=[P,P^{1+\epsilon/4})`$ for the second.

Take the measure $`\Pi`$ on two extensions $`i,j`$ given by

```math
\frac{w_i w_j}{p_i p_j}\,d\sigma,
```

summed over indices and averaged with $`N^{-2}`$ over pairs $`x,y`$. Its mass $`M`$ satisfies

```math
H^{-6}\ll M=N^{-2}\sum_{x,y}\int F^2\,d\sigma
  \ll H^{O(1)}. \tag{12}
```

This follows by Cauchy from the lower bound $`\gg H^{-3}`$ for the corresponding first moment supplied by the input selections.

Discard pairs failing (10) or having $`a_i b_j=a_j b_i`$. The cost is

```math
O(P^{-\epsilon/3}). \tag{13}
```

Indeed for fixed $`i`$, the $`p_j`$ dividing $`u_i`$ have at most $`P^{1-\epsilon/2}`$ choices by (5), and each prime costs $`O(H^{O(1)}/P)`$ by (11). Use symmetry for the opposite condition and the same bound for $`p_i=p_j`$.

For the equal-slope condition write $`(a_i,b_i)=k_i(a_0,b_0)`$ with primitive direction $`(a_0,b_0)`$. We have

```math
k_i(a_0 X+b_0Y_0)=-f_i z_i/G_i,\qquad G_i=(x,y,z_i).
```

Here $`(k_i,c_i)=1`$ by primitivity. Thus $`p_i`$ and all $`p_j`$ on the same slope divide the same nonzero integer $`a_0 X+b_0Y_0`$. Its prime factors in $`\mathcal I`$ lie among the factors of $`z_i/G_i`$ or of $`f_i`$, and $`f_i\mid J_i`$. By (5) and [the pair deletions](state.md#1-pair-deletions) there are at most $`2P^{1-\epsilon/2}`$ of them. The same summation proves (13), absorbing all fixed powers of $`H`$.

## 2. The output radius

On the retained pairs form $`J'=S p_i p_j`$ and the output residues as in [the matching argument](state.md#2-matching-the-residues). Keep $`v`$ and solve (7) with $`J'`$ for the output time $`t'`$, modulo one. The four centers are distinct. In fact

```math
\begin{aligned}
  c_i(x n'_i-z_i n'_x)&=-b_i\gamma J',\\
  c_i(y n'_i-z_i n'_y)&=a_i\gamma J',\\
  c_i c_j(z_i n'_j-z_j n'_i)&=(a_i b_j-a_j b_i)\gamma J'.
\end{aligned}
```

These are [the determinant identities (12)](../prime-gap/transfer.md#2-realizing-the-extensions-simultaneously), with the first two valid also for $`j`$.

Put $`\rho=J'/W_s`$. By (4), for either index we have

```math
W_s/S\ge p_i R_i/2\ge p_i^2 P^{\delta/2}/2.
```

The geometric mean of the two bounds and the state restriction give

```math
\lambda_0 Y^{-10}\le\rho\le 2P^{-\delta/2}.
```

By (7), the errors of the two input triples are multiplied in absolute value by at most $`\rho/\lambda_0`$ on passage to the output. Use the largest integer $`m`$ such that

```math
s'=s 2^{-m}\ge s\rho/\lambda_0.
```

All four labels hit at radius $`s'/N`$ with distinct centers even modulo one, since all centers are close to the same real lift. Both anchor ranks are at most $`K`$. The width satisfies the hypotheses of (6) and $`0\le m\ll\log Y`$ for large $`H`$.

The key point is the cost at this **variable** output radius. On each branch,

```math
N^2 (s')^{-2}\,dt'
  = (s/s')^2 \frac{J'}{\gamma W_s^2}\,dv
\asymp \frac{dv}{\gamma J'}.
```

Consequently for the transferred measure at the chosen $`m`$,

```math
\frac{1}{N^2}\frac{w_i w_j}{p_i p_j}d\sigma
  \ll \frac{w_i w_j}{\log Y}\,(s')^{-2}\,dt'. \tag{14}
```

These changes in the continuous coordinate may be performed on measurable subsets of the affine branches for the fixed discrete variables.

## 3. Recovery

Take $`m`$ and an output pair of centers and labels at time $`t'`$. Choose the common lift $`t'\in[0,1)`$, so both anchor numerators are fixed. Thus $`J',l'\bmod\gamma`$ and $`v`$ are determined, with $`v`$ computed in the original normalization $`s`$. Given the ordered primes $`p_i,p_j`$ dividing $`J'`$, we recover $`S=J'/(p_i p_j)`$ and the unique state by (9). The sum of $`w_i w_j`$ over the remaining choices is $`O(H^{O(1)})`$ by (11).

Write $`U_{s'}`$ for the maximum of $`\omega_{\mathcal I}(D)`$ over hit pairs at different centers at width $`s'/N`$, taking zero on an empty maximum. There are at most $`U_{s'}^2`$ ordered choices of primes, and at each center at most $`K`$ choices of a label of rank at most $`K`$. Thus if $`\Pi_*`$ denotes the retained measure with its output attached, for every nonnegative function $`B_*`$ of output time and width we have

```math
\int B_*\,d\Pi_*
  \ll H^{O(1)}
  \frac1{\log Y}\sum_m
\mathcal E_{s'}\!\left(U_{s'}^2 B_*\right). \tag{15}
```

Use all $`m\ge0`$ with $`s'=s 2^{-m}\ge sY^{-12}`$ here and below. The rank factor $`K^2`$ was absorbed into the fixed power of $`H`$. The measure on the left still has mass $`M-O(P^{-\epsilon/3})`$.
