# THM_ADELIC_TILT

[THM_ADELIC_TILT](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses THM_ADELIC_ORDERS].** Use the notation and assumptions of Orders, strengthening the miss bound to $`p(\theta/n)=o(n^{1-C}/\log n)`$, and assume

```math
\limsup_n 2\theta|V\setminus V_*|/n<1.
```

There exists $`g\mid g_*`$ with $`g_*/g=n^{o(1)}`$ such that **all but $`o(n)`$ integers $`q\le n/\theta`$** satisfy

```math
\exists v\in V,\qquad gq\mid v,\qquad v/g\le n^{C+2}.
```

The original order statistic allowed many different denominator branches. This conclusion uses a single ordinary grid.
2. **Step 2 [uses 1, LEM_ADELIC_SIEVE Step 3].** In Orders Step 2 use $`Z`$ slowly enough for $`n^{C-1}Z(\log n)p(\theta/n)=o(1)`$. In Step 3 condition $`qk+\ell`$ to be prime to every prime $`\le n`$ dividing $`g`$. This costs $`O(\log n)`$ in density by the Euler product bound of Sieve, so average miss still tends to zero. The variable $`qk+\ell\bmod gq`$ is now uniform subject to avoiding primes dividing $`q`$ and these extra primes. Modulo $`L=bQ`$ the variable

```math
j=\frac{a}{(a,q)}(qk+\ell)\pmod L
```

is uniform subject to avoiding primes dividing $`Q`$ or dividing $`b`$ and $`\le n`$. Indeed $`L\mid gq`$, the multiplier is a unit modulo $`L`$, and $`p\mid b,\ p\mid q`$ implies $`p\mid Q`$. Use CRT. Thus if $`W<1/2`$, a hit requires $`j=0`$, so $`Q=1`$ and $`b=1`$ since $`b<n`$. These imply the desired divisibility with $`a\le1/(2A)\le n^{C+2}`$.
3. **Step 3 [uses 2, LEM_ADELIC_ANNULI].** For $`W\ge1/2`$ the square argument of Annuli Steps 2–3 uses only divisors of $`L`$. Apply it with this enlarged set of forbidden primes. The probability is at most

```math
2\delta\left(1+O\left(F(q)
\min\{b/\varphi(b),F(b)W^{-1/6}\}\right)\right).
```

For the first term in the minimum use the unrestricted $`e=1`$ discrepancy in Annuli Step 2, then divide by the allowed proportion. Before increasing $`q/\varphi(q)`$ to $`F(q)`$ this gives relative cost $`O((q/\varphi(q))(b/\varphi(b)))`$. Also

```math
F(b)\le\exp(O(\sqrt{\log(2b)})),\qquad b/\varphi(b)\ll\log\log(3b).
```

For the first estimate split the sum of $`p^{-1/2}`$ at $`\log(2b)`$, using at most $`O(\log(2b))`$ primes above it. For the second use Sieve.
4. **Step 4 [uses 3, LEM_ADELIC_ANNULI Step 1].** For $`b\to\infty`$ the positive error in Step 3 averaged over $`\varepsilon n\le q\le(1/\theta-\varepsilon)n`$ is uniformly $`o(\delta)`$. Above $`W\ge\exp((\log b)^{3/4})`$ this follows by the second bound and the bounded average of $`F(q)`$. This always suffices if $`b>n^2`$ or $`a>n^{C+2}`$ since respectively $`W\ge b/n`$ or $`W\ge n/Z`$ with $`b\le n^2`$. In the remaining range $`1/2\le W<\exp((\log b)^{3/4})`$, the gcd lies in

```math
[\varepsilon U\exp(-(\log b)^{3/4}),2U],\qquad U=n\max(b\delta,aA)\ge b.
```

By Annuli Step 1 and Sieve Step 2 over $`O((\log b)^{3/4})`$ dyadic intervals above $`\sqrt b`$, the proportion is $`O((\log b)^{-1/4})+n^{-1+o(1)}`$. Apply Cauchy–Schwarz using the second moment of $`F(q)`$ and the first bound of Step 3.
5. **Step 5 [uses 2–4].** The exceptional speeds $`1<b\le B`$ of Orders Step 2 are $`O(n\log B/B)`$, hence their summed probabilities on $`W\ge1/2`$ average to $`o(1)`$ by Step 3. Above $`B`$ use Step 4. At $`b=1`$ all estimates of Orders Steps 4–6 apply unchanged. In particular a core hit forces $`Q=1`$ and gives the desired order. On orders failing Step 1, all remaining hit probabilities sum to at most $`2\delta|V\setminus V_*|`$ plus errors of vanishing mean. Step 2 and the strict gap in Step 1 prove the claim after exhausting the interval.
6. **Step 6 [uses 2–3].** If $`p(\theta/n)=o(n^{-C-2})`$, also the **original** step $`g_*`$ has the following property. Uniformly for integers $`h\le n`$, all but $`o(\log n)`$ weight among

