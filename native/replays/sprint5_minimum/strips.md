# How much clear time does a missing speed buy?

Sprint 5 strip proof (cards THM_S5_STRIP_CORRECTION, THM_S5_JOINT_TOTIENT), copied unchanged because minimum.md and transition.md cite its numbered displays (1)–(5) and Steps 4–7. The inverse strips, zero-residue accounting and pairing test come from THM_QUADRATIC_ISOLATION Steps 2–5 and bounded-height/replacement §§1–3. We give the details to specify the constants, the new two-sided formula and the joint arithmetic estimate. All logs are natural.

## 1. Results

For integers $`n\ge3,\ g\ge1`$ let $`V`$ be any finite set of positive integer speeds. Write $`p`$ for the Lebesgue measure on $`\mathbb R/\mathbb Z`$ where every $`\|vt\|>1/n`$. Let $`D=\{1\le q<n:gq\notin V\}`$, $`W=V\setminus g[1,n-1]`$, $`r=|D|`$, $`s=|W|`$. Write $`d=n-q`$, $`\ell(q)=\varphi(q)/q`$ (all primes), and $`L=\log(e+\log n)`$.

For $`q\in D`$, choose $`U`$ uniformly over the $`g`$ lifts of 1 modulo $`q`$ in $`\mathbb Z/(gq)`$. Set

```math
Z_q(U)=\max(\{gq/v:v\in V,\ gq\mid vU\}\cup\{0\}),\qquad
E_q=\frac{2n}{q}\sum_{\substack{d\le F<n\\(F,q)=1}}\mathbb E (d/F-Z_q(U))_+.
```

For every $`J\subseteq D`$ we have

```math
\sum_{q\in J} E_q-12s|J|\ \le\ n^2p\ \le\ \sum_{q\in D} E_q+2r(r-1). \tag{1}
```

Call $`q`$ paired if $`kgq\in W`$ for some integer $`k\ge2`$ with $`kd<n/2`$. For any $`u\ge1`$ distinct unpaired holes, with $`s_f`$ the number of $`w\in W`$ not divisible by $`g`$, uniformly for large $`n`$,

```math
n^2p+12us\ \gg\ \exp(-4s_f/u)\ \frac{u^2\log(en/u)}{L^{1/u}}. \tag{2}
```

In particular if $`s=O(r)`$, $`1\le r=o(n)`$ and at least a fixed positive fraction of the holes are unpaired, the same order lower bound holds for $`n^2p`$ alone, with constants depending on the two ratios and with the actual $`u`$ in the exponent of $`L`$. Thus $`n^2p=O(r^2)`$ forces all but $`o(r)`$ holes to be paired even for bounded $`r`$. The bound for $`u=r`$ is attained in order along sequences, including for every fixed $`r`$. For $`g=2`$ at height $`\lfloor9n/4\rfloor`$ all holes are unpaired. More generally a pairing requires $`kgq>(k-1/2)gn\ge3gn/2`$.

## 2. The strip calculation

On the circle, two of $`0,gt,\ldots,(n-1)gt`$ have circular separation at most $`1/n`$. Reduce the approximating fraction for $`gt`$ obtained from their difference. This writes $`t=(U+x/n)/(gq)`$ with $`1\le q<n`$, $`(U,q)=1`$ and $`|x|\le1`$. Strict clearance implies $`q\in D`$. We can ignore measure-zero boundaries and double the contributions of positive $`x`$ by reflection.

For $`0<x<1`$, a grid index $`1\le j<n`$ hits precisely if $`|ne+jx|\le q`$ for some $`e=jU-mq`$ with $`m\in\mathbb Z`$. Only $`e=0,-1`$ are possible. The former is included in $`Z_q`$ for every retained index. For the latter $`jU\equiv-1\bmod q`$ and $`jx\ge d`$. The largest $`j<n`$ in that class is the unique $`F\in[d,n)`$ with $`FU\equiv-1\bmod q`$, also for $`q=1`$. Thus the part $`Z_q(U)<x<d/F`$ avoids nonzero-residue hits from **every** grid index, including the omitted ones.

Each $`F`$ has $`g`$ lifts. The law of $`Z_q`$ is independent of which unit class modulo $`q`$ we lift. Indeed primes dividing $`q`$ never divide $`U`$ and for the prime powers in $`g`$ coprime to $`q`$ the residues are jointly uniform. This proves the formula for the total strip lengths multiplied by $`n^2`$.

Distinct such open parts are disjoint, including the reflected parts. Equal denominators give disjoint interiors by spacing. Two distinct denominators with overlapping strips would give, after choosing real lifts, $`0<|Uq'-U'q|\le(q+q')/n<2`$. Thus the absolute determinant is 1. Index $`q'`$ then gives a nonzero-residue hit on the first strip, impossible.

Any extra clear time on a positive strip must have $`F\in D`$, $`F\ne q`$, and $`x\ge d/F`$. Here $`F=q`$ is impossible by coprimality except possibly $`q=1`$, where $`F=n-1>1`$. There are at most $`r-1`$ such $`F`$ per hole. Each contributes at most $`(2n/q)(1-d/F)\le2`$ with both signs. This proves the upper bound.

