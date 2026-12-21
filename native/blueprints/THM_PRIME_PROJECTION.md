# THM_PRIME_PROJECTION

[THM_PRIME_PROJECTION](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_RETURN_PROJECTION]. Use uniform subpower comparisons $`\lesssim,\gtrsim,\asymp_*`$ along sequences with polynomial parameters. Write $`[x]=\lim\log_N x`$ on subsequences. Take $`1\le h\lesssim\sqrt N`$, $`V\subset [Nh/2,Nh]`$ with at most $`N`$ distinct integers, and $`N^\epsilon\le A\le W\lesssim\sqrt N`$ for fixed $`\epsilon>0`$. Put

```math
M=W/A,\qquad T=N/M,\qquad \sigma=1/(TA^2).
```

Assume a sample as in Dilation Renewal Step 1: on measure $`\gtrsim\sigma`$ at least $`\gtrsim T`$ hits $`|vt-n|\lesssim1/W`$ survive removal of one most populated center. Assume no centered integral progression of rank two and volume $`\lesssim N`$ contains $`\gtrsim N`$ members along any subsequence.

Step 2 [uses Step 1]. On a subsequence there exists an integer $`g\ge1`$ with $`P=h/(gA)`$ satisfying $`[P]>1/3`$. For every fixed $`0<u<[A]`$, $`k\ge1`$, choose fixed positive $`s_i`$ with $`\sum_{i=1}^k s_i=u`$, and put $`B=N^u,\ R=PB`$. There exist disjoint pools of primes of respective exponents $`s_i`$, such that on the reduced list

```math
V_g=\{v/g:v\in V,\ g\mid v\}
```

there are $`\gtrsim N^2R`$ distinct records

```math
m_1 z+m_2 x+m_3 y=0,\qquad x,y,z\in V_g\text{ distinct},
  \qquad (x,y)\lesssim1,\qquad |m_i|\asymp_* R
```

in which $`d\mid m_1`$ and $`(d,m_2m_3xy)=1`$ for a product of one prime from each pool. No character-sum alternative occurs. The lift denominator is selected **before** the marked product.

Step 3 [uses THM_GRID_INPUT, THM_LIFT_TAIL, THM_PRIME_NORMAL_SAMPLE Steps 3–6]. Maximize $`[g]`$ over subsequences where $`V_g`$ admits a sample at the same $`W,A`$. As in Prime Normal Sample a diagonal gives the maximum and the raw tail gives $`|V_g|\gtrsim N`$. Set $`Y=Nh/g,\ X=YW`$. Apply Grid Input with normalization $`N'=\min(N,\lfloor Y\rfloor)\asymp_*N`$, height $`Y/N'`$, multiplier $`W`$. Both powers are $`\le.5+o(1)`$ and any resulting progression would give one for $`V`$. Thus $`[P]>1/3`$. On measure $`\asymp_*\sigma`$ keep lists $`S_t`$ of $`\asymp_* T`$ hits at distinct centers. Discard contents $`(v,n)`$ above a suitable subpower as in Prime Normal Sample Step 4. Indeed a dyadic band of content $`F`$ yielding $`\gtrsim T`$ distinct centers would obey the raw tail with denominator list of size $`\lesssim N`$, width $`\lesssim1/(FW)`$ and hence measure $`\lesssim\sigma/F^2`$.

Step 4 [uses Step 3]. For every fixed $`\eta>0`$ the integral of the number of ordered pairs in $`S_t`$ with label gcd at least $`N^\eta`$ saves a power against $`\sigma T^2`$. Otherwise on measure $`\gtrsim\sigma`$ we retain $`\gtrsim T^2`$ pairs. In each row some common divisor $`r\ge N^\eta`$ occurs on $`\gtrsim T`$ labels by summing squares of counts and using divisors for the first powers. As in Prime Normal Sample Step 6, the corresponding time sets for fixed $`r`$ have measure $`\lesssim\sigma(N_r/N)^2`$ where $`N_r`$ counts multiples of $`r`$ in $`V_g`$. Since $`\sum_r N_r\lesssim N`$, subpower many $`r`$ suffice up to negligible losses. One occurs on measure $`\gtrsim\sigma`$, contradicting maximality of $`[g]`$ on dividing labels by $`r`$ and multiplying time by $`r`$.

