# THM_MEDIAN_EXCESS

[THM_MEDIAN_EXCESS](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_MEDIAN_EXCESS, THM_AFFINE_MEDIAN]. Under Affine Median Step 1 let $`B`$ be its weighted median and take its upper restriction and slow split from Steps 4–6. Keep the original least-speed election. Denote the restricted translated part by $`G`$, the vanishing-speed part of the remainder by $`S`$, and the positive finite-scale part by $`X`$, with speeds normalized by $`B`$. More explicitly discard the negligible middle band in the lower split, using the original masks throughout. This costs $`o(1)`$ covered measure. The remaining list almost covers. Write $`t=\lim M(X)>1`$, $`s_0=\lim M(S)`$ and $`g`$ for the limiting probability of a raw $`G`$ hit. Then

```math
g\le1/2,\qquad t+s_0+g\le2.
```

Indeed before the upper restriction the remainder has winning mass $`>3/2`$, so even the initial raw $`G`$ mass is below $`1/2`$. The length mass in $`X`$ is tight at finite positive ratios to $`B`$.

Step 2 [uses Step 1]. Set $`u=\min(t-1,1/8)`$ and $`h=t-u`$. Choose deterministic $`\tau\ge0`$ so the expected number of original winning intervals of $`X`$ containing time zero of observation but not time $`\tau`$ tends to $`u`$, with a uniform random starting time. Equivalently sum the winning masses times $`\min(1,N\tau v/2)`$. We may take $`NB\tau`$ fixed finite by tightness and continuity from zero to total mass. Let $`x`$ count original winning intervals of $`X`$ covering both times, and $`Y`$ count original winning intervals of $`S`$ at the start. Use $`e`$ for the initial raw $`G`$-hit bit. Pass to joint limiting laws, with $`(x)_j`$ falling factorials. Then at least one strict inequality holds:

```math
\mathbb E(x)_3>h^3,\qquad \mathbb E(x)_2Y> h^2 s_0. \tag{1}
```

Thus the excess always involves at least two median-scale positions. These are winning means. A finite clipping of both counts still gives strict excess.

Step 3 [uses THM_AFFINE_PAIRS, THM_AFFINE_SCALE_CUT Steps 3–8]. Put $`y=Y+e`$, $`s=s_0+g`$, $`w=1-s`$, $`a=\Pr(y=0)`$. Thus $`a\ge w\ge t-1>0`$. We have

```math
\mathbb E x=h,\quad \mathbb E(x)_2=h^2,\quad
\mathbb E(x)_2 e=h^2g,\quad
\mathbb E xy=hs,\qquad \mathbb E x\,1_{\{y=0\}}=ha. \tag{2}
```

Indeed the intersection of both endpoint tests is a deterministic interval within the first test. Apply Affine Pairs including its conditional identities given the translated observations, using also the disjoint-roles identity for $`xY`$. For the last identity use Affine Scale Cut (2) with the translated miss indicator and the slow winning miss bit. This bit is stable at the required shifts by the boundary estimate there. The means and pairs pass to the limit by the same uniform integrability.

Step 4 [uses THM_AFFINE_PAIRS, Step 2]. The last-departure argument gives

```math
p=\Pr(x=y=0)\le (1+g)u^2/2\le3u^2/4. \tag{3}
```

Here are the details to account for translated hits. Sample times $`j\tau/J`$ on a fixed integer mesh, using all $`j\in\mathbb Z`$ in the limit. Let $`e_j`$ be the raw translated bits. The slow winners do not change at each such time in the limit since their speeds are $`o(B)`$. Coverage holds at every mesh time. Let $`r_j`$ be the limiting mean departures in $`X`$ from the start by time $`j\ge0`$, also the mean arrivals since the start. It is concave and nondecreasing, $`r_0=0,r_J=u`$, with maximal increment $`\delta_J\to0`$ by tightness. Conditional on all $`e_j`$, the expectation of the product of departures in steps $`(i,j]`$ and arrivals by step $`k`$ is $`(r_j-r_i)r_k`$ for $`0\le i\le j,k`$. Here departures mean losses of initial intervals, arrivals are intervals present at $`k`$ but absent initially. These tests are disjoint on each interval.