## 3. Loss to outsiders

Write $`w/g=a/b`$ in lowest terms, so $`b\mid g`$. A hit requires $`|ne+ax|\le bq`$ for $`e=aU-mbq`$. The zero case is already excluded. Put $`h=(a,bq)`$. There are at most $`2(bq+a)/(nh)`$ nonzero multiples of $`h`$ in range. Each allows at most $`hg/b`$ values of $`U`$ modulo $`gq`$ and an interval of length at most $`\min(1,2bq/a)`$ in $`x`$. After dividing by $`g`$, their total length is at most $`6q/n`$ by splitting at $`a=2bq`$. Reflection and scaling give 12 per outsider per hole. Disjointness in Step 2 proves the lower bound of (1).

## 4. Zero residues and individual costs

For $`x>d/(2n)`$ and $`b>1`$, a zero hit requires $`q\mid a`$, say $`a=lq`$, and $`b\mid U`$, $`ld<2bn`$. Let $`H_q`$ sum $`1/b`$ over these possible outsiders ignoring the condition on $`U`$. We have $`\sum_{q\in D}H_q\le2s_f`$ since $`0<ln-a<2bn`$ allows at most $`2b`$ choices of $`l`$ for each outsider. Also $`(b,q)=1`$. The probability of avoiding all these divisibilities on each lift is at least $`\prod(1-1/b)\ge\exp(-2H_q)`$. Indeed the prime valuations, truncated at their exponents in $`g`$ for primes outside $`q`$, are independent. Decreasing events are positively correlated on this product. For one coordinate average the product of the differences of two decreasing functions at two independent draws, then induct by conditioning on the last coordinate. Iterate for intersections.

We use two elementary estimates. The count coprime to $`q`$ in an interval of length $`B`$ is $`B\ell(q)+O(2^{\omega(q)})`$ by inclusion-exclusion, with $`2^{\omega(q)}\le2\sqrt q`$ by counting divisors. Also $`1/\ell(q)\ll L`$ by Step 5.

For an unpaired $`q`$ we claim

```math
E_q\gg e^{-2H_q}d\ell(q)\log(en/d). \tag{3}
```

If $`d\ge n/4`$, take $`1/2<x<2/3`$ and $`d\le F<\min(n,3d/2)`$. This interval has length at least $`q/6`$, hence contains $`\gg\varphi(q)`$ units for large $`q`$ by the estimates above. For $`q\le n/3`$ it is a full period. Every integral zero obstruction has multiplier at least 2. This gives (3).

If $`d<n/4`$, no retained grid multiple of $`q`$ exists. Integral outsider zero hits require $`x\le2d/n`$ by nonpairing. Take $`d\le F<3n/8`$ and $`2d/n<x<d/F`$, a length at least $`d/(4F)`$. For $`A=2^j\max(d,n^{2/3})\le n/4`$, $`j\ge0`$, use the disjoint intervals $`[A,3A/2)`$. Each has $`\gg A\ell(q)`$ units by the same estimates. Their number is $`\gg\log(en/d)`$. This proves (3).

## 5. A joint totient estimate

For $`X\ge2`$, $`\prod_{p\le X}(1-1/p)^{-1}\asymp1+\log X`$, where products here run over primes. The lower bound follows by including the harmonic sum. For the upper bound put $`\sigma=1+1/\log X`$. The sum $`\sum_{p\le X}(\log p)/p\le 2\log X`$ follows by counting prime divisors of $`\lfloor X\rfloor!`$. Thus the logarithm of the ratio to the product at $`\sigma`$ is at most $`(2/\log X)\sum_{p\le X}(\log p)/p\le4`$. The latter product is bounded by $`\sum_{m\ge1}m^{-\sigma}\le1+\log X`$. For the prime divisors of $`Q\ge1`$ truncate at $`X=\max(2,\log Q)`$. Larger prime divisors add at most $`2\log Q/(X\log 2)`$ to the log product. This proves $`Q/\varphi(Q)\ll\log(e+\log Q)`$.

Take any $`u`$ distinct $`d\in[1,n-1]`$. A prime $`p>d`$ dividing $`n-d`$ can be counted in this large-prime role at most once, because two such $`d`$ differ by less than $`p`$. Their reciprocal totient factors together cost at most $`O(\log(e+u\log n))\le C^u L`$ by applying the preceding estimate to the product of the $`u`$ denominators.

For primes $`p\le d`$ put $`h_d=\prod_{p\mid n-d,\ p\le d}(1-1/p)^{-1}`$. On each shell $`B\le d<2B`$, intersected with $`[1,n-1]`$, we have

```math
\sum h_d^4\le B\prod_{p\le2B}(1+c_p/p)+\prod_{p\le2B}(1+c_p)\ll B,\qquad c_p=(1-1/p)^{-4}-1.
```

Expand over squarefree products $`m`$ and count $`d\equiv n\bmod m`$ by $`B/m+1`$. The first product is bounded since $`c_p=O(1/p)`$, and the second is $`O((1+\log(2B))^4)=O(B)`$.

