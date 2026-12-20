# LEM_ADELIC_FAN

[LEM_ADELIC_FAN](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses LEM_ADELIC_SIEVE Step 3].** For $`0<c<1`$, $`B>0`$, call $`q`$ regular here if

```math
\ell(q)=\sum_{p\mid q}\frac{\log p}{p}\le B.
```

At most $`O(n/B)`$ integers up to $`n`$ are irregular since $`\sum_p\log(p)/p^2<\infty`$. For any integer $`a\ge n`$ and $`L=a/n`$,

```math
\#\{q\in[cn,n]:q\mid a,\ \ell(q)\le B\}\ll_{c,B}\frac{L}{\log(2L)}.
```

There is no restriction on $`a`$.
2. **Step 2 [uses 1].** Anchor one counted $`q`$ if possible, and put $`u=a/q\le L/c`$. Each other order $`q'`$ gives a different $`d=a/q'\le L/c`$ dividing $`qu`$. If $`(d,q)\le L^{1/3}`$, then $`d/(d,q)`$ divides $`u`$, giving at most $`L^{1/3}\tau(u)\ll_c L^{2/3}`$ possibilities by Sieve Step 3. For the other $`d`$ use

```math
\sum_{d\le L/c}\log\gcd(d,q)\le\frac Lc\sum_{p\mid q}\sum_{h\ge1}\frac{\log p}{p^h}
  \le 2BL/c.
```

This gives Step 1 for $`L\ge2`$. Below two count all $`d`$.
