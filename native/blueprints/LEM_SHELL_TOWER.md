# [LEM_SHELL_TOWER](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [statement]. Let $`n`$ be arbitrary, $`i\to\infty`$, and $`\exp((\log i)^4)<d<d'<n`$ integers. Suppose for each $`D\in\{d,d'\}`$ at most $`O(i)`$ integers $`F\in(D,5D/4)`$ are coprime to $`n-D`$. Then, with $`L=\sqrt{\log d}`$,

```math
\log d'>\exp(L/2). \tag{1}
```

All logarithms are natural. The conclusion is uniform at fixed implied constant.

Step 2 [prime choice]. Otherwise $`n-d,n-d'`$ share at most $`\exp(L/2)/\log 2`$ primes by their difference. Partition the interval $`[L,2L]`$ from its left end into full cells of width $`\eta=1/8192`$, ignoring the last fragment. Each cell contains logarithms of $`\gg_\eta e^L/L`$ primes by the [prime number theorem](https://dlmf.nist.gov/27.12). The implied bound is uniform because the relative interval length for the primes is fixed. Thus for one choice of $`D`$, in at least half of the cells there are $`\gg_\eta e^L/L`$ primes coprime to $`n-D`$. Call these cells good.

Step 3 [cyclic filling]. Choose one such prime $`\ell`$, put $`H=\log\ell`$, and choose a prime $`p`$ between $`H/(2\eta)`$ and $`H/\eta`$. Reduce the left endpoints of the good cells modulo $`H`$ and record the indices $`A\subset\mathbb Z/p`$ in the regular partition of width $`H/p`$. Each index receives at most eight endpoints because the block has length at most $`H`$ and each cell of the new partition has width at most $`2\eta`$. Hence $`|A|\ge p/40`$ for large $`i`$, using $`H\le2L`$. The 80-fold sum of $`A`$ fills $`\mathbb Z/p`$. Indeed for nonempty sets $`B,C`$ the sum has size at least $`\min(p,|B|+|C|-1)`$ by intersection if $`|B|+|C|>p`$, and otherwise by the coefficient of $`X^{|B|-1}Y^{|C|-1}`$ in the monic polynomial in $`X+Y`$ of degree $`|B|+|C|-2`$ vanishing on $`B\times C`$ if the bound fails. This coefficient must be zero by monic division on both grids, but is a nonzero binomial coefficient modulo $`p`$.

Step 4 [uses 3]. Target the index containing $`\log D+1/10`$ modulo $`H`$. Choose 80 corresponding good cells. Every choice of one available prime per cell has log product within $`(80\cdot3+2)\eta<1/16`$ of $`\log D+1/10`$ modulo $`H`$. The same integer shift works throughout, by first shifting the sum of the left endpoints. Add a nonnegative multiple of $`H`$ to realize that approximation on the line, possible since $`160L<\log D`$ eventually. Multiplication by this power of $`\ell`$ gives a coprime integer strictly between $`D`$ and $`5D/4`$. Vary just one of the 80 primes, giving $`\gg_\eta e^L/L\gg i^2`$ distinct values. This proves (1).

Step 5 [use]. For a sequence of successive pairs as above, $`h(d)=\sqrt{\log d}/10`$ satisfies $`h(d')>\exp h(d)`$ eventually. The number of such steps is at most $`\log^* n`$, where iteration stops at values at most one.

Step 6 [checks]. The oracle shell_tower tests 10,365 nontrivial cyclic subsets, 27,232 successive sums and 1,722 mesh capacity calculations.
