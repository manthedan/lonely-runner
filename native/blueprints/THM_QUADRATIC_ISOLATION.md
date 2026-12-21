# [THM_QUADRATIC_ISOLATION](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [statement]. Write $`p_n(V)`$ for the measure of times with $`\|vt\|>1/n`$ for every speed. Here $`\log^*n`$ counts natural logarithms until the value is at most one. Let $`n\to\infty`$, let $`g\ge1`$ be any integer, and let $`V`$ consist of distinct positive integers of arbitrary height. Write $`r=|g[1,n-1]\setminus V|`$ and $`s=r-\log^* n`$. Uniformly,

```math
s\to\infty,\qquad r=o(n),\qquad |V|\le n+o(s)
  \quad\Longrightarrow\quad p_n(V)\gg(s/n)^2. \tag{1}
```

Equivalently there are absolute $`c,\alpha,\xi>0`$ and $`A`$ such that for all large $`n`$ the bound $`p_n\ge c(s/n)^2`$ holds for $`r\le\alpha n,\ s\ge A,\ |V|\le n+\xi s`$. Failure gives a diagonal sequence by taking $`c,\alpha,\xi\to0`$ and $`A\to\infty`$.

Step 2 [full strips]. Suppose $`p_n=o((s/n)^2)`$. Use template speeds $`V/g`$, with $`\ell\le r+o(s)`$ insertions. For a missing $`q=n-d`$ define

```math
L_q=\frac1g\sum_{0\le U<gq,\ (U,q)=1}
\int_0^1 1_{\{\text{all speeds clear strictly at }(U+x/n)/(gq)\}}\,dx.
```

Each strip runs to the right of a distinct rational center. On the circle before taking the $`g`$ lifts, reduced fraction separation $`1/(qq')`$ exceeds the strip length $`1/(qn)`$. Thus

```math
\sum_q n L_q/q\le n^2p_n=o(s^2).
```

Outside $`o(s)`$ holes we have $`nL_q/q=o(s)`$ uniformly.

Step 3 [inverse tests, uses bounded-height/replacement §§1–3]. For $`F\in[d,n)`$ coprime to $`q`$ take the $`g`$ lifts with $`UF\equiv-1\bmod q`$. These residues are distinct for distinct $`F`$. If $`xF<d`$ and $`x>1/2`$ whenever $`q<n/2`$, all retained speeds clear strictly. An insertion $`w=a/b`$ in lowest terms can block only with

```math
aU\equiv-e\bmod bq,\qquad |wx-ne/b|\le q.
```

