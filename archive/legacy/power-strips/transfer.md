# From primitive pairs to general strips

[Theorems](README.md) · [Grouping](bands.md) · [Boundary estimates](boundaries.md)

## 1. Winding with primitive support

Use (4) in the primitive case for uniform $`u`$, with exponent $`c_0`$, proved in [the band argument](bands.md). Take the law $`u=st`$ satisfying (2) and still use primitive support. Choose $`i,k`$ distinct with $`|s_k|L_k\asymp NH`$. Any fiber of $`f\mapsto s\cdot f`$ on integer vectors in $`|f_l|\le2M L_l`$ has size $`O(1+M/H)`$. Indeed two such vectors differ by a multiple of $`(s_2,-s_1)`$, and $`|s_k|\asymp H L_i`$.

Let $`\rho=H^{-c_0/2}`$ and take $`h`$ independently uniform in $`[-\rho/(H L_i),\rho/(H L_i)]`$. The law of $`st+h e_i`$ has density $`O(1/\rho)`$ relative to Haar probability. Conditional on its $`k`$ coordinate, the unshifted $`i`$ coordinate is uniform on $`|s_k|`$ equally spaced points. For each fixed shift the harmonic phases change by $`O(\rho M/H)`$. By Parseval on the circle and Cauchy on the fibers,

```math
\mathbb E_t |S_M(st+h e_i)-S_M(st)|^2
  \lesssim \rho^2 M/N.
```

Using the Haar result on the shifted variable and Chebyshev's inequality for the change gives (4), for instance with exponent $`c_0/5`$.

## 2. The contents

Use general weights, decreasing $`\epsilon,\xi`$ to at most $`1/10`$ if necessary. Deleting the origin costs $`\lesssim M/N`$ pointwise. Deleting all axes in (1) changes the Fourier transform by $`O(1/L_2)`$. For the harmonic sum the nonzero axes have squared norm

```math
\lesssim (M/N)/L_2
```

in either law by [the collision bound (14)](../lift-radial/smooth.md#2-content-and-collisions). Likewise the nonaxis terms with content $`g=\gcd(j_1,j_2)>G`$ have squared norm

```math
\lesssim\frac M N
\sum_{g>G}g^{-3}\sum_{g'\le g}(g,g')
  \ll (M/N) G^{-1/2}.
```

Indeed [the ray count (13)](../lift-radial/smooth.md#2-content-and-collisions) has a factor $`1+M/H`$, subpower here. The inner sum is bounded by $`g`$ times its divisor count. These estimates also show that §1 applies without the primitive restriction once (4) is proved under Haar measure. To see this, repeat the calculation for the change in the sum, using $`\psi`$ bounded in modulus by a subpower. Group identical vector frequencies before using the scalar fibers. The change at each vector frequency multiplies the coefficient by the same phase difference of modulus $`O(\rho M/H)`$, and the collision bounds with absolute values give squared norm $`\lesssim M/N`$ before that factor. The origin is unchanged.

It remains to prove (4) for general weights under Haar measure. For $`1\le g\le G=H^\chi`$ write $`j=g j'`$ and use parameters $`L'_i=L_i/g,\ N'=N/g^2`$. Take $`0<\chi<\min(\xi,\epsilon)/20`$.

For an individual such $`g`$ the weights $`b(gj')`$ restricted to primitive nonaxis pairs $`j'`$ satisfy (1) with normalization $`N'`$ and exponent $`\xi/4`$. In fact expand the indicator of exact content by Möbius inversion on the two coordinates of $`j'`$, keeping divisors $`d\le H^{\xi/2}`$. The condition $`gd\mid j_1,j_2`$ is a normalized sum of characters, so each term costs $`O(g^2 H^{-\xi})`$ by (1) after removing axes and changing normalization. The remaining terms cost in total $`O(\sum_{d>H^{\xi/2}} d^{-2})`$ by counting nonzero multiples in each coordinate. These bounds prove the claim.

The side hypothesis holds with $`\epsilon/2`$. Apply the primitive result at $`gu`$, still uniform on the torus, with exponent $`c_1`$ given for $`\epsilon/2,\xi/4`$. This is uniform over $`g`$, by applying it on any sequence of choices. Take $`\chi<c_1/10`$. The total exceptional probability for these choices is at most

```math
\sum_{g\le G} (M g^2/N) H^{-c_1}\ll (M/N) H^{-c_1/2}.
```

Outside it the total contribution is at most $`\sum_g H^{-c_1}/g^2`$. Together with Chebyshev on the tails above, this proves (4) with a smaller positive exponent, and completes Theorem 2.

## 3. Smooth functions

A slightly uniform version is useful. Allow $`\phi`$ supported in a fixed bounded interval, with bounds $`H^{o(1)}`$ on each fixed derivative including order zero. We may omit the origin at cost $`\lesssim H/N`$, decreasing $`\xi`$ if needed.

Periodization gives

```math
\frac H N\sum_{j\ne0} b(j)\phi(H\langle j\cdot u\rangle)
  =\sum_{m\in\mathbb Z}\widehat\phi(m/H) F(mu),
```

where $`F`$ now omits the origin. The zero harmonic costs $`\lesssim H^{-\xi}`$. Partition positive frequencies smoothly into bands of ratio $`3/2`$, using dilates of a smooth function supported on $`[1,2]`$ whose dilates sum to one. Such a function is obtained by dividing a smooth bump positive in $`(1,2)`$ by the sum of its dilates. The bounded first bands at scale below one cost $`\lesssim H^{-\xi}`$. Reflect for negative frequencies.

For some $`T=H^{o(1)}`$, $`T\ge1`$, we have

```math
|\widehat\phi(y)|\le H^{-4}|y|^{-3}\qquad (|y|\ge T).
```

Indeed for each integer $`k>3`$, integration by parts gives a bound $`C_k |y|^{-k}`$ with $`C_k\lesssim_k 1`$. Choose $`k\to\infty`$ sufficiently slowly that $`C_k\le H`$ and take $`T=H^{5/(k-3)}`$. The bands $`M>TH`$ thus have total squared norm $`O(H^{-8} H/N)`$: use the collision bounds of §2 on each, including the factor $`1+M/H`$ and the logarithmic factor in the axis bound, then sum the norms. In the latter estimate $`\log(2+M)/L_2\ll M/H`$ for $`M\ge H`$.

For $`1\le M\le TH`$ the normalized band multiplier is the smooth partition function times $`\widehat\phi(\pm M x/H)`$. All fixed derivative bounds are subpower, by compact support of $`\phi`$ and the bound on $`T`$. Therefore (4) holds uniformly for these bands, again by considering any sequence of choices. Their number is $`O(\log H)`$, and the sum of their scales is $`O(TH)`$. Taking a smaller exponent, applying the union bound here and Chebyshev to the higher tail gives (3) for these smooth functions, with a common power saving for the entire class along such sequences.
