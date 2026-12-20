# [FALSE_COPRIME_EVEN_HALF](../claims.jsonl)

AI-assisted proof for independent review.

1. **Step 1 [uses EX_EVEN_HALF].** In $`V=\{1,5,7,11,12\}`$ the speeds are pairwise coprime. For odd $`j`$, the minimum of $`\operatorname{dist}(ju,24\mathbb Z)`$ over $`u=1,5,7,11`$ is $`1`$ or $`3`$. Hence no $`j/24`$ attains $`1/6`$, though $`11/23`$ attains $`6/23`$.
2. **Step 2 [uses EX_EVEN_HALF].** More generally let $`n\ge5`$ be any integer other than a power of two, $`N=n+1`$, $`d`$ the largest power of two $`\le n-1`$. Thus $`d<N\le2d`$. Let $`e`$ be any multiple of the lcm of positive integers $`\le N`$ whose prime factors are all $`\le N/2`$. Then $`d\mid e`$, and $`2d\mid e`$ if $`N=2d`$.
3. **Step 3 [uses 2].** Write $`q=2e`$. The $`d`$ residues $`u_i=1+iq/d`$ for $`0\le i<d`$ are units modulo $`q`$ since $`q/d`$ contains every prime factor of $`q`$. For every odd $`j`$, the multiset of $`j u_i`$ modulo $`q`$ consists of every lift of $`j\bmod(q/d)`$ once. The minimum distance to zero is at most $`e/d`$. It is strictly below $`q/N`$ if $`N<2d`$, and also if $`N=2d`$ since $`e/d`$ is even and the residues are odd.
4. **Step 4 [uses 3].** Lift the residues to distinct positive integers successively, beginning with $`1`$, imposing also residue $`1`$ modulo the product of previous lifts by CRT. Pad to $`n-1`$ lifts with new distinct integers congruent to $`1`$ modulo $`q`$ and the product of earlier lifts. Adding $`e`$ yields a pairwise coprime set defeating every time with $`et=1/2\bmod 1`$. This tests only that restricted time family.
