# A finite reduction from sparse multiples

[THM_EFFECTIVE_INCIDENCE](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [THM_EFFECTIVE_GRID, OBJ_WEIGHTED_PRIME_INCIDENCE].** For integers $`H\ge1`$ and $`G\ge10^8 H^2 T`$, put

```math
L=10^5 H^2,\quad T=H\,64^L,\quad
A=e^{n/G},\qquad \delta=1/n+e^{-n/100}.
```

Take $`n\ge n_*(G)`$ from [Effective Grid](THM_EFFECTIVE_GRID.md). Let $`V`$ consist of $`n`$ distinct positive integers. If $`\Pr_t(\min_{v\in V}\|vt\|>\delta)<e^{-200n}`$, take the integer grid step $`g`$ given there. Write $`v/g=a_v/b_v`$ in lowest terms. For each $`1\le h\le H`$ set

```math
S_g(hp)=\sum_{\substack{v\in V,\ a_v\le n^4 A\\hp\mid a_v}}1/b_v,\qquad
X_i=\left\lfloor n/(8h\,64^i)\right\rfloor,\quad 0\le i<L.
```

For at least $`L/2`$ indices $`i`$ we claim

```math
\sum_{\substack{X_i/16<p\le X_i\\p\ {\mathrm{prime}},\ S_g(hp)\ge1/1000}}
\log p\ \ge X_i/8. \tag{1}
```

The same grid works for every $`h`$. This is an effective version of the [Prime Fibers](THM_PRIME_FIBERS.md) argument at a fixed set of scales and with a larger allowed numerator.

**Step 2 [1].** We have $`X_i\ge n/T`$, and successive bands are separated by a factor at least four. In each band the sum of $`\log p`$ is at least $`X_i/4`$. Indeed for $`X=X_i`$ the log of the lcm through $`X`$ is at least $`(X-1)\log 2`$ and that through $`\lfloor X/16\rfloor`$ at most $`(X/8)\log 4`$, by the binomial estimates in [Completion](THM_COPRIME_COMPLETION.md) Steps 5–6. Higher prime powers together cost at most $`\sqrt X\log X`$.

For fixed $`h`$ suppose (1) fails on at least $`L/2`$ bands. In each failing band choose $`p_i`$ with $`S_g(hp_i)<1/1000`$ and

```math
\#\{v:a_v\le n^4A,\ p_i\mid a_v\}\le 16nT/G.
```

Indeed weight the eligible primes by $`\log p`$. Each numerator counted contributes total weight at most $`\log(n^4 A)\le2n/G`$ and the denominator is at least $`X_i/8`$.

**Step 3 [2].** Choose a failing index uniformly, put $`p=p_i,\ q=hp`$, and take

```math
t=(k+\ell/q+x)/g,\qquad k\bmod g,\quad \ell\in(\mathbb Z/q)^\times,\quad
x\in[0,\tau],\quad\tau=1/(n^2 A)
```

independently uniform. This law has density at most $`1/\tau`$ modulo one. For a speed with ratio $`a/b`$, put $`Q=q/\gcd(q,a),\ N=bQ,\ D=a\tau Q,\ W=\max(D,N\delta)`$. Its phase has law

```math
(j+y)/N\bmod1,\qquad 0\le j<N,\quad\gcd(j,Q)=1,\quad y\in[0,D],
```

independently uniform. Indeed $`\ell`$ gives uniform units modulo $`Q`$ after multiplication by $`a/\gcd(q,a)`$, and $`k`$ gives the $`b`$ lifts since $`b\mid g`$ and $`(a,b)=1`$.

**Step 4 [3].** If $`Q>1`$ and $`W<1/2`$ the hit probability $`P`$ is zero. In particular the core $`V\cap g[1,\lfloor A\rfloor]`$ never hits. Here $`Q=1`$ would contradict $`S_g(q)<1/1000`$ since $`b=1`$. In general

```math
|P-2\delta|\le2\delta\cdot4h^2/W.
```

For each divisor $`d\mid Q`$ first use unrestricted uniform $`j`$ and count hits with $`d\mid j`$. This joint probability differs from $`2\delta/d`$ by at most $`\min(1/N,2\delta/D)`$. The first bound counts grid points. For the second, the joint probability at fixed $`y`$ has period $`d`$ in $`y`$ and integral $`2\delta`$ per period, so the remainder contributes discrepancy at most $`2\delta`$ before averaging. Apply inclusion-exclusion and divide by $`\varphi(Q)/Q\ge1/(2h)`$, using at most $`2h`$ divisors because $`Q\mid hp`$. For $`Q=1`$ also retain the bound $`P\le2\delta+1/b`$.

**Step 5 [2–4].** On the at most $`0.49n`$ noncore rows allocate the baseline $`2\delta`$ each.
* If $`a>n^4 A`$ then $`W>n^2`$. The extra cost is $`\le 2\delta\cdot 4H^2/n^2`$ per row.
* At each chosen prime, for $`a\le n^4A`$ with $`p\mid a`$, the $`Q=1`$ extra costs sum to at most $`1/1000`$. For $`Q>1`$ only $`W\ge1/2`$ needs an extra cost, at most $`2\delta\cdot8H^2`$ per row on at most $`16nT/G`$ rows.
* For each remaining row on indices with $`p\nmid a`$, we have $`Q=p h/(h,a)`$ and $`W`$ is a fixed factor times $`p`$. Among those indices where $`W\ge1/2`$, the sum of $`1/W`$ is at most four by geometric decay. The average extra cost, counting zero for the other indices in this item, is $`\le2\delta\cdot 32H^2/L`$ per row.

The resulting union bound is

```math
.49n(2\delta)(1+4H^2/n^2+32H^2/L)
  +1/1000+(2\delta)8H^2\cdot16nT/G <.99.
```

Thus ordinary clearance above $`\delta`$ has probability at least $`\tau/100>e^{-200n}`$. This contradicts Step 1 and proves (1).

**Step 6 [1–5].** In particular for every $`h\le H`$,

```math
\sum_{\substack{v\in V,\ a_v\le n^4 A\\ h\mid a_v}}
  \frac1{b_v}\sum_{\substack{p\ {\mathrm{prime}}\\n/(16T)<p\le n/(8h)\\p\mid a_v}}\log p
\ \ge\ \frac{n}{8000T}.
```

Use any one band in (1). Since $`a_v\mid v`$ and $`\log a_v\le 2n/G`$ in this sum, at least $`G/(16000T)`$ speeds are divisible by $`h`$ and have a prime factor greater than $`n/(16T)`$. No limit on other gcds or on the heights of uncharged labels was used.

**Step 7 [6, OBJ_SPARSE_MULTIPLES].** Fix integers $`H,B\ge1`$, $`M\ge0`$. Consider the class where for some $`1\le h\le H`$ at most $`M`$ speeds are divisible by $`h`$ **and** have any prime divisor exceeding $`B`$. This permits unboundedly many $`h`$-multiples with all prime factors $`\le B`$, and unbounded heights and gcds on all other rows. Take

```math
G=10^8 H^2 T(M+1),\qquad N=\max\{n_*(G),16TB\}.
```

For every member with $`n\ge N`$ the probability of clearance above $`\delta`$ is at least $`e^{-200n}`$. Indeed in Step 6 every positive term must come from one of those $`M`$ speeds, costing at most $`2n/G`$ each. For instance if removing at most $`m`$ arbitrary speeds leaves all pair gcds at most $`D`$, use $`H=D+1,\ B=1,\ M=m+1`$ since at most one remaining speed is divisible by $`D+1`$.

**Step 8 [7, THM_NEAR_BRANCHES].** There is a terminating exact decision procedure for LRC in this class or any decidable subclass closed under deletion and division of the list by any common divisor. The class of Step 7 itself has both closures. A counterexample of smallest cardinality $`n`$ could be taken primitive and satisfies $`2\le n<N`$. Apply [Near Branches](THM_NEAR_BRANCHES.md) Steps 2–3 at $`\alpha=1/(n+1)`$ to obtain a sublist of clearance $`\le\alpha`$ and height after dividing by its gcd at most

```math
(2^n (n+1))^{2^{n-1}-1}.
```

For $`n=2,3`$ the same steps apply, since $`\alpha<1/n`$ excludes all root equality cases and a one-speed list has clearance $`1/2`$. If the sublist were proper it would be a smaller strict counterexample. Thus the original primitive speeds are within this bound. Enumerate the indicated finite ranges and test clearance by rational breakpoints. This gives a finite reduction, without asserting feasibility or passing those outstanding sizes.


**Step 9 [checks].** The [shared oracle](../oracle.py) tests the unit fibers and their exact discrepancies in `verify_prime_fibers_exact`. The supplementary `verify_effective_incidence` tests 1,950 prime bands, 464 discrepancy multipliers, 600 reciprocal-scale sums and 1,260 hereditary systems.
