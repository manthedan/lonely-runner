# THM_CODIMENSION_SPECTRUM

[THM_CODIMENSION_SPECTRUM](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_CODIMENSION_SPECTRUM].** Use clearance $`L`$ in place of $`1/2-L`$ in [Giri–Kravitz, Conjecture 1.5 and Problem 1.6](https://arxiv.org/pdf/2304.01462#page=4). Write $`S_k(n)`$ for all clearances on connected proper $`k`$-subtori of $`\mathbb T^n`$, $`1\le k\le n`$, and $`S(h)=S_1(h)`$, empty for $`h\le0`$. Proper means no coordinate vanishes identically. A subtorus is represented by $`n`$ nonzero integral rows on $`\mathbb T^k`$ of rank $`k`$, allowing repetitions. Its clearance is $`\max_x\min_i\|v_i x\|`$. For one-dimensional spectra we may demand exactly $`h`$ distinct positive speeds. Delete repeats and signs, then pad at a rational maximizing time by fresh positive speeds congruent to an original one modulo the time denominator.

**Step 2 [uses 1].** Put $`h=n-k+1`$, $`a=99h/200`$ and $`\rho_h=(1+\eta)/h`$ for a sufficiently small absolute $`\eta>0`$. Choose a sublist $`F`$ maximizing

```math
|F|-a\operatorname{rank}F
```

including the empty choice. With $`s=\operatorname{rank}F`$ one has $`as\le |F|\le h-1+s`$ since the omitted rows supply rank $`k-s`$. Thus $`s\le2`$ for large $`h`$. Every sublist $`J`$ outside $`F`$ satisfies

```math
|J|\le a(\operatorname{rank}(F\cup J)-s).
```


**Step 3 [uses 2, THM_VOLUME_ANCHOR].** Fix any phase of the $`F`$ rows that occurs. In the connected component of that fiber, all remaining rows are nonconstant integral covectors plus arbitrary shifts. Their ranks are the increments above, by restriction to the kernel of $`F`$. At radius $`\rho_h`$, every subspace has total forbidden width at most $`2a\rho_h<1`$ times its dimension. Thus the [Volume lemma](../../archive/legacy/torus-lines/volume.md#appendix-a-a-lower-bound-on-the-measure-of-avoidance) gives positive conditional measure clearing that radius. No uniform lower bound in the dimension is required. If $`L<\rho_h`$, necessarily $`F\ne\varnothing`$ and $`L=L(F)`$ by lifting a maximizing phase.

**Step 4 [uses 3, THM_TORUS_COMMON].** Take $`N=h+1`$. The avoidance at radius $`1/N`$ on $`F`$ is at most $`2N(\rho_h-1/N)=2\eta+O(1/h)`$ by the uniform marginals and $`|F|\le N`$. Choose $`\eta<1/1000`$ small enough to apply the [common-start corollary](../../archive/legacy/torus-lines/README.md#the-direction-that-almost-covers) at large $`h`$. A line in $`F`$ contains more than $`51N/100`$ rows, even counting distinct absolute multipliers only. For $`s=2`$ removal of all other rows of $`F`$ would strictly increase the objective since their number is less than $`49N/100<a`$. Hence $`s=1`$ and $`|F|\le h`$. Its clearance is attained on the corresponding ordinary speeds by surjectivity of the primitive row.

**Step 5 [uses 1–4].** This proves, simultaneously for all $`k`$ and all sufficiently large $`h`$,

```math
S_k(n)\cap(0,\rho_h)=S(h)\cap(0,\rho_h). \tag{1}
```

Indeed the converse uses the product of any $`h`$-speed circle with $`k-1`$ free coordinates. If $`L<d_{h-1}/h`$ in the notation of [Record Height](THM_RECORD_HEIGHT.md), then $`F`$ has exactly $`h`$ distinct absolute multipliers. Otherwise Step 1 gives $`L\ge d_{h-1}/h`$. All $`k-1`$ remaining coordinates are independent modulo this line, so the entire subtorus up to coordinate order and signs is the product just described. In particular if smaller LRC holds through size $`h`$, all subtori attaining $`1/(h+1)`$ are such products with a tight $`h`$-speed circle.

**Step 6 [uses 1,5].** Write $`\operatorname{acc}`$ for accumulation of distinct values. We have locally at every $`x\in(0,\rho_h)`$,

```math
x\in\operatorname{acc} S(h)\quad\Longleftrightarrow\quad x\in S(h-1).
```

For the forward implication, the compactness argument in [Record Height Step 1](THM_RECORD_HEIGHT.md) applied to distinct values tending to $`x`$ gives a limiting connected subtorus. The eventual relations are saturated since integer speed vectors have no torsion. It is proper since no coordinate vanishes eventually. Its dimension $`d`$ is at least two because every late circle lies inside it. If $`h-d+1`$ is sufficiently large, apply (1) at $`n=h,k=d`$, giving $`x\in S(h-d+1)\subseteq S(h-1)`$. If $`h-d+1`$ is bounded, a positive absolute lower bound on $`x`$ follows from Step 3's volume argument directly. Every subset of rank $`s\ge1`$ has size at most $`h-d+s\le(h-d+1)s`$, so radius $`1/(4(h-d+1))`$ is feasible. This contradicts $`x<\rho_h`$ for large $`h`$.

For the converse add to a realizing $`(h-1)`$-list one arbitrarily large speed divisible by every denominator of the finitely many maximizing times. The new value is strictly smaller and converges to $`x`$ by moving a maximizer at most half a period. This is the construction of [Kravitz, Theorem 6.5](https://escholarship.org/content/qt3wx931fh/qt3wx931fh.pdf#page=17).

**Step 7 [uses 5–6].** Accumulation commutes with restriction to an open interval at every interior point. Since $`\rho_{h-j}\ge\rho_h`$ for $`0\le j<h`$, iteration yields

```math
\operatorname{acc}^j(S_k(n))\cap(0,\rho_h)=S(h-j)\cap(0,\rho_h)
  \qquad(j\ge0). \tag{2}
```

Increase the initial threshold on $`h`$ once so that all finitely many small indices below the validity range of Step 6 have no values in $`(0,\rho_h)`$ by the union bound. Once one such index occurs both sides stay empty. Thus the threshold on $`h`$ in (2) is independent of $`k,j`$. Finite rank and fiber tests are in [verify_codimension_frame](../oracle.py).

**Step 8 [uses 2–3, exact cutoff for every codimension].** Fix any $`c=n-k\ge1`$ and any $`0<\ell<1/2`$. Put

```math
B=\left\lfloor\frac{2c\ell}{1-2\ell}\right\rfloor.
```

Every value $`L\le\ell`$ in $`S_k(n)`$ is realized on a sublist of rank at most $`B`$. Indeed use Steps 2–3 with a coefficient

```math
1+c/(B+1)<a<1/(2\ell)
```

and any replacement radius strictly between $`\ell`$ and $`1/(2a)`$. The integer $`s`$ satisfies $`1\le s\le c/(a-1)<B+1`$. The sublist uses at most $`s+c`$ rows. Repeat rows to fill $`s+c`$, then append free coordinates. Consequently the truncated spectrum $`S_k(k+c)\cap(0,\ell]`$ is independent of $`k`$ for $`k\ge\max(1,B)`$, and is empty if $`B=0`$. For $`\ell<1/(c+2)`$ this gives equality across **all** dimensions, since $`B\le1`$. The endpoint $`1/(c+2)`$ itself belongs to every dimension by the speeds $`1,\ldots,c+1`$ and free coordinates. This step uses only the Volume lemma. It applies to connected proper subtori and makes no assertion for finite subgroups.
