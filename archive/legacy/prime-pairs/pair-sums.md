# Two prime exponents sum to at least the displacement exponent

[Main results and proof index](README.md)

Work in the limiting notation of [the cofactor iteration](../prime-cells/iteration.md) for a large family of original triples. We use [the short-slope graph lemma](short-slopes.md), [own loads](../prime-cells/cells.md), and the comparison from [the auxiliary determinant](../prime-cells/determinants.md). This is independent of the mixed-height extension.

**Theorem.** For every two different coefficient positions $`i,j`$,

```math
\pi_i+\pi_j\ge\mu-1,\qquad\text{equivalently}\qquad
\gamma_i+\gamma_j\le L.
```

Thus at most one of the three prime exponents is strictly below $`(\mu-1)/2`$.

Take $`i=b,j=c`$ and abbreviate

```math
|b|=q t,\quad |c|=p s,\quad
\nu=[q]=\alpha-v,\quad \pi=[p]=\alpha-g,\quad v=[t],\quad g=[s].
```

Suppose $`g+v>L`$. Then $`g,v>0`$. If all three cofactor exponents are positive the theorem follows already from [the auxiliary determinant](../prime-cells/determinants.md). Otherwise cofactor comparison gives $`v,g\le1-\alpha<1/4`$. We need only $`g+v<1/2`$ below, which follows in either case from those same estimates.

Fix signs and common dyadic speed bands, and take all the earlier gcd deletions. Apply the [own-load bound](../prime-cells/cells.md) now. We use the fixed-margin conclusion of its proof, which rules out every large restriction, even on a subsequence, on which the bound fails by a fixed positive exponent. Taking the margin to zero slowly preserves largeness here, including when the starting weight is $`o(N^2)`$. Fix the triple gcd $`G`$ at each $`x,z`$ on a further large family, using $`G\mid x`$. As usual $`X=x/G,\ Y=y/G,\ Z=z/G`$.

## 1. Two conditional weights

Measure two weight sums on this family and restrict to joint dyadic bands where

```math
\sum_{z':\ t'=t,\ s'=s}w(x,y,z')=N^{-\rho+o(1)},\qquad
\sum_{y':\ q'=q,\ p'=p}w(x,y',z)=N^{-\nu-r+o(1)}.
```

Primes on labels here denote assignments at alternative completions. We may disregard loads below $`N^{-20}`$ at negligible cost. The caps give $`\rho,r\ge0`$. There are at most $`N^{2+\rho+o(1)}`$ settings $`x,y,t,s`$ and $`N^{2+\nu+r+o(1)}`$ settings $`x,z,q,p`$ on these bands. Also $`\rho\le v+g`$ by the $`N^{2+v+g+o(1)}`$ possible settings of the first kind and largeness. We claim

```math
\rho\le g+r.\tag{1}
```

At each setting $`x,z,q,p`$ of remaining weight $`M_*`$ pair edges with weights $`w_1w_2/M_*`$. We may first restrict to $`M_*\ge N^{-\nu-r-o(1)}`$ at negligible cost by the setting count. The paired weight is large. At fixed settings $`G`$ is common. Multiply the equations by the opposite $`s_i`$ and subtract, choosing $`b`$ positive. The two labels $`y_1,y_2`$ satisfy

```math
q(t_1s_2Y_1-t_2s_1Y_2)=(a_2s_1-a_1s_2)X.
```

Restrict to a common exponent $`\delta=[D]`$ for $`D=(t_1s_2,t_2s_1)`$. Put $`h=v+g-\delta<1/2`$, $`B=t_1s_2/D`$, $`C=t_2s_1/D`$. Then

```math
B Y_1\equiv C Y_2\pmod{X/(X,D)},\qquad
|B Y_1-C Y_2|\le N^{h+o(1)}X.
```

Here $`q`$ is a unit modulo $`X`$, and $`(t_1t_2s_1s_2,X)`$ is subpower. The [short-slope lemma](short-slopes.md) gives at most $`N^{2+h+o(1)}`$ records $`x,G,y_1,y_2`$. The speed comparison needed there holds since if $`x`$ is slow then both $`y_i`$ are fast.

At each record the reduced ratio $`B/C`$ is unique for large $`N`$. Indeed its range length is at most $`N^{o(1)}x/M`$ by size for fast $`x`$ and by the real inequality for slow $`x`$, where $`M`$ is the common speed scale. Cross-determinant separation gives at least $`XN^{-2h-o(1)}`$ between distinct ratios, and $`2h<\mu`$. This leaves at most $`N^{\delta+o(1)}`$ choices of $`t_1,t_2,s_1,s_2`$ by guessing $`D`$ and factoring $`BD,CD`$. For prescribed values, sum the first edge at $`x,y_1,t_1,s_1`$ using its original bound $`N^{-\rho+o(1)}`$. Given this edge, all possible second edges with $`t_2`$ have $`q t_2\mid b_2`$ at the fixed $`x,z`$. Their weight before dividing by $`M_*`$ is at most $`N^{-\nu-v+o(1)}`$ by the opposite cap. Thus the paired weight is at most

