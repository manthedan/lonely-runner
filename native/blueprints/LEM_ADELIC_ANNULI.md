# LEM_ADELIC_ANNULI

[LEM_ADELIC_ANNULI](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses LEM_ADELIC_SIEVE Step 2].** Fix $`D\ge1`$ and use $`1\le a\le n^D`$. For any interval $`I\subset[1,n]`$ and any set $`\mathcal D`$ of divisors of $`a`$,

```math
\#\{q\in I:(a,q)\in\mathcal D\}=|I|\Pr\{(a,Z)\in\mathcal D\}+O(\tau(a)^2)
```

for uniform $`Z\bmod a`$, by inclusion-exclusion at each divisor. Here $`(a,q)=\gcd(a,q)`$ and $`\tau(a)=n^{o(1)}`$ uniformly by Sieve Step 3. Thus for fixed $`0<c<C`$ and $`U\to\infty`$, only $`o(n)`$ orders $`q\le n`$ have $`(a,q)\in[cU,CU]`$, by Sieve Step 2.
2. **Step 2 [uses OBJ_ADELIC_ORDERS].** Let $`Q\mid q`$ be positive, $`b\ge1`$ integral, $`L=bQ`$, $`0<\delta<1/2`$. Let $`j\bmod L`$ be uniform subject to $`(j,Q)=1`$, $`y`$ independently uniform on $`[0,T]`$, $`T>0`$. Put $`W=\max(T,L\delta)`$. For $`W\ge1/2`$ we have

```math
\Pr(\|(j+y)/L\|\le\delta)
  \le 2\delta\big(1+O(F(q)W^{-1/6})\big),
  \qquad
F(q)=\frac q{\varphi(q)}\prod_{p\mid q}(1+3/\sqrt p).
```

Indeed for $`e\mid Q`$ the hit probability for unrestricted uniform $`j`$ with the additional requirement $`e\mid j`$ is $`2\delta/e+O(\delta/W)`$. Its discrepancy is at most $`1/L`$ at fixed $`y`$ by spacing. As a function of $`y`$ it has period $`e`$ and integral $`2\delta`$ per period, giving error at most $`2\delta/T`$ as well.
3. **Step 3 [uses 2].** Before conditioning, majorize $`1_{(j,Q)=1}`$ by

```math
\left(\sum_{d\mid(j,Q),\,d\le K}\mu(d)\right)^2,\qquad K=\max(1,\lfloor W^{1/3}\rfloor).
```

The error in Step 2 sums to $`O(\delta K^2/W)`$. In the main term the unrestricted square gives $`\varphi(Q)/Q`$ after dividing by $`2\delta`$. The omitted terms have total absolute value at most

```math
\sum_{e\mid Q,\ e>K,\ e\text{ squarefree}}\frac{3^{\omega(e)}}e
  \le K^{-1/2}\prod_{p\mid Q}(1+3/\sqrt p)
```

by grouping the two divisors by their lcm $`e`$. Divide by $`\varphi(Q)/Q`$ to get Step 2. Also $`\sum_{q\le n}F(q)^2\ll n`$ by expanding the product with local factors $`1+O(p^{-1/2})`$ and using $`\#\{q\le n:d\mid q\}\le n/d`$.
4. **Step 4 [uses 1–3].** For fixed $`\varepsilon>0`$, take $`\varepsilon n\le q\le n`$, $`Q=q/(a,q)`$ and $`W=Q\max(b\delta,aA)`$ with $`A>0`$ and parameters independent of $`q`$ except $`Q,W`$. Whenever $`U=n\max(b\delta,aA)\to\infty`$,

```math
\frac1n\sum_{q}1_{\{W\ge1/2\}} F(q) W^{-1/6}=o(1),
```

interpreting the estimate as uniform over $`1\le a\le n^D`$. For $`1/2\le W\le H`$ with fixed $`H`$, the gcd is in $`[\varepsilon U/H,2U]`$; apply Step 1 and Cauchy–Schwarz. Above $`H`$ use Step 3 and then let $`H`$ grow.
