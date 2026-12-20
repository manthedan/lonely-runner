# [LEM_PREFIX_SIEVE](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [statement]. Let $`i\to\infty`$, $`Y=(\log i)^8`$, $`T_i=\exp((\log i)^4)`$, and $`q_1,\ldots,q_i`$ distinct positive integers in an interval of length $`T_i`$ at arbitrary height. Write $`b(q)=\prod_{p\mid q,\ p\le Y}(1-1/p)^{-1}`$. For fixed integer $`K\ge2`$ and $`P_K=\prod_{p\le K}p`$, outside $`o_K(i)`$ indices both bounds hold simultaneously on every interval $`J\subset[1,K T_i]`$ of length $`U\ge i/(8K)`$ with $`\sup J\le 6U`$:

```math
\#\{F\in J:(F,q_j)=1\}\ge U/(2b(q_j)),\qquad
\#\{F\in J:(F,q_jP_K)=1\}\ge \frac{U}{2b(q_j)}\prod_{p\le K}(1-1/p).
```

Step 2 [small primes]. First test primes at most $`Y`$. Truncate inclusion-exclusion at an odd order $`h\sim\sqrt{\log i}`$, giving a lower bound. Integer rounding costs at most $`(1+Y)^{h+1}=i^{o(1)}`$. The omitted product tail has absolute value at most $`\sum_{\nu>h}(\sum_{p\le Y}1/p)^\nu/\nu!=o(1/\log^3 Y)`$. Here $`\sum_{p\le y}1/p\le 2\log\log y+O(1)`$ by partial summation of the [prime number theorem](https://dlmf.nist.gov/27.12), so the full product is $`\gg1/\log^2 Y`$. This works also with the fixed extra primes included.

Step 3 [large primes]. For primes $`Y<p\le KT_i`$ dividing two of the $`q_j`$ the reciprocal sum for that pair is at most $`\log T_i/(Y\log 2)`$ by their difference. If $`\lceil\log i\rceil`$ indices each have reciprocal sum above $`1/\sqrt{\log i}`$, the union has sum at least $`\sqrt{\log i}-O(1/\log^2 i)`$ after pair subtraction. Yet the sum over all primes up to $`KT_i`$ is $`O_K(\log\log i)`$. On the remaining indices the deletion costs at most $`6U/\sqrt{\log i}`$ by counting multiples up to $`\sup J`$. This proves Step 1.

Step 4 [local moments]. On any interval $`I`$ of positive integers,

```math
\sum_{q\in I} b(q)^2\ll |I|+(\log Y)^6.
```

Expand into divisor indicators with squarefree coefficients $`c(d)=\prod_{p\mid d}((1-1/p)^{-2}-1)`$ on the allowed primes. Then $`\sum c(d)/d\ll1`$ and $`\sum c(d)\ll(\log Y)^4`$ by Step 2. Also $`b(q)\ll(\log Y)^2`$. For $`q\le n`$ one may instead take all primes and get the same second moment bound with $`Y=n`$. The crude full bound $`q/\varphi(q)\ll\sqrt{\log(2n)}`$ follows by counting at most $`\log n/\log 2`$ distinct primes and bounding them below by $`2,3,5,7,9,\ldots`$ in order.
