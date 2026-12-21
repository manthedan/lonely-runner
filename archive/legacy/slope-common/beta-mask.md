# Truncating the divisor expansion

[Main results and proof index](README.md)

Use [the auxiliary mask](../slope-radial/phases.md#1-auxiliary-mask) and either orientation. Write $`X=M/N`$ and fix $`0<\lambda<1/10`$. Impose the prescribed valuations at all primes through the fixed cutoff and all primes dividing the original common part $`\beta`$, even if one is no longer in the common part after restriction of the horizontal lattice.

In the auxiliary weight $`f((i,A)) f_w((i,W))+e(i)`$ the second function ignores all the prescribed primes. We may take it to be decreasing for divisibility. Indeed at a prime dividing $`W`$, an increase in $`\nu_p((i,W))`$ increases the prescribed numerator valuation at $`w`$ up to $`\nu_p(W)`$ or gives the uniform higher digits at this endpoint. The resulting valuation of the numerator with the speed is stochastically increasing. Couple these choices prime by prime, using that the winner predicate is decreasing for divisibility. We make a further comparison from above, before splitting the signed sum into any ranges.

In both orientations

```math
\#\{l\mid W:l\le C_1 X\}\le X^{o(1)} \tag{1}
```

for each fixed $`C_1`$. In fact $`W=\delta' C_w/\beta`$ with the original reduced label $`C_w`$ and $`\delta'\mid g_v\ll X`$. Use [local (3)](../slope-radial/local.md#2-divisors-near-this-length) at an appropriate constant times $`X`$, since $`L_w\ll U_w\ll X`$, and the ordinary divisor bound on $`\delta'`$.

First erase primes $`p>X^{\lambda/2}`$ from the argument of $`f_w`$. For $`0<|i|\le Y`$ with $`Y\ll X`$, the sum of the increases is $`\ll Y X^{-\lambda/2+o(1)}`$, by counting nonzero multiples and (1). Denote the modified function by $`f_w^0`$ and write its divisor coefficients as $`b_l=(\mu_{\mathrm{ar}}* f_w^0)(l)`$, where $`\mu_{\mathrm{ar}}`$ is the Möbius function. These vanish if $`l`$ uses any erased or prescribed prime, and $`|b_l|\le\tau(l)`$. Put

```math
C_W=1+\sum_{l\mid W,\ l\le X^\lambda}\tau(l)\le X^{o(1)}.
```

Truncate the divisor expansion at $`l\le X^\lambda`$ and add $`C_W`$ to the coefficient at each $`X^{\lambda/2}<l\le X^\lambda`$ built only from unerased and unprescribed primes dividing $`W`$. The resulting sum

```math
\sum_{\substack{l\mid i,\ l\mid W\\ l\le X^\lambda}}
b_l^+(w)
```

dominates $`f_w^0((i,W))`$. Indeed if the unerased and unprescribed part of $`(i,W)`$ exceeds $`X^\lambda`$, it has a divisor in the indicated interval by multiplying its prime factors successively with repetition. The added term there exceeds the possible deficit. Again the sum of all excesses over $`0<|i|\le Y`$ is $`\ll Y X^{-\lambda/2+o(1)}`$, by (1) and the same nonzero-multiple count. All coefficients satisfy $`|b_l^+(w)|\ll_\zeta l^\zeta`$ for any fixed $`\zeta>0`$.

Consequently the extra cost in the upper comparison for the signed sum is $`o(1)`$ with the $`q^2`$ normalization. Indeed the full signed test is bounded below by a fixed negative constant, by Poisson summation also on the restricted horizontal lattice. Use the same calculation as for $`e(i)`$ in [the auxiliary mask comparison](../slope-radial/phases.md#1-auxiliary-mask), with $`Y=C_1 X/(qG)`$ and the uniform excess just proved. The valuation prescriptions at the fixed and common primes are disjoint events, so charging the excess before the split costs no factor for their number. This also bounds the total excess against the raw positive pair measure, without any test.

For uses in smaller-ratio ranges the new weight is bounded by an absolute constant unless at least one of the added indices divides $`i`$. More precisely its upper bound is the original bound for $`f_w^0`$ plus $`2C_W`$ times the sum of the added divisibility indicators. Each such index has $`l\mid i`$ and is prime to the full common part and to $`A`$, so the [repetition calculation](../slope-radial/phases.md#3-a-divisor-of-the-second-label) gives $`l/(l,c)\mid n_1`$ in the notation there. If $`c\ll X^{\lambda/8}`$ this forces a divisor $`\gg X^{3\lambda/8}`$ on the nonzero repetition.
