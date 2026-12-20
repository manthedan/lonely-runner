# [FALSE_ONE_EVEN_WINDOW](../claims.jsonl)

AI-assisted proof for independent review.

1. **Step 1 [uses EX_ONE_EVEN_WINDOW].** In $`V=\{7,12,13,19,25\}`$ all pairs are coprime. With $`N=|V|+1=6`$, the sole even speed $`e=12`$ is the lcm of the integers up to $`N`$ having no prime factor above $`N/2`$. At times $`t=1/2+z/e`$ the even constraint $`\|et\|\ge1/N`$ selects $`1/6\le z\le5/6`$ in the first period $`0\le z\le1`$.
2. **Step 2 [uses 1].** For each odd speed $`u`$, its first open failure interval is $`(4/u,8/u)`$ in the variable $`z`$, since $`\|ut\|<1/6`$ there. In order $`u=25,19,13,7`$, the first interval contains $`1/6`$, each overlaps the next, and the last reaches beyond $`5/6`$. The reflected period fails by symmetry.
3. **Step 3 [uses 1–2, EX_EVEN_HALF].** The odd residues modulo $`24`$ agree up to signs with those of EX_EVEN_HALF. Hence the full collection of times with $`et=1/2\bmod1`$ fails as well. The unrestricted clearance is $`10/37`$, attained at $`7/37`$, as checked by `verify_coprime_window_barriers` in [the oracle](../oracle.py).