Over all tested residues the normalized length blocked with $`e\ne0`$ in $`0<x<C\le1`$ is at most $`6qC/n`$ per insertion by [Replacement §2](../../archive/legacy/bounded-height/replacement.md#2-a-bound-for-nonzero-residues).

Step 4 [zero residues]. Pair $`q`$ to the least $`k\ge2`$ with $`kq`$ inserted and $`kd<n/2`$, if any. This is injective since $`kn-n/2<kq<kn`$. If $`u`$ holes are unpaired there are at most $`u+o(s)`$ nonintegral insertions. Use only $`x>d/(2n)`$. For $`b>1`$, $`e=0`$ requires $`a=lq,\ ld<2bn,\ b\mid U`$. Let $`H_q`$ sum $`1/b`$ over these potential insertions without requiring $`b\mid U`$. Then $`\sum H_q\le2u+o(s)`$ since $`0<ln-a<2bn`$ gives at most $`2b`$ choices. A fraction at least $`\exp(-2H_q)`$ of lifts for each $`F`$ avoid them by [Replacement §3](../../archive/legacy/bounded-height/replacement.md#3-zero-residues-and-the-uniformity-in-the-dilation). For $`b=1`$ a zero obstruction requires $`w=lq,\ lx\le1`$. Thus on tests excluding integral zero obstructions, with total $`x`$-length $`M`$ summed over $`F`$ and at most $`R`$ possible interfering insertions,

```math
e^{-2H_q}M\le L_q+6R q C/n. \tag{2}
```

Step 5 [unpaired costs]. Restrict to unpaired holes with $`H_q\le4`$ satisfying Step 2. Write $`b_*(q)=q/\varphi(q)`$. If $`q\le n/3`$, take all allowed $`F`$, $`1/2<x<2/3`$, so (2) with $`R=\ell,C=1`$ gives $`n/b_*(q)\ll r`$. Otherwise put $`Y=\max(2d,n/2)`$, take $`F\in[d,3Y/4)`$ and $`d/Y<x<4d/(3Y)`$. These tests satisfy Step 3 and avoid integral zero obstructions since $`ld\ge Y`$. The interval for $`F`$ has length at least $`n/8`$, so its coprime count is $`\gg n/b_*(q)`$ by inclusion-exclusion with error $`2^{\omega(q)}=n^{o(1)}`$ in upper bound. Thus

```math
d/b_*(q)\ll o(s)+rd/n. \tag{3}
```

Step 6 [uses 5, LEM_PREFIX_SIEVE Step 4]. For $`d\ge n^{3/10}`$ these estimates imply $`d\ll r b_*(q)`$, so existence requires $`r\gg n^{3/10}/\sqrt{\log n}`$ and $`s\sim r`$. For fixed $`K`$, the number here with $`b_*(q)>K`$ is $`O(r/K)+o(r)`$. Indeed on $`2^j K<b_*\le2^{j+1}K`$ use the second moment on the terminal interval of length $`O(r2^j K)`$. For $`b_*\le K`$ the small-$`q`$ case is impossible and (3) implies $`d=o(r)`$. Let $`K\to\infty`$.

Step 7 [harmonic exposure]. For $`d<n^{3/10}`$ in Step 5 use instead $`n^{2/5}<F<n^{9/10}`$ and $`d/(3F)<x<d/(2F)`$. No inserted integral $`lq`$ can obstruct at zero since $`ld\ge n/2`$. On each dyadic subinterval the coprime count is $`\gg`$ its length divided by $`b_*(q)`$ by the same inclusion-exclusion. Hence $`M\gg d\log n/b_*(q)`$ in (2) with $`C=1`$, giving $`d\ll r/\sqrt{\log n}=o(s)`$. The last relation also holds if $`s\ll\log^* n`$. Steps 5–7 leave $`u\le u/2+o(s)`$ by Step 4, so $`u=o(s)`$.

Step 8 [ordered prefixes]. Keep the $`m=r-o(s)`$ paired holes with $`H_q\le1`$ satisfying Step 2. Order by increasing $`d_j`$, with $`q_j=n-d_j`$ and multiplier $`k_j`$. On tests with $`F<n/2,\ xF<d_j`$, a later paired insertion $`k'(n-d')`$ cannot interfere. Indeed $`e\ge0`$ and the congruence requires $`q_j\mid eF+k'(d'-d_j)`$, whereas

```math
0< eF+k'(d'-d_j)< q_j(k'd'+F)/n <q_j.
```

Thus at any index $`i\ge s/4`$ the first $`i`$ holes may use $`R\le i+o(s)`$ in (2).

Step 9 [short prefixes, uses LEM_PREFIX_SIEVE]. We claim $`d_i>\exp((\log i)^4)`$ for every $`i\ge s/4`$. Suppose otherwise along a subsequence. Fix a large integer $`K`$. For $`j\le i`$ with $`d_j\ge i/K`$, put $`a=\min(k_j,K)`$ and take $`F\in(d_j,3ad_j/4),\ 1/a<x<4/(3a)`$. Step 3 applies, $`F<n/2`$, and minimality of $`k_j`$ rules out integral zero obstructions. With the truncated $`b(q)`$ of the sieve, except for $`o_K(i)`$ holes, (2) gives

```math
a d_j\le A i b(q_j)
```

for an absolute $`A`$, since $`aL_{q_j}=o_K(i)`$. By the same dyadic second-moment calculation as Step 6 on intervals of length $`O(i2^jK)`$, the count with $`b>K`$ is $`O(i/K)+o_K(i)`$. With $`a=K`$ instead use the intervals of length $`O(i2^j/K)`$ for $`2^j\le b<2^{j+1}`$, giving the same count bound. Thus all but $`O(i/K)+o_K(i)`$ insertions in the prefix satisfy $`k_j\le K,\ k_j d_j\le A K i`$.

Step 10 [final sieve]. First fix $`K=B`$ large enough that among $`d_j\ge i/2`$ one can choose a hole with $`b(q_j)\le B,\ d_j\ll_B i`$. For any larger fixed $`K`$ choose it outside the additional $`o_K(i)`$ exceptions in the sieve. Take $`d_j<F<5d_j/4`$, coprime to $`q_j`$ and all primes at most $`K`$, and $`2/3<x<3/4`$. This gives $`M\gg_B i/\sqrt K`$ by the sieve, bounding the prime product below by including 2 and every odd integer up to $`K`$. A regular prefix insertion $`k'(n-d')`$ from Step 9 would require $`e>0`$ since $`k'\ge2`$ and $`k'd'=O_K(i)=o(n)`$. Then $`e=O(K)`$ and $`eF\equiv k'(d_j-d')\bmod q_j`$ is equality since both sides are $`O_K(i)`$. This forces $`0<e<k'`$ and $`k'\mid e`$, impossible. Hence $`R=O(i/K)+o_K(i)`$ in (2), a contradiction for large fixed $`K`$. This proves Step 9.

Step 11 [uses LEM_SHELL_TOWER]. At each retained index $`i\ge s/4`$ apply the same final strip without the extra coprimality conditions. Step 8 gives only $`O(i)`$ choices of $`F`$ coprime to $`q_i`$. The shell lemma therefore applies to each successive pair, giving $`m\le\lceil s/4\rceil+\log^* n`$. This contradicts $`m=r-o(s)`$ and proves (1).

Step 12 [checks]. The shared exact oracle supplies the global miss measures. The oracle function grid_prefixes checks 10,591 chart positions, 315,222 retained inequalities, 123,072 later exclusions and 4,158 zero charges. grid_mass checks 81 sets with 38,232 strip cells, including 10,370 certified strict cells, and 94 upper examples in the next card.
