# THM_SMOOTH_SPECTRUM

[THM_SMOOTH_SPECTRUM](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_SMOOTH_SPECTRUM]. Use [Rough Transfer](THM_ROUGH_TRANSFER.md) Step 1 except **do not assume minimality**, and its test $`F`$ and subpower $`C\ge1`$. Thus

```math
V\subset[Nh/2,Nh],\quad Y=Nh,\quad W=AM,\quad
N^\epsilon\le M,A,\quad M^2,hW\le N^{1-\epsilon},\quad
T=N/M,\quad \sigma=M/(NA^2).
```

Write $`P^+(m)`$ for the largest prime divisor of $`m`$, with $`P^+(1)=1`$.

Step 2 [uses Step 1]. Suppose no sample occurs at any strictly smaller $`[W']`$ with the **same** excess exponent $`[A]`$, allowing subsequences, as in [Divisor Flow](THM_DIVISOR_FLOW.md) Step 17. For some constants $`\theta,c>0`$,

```math
\int_E \sum_{\substack{1\le m\le C W\\ P^+(m)\le N^\theta}}
|F(mt)|\,dt
  \le \sigma A N^{-c}. \tag{1}
```

Consequently even without the smaller-width exclusion, saturation $`\gtrsim\sigma`$ at level $`\gtrsim A`$ on multipliers with $`P^+(m)\lesssim1`$ forces a strictly smaller $`[W']`$. The tests may use any subfamily of the allowed multipliers, even chosen depending on $`t`$.

Step 3 [uses THM_LIFT_TAIL, Step 2]. If (1) fails, take a diagonal with $`\theta,c\downarrow0`$ slowly. The cardinality bound, frequency range and pointwise upper bound for $`|F|`$ are polynomial with fixed exponents. Split above $`N^{-2}`$ into dyadic bands of $`|F|`$, discarding the smaller terms at negligible cost. Thus a common dyadic number of contributing multipliers in one amplitude band gives an integrated contribution $`\gtrsim\sigma A`$. Taking the lower endpoint $`L`$ of the count band and keeping that many terms, write the amplitude band as $`[H/L,2H/L)`$. Necessarily $`L\gtrsim H\gtrsim A`$ and the retained set has measure $`\gtrsim\sigma A/H`$. Here we use that the contributing list per time is dyadically sortable, the number of bands is subpower, and $`|E|\lesssim\sigma`$ by the raw tail. All prime factors in all chosen lists are $`\le D\lesssim1`$ with $`D\ge2`$.

Step 4 [uses Step 3]. At each time write the $`L`$ multipliers as strings of their prime factors in nondecreasing order, then pad each string by ones to a common length $`k=O(\log N)`$. Let $`a=\min(H,L)\asymp_*H`$. Each leaf has a first prefix containing at most $`L/a`$ leaves. Each of the $`k`$ possible parent depths has at most $`a`$ parents with more than $`L/a`$ leaves, each parent with at most $`D`$ children. Thus at most $`kaD`$ first prefixes are used. Keep those containing at least $`L/(2kaD)`$ leaves. They retain at least half of all leaves and number at least $`a/2`$. Their products $`d`$ are distinct: the primes are recoverable from the product, and prefixes differing only by padding are comparable so cannot both be first.

Step 5 [uses Step 4]. For $`\gtrsim\sigma A/H`$ times keep $`\gtrsim H`$ such $`d`$ in a common dyadic interval $`[P,2P)`$, $`A\lesssim H\lesssim P\lesssim W`$. For each,

```math
\sum_{1\le b\le C W/P} |F(bdt)| \gtrsim1,
```

by writing the corresponding leaves as $`m=db`$ with distinct $`b`$. Thus these pairs give $`\gtrsim\sigma A`$ integrated marks.

Step 6 [uses THM_TERMINAL_FLOW, THM_ROUGH_TRANSFER Step 6, Step 5]. The common target for $`dt`$ has measure $`\lesssim W/(PN)`$. Indeed at each target keep a dyadic $`J_0`$ for $`b`$ and $`L_0`$ for the reciprocal threshold with $`\gtrsim L_0`$ terms at level $`\gtrsim1/L_0`$, $`1\lesssim L_0\lesssim J_0\lesssim W/P\lesssim M`$. Rough Transfer Step 6 gives measure $`\lesssim J_0/N`$ per choice. Summing these bounds proves the assertion. Apply Terminal Flow with $`A'=1`$. If $`P/A`$ grows by a power along any subsequence, it gives a strictly smaller width exponent at the same excess exponent.

Step 7 [uses THM_ROUGH_TRANSFER Steps 1–2, Steps 5–6]. Otherwise $`P\asymp_* A`$. The contributing $`b`$ in Step 5 all have $`P^+(b)\le D=N^{o(1)}`$. They are not exceptional in Rough Transfer since an exceptional $`b`$ would have a prime factor $`\ge M N^{-2\delta}`$ with $`\delta<\epsilon/10`$. Use a common larger subpower allowance for the ranges of $`d,b`$ and apply that theorem with $`r=d`$. This contradicts the integrated mark count.

Step 8 [uses Steps 1–7]. One version for signed harmonic tests follows without smoothness or shape restrictions on the multiplier coefficients. Fix a bounded number of lists $`B_i`$ as in Rough Transfer Step 2 and subpower coefficients $`c_{i,w}`$. If

```math
G_i(t)=\frac1N\sum_{w\in B_i} c_{i,w}
\sum_{\substack{1\le |m|\le C W\\P^+(|m|)\le N^\theta}}
a_{i,m}(t)e^{2\pi i mwt},
  \qquad |a_{i,m}(t)|\lesssim1,
```

then one has $`\int_E\max_i |G_i|\le\sigma A N^{-c'}`$, with common $`\theta,c'>0`$, assuming the same smaller-width exclusion. Use the two signs in (1) and decrease $`c'`$ to absorb the subpower bound. For instance one may include two further factors uniformly $`\lesssim A`$ on $`E`$, obtaining a power saving against $`\sigma A^3=W/N`$ for that integral.
