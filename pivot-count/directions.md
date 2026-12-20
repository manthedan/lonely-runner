# A repeated direction

[Main results and proof index](README.md)

Work with the paired measure after [clipping](pairing.md#2-output-and-clipping). Throughout this chapter take a repeated direction $`a_i b_j=a_j b_i`$. Put

```math
A_{ij}=\frac{u_j}{(u_i,u_j)}
  =\frac{G_i}{(G_i,G_j)},\qquad
A_{ji}=\frac{u_i}{(u_i,u_j)}.
```

The [direction calculation](../last-prime/pairing.md#2-repeated-primes-and-coincident-directions) gives

```math
z_i\asymp z_j,\qquad
  \frac{A_{ij}}{A_{ji}}\asymp\frac{f_i}{f_j},\qquad
(z_i/G_i) f_i=k_i |a_0 X+b_0 Y_0|, \tag{10}
```

where $`(a_i,b_i)=k_i(a_0,b_0)`$ and $`(a_j,b_j)=k_j(a_0,b_0)`$ with the same primitive pair. The comparability uses the input lower cutoffs on $`|J|`$ and the third hit error.

## 1. Counting factors

Write $`\Omega_h`$ for multiplicity up to $`\exp(\exp h)`$, using all primes from two. Outside paired mass $`O(H_*^{-c})`$ for some $`c>0`$, we have simultaneously for every dyadic $`h\ge H_*`$

```math
\Omega_h(A_{ij}),\Omega_h(A_{ji})\le h^\rho,\qquad
\Omega_h(C_i),\Omega_h(C_j)\le h^2, \tag{11}
```

where $`C_i=\prod_r r^{V_r}`$ uses the digits of the [variance argument](count.md) at the input branch of $`i`$ for the pair $`x,z_i`$.

Indeed $`A_{ij}`$ divides $`(x,z_i)/(x,z_i,z_j)`$ since at any prime dividing $`A_{ij}`$ the level of $`z_j`$ is the level of $`G_j`$ and is strictly below that of $`G_i`$.

At the output $`z_i,z_j`$ are at the same center, different from that of $`x`$. Use (8), restricting first to $`R_{s'}\le h^\epsilon`$ with $`0<3\epsilon<\rho-1/2`$. The complementary cost is $`O(h^{-\epsilon/10})`$. At any one width (1) with $`K=h^\epsilon`$ and prime reciprocal sum $`O(h)`$ bounds the integral of the bad event against $`(s')^{-2}dt'`$ by $`O(h^{1/2+\epsilon-\rho})`$, summing over individual pairs $`x,z_i`$. Multiply by at most $`h^{2\epsilon}`$ for all choices of the two distinguished centers. The weights in (8) have bounded sum. This proves the bound for $`A_{ij}`$ after summing a geometric series.

For $`C_i`$, use the first input marginal in (9) and $`R_s\le K`$. An event for a pair $`x,z_i`$ costs at most $`K^2`$ times its individual-pair bound summed over all such pairs, to allow the original choices $`x,y`$. By (3) the mean of the indicated digit sum at a pair is $`O(h)`$ conditional on the pair event, giving $`O(1/h)`$ for the failure of the bound. Include the symmetric estimates for the other index.

## 2. Transport of the digits

We claim

```math
[A_{ij}]_{r\ne p_j}\mid C_i, \tag{12}
```

with brackets denoting the full part on the indicated primes. Fix $`r\ne p_j`$ dividing $`A_{ij}`$. It cannot be $`R_i`$ by (5). The output and input multipliers at $`i`$ differ by a unit $`b=U'/U_i`$ at $`r`$. By the residue state the corresponding residues $`l',l_i`$ satisfy $`l'-b l_i\equiv0\bmod r^{\nu_r(\gamma)}`$.

In the input coordinates $`n_x=P_0 J_i+X l_i,\ n_y=Q_0 J_i+Y_0 l_i`$ with $`XQ_0-Y_0P_0=1`$, we have

```math
n_{z_i}=-(a_i P_0+b_i Q_0)J_i/c_i+(z_i/\gamma) l_i.
```

Thus $`n'_{z_i}-b n_{z_i}`$ vanishes modulo $`r^{\nu_r(z_i)}`$ with rational unit denominators allowed. At the output $`z_i`$ shares its center with $`z_j`$, so

```math
\nu_r(n'_{z_i})\ge \nu_r(z_i)-\nu_r(z_j)
  \ge \nu_r(z_i/(x,z_i))+\nu_r(A_{ij}).
```

The same holds at the input. This proves (12) by the definition of $`V_r`$.

## 3. The smaller primes

First order $`p_i<p_j`$ and take a band $`P\le p_j<P^2`$ with $`P=2^{2^b}`$ for an integer $`b\ge0`$. Put $`H=\log\log P\ge H_*-\log2`$. Consider the case

```math
\log\log r\le 8(H+1)\quad\text{for every prime }r\mid A_{ij}A_{ji}.
```

Work after (11), with $`h`$ the first dyadic value at least $`8(H+1)`$. Fix the state and input $`i`$ including its branch. The number of possible $`A_{ji}`$ is at most

```math
(1+\omega(u_i))^{\lceil h^\rho\rceil}=\exp(o(H))
```

by (2) and $`\beta+\rho<1`$. Likewise by (11) and (12) there are at most $`(1+h^2)^{\lceil h^\rho\rceil}=\exp(o(H))`$ choices for the part of $`A_{ij}`$ away from $`p_j`$. The exponent $`a`$ of $`p_j`$ in $`A_{ij}`$ is at most $`h^\rho`$.

Also $`f_j/p_j`$ has $`\exp(o(H))`$ choices uniformly in the band by [Last prime, Pairing §2](../last-prime/pairing.md#2-repeated-primes-and-coincident-directions), prior to any use there of the interval hypothesis. Each set of choices restricts $`p_j^{1+a}`$ to an interval of bounded ratio by (10). So $`p_j`$ has reciprocal-prime sum $`O(e^{-H})`$ per choice, by the prime number theorem. Using (6), the total over the second indices is $`O(\exp(-H+o(H)))`$. This sums to $`O(\exp(-H_*/2))`$ over the bands. Integrate against the first input, using also symmetry for $`p_i>p_j`$.