Step 5 [uses Step 4, THM_AFFINE_SCALE_CUT Step 3]. For this conditional identity first keep finitely many times and speed ratios in a compact interval of $`(0,\infty)`$. All scaled windows are bounded, so Affine Pairs applies. The translated bits may be retained by the same finite approximation as at the start: discard $`o(N)`$ upper tails and at fixed tolerance approximate by finitely many translated pieces with $`v\le C B`$. Each shifted test is a deterministic interval test on the same marked piece, with bounded displacement $`N v j\tau/J`$. This is an affine function of the index divided by $`N`$ with bounded coefficients on every positive piece, by spacing. Take coefficient limits and use the same null-boundary argument. Restoring omitted $`X`$ terms costs vanishing first and second moments at each time by tightness and Affine Pairs at that time. Condition on all bits by finite tests. This argument ignores the additional restriction $`Y=0`$ for upper bounds.

Step 6 [uses Steps 4–5]. On $`x=y=0`$, partition $`[0,i_*]`$ by successive zero bits where $`i_*`$ is the last zero index up to $`J`$. There was an initial fast interval. If the last loss of such intervals falls in a group $`(i,j]`$, there is an arrival at $`j`$ by coverage. The charge is at most

```math
\sum_{(i,j]}(r_j-r_i)r_j
  =\tfrac12 r_{i_*}^2+\tfrac12\sum_{(i,j]}(r_j-r_i)^2.
```

Taken as zero unless $`e_0=0`$, the sum of squares has expectation $`\le u(\delta_J+gu)`$: bound one factor by $`u`$, charging nonfinal increments to active indices, and charge final increments in the other factorization by $`\delta_J`$.

Step 7 [uses Step 6]. Replace the first square by $`u^2/2`$ on $`e_0=0`$. If $`i_*<J`$, the run of ones at $`J`$ has age $`b=J-i_*`$ and length $`l`$. The next zero $`v=J+l-b+1`$ receives an arrival if the last loss is later than $`i_*`$. Its extra charge after the replacement is at most

```math
(u-r_{i_*})\left(r_v-u+(u-r_{i_*})/2\right)
  \le u^2 b(l+1)/J^2
```

by concavity. By stationarity a run with beginning is almost surely finite. If $`\pi_l`$ is the probability of a run of length $`l`$ beginning at a specified index, each age costs at most $`\pi_l`$ and $`\sum l\pi_l\le g`$. For $`b\le\min(l,J)`$ sum the displayed bound using $`(l+1)\sum b\le l(J+1)^2/2`$. The total extra is at most $`(1+1/J)^2gu^2/2`$. Send $`J\to\infty`$ for (3). This is the [common interval argument](../../archive/legacy/raw-common/laws.md#2-starting-outside-the-one-dimensional-union).

Step 8 [uses Steps 2–3]. Suppose neither inequality in (1) holds. Write $`z=\mathbb E[(x)_2 1_{\{y=0\}}]`$. Since $`\mathbb E(x)_2 y\le h^2s`$ and $`(x)_2\ge2(x-1)`$, charging the excess $`(y-1)_+`$ with (2) gives

```math
z\ge h^2 w+2(h-1)(a-w)=:z_0.
```

Off $`\{y=0\}`$ the inequality $`(x)_3\ge 2(x)_2-2x`$ costs at least $`2(h^2-z)-2h(1-a)`$ of the available cubic. On $`\{y=0\}`$ apply Cauchy with weight $`(x-1)_+`$ and the function $`x`$. Using (3),

```math
z^2\le (h^3-2h^2+4z+2h(1-a))\, (a(h-1)+3u^2/4). \tag{4}
```

Step 9 [uses Step 8]. The gap left minus right in (4) increases in $`z\ge z_0`$ because half its derivative is at least $`(1+(h-1)^2)w-3u^2/2>0`$. At fixed $`a,h`$ replace $`w`$ by $`w_0=h-1+u\le w`$. For $`u<1/8`$ we have $`h=1`$ and the reduced gap is at least $`u^2(1-3(1+2u)/4)>0`$.

Step 10 [uses Step 9]. At $`u=1/8`$ write

```math
h-1=(1-u)(i+r)/2,\quad i=0,1,\quad
a=w_0+(1-w_0)b,\quad r,b\in[0,1].
```

At $`z=(1+(h-1)^2)w_0+2a(h-1)`$ the gap is a polynomial of bidegree at most $`(6,2)`$ in $`(r,b)`$. Its minimum Bernstein coefficients at this bidegree for $`i=0,1`$ respectively are $`73/196608`$ and $`107767/15728640`$. To reproduce, evaluate on $`(j/6,k/2)`$ for $`0\le j\le6`$, $`0\le k\le2`$ and solve in each coordinate with matrix $`\binom{n}{l}j^l(n-j)^{n-l}/n^n`$ for degree $`n`$. The basis is nonnegative and sums to one. This contradicts (4) and proves (1). Finite clipping follows by monotone convergence.
