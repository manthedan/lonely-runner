# Summing the infinite prime tail

[Statement and proof map](README.md)

Continue [the Euler product](entropy.md) §3 with its notation and all the local hypotheses at $`P_0=2048`$. We prove a total uniform allowance of $`0.0089`$.

Take $`b_*=1.016`$, $`\rho=\gamma a\le0.42`$. As in the cited proof the large-$`q`$ cost is nonpositive. At $`q\le4/p`$ and $`\theta=2G(p)q`$ use $`B_p-1\le b_*p^{-1+\rho}`$. Completing a square gives

```math
U_p\le -G(p)q^2+2s b_* (1.15)G(p)q/p+s b_*p^{-2+\rho}
  \le (s b_*\cdot1.15)^2 G(p)/p^2+s b_*p^{-2+\rho}.
```

Write

```math
A_k=\sum_{p>P_0}p^{-2+k/20},\qquad
B=\sum_{p>P_0}\frac{\log(p/P_0)}{p^2}.
```

[The short sieve](check_tail.py) gives $`10^7 B\le758`$, and for $`0\le k\le11`$ in order the upper bounds on $`10^7 A_k`$ are

```math
575,882,1357,2094,3243,5043,7883,12393,19626,31360,50673,83053.
```

It sieves all primes strictly between $`2048`$ and $`H=1050000`$. On $`i\le p<j`$ with $`j=\min(H,i+\lfloor i/128\rfloor)`$ each power term is at most $`i^{-2+k/20}`$. The logarithm is bounded by $`0.694`$ times the bit length of $`j-1`$ minus eleven times $`0.694`$. The root for $`i^{k/20}`$ is rounded up in units $`10^{-10}`$ using integer powers. Above $`H`$ apply the integral over the preceding block to each block of length $`210`$ with at most $`48`$ primes. All summands are decreasing here. Write $`H'=H-210`$. The contributions to $`A_k,B`$ are at most

```math
\frac{48}{210}\frac{(H')^{-1+k/20}}{1-k/20},
  \qquad
  \frac{48}{210}\frac{1+\log(H'/P_0)}{H'}
```

respectively.

Let $`A(\rho)`$ interpolate the upper bounds for $`A_k`$ linearly at $`\rho=k/20`$. Convexity in $`\rho`$ gives $`\sum p^{-2+\rho}\le A(\rho)`$. The whole tail costs at most

```math
(s b_*\cdot1.15)^2(G(P_0)A_0+\gamma B)+s b_* A(\rho).
```

Using $`s\le1`$, $`\rho\le0.42`$, $`\gamma\le9`$ and $`G(P_0)\le9\cdot11\cdot0.694`$ gives $`0.0089`$ with room. For a stronger variable bound use upper estimates of $`s,\rho,\gamma,G(P_0)`$ for each comparison separately. The same uniform allowance works in the preliminary height moment. Run *python3 -B check_tail.py* for the [rational replay](replay.out).
