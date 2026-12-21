# THM_ADELIC_RAYS

[THM_ADELIC_RAYS](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_ADELIC_RAYS].** Let $`G=G_n`$ be positive integers, $`|V|\le n`$, $`V\subset\mathbb N`$, $`\theta\ge1`$ fixed, $`p(\theta/n)\to0`$, with no rate or height bound. Suppose for some fixed $`C`$ that

```math
\limsup_n 2\theta |V\setminus D_G(C)|/n<1,\qquad
D_G(C)=\{v\in V:v\le CnG,\ G/(G,v)\le C\}.
```

For **every** $`X_n\to\infty`$ and positive integers $`H_n`$ eventually divisible by each fixed integer, set

```math
g=G/\gcd(G,H_n),\qquad W=\{v\in V:v\le X_n nG,\ g\mid v\}.
```

All but $`o(n)`$ integers $`1\le q\le n/\theta`$ have $`gq\mid v`$ for some $`v\in W`$.
2. **Step 2 [uses 1, THM_ADELIC_ORDERS Steps 2–4].** Use Orders with exponent one and step $`g_*=G`$. Write $`\delta=\theta/n`$. Choose $`Z\to\infty`$ slowly so

```math
Z^3p(\delta)\to0,\quad Z\le\log\log n,\quad
\lfloor Z\rfloor!\mid H_n,\qquad M=\exp(Z^2)\le X_n.
```

Use $`D=\gcd(G,\lceil C\rceil!)`$ in Orders Step 2. Call its adjusted step $`g'`$ so $`G/g'\le Z^{1/4}`$ and $`g\mid g'`$. Write $`v/g'=a/b`$ reduced. Every speed of $`D_G(C)`$ has $`b=1`$, $`a\le CZ^{1/4}n`$, hence $`aAn=o(1)`$ where $`A=n^{-2}Z^{-u}`$.
3. **Step 3 [uses 2, THM_ADELIC_TILT Steps 2–5].** On $`\varepsilon n\le q\le(1/\theta-\varepsilon)n`$ apply the sampling of Orders Step 3 with $`g'`$ in place of the step. Tilt only at primes up to $`M`$ dividing $`g'`$, costing $`O(\log M)=O(Z^2)`$ in density. The average sampled miss still tends to zero by Step 2. For $`Q=q/(a,q)`$ and $`W'=Q\max(aA,b\delta)\ge1/2`$, the proof of Tilt Steps 3–5 still applies. The square estimate works for any subset of forbidden primes of $`b`$ in addition to those of $`Q`$, and both error bounds only increase when using all primes of $`b`$ in the estimates. The case $`b=1`$ is unchanged. Speeds of $`D_G(C)`$ cannot hit here by Orders Step 4 and $`Q=1\Rightarrow W'=o(1)`$ on that core. Thus the summed probabilities at $`W'\ge1/2`$ are at most $`2\delta |V\setminus D_G(C)|`$ plus errors of vanishing mean.
4. **Step 4 [uses 3, LEM_ADELIC_FAN].** A hit at $`W'<1/2`$ requires $`Q=1`$, $`j=0`$ as in Tilt Step 2. It is impossible if $`b`$ has a prime factor at most $`M`$. Otherwise $`j`$ is unrestricted modulo $`b`$, so the hit costs at most

```math
\min(1/b,\delta/(aA))=\min(1/b,\theta Z^u/L),\qquad L=a/n.
```

For $`b=1,\ L\le M`$, the divisibility $`q\mid a`$ gives the conclusion at $`g`$ since $`v=g'a\le X_n nG`$. Discard irregular $`q`$ in Fan with a fixed large cutoff $`B'`$, losing at most $`O(n/B')`$ orders. For $`L\ge\sqrt M`$, summing the cost of this one speed over all remaining eligible orders gives $`O_{\varepsilon,B',\theta}(Z^u/\log M)=o(1)`$ by Fan. For $`L<\sqrt M`$ and $`b>M`$, there are at most $`L/\varepsilon`$ eligible $`q`$ by counting $`a/q`$, hence the sum costs $`o(1)`$ here too. Summing over speeds, the total additional cost averaged over orders vanishes. On each failing regular order, the miss plus the two error terms therefore pay the strict positive gap in Step 1. Let $`B'\to\infty`$, then $`\varepsilon\downarrow0`$.
5. **Step 5 [uses 4, THM_ADELIC_ATLAS Step 3].** In any convergent chart at $`G`$, fix by extraction which integers divide $`G`$ eventually. Let $`\mathcal D`$ be that set of divisors. Then for Haar-a.e. $`y=(s,J)\in(0,1/\theta)\times K`$ the array law satisfies

```math
\pi_y\{\exists r\in\mathbb Q_{>0}:
\operatorname{den}(r)\in\mathcal D,\ b_r=1\}=1.
```

Indeed, for bounded numerator and denominator $`\le m`$ the normalized count of successful $`q`$, testing $`rGq\in V`$, tends to this integral with the same cut. The horizontal labels with finite coordinate in $`K`$ are exactly the integers. Restrict first to $`s>\varepsilon`$, where replacing the chart list by all of $`V`$ does not change the limit by Atlas Step 2. If a positive deficit remained, it would persist for all fixed cuts on some such interval. Take $`H_n=j!`$, $`X_n=j`$ for $`j`$ diverging sufficiently slowly. Each success of Step 1 on the interval gives $`r=v/(Gq)`$ with denominator dividing $`\gcd(G,j!)`$ and numerator at most $`jj!/\varepsilon`$. At every fixed $`j`$ all these denominators have stabilized eventually. Diagonalization contradicts Step 1. Conversely Step 5 on all extracted limits implies Step 1 by retaining a finite cut, since $`\operatorname{den}(r)`$ then divides $`\gcd(G,H_n)`$ and $`r\le X_n`$ eventually.
6. **Step 6 [uses 1,5].** The same ray condition holds in every chart of zero miss at $`[-\theta,\theta]\times K`$: apply Steps 1–5 to its own tight list, whose miss tends to zero by chart convergence and zero boundary intensity. For $`\theta=1`$ under Step 1, $`W`$ also almost covers by [Grid Remainder, Theorem B](../../archive/legacy/grid-remainder/README.md#2-a-finite-family-given-in-advance) with one step. In this case both near-full order support and almost coverage hold on one ordinary grid of length at most $`nT_n`$ for any prescribed $`T_n\to\infty`$, by taking $`X_n H_n\le T_n`$.
7. **Step 7 [uses 6, INPUT_GRID_BESSEL, THM_POLYNOMIAL_HEIGHT_MAJORITY].** In particular such a grid exists whenever $`\theta=1,\ p(1/n)\to0,\ \limsup k_{\mathrm{eff}}(V)/n\le.752`$. Indeed some fixed $`C`$ supplies steps $`G`$ with $`\left|V\cap G[Cn]\right|>.51n`$ eventually. Otherwise pass to a subsequence where this fails for a diverging $`C`$. By [Grid Bessel §1](../../archive/legacy/grid-bessel/README.md#1-result) some sublist on such a grid almost covers, contradicting [Polynomial Height, Theorem 1](../../archive/legacy/polynomial-height/README.md#results).
