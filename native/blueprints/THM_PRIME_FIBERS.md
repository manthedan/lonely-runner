# THM_PRIME_FIBERS

[THM_PRIME_FIBERS](../claims.jsonl) · AI-assisted proof for independent review.

A shortage of multiples of even one fixed integer forces a polynomial measure of good times. In particular this implies [coprime clearance](THM_COPRIME_SHELLS.md) by taking $`h=2`$. All logarithms here are natural. Write $`\|x\|`$ for distance to the nearest integer, $`t`$ uniform modulo one and $`p_n(V)=\Pr(\min_{v\in V}\|vt\|>1/n)`$.

**Step 1 [uses THM_POLYNOMIAL_HEIGHT_MAJORITY, OBJ_PRIME_FIBERS].** Let $`n`$ be sufficiently large and $`V`$ consist of $`n`$ distinct positive integer speeds. Write $`\delta=(1+\eta)/n`$ with $`0<\eta\le\min(c/4,1/200)`$, where $`c,C`$ come from [Polynomial Height, Theorem 1](../../archive/legacy/polynomial-height/README.md#results) at tolerance $`1/2`$, enlarging $`C`$ to at least 1. Assume

```math
\Pr_t(\min_{v\in V}\|vt\|>\delta)< n^{-C-3}.
```

Then $`p_n(V)<c`$ by the union bound on the added arcs. Some $`g\in\mathbb N`$ has more than $`51n/100`$ core speeds $`v`$ with $`v/g`$ integral and $`\le n^C`$. For all speeds write $`v/g=a/b`$ in lowest terms. Put $`S_g(d)=\sum_{a\le n^{C+4},\,d\mid a}1/b`$, summing over speeds. We will prove, simultaneously at all integers $`h\ge1`$ with $`R=2+\log\log(3h)`$,

```math
\sum_{\substack{p\ \mathrm{prime},\ (\log n)^2\le p\le n/(4h)\\ S_g(hp)<1/1000}}\frac{\log p}p\ll R^3. \tag{1}
```


**Step 2 [elementary estimates].** We have $`\sum_{p\le X}(\log p)/p=\log X+O(1)`$ for $`X\ge2`$. Indeed the central binomial coefficient gives $`\sum_{p\le X}\log p=O(X)`$ by dyadic summation. Taking prime exponents in $`\log(\lfloor X\rfloor!)`$, replacing first floors by $`X/p`$ costs $`O(X)`$ and higher powers contribute $`O(X)`$ by convergence. Also $`\prod_{p\le X}(1-1/p)^{-1}\ll\log X`$. At $`s=1+1/\log X`$ the product with $`p^{-s}`$ is $`\le\sum_{j\ge1}j^{-s}\le1+\log X`$ and the logarithmic change is $`O(\sum_{p\le X}(\log p)/(p\log X))`$. Consequently for any $`Q\mid hp`$, prime $`p`$, the ratio $`1/H=Q/\phi(Q)`$ is $`O(R)`$, splitting factors of $`h`$ at $`X=2+\log h`$ with $`O(1+\log h)`$ factors above it.

**Step 3 [uses 1].** For each prime in (1) put $`q=hp`$, $`A=n^{-C-2}`$ and sample $`t=(k+\ell/q+x)/g`$ modulo one with $`k`$ uniform modulo $`g`$, $`\ell`$ uniform among units modulo $`q`$, and $`x`$ uniform on $`[0,A]`$, independently. Its density is $`\le1/A`$ by averaging the $`g`$ lifts, so a hit occurs with probability at least $`1-1/n`$. For one speed put $`Q=q/(q,a)`$, $`N=bQ`$, $`T=aAQ`$, $`W=\max(T,N\delta)`$, $`H=\phi(Q)/Q`$. Its argument $`vt`$ is distributed as

```math
(j+y)/N,\qquad 0\le j<N,\quad (j,Q)=1,\quad y\in[0,T],
```

with $`j,y`$ independently uniform. Indeed reducing $`\ell`$ to units modulo $`Q`$ and multiplying by $`a/(a,q)`$ permutes those residues after reduction. Then $`k`$ supplies all $`b`$ lifts equally since $`(a,b)=1`$ and $`b\mid g`$. Every core speed has $`Q>1`$ by $`S_g(q)<1/1000`$, and $`W<1/2`$, hence cannot hit.

**Step 4 [uses 2, 3].** Let $`P`$ be this speed's hit probability. For $`e\mid Q`$ let $`B_e`$ be the hit contribution with $`e\mid j`$ for unrestricted uniform $`j`$ modulo $`N`$. We have

```math
|B_e-2\delta/e|\le\min(1/N,2\delta/T)\le2\delta/W.
```

Indeed the translated grid has discrepancy at most one point. Its hit probability has period $`e`$ in $`y`$ and mean $`2\delta/e`$ including the mass $`1/e`$ of the selection. Both the actual integral and the mean contribution on a leftover interval of length at most $`e`$ belong to $`[0,2\delta]`$. In particular $`P=0`$ for $`Q>1`$ and $`W<1/2`$, and $`P\le B_1/H\le6\delta/H`$ for $`W\ge1/2`$.

For even $`r=2\lceil c_1 R\rceil`$ with sufficiently large absolute $`c_1`$, Bonferroni gives

```math
HP\le\sum_{\substack{e\mid Q\\\omega(e)\le r}}\mu(e)B_e
  \le 2\delta (H+H/1000)+2\delta \exp(O(R^2))/W.
```

Indeed $`\sum_{l\mid Q,\ l\ \mathrm{prime}}1/l\le\log(1/H)\ll R`$. The omitted absolutely summed reciprocal terms are at most $`\sum_{j>r}\log(1/H)^j/j!\le H/1000`$ by increasing $`c_1`$. The number of retained squarefree terms is at most $`(1+\omega(Q))^r\le\exp(O(R^2))`$. Thus for $`W\ge\exp(c_2 R^2)`$ with sufficiently large absolute $`c_2`$, $`P\le2\delta(1+1/500)`$.

**Step 5 [uses 2–4].** Sum over the primes in (1) with weights $`(\log p)/p`$, of total mass $`M`$. For every noncore speed,

```math
\sum_p\frac{\log p}p P
  \le 2\delta(1+1/500)M+O(\delta R^3)
  +\sum_{\substack{p\\hp\mid a,\ a\le n^{C+4}}}\frac{\log p}{p b}. \tag{2}
```

For $`a>n^{C+4}`$ use $`T>n^2>\exp(c_2 R^2)`$ for all large $`n`$ in nonempty ranges. For smaller $`a`$, charge the $`Q=1`$ terms to $`2\delta+1/b`$ by Step 4. The terms with $`Q>1`$, $`p\mid a`$ cost $`O(\delta R)`$ in total by the coarse bound, since the prime weights sum to at most $`\log a/(\log n)^2`$. For $`p\nmid a`$ we have $`W=p(h/(h,a))\max(aA,b\delta)`$. Thus $`1/2\le W<\exp(c_2 R^2)`$ restricts $`p`$ to a multiplicative interval of logarithmic width $`O(R^2)`$ and total weight $`O(R^2)`$ by Step 2. This contributes $`O(\delta R^3)`$, proving (2).

**Step 6 [uses 1, 3, 5].** Summing (2) over the fewer than $`49n/100`$ noncore speeds gives

```math
(1-1/n) M\le
  \big( (49/100)\,2(201/200)(501/500)+1/1000\big) M+O(R^3).
```

The coefficient is below $`99/100`$. This proves (1), without any bound on $`g`$.

**Step 7 [uses 1, 2, 6].** Put $`X=n/(4h)`$. For a sufficiently large absolute $`K_0`$, let $`Y=X\exp(-K_0R^3)`$. If $`Y\ge(\log n)^2`$, the primes in $`[Y,X]`$ with $`S_g(hp)\ge1/1000`$ have total weight at least one by Steps 2 and 6. Therefore

```math
1/1000\le\sum_{Y\le p\le X}\frac{\log p}p S_g(hp)
  \le S_g(h)\,(C+4)\log n/Y,
```

since each selected numerator pays at most $`\log a/Y`$. Enlarging the absolute constant to $`K`$, when $`X\ge(\log n)^2\exp(KR^3)`$,

```math
\#\{v:h\mid v\}\ \ge\ S_g(h)\ \ge\
  \frac{n}{h\log n}\exp(-KR^3).
```

This is $`\gg_h n/\log n`$ for every fixed $`h`$, and $`(n/h)n^{-o(1)}`$ uniformly through $`h\le n^{1-\varepsilon}`$ for each $`\varepsilon>0`$. Failure for one $`h`$ gives measure at least $`n^{-C-3}`$ above $`(1+\eta)/n`$. At $`h=2`$ this includes all sufficiently large pairwise coprime sets. The finite grids in Steps 3–4 are exercised by [verify_prime_fibers_exact](../oracle.py).
