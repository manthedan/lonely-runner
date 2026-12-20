# Pairing at a common state

[Main results and proof index](README.md)

## 1. Selection weights

Take the narrow [inputs](input.md#3-keeping-a-narrow-input) at the chosen $`s`$. Assign each a further prime $`R\in\mathcal R`$ dividing its common displacement, uniformly over the available choices. Thus each branch has weight at most $`1/B`$.

Use the coordinates of [Late primes, State](../late-primes/state.md). In detail choose integers $`P_0,Q_0`$ with $`XQ_0-Y_0P_0=1`$, and write

```math
\begin{aligned}
  n_x&=P_0 J+X l,\quad n_y=Q_0J+Y_0 l,\qquad l\bmod\gamma,\\
  J&=SU,\qquad S>0,\quad U=\pm pR,\\
  v&=\frac{N(xt-n_x)}s\frac{W_s}J,\qquad
    l_0\equiv(U/r^{\nu_r(U)})^{-1}l\bmod r^{\nu_r(\gamma)}
    \quad(r\mid\gamma\text{ prime}).
\end{aligned}
```

For each $`U`$ this defines a bijection of residues. At fixed $`x,y`$ use the state $`(S,l_0,v)`$ and an index $`i=(z_i,a_i,b_i,c_i,p_i)`$ with $`p_i=p`$. The same index may have several choices of $`R`$ or sign. With $`Z=W_s/S`$ take the reference measure

```math
d\sigma=\frac{dv}{\gamma S B\log Z}
```

summed over $`l_0\bmod\gamma`$ and positive integers $`S`$ on

```math
|v|\le 1/\lambda,\qquad
\tfrac12\exp(4B)\le\log Z\le2\exp(8B).
```

This covers the inputs since $`\lambda Z\le pR\le2 Z`$. It has bounded mass by comparison with the integral of $`dS/(S B\log(W_s/S))`$ over this range. One endpoint term is bounded too.

Write $`w_i/p_i`$ for the density with respect to $`\sigma`$ under $`N^2d\nu_s`$ at the given pair, including the prime selection weight. Then at each prime $`r`$

```math
\sum_{i:p_i=r}w_i\ll 1. \tag{11}
```

Indeed $`N^2d\nu_s=|J|\,dv/(\gamma W_s^2)`$ on each branch by [State (7)](../late-primes/state.md). For the prime $`p_i=r`$ the number of $`R`$ is $`O(Z/(r\log Z))`$ since $`r\le L^2`$ and $`R\le 2Z/r`$. At each signed $`U`$ there was at most one chosen extension. The density cost per branch including weight is $`O((\log Z)/Z)`$.

Put

```math
F=\sum_i w_i/p_i,\qquad
d\mu=N^{-2}\sum_{x,y}d\sigma,\qquad
d\Pi_{ij}=\frac{w_i w_j}{p_i p_j}\,d\mu.
```

Then $`\int F\,d\mu`$ is bounded above and below by positive constants. Write $`\Pi`$ for the measure summing over all ordered choices $`i,j`$, so $`\Pi(1)=\int F^2\,d\mu`$.

## 2. Repeated primes and coincident directions

Discard

```math
p_i=p_j,\quad p_j\mid u_i,\quad p_i\mid u_j,
  \quad a_i b_j=a_j b_i. \tag{12}
```

Their combined $`\Pi`$-mass is $`o(1)`$. Indeed at fixed $`i`$ the first two cost $`o(1)`$ in the sum of $`w_j/p_j`$ by (7) and (11). Integrate against $`w_i/p_i`$ and use symmetry for the third.

For the last test fix $`i`$ and the state. Write $`(a_i,b_i)=k_i(a_0,b_0)`$ with primitive $`(a_0,b_0)`$ and $`k_i>0`$. All extensions on this direction have the same sign of the multiplier by the relation and $`c>0`$. They obey

```math
z_j=k_j |a_0 x+b_0y|/(u_j f_j),\qquad 1\le k_j\le K_0.
```

Also $`z_j\asymp z_i`$ uniformly. To see this write $`E_z=N(zt-n_z)/s`$ on the appropriate input. At the fixed state,

```math
\frac{E_{z_j}}{z_j}
  =\frac{J_j}{W_s}\,
  \frac{a_0 v+b_0(Y_0 v/X-1)}{a_0x+b_0y}.
```

Both $`|J_j|/W_s`$ and $`|E_{z_j}|`$ are bounded above and below by positive constants. Consequently all $`u_j f_j`$ are within fixed factors of $`u_i f_i`$. Likewise $`(z_j/G_j) f_j=k_j |a_0 X+b_0 Y_0|`$.

Take one band $`P\le p_j<P^2`$ meeting $`[P_N,L^2]`$ and let $`H=\log\log P`$, so $`H\ge H_*-\log 2`$. On any such index $`f_j/p_j`$ divides the **same** integer $`S`$, since $`R_j`$ is common and $`p_j`$ divides $`J_j`$ only once. The number of possible $`f_j/p_j`$ is at most $`\exp(o(H))`$, uniformly in the band. Here are the details.

* All its prime factors above $`L^2`$ exceed $`N^{\kappa(1-\delta)}`$. Since $`S\le 2T N^A`$ only boundedly many choices of these and their exponents occur.
* Primes below $`\exp(\exp h_0)`$ give at most $`\exp(H_*^{1/2})`$ choices by (4) on any one input.
* The remaining primes are at most $`p_j`$. In each dyadic block $`\mathcal P_h`$ with $`h_0\le h\le H+\log 2`$, (3) gives at most $`O(h)`$ available primes and at most $`4h^{9/10}`$ used in $`f_j`$. There are no repeated factors here. The logarithm of the number of choices is $`O(h^{9/10}\log h)`$ for this block, thus $`o(H)`$ after summing the geometric series.

At fixed $`f_j/p_j`$ and prescribed interval for $`u_j`$ or $`z_j/G_j`$, the preceding comparabilities restrict $`p_j`$ to an interval of bounded ratio. Such an interval intersected with $`[P,P^2)`$ has reciprocal-prime sum $`O(1/\log P)`$ by the prime number theorem. By (11) and the interval count this part of the sum over $`j`$ costs

```math
O\big(\exp(o(H))(\log P)^{1-\epsilon}/\log P\big)
  \ll \exp(-\epsilon H/2)
```

for the whole band. These bounds sum to $`o(1)`$ as $`P_N\to\infty`$. Integrating against the first input proves the last deletion in (12).