```math
p\ \text{prime},\quad e^{\sqrt{\log n}}\le p\le n/(4\theta h),
  \qquad\text{weight }(\log p)/p,
```

satisfy $`g_* hp\mid v`$ for some $`v\in V`$ with $`v/g_*\le n^{C+2}`$. In particular every $`h\le n^{1-\nu}`$ has at least $`(n/h)n^{-o(1)}`$ such multiples of $`g_*h`$, for each fixed $`\nu>0`$. The same conclusions hold at the step $`g`$ in Step 1.
7. **Step 7 [uses 6].** Apply the conditioned sampling with $`q=hp`$, $`A=n^{-C-3/2}`$, and either step, using its own reduced fractions $`a/b`$. The sampled miss is uniformly $`o(1)`$ since the unconditioned density is at most $`1/A`$ even for a single $`q`$ and the additional cost is $`O(\log n)`$. The core has $`a\le n^{C+o(1)}`$, $`b=1`$. Thus it cannot hit on any failing $`p`$, since then $`Q>1`$ and $`T+bQ\delta<1`$. If $`W<1/2`$ a hit would again give the required divisibility.
8. **Step 8 [uses 7,3].** Write $`L_0=\log n`$. On $`W\ge\exp(L_0^{3/4})`$ the relative errors in Step 3 are $`o(1)`$ uniformly, using $`F(q)\le\exp(O(\sqrt{L_0}))`$ and treating $`b>n^2`$ separately as before. This includes all $`a>n^{C+2}`$. In the range $`1/2\le W<\exp(L_0^{3/4})`$ the relative cost is $`O((\log L_0)^2)`$ by the unrestricted $`e=1`$ estimate in Step 3, using $`b\le n^2`$. For a given speed the primes dividing $`a\le n^{C+2}`$ carry weight at most $`\log(a)e^{-\sqrt{L_0}}`$. Otherwise

```math
W=p\frac{h}{(a,h)}\max(b\delta,aA),
```

so the relevant primes lie in an interval of logarithmic width $`O(L_0^{3/4})`$. They have total weight $`O(1+L_0^{3/4})`$ by $`\sum_{p\le X}(\log p)/p=\log X+O(1)`$, obtained by counting prime powers in $`\lfloor X\rfloor!`$ and using the binomial prime bound for the floor errors. Thus the error per speed has total weight $`o(\delta\log n)`$. Sum and use the strict gap from Step 1 to prove Step 6. For the multiplicity consequence retain primes above $`(n/h)n^{-\epsilon}`$ for arbitrarily small fixed $`0<\epsilon<\nu`$; they have surviving weight $`\gg\epsilon\log n`$, and a polynomial $`a`$ supports only $`O_{\nu,\epsilon,C}(1)`$ of them.
9. **Step 9 [uses 1,6, THM_POLYNOMIAL_HEIGHT_MAJORITY, INPUT_FIXED_HEIGHT].** Thus there are absolute $`C\ge1,\eta>0`$ such that if $`|V|\le n`$, $`1\le\theta\le1+\eta`$ is fixed and $`p(\theta/n)=o(n^{-C-2})`$, Steps 1 and 6 hold at arbitrary original heights, with $`|V_*|>.51 n`$. Indeed take $`C`$ and $`c`$ from [Polynomial Height, Theorem 1](../../archive/legacy/polynomial-height/README.md#results) at tolerance $`1/2`$, increasing $`C`$ to at least one. Choose $`\eta\le\min(c/4,1/200)`$ so $`p(1/n)\le p(\theta/n)+2\eta<c`$. Take $`g_*`$ equal to the gcd of the resulting majority. If $`\theta=1`$, the same sublist $`V\cap g[n^{C+2}]`$ giving both conclusions at $`g`$ can be taken to have miss tending to zero. Use [Fixed Height, Theorem 2](../../archive/legacy/fixed-height/README.md) with the majority $`V_*`$, factor $`n`$ and divisor $`D_n(g_*)`$. In Orders Step 2 take $`Z=R`$ and $`D=D_n(g_*)\le Z^{1/8}`$ eventually by that theorem's logarithmic bound. The sublist includes its almost cover, since $`g\mid g_*/D`$, $`g_*/g\le Z^{1/4}\le n`$ and every retained speed there is at most $`n\max V_*`$.
