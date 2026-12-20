# Independent sign tests can require every speed

[THM_MAX_HALF_ARITY](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [OBJ_W13C_LPLUS, OBJ_HALF_CHAIN].** For every $`k\ge3`$ put $`q=k+1=2m+e`$ with $`e\in\{0,1\}`$. Take a multiple $`H`$ of $`q`$ with $`H\ge160mq`$. Use these $`k`$ distinct positive speeds:

```math
A_i=H^i\quad(0\le i<m),\qquad B_i=A_{i+1}-A_i\quad(0\le i<m-1)
```

and, only for $`e=1`$, $`D=A_{m-1}+A_0`$. For the all-plus pattern the exact least failing arity $`r_*`$ is $`k`$. This pattern occurs in an open chamber by taking a small positive time. Each proper restriction attains all its phases strictly in $`(1/q,1/2)`$, with the time allowed to depend on the restriction.

2. **Step 2 [1].** Use phase units modulo $`q`$, so the required interval is $`[1,P]`$, $`P=q/2`$. If all speeds pass, the phases $`x_i`$ of $`A_i`$ strictly increase with $`x_{i+1}\ge x_i+1`$. The sum of $`x_i`$ and the $`B_i`$ phase is at most $`q`$, and equality would give $`x_{i+1}=0`$. For $`e=1`$, $`P<x_{m-1}+x_0\le q`$ contradicts the $`D`$ test. For $`e=0`$ the only possibility is $`x_i=i+1`$. Then $`x_1=0`$ modulo $`q`$ since $`q\mid H`$, also impossible.

3. **Step 3 [1].** Write $`\eta=1/(40m)`$, $`c=1+4\eta`$. Prescribe the $`x_i`$ modulo $`q`$ with every undeleted test in $`[1+\eta,P-\eta]`$. To realize them, choose the last $`A`$ phase exactly, then lift backwards. The $`H`$ preimages of each chosen phase have spacing $`q/H`$, so a nearest lift misses the preceding target by at most $`\eta/8`$. The differences and the optional sum lose at most $`\eta/4`$.

4. **Step 4 [3].** For a deletion of $`D`$ or a deletion of $`A_{m-1}`$ when $`e=0`$, take $`x_i=(i+1)c`$. For a deletion of $`B_j`$ take $`x_i=(i+1)c`$ up to $`i=j`$ and $`x_i=(i-j)c`$ afterwards. For a deletion of $`A_0`$ take $`x_i=ic`$. The tested phases are positive multiples of $`c`$ at most $`mc`$ if $`e=1`$ and at most $`(m-1)c`$ otherwise, hence within the margin.

5. **Step 5 [3].** Delete $`A_j`$ for $`1\le j\le m-2`$. Set

```math
x_i=(i+1)c\ (i<j),\quad x_j=jc+P-\eta,\quad
x_i=(i-1)c-2\eta\ (i>j).
```

The two adjacent differences are $`P-\eta`$ modulo $`q`$; every other difference is $`c`$. The remaining $`A`$ phases and the optional sum lie between $`c-2\eta`$ and $`(m-1)c`$.

6. **Step 6 [3].** Finally delete $`A_{m-1}`$ when $`e=1`$. Take $`x_i=2+ic`$ through $`i=m-2`$ and $`x_{m-1}=x_{m-2}+P-1/8`$. The initial phases are at most $`m+1/10`$, the differences are $`c`$ or $`P-1/8`$, and $`D`$ has phase $`1+3/8+4(m-2)\eta`$ modulo $`q`$. These meet the margin also for $`m=2`$.

7. **Step 7 [2–6].** Every deletion passes while the full list fails, proving the claim. The upper endpoint $`k`$ is sharp even among patterns realized on open chambers. Independent local tests allow unrelated windings on the restrictions. This result leaves the ordinary two-sided question open.
