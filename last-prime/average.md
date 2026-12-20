# Averaged bounds at earlier primes

[Main results and proof index](README.md)

## 1. Uniform moments

Both measures in [the two window averages](input.md#2-two-window-averages) have bounded mass by the pair estimate. At width $`s'/N`$ in either average write $`R=R_{s'}`$ for the hit count. We claim

```math
\mathcal L_i R^{1/10}\ll1,\qquad i=1,2. \tag{8}
```

This holds also with every width multiplied by $`l`$, for any $`1\le l\le\exp(L^{1/1000})`$.

At $`l=1`$ the first statement for $`\mathcal L_1`$ is [Common factors, averaged windows (5)](../common-factors/windows.md#2-averaging-over-the-later-primes). Here is a common comparison for all other cases. Group the denominators $`T/(ls')`$ by dyadic intervals $`[2^j,2^{j+1})`$. In the first average the sum of the weights $`1/(BQ)`$ for one group is $`O(1/(Bj))`$ by the prime number theorem. In the second there is at most one term per group and $`m\asymp j`$, giving the same bound. In both cases $`\log j`$ lies between $`B/2`$ and $`16B`$ for all large $`N`$. The reciprocal sum of the primes $`r`$ in $`[2^{j-1},2^j)`$ is $`\gg 1/j`$. For every such $`r`$ we have

```math
\mathcal E_{ls'} R_{ls'}^{1/10}
  \le 16\,\mathcal E_{T/r} R_{T/r}^{1/10}
```

by inclusion of windows, taking the new width at $`r`$. Thus (8) follows by applying the cited estimate on a bounded number of dyadic log-log blocks. The same proof allows fixed constant changes of the widths.

## 2. Irregularity

Call a configuration irregular at a prime $`l`$ if some center has hits at different $`l`$-valuations of the labels, or among some three centers the minimum of the three maximal levels occurs just once. For every $`2\le l\le\exp(L^{1/1000})`$ prime,

```math
\mathcal L_i\{\text{irregular at }l\}\ll l^{-c}
  \quad(i=1,2) \tag{9}
```

for some absolute $`c>0`$. The point is uniformity even as $`\log(1/s')`$ grows faster than every power of $`l`$.

Use the proof of [Common factors, windows §1](../common-factors/windows.md#1-rare-level-patterns), with its cutoff estimates now averaged. We give the details. For a center with two levels there is a hit there with both label and numerator divisible by $`l`$. Below $`X_{s'}\le A`$ the normalized count of center pairs on this event is bounded by $`A`$ times the normalized count of individual pairs with first hit divisible and second at a different center. By the [divided pair bound](../common-factors/projection.md#1-windows-and-pair-integrals) and (8), this gives total cost $`O(A/l+A^{-1/10})`$ for $`A\ge2`$.

For a pair with a third center strictly below both maximal levels, use [inequality (4) there](../common-factors/windows.md#1-rare-level-patterns), at larger width $`ls'`$ and narrower width $`s'`$. The normalized integral counting such ordered pairs at width $`s'`$ is at most

```math
\mathcal E_{s'} 1_{\{X_{s'}>A\}}
  +\frac{l}{(ls')^2}
\int_0^1 X_{ls'}\min(A^2,D_l^*)\,dt,
```

where $`D_l^*`$ counts ordered individual pairs at different centers with both hits divisible at $`l`$, at the larger width. The average of the first term is $`O(A^{-1/10})`$. Split the second at $`X_{ls'}=l^{.97}`$. On the lower part use the divided pair bound twice, giving $`O(l^{-.03})`$. On the upper part use (8) at the larger width, bounding $`X_{ls'}`$ there by $`O(l^{-.97(1.1)}X_{ls'}(X_{ls'}-1) R_{ls'}^{1/10})`$ for large $`l`$. This gives $`O(A^2 l^{1-.97(1.1)})`$. Use $`A=l^{.01}`$, treating bounded primes by enlarging constants.

For the event of such a pair, below $`X_{s'}\le l^{.0001}`$ multiply this count by at most $`l^{.0002}`$ to include all choices of distinguished pair. The complementary cutoff costs $`O(l^{-.00001})`$ by (8). This proves (9).

## 3. Prime counts

At each width let $`V`$ be the maximum of $`\omega_{\mathcal P_h}(D_{ij})`$ over individual hit pairs at distinct centers, taking zero on the empty maximum. For $`h\to\infty`$,

```math
\mathcal L_i\{V\ge v\}\ll \exp(-c_1 v)\qquad(v\ge3h/2)
\tag{10}
```

for some absolute $`c_1>0`$. Indeed at each width the ordinary time probability divided by $`(s')^2`$ is at most

```math
O\left(\exp((e^a-1)(h+o(1))-av)\right)
```

by the [individual-pair comparison (1)](../common-factors/comparison.md#1-counting-prime-factors-on-one-pair). Take $`a>0`$ a sufficiently small constant for exponential decay. Below $`X_{s'}\le\exp(c_2 v)`$ use the square of that cutoff to bound the center pair count, choosing $`c_2>0`$ small enough. Above it use (8) after averaging. This proves (10).
