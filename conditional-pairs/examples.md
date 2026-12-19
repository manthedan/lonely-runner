# Why both hypotheses enter

[Main results and proof index](README.md)

Use $`H`$ the first coordinate axis, write $`u=t_1`$ and use $`I=I'=[-r,r]`$ with $`r=1/20`$. The examples concern the [conditional theorem](README.md). Every included pair has weight one.

**Positive energy.** Take the two lists both equal to $`(i,1)`$ for $`1\le i\le N`$, using all pairs with different indices. All directions within a list differ, so election is automatic. The list has energy $`\gg N^3`$ by counting sums. A simultaneous hit requires $`\|(i-j)u\|\le2r/N`$. The union of these events has measure at most $`4r`$ by counting positive differences. Thus the conditional sum vanishes on a set of measure at least $`1-4r`$, while its mean tends to $`4r^2`$.

**No election.** Take $`L`$ the least common multiple of the integers in $`[N,2N)`$. Use the two lists

```math
(0,L/i),\qquad (L/j,L/j)\qquad(N\le i,j<2N).
```

Both have energy $`N^{2+o(1)}`$. Indeed a fixed sum $`1/i+1/i'=a/b`$ in lowest terms has $`b\le4N^2`$. Then

```math
(a i-b)(a i'-b)=b^2
```

with both factors positive, giving at most $`N^{o(1)}`$ representations by the elementary divisor bound. Keeping all centers violates the election in each list.

Use only the pairs with $`\gcd(i,j)=1`$. Their number is $`\gg N^2`$, since the proportion with a common divisor greater than one is at most

```math
N^{-2}\sum_{d=2}^{2N}(N/d+1)^2
  \le\sum_{d=2}^\infty d^{-2}+o(1)<1.
```

The unconditional mean stays bounded below. But multiplying the two hit relations by $`i`$ and $`j`$ respectively and subtracting gives $`\|Lu\|\le4r`$. Thus on a set of measure at least $`1-8r`$ the conditional sum again vanishes.
