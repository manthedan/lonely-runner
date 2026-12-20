# [FALSE_BOHR_CONTRACTION](../claims.jsonl)

AI-assisted proof for independent review.

1. **Step 1 [uses EX_BOHR_CONTRACTION].** Let $`N=8`$, $`U=\{1,5,7,11,19,53\}`$ and $`e=24`$. All speeds in $`V=U\cup\{e\}`$ are pairwise coprime, and $`e`$ is again the lcm of the integers up to $`N`$ with largest prime factor at most $`N/2`$. Put $`c=N/4=2`$ and $`D=\operatorname{lcm}\{d\le c:d\text{ odd}\}=1`$.
2. **Step 2 [uses 1].** On $`\mathbb R/\mathbb Z`$, put $`B_c=\{x:\max_{u\in U}\|ux\|\le1/2-c/N\}`$. Removing the open intervals $`((4j+1)/(4u),(4j+3)/(4u))`$ for $`0\le j<u`$ gives

```math
B_c=[-1/212,1/212]\ \cup\ \pm[35/212,13/76]\ \cup\ \{\pm1/4\}.
```

3. **Step 3 [uses 2].** On the first interval $`\|24x\|\le6/53`$, on the next two $`\|24x\|\le2/19`$ and at both singleton points $`24x`$ is integral. Thus $`\|24x\|\le6/53<1/(ND)`$. Every sum $`y`$ of $`ND/2=4`$ elements of $`B_c`$ satisfies $`\|24y\|\le24/53<1/2`$, excluding $`y=1/48`$. This kills the diameter claim for the contracted set. The full list has clearance $`17/72`$ at $`35/72`$. See `verify_coprime_window_barriers` in [the oracle](../oracle.py).