Step 5 [uses Steps 1,3]. Let $`E`$ be the retained time set and $`Q=T/B`$. Use all primes $`q\in[Q,2Q)`$, of which there are $`\gtrsim Q`$ by the elementary dyadic estimate used in [Cluster Planes](../../archive/legacy/cluster-planes/converse.md#1-choosing-a-scale-and-prime-denominators). Here $`Q`$ grows by a fixed power. At fixed $`t\in E`$ let $`L_{q,j}`$ count hits in $`S_t`$ with $`n+jv\equiv0\bmod q,\ 0\le j<q`$. Their total is $`\asymp_* QT`$ since each label loses at most boundedly many primes and the contents are subpower. Also

```math
\sum_{q,j} L_{q,j}^2\lesssim T^2.
```

The diagonal costs $`\lesssim QT`$. A pair of distinct centers determines a nonzero polynomial determinant divisible by $`q`$, then fixes $`j`$ by invertibility. Cells with $`L_{q,j}<BN^{-\eta}`$ cost $`\lesssim QTN^{-\eta}`$ incidences by counting cells. Those with $`L_{q,j}>BN^\eta`$ cost the same bound by the square, for any fixed $`\eta>0`$. Thus $`\gtrsim Q^2`$ digits $`(q,j)`$ have $`\asymp_* B`$ hits.

Step 6 [uses Steps 3–5]. We may assume at least half the pairs in each of the retained digits have gcd $`\lesssim1`$. Indeed fixed-power exceptions in Step 4 count with bounded multiplicity by Step 5. Dividing this bound by the squared lower cutoff for $`L_{q,j}`$ gives a power saving in the integrated digit count. Send the gcd exponent to zero sufficiently slowly. For each retained digit pass to

```math
\xi=(t+j)/q,\qquad k_v=(n+jv)/q,\qquad
|v\xi-k_v|\lesssim1/(WQ).
```

The centers remain distinct in a common real lift, and the new content divides the original one. Since $`d\xi=dt/q`$, these images have integrated multiplicity $`\gtrsim\sigma Q`$.

Step 7 [uses THM_LIFT_TAIL, Steps 3,6]. Their union $`Z`$ has measure $`\gtrsim\sigma Q`$. Indeed cover $`E`$ by cells at mesh $`1/X`$. All points in each meeting cell support the same distinct hits at subpower enlarged width, hence the cover has measure $`\lesssim\sigma`$. Majorize its indicator by a nonnegative trigonometric polynomial $`H`$ of degree $`O(X)`$, bounded by a constant, with $`\int H^2+\int H\lesssim\sigma`$. For example convolve the indicator of the cover enlarged by $`1/X`$ with the Fejér kernel of order $`\lfloor X\rfloor`$ and multiply by a fixed constant. The enlarged cover still has measure $`\lesssim\sigma`$. Parseval gives

```math
\int \Big|\sum_q H(q\xi)\Big|^2 d\xi
  \lesssim Q\sigma+(Q\sigma)^2\lesssim Q\sigma
```

because every nonzero product frequency has subpower multiplicity by divisors and $`Q\sigma=1/(BA^2)`$. The multiplicity in Step 6 is bounded by the sum, with at most one digit for each $`q`$. Use Cauchy.

Step 8 [uses THM_LIFT_TAIL, THM_PRIME_NORMAL_SAMPLE Step 8, Step 7]. The measure of $`Z`$ is also $`\lesssim\sigma Q`$ by the raw tail since

```math
\sigma Q=(N/(WQ))^2/B^3,\qquad
Y/(WQ)=R.
```

Keep one list of $`L\asymp_*B`$ hits per point. On measure $`\gtrsim\sigma Q`$, at least three quarters of its ordered pairs have determinant $`D_{xy}=x k_y-y k_x`$ of magnitude $`\asymp_*R`$. The upper bound is immediate. For the lower use Prime Normal Sample Step 8 at width $`1/(WQ)`$: many smaller pairs by a fixed power would give a cluster of $`\gtrsim B`$ centers at that power smaller radius, violating the raw tail after thickening to the smaller widths. The level $`B`$ exceeds both one and the mean by powers.

Step 9 [uses Steps 6,8]. Choose the pools, putting their primes in disjoint dyadic intervals at exponents $`s_i`$ with $`d\le L/10`$ for every product and row. This is possible by shifting the intervals down by a sufficiently large subpower and using fixed dyadic separations at equal exponents. In each row remove primes in these pools for which one projective direction of $`(v,k_v)\bmod p`$ contains $`\ge L N^{-\delta}`$ hits, taking $`0<\delta<\min_i s_i/4`$. Every hit is nonzero modulo $`p`$ by content. A removed prime consumes $`\gtrsim L^2 N^{-2\delta}`$ distinct-center pairs, and each pair's determinant permits only boundedly many primes. Hence $`\lesssim N^{2\delta}`$ primes are removed. There remain $`\gtrsim B`$ products per row.

Step 10 [uses Step 9]. For each remaining $`d`$, at least $`3L/4`$ hits have $`(v,d)=1`$ by the bound on vertical directions. Cauchy on the $`d`$ slope classes gives $`\gg L^2/d`$ ordered distinct pairs $`x,y`$ of these hits with $`d\mid D_{xy}`$. To ensure these pairs satisfy the gcd and size requirements of Steps 6,8 one needs more than constant-fraction control, as the collision pairs could be exceptional. For each fixed $`\eta>0`$, pairs failing $`(x,y)<N^\eta`$ or $`|D_{xy}|\ge R N^{-\eta}`$ save a power against $`L^2`$ except on a power-smaller time set by Steps 4,6,8. The smaller-determinant argument gives this stronger form since $`\gtrsim L^2`$ such pairs already forces a cluster of $`\gtrsim L`$ centers. Every distinct pair appears for boundedly many products by divisors at fixed prime exponents. Summing over $`d`$, then sending $`\eta`$ slowly to zero, therefore retains $`\gtrsim L^2`$ good marked pairs per row on measure $`\gtrsim\sigma Q`$.

Step 11 [uses Steps 9–10]. Each marked pair allows $`\ge L/2`$ choices for $`z`$ outside its common direction at every $`p\mid d`$. These satisfy $`(d,D_{xz}D_{yz})=1`$ and are distinct from $`x,y`$. As in Step 10 the triples lost to smaller determinants at either remaining pair save a power for each fixed exponent loss. Thus $`\gtrsim L^3`$ triples per retained row have all required determinant sizes, and the identity

```math
D_{xy}z-D_{xz}y+D_{yz}x=0
```

gives the records of Step 2.

Step 12 [uses Steps 8,11]. Take $`\gtrsim\sigma Q XQ`$ points spaced by $`1/(XQ)`$ on the retained rows. A fixed pair of labels $`x,y`$ and determinant $`D_{xy}`$ determine their two numerators up to $`\lesssim1`$ possibilities modulo joint translation by their labels, since $`(x,y)\lesssim1`$. Each such pair of numerators requires $`\xi`$ in an interval of length $`\lesssim1/(XQ)`$. Thus the record multiplicity is subpower, and $`\sigma Q XQ B^3=N^2 R`$ proves Step 2.
