# [THM_GRID_EDGE](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [exact strip mass]. Let $`K\ge2`$ and $`Q\subset(Kn/(K+1),n)`$ be integers. In $`[1,n-1]`$ replace each $`q\in Q`$ by $`k_q q`$, where $`2\le k_q\le K`$ are integers and every $`k_q`$ divides every element of $`Q`$. The resulting set $`V`$ has $`n-1`$ speeds and, with $`d_q=n-q`$,

```math
p_n(V)=\frac{2}{n}\sum_{q\in Q}\frac1q
\sum_{\substack{d_q\le F<k_q d_q\\(F,q)=1}}
  \left(\frac{d_q}{F}-\frac1{k_q}\right). \tag{1}
```

For the equality classification at zero more generally see [Replacement](../../archive/legacy/bounded-height/replacement.md) and its reference to Alvarez. Here the formula is for the full measure including positive values.

Step 2 [centers]. All $`k_q q\in((k_q-1)n,k_q n)`$, so the new speeds are distinct and outside $`[1,n-1]`$. By the smallest circular gap among $`0,t,\ldots,(n-1)t`$, any strict miss lies within $`1/(nq)`$ of some fraction $`p/q`$ with $`q\in Q`$. A nonreduced fraction would yield a hit at a retained denominator at most $`q/2`$. The reduced strips are disjoint since distinct centers have distance at least $`(q,q')/(qq')\ge2/(qq')`$. Endpoints may be omitted. By reflection use $`t=(p+x/n)/q`$ with $`0<x<1`$. Its own new speed clears iff $`x>1/k_q`$ since $`n>K+1`$ when $`Q\ne\varnothing`$.

Step 3 [retained speeds]. Write $`d=d_q`$ and $`1\le F<q`$ for the inverse with $`pF\equiv-1\bmod q`$. If $`F<d`$, the speed $`q+F<n`$ is retained since coprime to $`q`$. It hits because $`(q+F)x>q/K>d`$. If $`F\ge d`$ and $`xF\ge d`$, the speed $`F`$ is retained for the same reason and hits. Conversely for $`F\ge d`$, $`xF<d`$, all retained speeds clear by [Replacement §1](../../archive/legacy/bounded-height/replacement.md#1-setting-up-a-contradiction). Thus exactly the intervals in (1) remain to test.

Step 4 [no other insertion]. A hit by $`k' q'`$ with $`q'\ne q`$ would require an integer $`e`$ with

```math
k' q' p\equiv-e\bmod q,\qquad |k'q'x-ne|\le q.
```

Since $`k'\mid q`$, only $`e=0,k'`$ can occur. Put $`R=q/k'`$. We have $`|q'-q|<n/(K+1)<R`$. So $`e=0`$ is impossible since $`R\mid q'`$ would force $`q'=q`$. If $`e=k'`$, then $`R\mid q'-F`$ and $`x\ge(n-R)/q'`$. Yet

```math
q'-q<d\le F<\frac{dq'}{n-R}<q'-q+R
```

by $`(q-R)(q'-n+R)>0`$. This proves (1).

Step 5 [sharpness of THM_QUADRATIC_ISOLATION]. Use $`K=2`$ and any even holes $`q>2n/3`$ doubled. Start with an iterated factorial construction and add fresh holes. Given integers $`h\ge1`$, $`u\ge0`$, take

```math
d_1=2u+4,\qquad d_{j+1}=d_j+(2d_j)!,\qquad n=d_{h+1}.
```

Use $`Q=\{n-d_j:1\le j\le h\}\cup\{n-2a:1\le a\le u\}`$. All are distinct even and above $`2n/3`$. Every $`n-d_j`$ is divisible by $`(2d_j)!`$ and gives zero contribution. At an additional distance $`2a`$ there are at most $`a`$ odd candidates and $`2(d_q/F-1/2)\le1`$. Thus

```math
r=h+u,\qquad p_n(V)\le\frac{3u(u+1)}{4n^2}.
```

Step 6 [tower length]. At $`d\ge4`$, $`d+(2d)!>e^d`$ and $`3\log(d+(2d)!)\le3\log 2+6d\log(2d)\le d^3`$. Hence

```math
h+\log^* d_1\le\log^* n\le h+\log^*(d_1^3).
```

Here $`\log^*(d_1^3)\le\log^* d_1+2`$ by $`d_1^3\le\exp(\exp d_1)`$. At $`u=0`$ this realizes $`p_n=0`$ with $`r=\log^* n+O(1)`$. For $`u\to\infty`$, $`r-\log^* n\sim u`$ and the bound is of the exact order in THM_QUADRATIC_ISOLATION, even if $`h/u\to\infty`$. All height ratios are below two.

Step 7 [checks]. The shared exact oracle gives (1) on 888 systems with 2,947 summands, including 22 mixed systems. A further 22 checks include the prime-product variant $`n=214`$, replacing 210 alone or with 212, giving respectively $`0`$ and $`1/136104`$. See exact_grid_edge().
