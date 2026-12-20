# THM_ADELIC_ORDERS

[THM_ADELIC_ORDERS](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_ADELIC_ORDERS].** Let $`V=V_n`$ consist of at most $`n`$ distinct positive integers. Write $`p(\delta)=\Pr_t(\forall v\in V:\|vt\|>\delta)`$ for uniform circle time. Fix $`C\ge1`$, $`\theta\ge1`$ and suppose $`p(\theta/n)=o(n^{1-C})`$. At any integer step $`g_*`$ take the core $`V_* = V\cap g_*[n^C]`$. There exists $`g\mid g_*`$ with $`g_*/g=n^{o(1)}`$ such that

```math
\frac1n\sum_{1\le q\le n/\theta}
  \left(1-\frac{2\theta}n|V\setminus V_*|-D_g(q)\right)_+\longrightarrow0.
```

Here write $`v/g=a/b`$ in lowest terms, put $`R=\exp(\log n/\sqrt{\log\log n})`$, and define

```math
D_g(q)=\Pr_{r\in\widehat{\mathbb Z}}\{\exists v\in V:
a\le n^{C+2},\ b\le R,\ q\mid a,\ b\mid r\}.
```

Haar measure charges the union of the denominator conditions, including their exact overlaps. In particular if $`g_*=1`$ and $`|V\setminus V_*|/n`$ stays strictly below $`1/(2\theta)`$, all but $`o(n)`$ of these orders divide a speed at most $`n^{C+2}`$.
2. **Step 2 [uses 1].** Take $`Z\to\infty`$ with $`Z\le R`$ and $`n^{C-1}Zp(\theta/n)=o(1)`$. Allow any prescribed $`D\mid g_*`$ with $`D\le Z^{1/8}`$. Choose integer $`B\to\infty`$ slowly so $`\prod_{p\le B}p^{2B}\le Z^{1/8}`$. Put $`G=g_*/D`$ and $`g=G/\gcd(G,\prod_{p\le B}p^j)`$ for a common $`B\le j\le2B`$ making $`1<b\le B`$ exceptional on $`o(n)`$ speeds. This is possible since dividing the denominator relative to $`G`$ by its gcd with $`\prod p^j`$ incurs such an exception at most $`1+\log_2 B`$ times per speed, by its largest prime exponent. Choose

```math
A=n^{-C-1}Z^{-u},\qquad 1/2\le u\le3/4,
```

so only $`o(n)`$ speeds have $`e^{-\sqrt{\log Z}}\le aAn\le e^{\sqrt{\log Z}}`$, by averaging $`u`$. For the core $`b=1`$ and $`aAn\le Z^{-1/4}`$.
3. **Step 3 [uses 2, LEM_ADELIC_ANNULI Step 3].** Fix $`0<\varepsilon<1/(2\theta)`$. For each integer $`\varepsilon n\le q\le(1/\theta-\varepsilon)n`$ sample

```math
t=(k+\ell/q+x)/g,\qquad k\bmod g,\quad \ell\in(\mathbb Z/q)^\times,\quad 0\le x\le A
```

independently uniformly with standard representatives. The average miss probability tends to zero. Indeed the translated intervals of length $`A/g`$ for all $`q,k,\ell`$ are disjoint since distinct reduced fractions have spacing at least $`1/n^2`$. Restricting to $`q/\varphi(q)\le H`$ the summed sampling density divided by $`n`$ is at most $`H/(\varepsilon n^2 A)`$, so apply Step 2. The other orders have upper proportion $`O(H^{-2})`$ by Annuli Step 3. Let $`H\to\infty`$.
4. **Step 4 [uses 2–3].** Put $`Q=q/(a,q)`$, $`\delta=\theta/n`$, $`T=aAQ`$ and $`W=Q\max(aA,b\delta)`$. Each $`vt`$ is distributed modulo one as $`(j+y)/(bQ)`$ in Annuli Step 2. Indeed $`(a/(a,q))\ell`$ runs uniformly over units modulo $`Q`$, then $`akQ`$ supplies all $`b`$ lifts since $`b\mid g`$ and $`(a,b)=1`$. For $`Q>1`$ there is no hit if $`W<1/2`$, nor if $`b=1`$ and $`aAn=o(1)`$ uniformly, since $`j`$ is nonzero modulo $`bQ`$ and $`T+bQ\delta<1`$.
5. **Step 5 [uses 4].** Charge **all** $`Q=1`$, $`W<1/2`$ hits, and all $`Q=1`$ with $`b=1`$, $`aAn=o(1)`$ from the low side of the Step 2 split, to Step 1's union. Indeed $`a\le n^{C+2}`$ and a hit requires

```math
b\mid qk+\ell
```

since $`(a/q,b)=1`$ and $`T+b\delta<1`$. The lcm of the eligible $`b`$ divides $`g`$ and is coprime to $`q`$, so $`qk+\ell`$ is uniform on that common quotient. The part $`b>R`$ omitted from the union costs $`o(1)`$ in average over $`q`$ by

```math
\frac1n\sum_{v:\ a\le n^{C+2},\,b>R}\frac{\tau(a)}b=o(1)
```

from Sieve Step 3.
6. **Step 6 [uses 2,4–5, LEM_ADELIC_ANNULI].** The remaining possible hits are noncore with $`W\ge1/2`$. Sum their probabilities using Annuli Step 2. The sum of the baseline terms is at most $`2\delta |V\setminus V_*|`$. The positive errors sum to $`o(1)`$ on average over orders. Indeed the $`o(n)`$ exceptional speeds of Step 2 cost $`o(1)`$ by the bounded average of $`F`$. For others with $`a\le n^{C+2}`$, unless $`b=1`$ and $`aAn`$ is on the low side, $`n\max(aA,b\delta)\to\infty`$ uniformly, so apply Annuli Step 4. Above this height $`W\ge aA\gg n/Z\to\infty`$ directly. Thus the positive part in Step 1 is bounded by the sampled miss probability plus the errors, of vanishing average. Exhaust the interval by $`\varepsilon\downarrow0`$.
