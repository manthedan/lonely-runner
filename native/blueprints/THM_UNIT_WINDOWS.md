# Long gaps for finite residue windows

[THM_UNIT_WINDOWS](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_UNIT_WINDOWS].** Fix $`1\le C<2`$, a positive integer $`Q`$ and finite unions of intervals $`I_j\subset(0,C]`$, $`j\bmod Q`$. Endpoints may be included or omitted individually. Let

```math
G_N=\{v\in\mathbb N:v/N\in I_{v\bmod Q}\}.
```

Write $`D_N`$ for $`N^2`$ times the largest distance on the unit circle to the set of hits $`\|vt\|\le 1/N`$ for some $`v\in G_N`$. Let $`p_N(T)`$ be the probability that this scaled distance exceeds $`T`$ at a uniform time. Distance to the empty set is infinite. The following are equivalent.

1. $`D_N`$ stays bounded as $`N\to\infty`$.
2. Some fixed $`T>0`$ has $`\liminf p_N(T)=0`$.
3. Both conditions below hold.
   * Every $`I_j`$ contains $`(0,\epsilon]`$ for some common $`\epsilon>0`$.
   * For every unit $`a`$ modulo $`Q`$ and almost every $`x\in(0,1)`$ there is an integer $`m\ge1`$ with $`mx\in I_{ma\bmod Q}`$.

When the first window condition holds one need only test $`m\le C/\epsilon`$ on $`[\epsilon,1)`$. The equivalence of 2 and 3 persists under arbitrary changes of $`o(N)`$ labels at heights $`O(N)`$. The cutoff $`C<2`$ is sharp for this criterion.

**Step 2 [uses 1, BARRIER_UNIT_GAP].** Suppose 3 holds, reducing $`\epsilon`$ below one if needed. For each unit $`a`$, the exceptional $`x`$ in $`[\epsilon,1]`$ form a finite set by the finite interval hypothesis. Let $`K`$ bound their total number over all units. Among the unit residues $`v\bmod Q`$ with $`1\le v\le N`$ at most $`K`$ integers $`v`$ lack a multiple $`mv`$ in $`G_N`$. Whenever such a multiple exists, every center $`j/v`$ is a hit, though the neighborhood it covers may be smaller than for $`v`$.

Use [Unit Gap](BARRIER_UNIT_GAP.md) Steps 4–5, taking the same initial segment and using $`L=Q(K+1)`$ in the Euclidean stopping rule and distance bounds. For consecutive Farey denominators $`q,r`$ of order $`N`$, the case $`\min(q,r)\le\epsilon N`$ uses only the initial segment. Otherwise stop with coprime $`z,w`$ and

```math
N/(4L)<z\le N,\qquad 0\le w\le N/(4L).
```

For $`N>4L`$ we have $`w>0`$. With $`\sigma=1`$ for $`z\le N/2`$ and $`-1`$ otherwise, the $`L`$ integers $`v=z+\sigma jw`$, $`0\le j<L`$, are distinct and in $`[N]`$. Some residue of $`j\bmod Q`$ makes $`v`$ coprime to $`Q`$, by avoiding at most one class per prime divisor. This gives $`K+1`$ choices, one having an accepted multiple. The distance estimate there uses only a hit at $`j'/v`$. Consequently $`D_N\le\max(2,4/\epsilon+8L,32L^3)`$. This proves 1 and hence 2.

**Step 3 [uses 1, BARRIER_UNIT_GAP].** Fix $`T>0`$. If one window fails at zero, a whole residue class is missing on some $`(0,\epsilon]`$. For each missing $`2\le q\le\epsilon N`$ and each reduced $`a/q`$, a hit is impossible at

```math
t=a/q+y/(Nq),\qquad 1/2<y<(1-q/N)/C.
```

A nonmultiple $`v`$ has $`\|vt\|\ge(1-Cy)/q>1/N`$. For $`v=mq`$, $`m\ge2`$, one has $`1/N<my/N<1/q\le1/2`$. Take $`\epsilon`$ so small that $`(1-\epsilon)/C-1/2-2T\epsilon>0`$. The intervals are disjoint by the separation $`1/(qr)`$ between different reduced fractions. After trimming $`T/N^2`$ at both ends, summing their lengths and using [Unit Gap](BARRIER_UNIT_GAP.md) Step 3 on the positive proportion of missing denominators gives $`\liminf p_N(T)>0`$.

**Step 4 [uses 1].** If only the second condition fails, there are a unit $`a`$, a closed interval $`J=[u,v]\subset(0,1)`$ of positive length and $`c>0`$ with

```math
\operatorname{dist}(kJ,I_{ka\bmod Q})\ge c\qquad(k\ge1).
```

Indeed shrink an uncovered interval away from the finitely many relevant endpoints and use the height bound for large $`k`$. Put $`L=1+C(T+1)`$ and choose $`\rho>0`$ with

```math
L\rho<\min(u,c),\qquad (T+1)L\rho<1/v-1.
```

Take $`r\in NJ`$ with $`r\equiv a\bmod Q`$, and $`0<b\le\rho N`$ divisible by $`Q`$, with $`\gcd(b,r)=1`$. Let $`z`$ be the inverse of $`b`$ modulo $`r`$. At

```math
t=z/r+\tau/N^2,\qquad |\tau|\le T+1,
```

a hit $`|wt-n|\le1/N`$ would give an integer $`j=wz-rn`$ with $`|j|\le L`$. Hence $`w=kr+jb`$ with $`k\ge0`$ since $`L\rho<u`$. If $`k\ge1`$, then $`w/N`$ is within $`L\rho<c`$ of $`kJ`$ and has index $`w\equiv ka\bmod Q`$, impossible. If $`k=0`$ then $`j\ne0`$ and

```math
N|wt-n|\ge 1/v-(T+1)L\rho>1.
```

**Step 5 [uses 4].** There are

```math
\frac{|J|\rho N^2}{Q^2}\prod_{p\nmid Q}(1-p^{-2})+O_Q(N\log N)
```

such pairs $`(r,b)`$. Indeed insert $`\sum_{d\mid(r,b)}\mu(d)`$, where $`\mu`$ is the Möbius function. Only $`d`$ prime to $`Q`$ occur. Count each variable in a single progression of step $`dQ`$, sum the rounding errors and extend the absolutely convergent main sum. The reduced centers $`z/r`$ are distinct since $`b<r`$, so are separated by at least $`1/N^2`$. Each contributes disjointly to $`p_N(T)`$ on its interval of radius $`1/(4N^2)`$. This proves the positive lower limit, finishing the equivalence.

**Step 6 [uses 2–5].** At fixed $`T`$ a speed $`w\le C'N`$ can affect $`p_N(T)`$ by at most $`(2+2C'T)/N`$, proving the stability assertion. At $`C=2`$ the list of all even speeds through $`2N`$ covers the circle by the pigeonhole principle on $`0,2t,\ldots,2Nt`$. Its odd window is empty, proving sharpness. The checker `verify_unit_windows` tests missing low speeds, the inverse construction and the Euclidean choice with accepted multiples and exceptional denominators.