```math
N^{2+h+\delta-\rho-\nu-v+\nu+r+o(1)}
  =N^{2+g-\rho+r+o(1)}.
```

This proves (1).

## 2. Pairing at both cofactors

Return to the original joint load band in §1. This time pair at the settings $`x,y,t,s,G`$, of which there are at most $`N^{2+\rho+o(1)}`$ by the first load and $`G\mid x`$. Let the remaining weight at a setting be $`M_{**}`$. Again use normalized products $`w_1w_2/M_{**}`$, first retaining only $`M_{**}\ge N^{-\rho-o(1)}`$ at negligible cost.

We can require $`p_1\ne p_2`$ and $`q_1\ne q_2`$. Given a first edge, a second with the same $`p`$ costs at most $`N^{-\alpha+o(1)}`$ before normalization by the opposite cap with $`p s\mid c_2`$. A second with the same $`q`$ has $`|b_2|=q t`$ fixed at the pair $`x,y`$ and so costs at most $`N^{-(\mu-2)+o(1)}`$ by [the own-load theorem](../prime-cells/cells.md), applied before the band restriction. Both costs remain negligible relative to the normalization since $`\rho\le v+g<1/2<\mu-2`$.

Take $`c_i>0`$ by signs. Eliminating $`Y`$ gives

```math
(a_1q_2-a_2q_1)X+s(q_2 p_1 Z_1-q_1 p_2 Z_2)=0.
```

Put

```math
\beta=\pi+\nu=2\alpha-g-v.
```

The ratio $`(q_2p_1)/(q_1p_2)`$ is reduced, since repeated primes of the same role were excluded and the two primes within each edge are different. The products have exponent $`\beta`$, and satisfy the congruence between the indicated multiples of $`Z_1,Z_2`$ modulo $`X/(X,s)`$, losing at most a subpower. Their real difference after multiplication by the respective $`Z_i`$ is at most $`N^{\alpha+\nu-g+o(1)}X=N^{\beta+o(1)}X`$.

At fixed $`x,G,z_1,z_2`$ the usual spacing argument therefore gives at most $`N^{(2\beta-\mu)_++o(1)}`$ choices of these products, and hence also of $`q_1,q_2,p_1,p_2`$ by factorization. As above, when $`x`$ is slow both $`z_i`$ are fast and the real estimate restricts the range by $`x/M`$.

For each choice of the four primes, sum the original first edges using the second load in §1, at most $`N^{-\nu-r+o(1)}`$ at $`x,z_1,q_1,p_1`$. Once a first edge is given, the second has its entire triple fixed and costs at most $`N^{-\alpha+o(1)}`$. Including normalization, the cost is at most

```math
N^{-\nu-r-\alpha+\rho+o(1)}
  =N^{-\beta+\rho-g-r+o(1)}
  \le N^{-\beta+o(1)}
```

by (1). Thus largeness gives

```math
2\le3-\beta+(2\beta-\mu)_+.
```

But $`\pi,\nu>1/2`$ give $`\beta>1`$, while the assumed violation $`g+v>L`$ gives $`\beta<\mu-1`$. This is impossible and proves the theorem.

## 3. When two cofactors have positive exponents

Put $`g=\max_i\gamma_i`$ and let $`v`$ be the median cofactor exponent. If $`v>0`$ then

```math
g\le 2L/3,\qquad \min_i\pi_i\ge(4\mu-5)/7>5/7.
```

Indeed $`g+v\le L`$ by this theorem and $`2g\le L+v`$ by [the auxiliary determinant](../prime-cells/determinants.md) with the middle cofactor in the opposite role. This proves $`3g\le2L`$. When all three are positive the earlier lower bound $`(\mu-1)/2`$ on all three prime exponents is at least $`(4\mu-5)/7`$ since $`\mu\le3`$. When one cofactor exponent is zero we also have $`g\le 1-\alpha`$ by comparison. Thus

```math
\alpha-g\ge\max\left(2\alpha-1,\frac{2\mu-2-\alpha}{3}\right)
  \ge\frac{(2\alpha-1)+2(2\mu-2-\alpha)}{7}
  =\frac{4\mu-5}{7}.
```
