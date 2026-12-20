# [FALSE_PARITY_OCCUPANCY](../claims.jsonl)

AI-assisted proof for independent review.

1. **Step 1 [uses EX_ODD_PRODUCT_SETS].** Let $`n=32`$, take $`d\in\{1,5\}`$ and put

```math
S_d=\{17^i19^j w: i,j\in\{0,1\},\ w\in\{d,21\}\}.
```

   Each set has eight distinct positive odd speeds. The count $`X_d(t)`$ of speeds satisfying $`\|vt\|\le1/32`$ has mean $`1/2`$.
2. **Step 2 [uses 1].** Take $`P=32\operatorname{lcm}(S_d)`$. On the circle of length $`P`$ the intervals for $`X_d`$ have centers $`kP/v`$ and radii $`P/(32v)`$. For $`X_d(t+1/2)`$ shift each center by $`P/2`$. These are integer endpoints. At zero the two counts are $`(8,0)`$ by oddness. Sweeping in order gives

```math
\int_0^1 X_d(t)X_d(t+1/2)\,dt
=\begin{cases}547/1938&d=1,\\1372/4845&d=5.\end{cases}
```

   Both exceed $`(9/8)(1/2)^2=9/32`$.
3. **Step 3 [checks].** [The oracle](../oracle.py) function `verify_parity_occupancy` sweeps the two sets and checks the same integral by summing individual overlaps. For a pair of speeds reduced by their gcd to $`r,s`$, dilation preserves Haar measure. After scaling the unit circle by $`rs`$, differences of centers between the two families run once through the half-integers modulo $`rs`$ by coprimality and oddness. The radii are $`s/n`$ and $`r/n`$. The overlap summed over both signs of these differences and divided by $`rs`$ is

```math
\frac1{nrs}\sum_{\substack{h=n,3n,5n,\ldots\\h<2(r+s)}}\min\{4\min(r,s),2(r+s)-h\}.
```

   This failure concerns the uniform finite bound. It leaves its asymptotic version open.