Write $`R_d=u\log(en/u)/(d\log(en/d))`$. For $`d<u`$, $`R_d\le u/d`$ and summing $`\log(u/d)+\log h_d`$ over that initial segment costs $`O(u)`$ by integral comparison and the shell bound. For $`d\ge u`$, $`R_d\le(u/d)(1+\log(d/u))\ll(u/d)^{1/2}`$. Sum $`\log^+(h_dR_d)\le(h_dR_d)^4`$ over the shells starting at $`2^j u`$ to get $`O(\sum_j u/2^j)=O(u)`$. Combining the two prime ranges proves

```math
\prod_{d\ {\mathrm{chosen}}} d\ell(n-d)\log(en/d)
\ \ge\ (c u\log(en/u))^u/L. \tag{4}
```

This single loss of $`L`$ across the whole product is essential.

## 6. Lower bound and sharpness

Use (1) on these $`u`$ holes with (3), (4) and the arithmetic-geometric mean. This gives (2). When $`s=O(u)`$ and $`u=o(n)`$ the factor $`\log(en/u)/L^{1/u}`$ tends uniformly to infinity. For $`u\le\sqrt n`$ use $`(\log n)/(2L)`$ and otherwise $`L^{1/u}\to1`$. The additive error is absorbed.

For each large integer $`X`$ take any $`1\le r\le X`$. Split the primes up to $`X`$ into $`r`$ groups by assigning each successive prime to a group of smallest current product of $`p/(p-1)`$. The products stay within a factor of two, so each is at least $`(\log X)^{1/r}/2`$. Choose $`n\ge 2^X`$ in the first full period starting there such that $`n\equiv d`$ at every prime in group $`d`$, $`1\le d\le r`$. The Chinese remainder theorem gives $`n<2^X+X^X`$, hence $`L\asymp\log X`$. Delete the $`r`$ top indices $`q=n-d`$. Their $`\ell(q)`$ are at most $`2/(\log X)^{1/r}`$. The harmonic estimate below and (1) give the matching upper bound $`O(r^2\log(en/r)/L^{1/r})`$. More generally for $`r\ge\log L`$ with $`r=o(n)`$ the loss $`L^{1/r}`$ is bounded and the top $`r`$ deletions work for every $`n`$ by $`\sum_{d\le r}d\log(en/d)\ll r^2\log(en/r)`$. At $`g=2`$ one may add the first $`r`$ positive odd speeds to reach size $`n-1`$.

## 7. Leading term at the top

Uniformly for $`1\le d=o(n)`$ and $`q=n-d`$,

```math
\sum_{\substack{d\le F<n\\(F,q)=1}}\frac1F=(1+o(1))\ell(q)\log(n/d).
```

For $`d\ge n^{2/3}`$ use partial summation with Step 4's error, giving $`O(\sqrt n/d)`$ absolute error. Otherwise use Möbius inversion. The harmonic sum over multiples of each squarefree $`m\mid q`$ differs from $`\log(n/d)/m`$ by $`O((1+\log m)/m)`$ by integral comparison, including $`m>d`$. Summed absolutely this costs
$`O(\prod_{p\mid q}(1+1/p)(1+\sum_{p\mid q}(\log p)/p))=O(L^2)`$ by Step 5, splitting the prime sum at $`\max(2,\log n)`$. This is negligible against $`\gg\log n/L`$.

Suppose $`1\le r=o(n)`$, all $`d=o(n)`$ uniformly, $`s=O(r)`$ and $`V\subseteq[1,Cgn]`$ for fixed $`C\ge1`$. Put $`\alpha_q=\Pr(Z_q=0)`$ and assume $`\inf_{n,q}\alpha_q>0`$. Then

```math
n^2p=(2+o(1))\sum_{q\in D}\alpha_q d\ell(q)\log(n/d). \tag{5}
```

Indeed a positive $`Z_q`$ is at least $`1/(2C)`$ for large $`n`$, so on these lifts only $`F\le2Cd`$ can contribute. For $`d<n^{2/3}`$ their total contribution per hole is $`O_C(d)`$, negligible as above. Otherwise it is $`O_C(d\ell(q)+\sqrt n)`$, again negligible. Equation (4) and the divergence argument of Step 6 absorb both $`O(r^2)`$ errors in (1). For $`g=2,\ \max V\le9n/4`$, the only possible zero hit near the top comes from $`v=q`$ since $`q\mid v`$ and $`2q`$ is absent. Thus $`\alpha_q=1/2`$ if $`q\in V`$ is odd and 1 otherwise. For even $`q`$ both lifts are odd, hence neither is clipped.

## 8. Scope

These local statements allow arbitrary heights in (1) and (2). They distinguish the order of the measure when a positive proportion of omissions are unpaired. They leave the nearly fully paired case to other arguments, including THM_QUADRATIC_ISOLATION. They do not imply global stability. The strict inequality in the definition of $`p`$ matters for individual witnesses. Changing it on a finite set of endpoints preserves the measure.
