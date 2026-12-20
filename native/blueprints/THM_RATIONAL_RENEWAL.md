# THM_RATIONAL_RENEWAL

[THM_RATIONAL_RENEWAL](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_LIFT_CANCELLATION]. Fix $`L>1,\epsilon>0`$, use $`\lesssim,\gtrsim,\asymp_*`$ allowing uniform $`N^{o(1)}`$ losses along sequences. Let $`1\le M\le N^{1-\epsilon}`$, $`T=N/M`$, $`1\le H\le N^L`$, $`N^\epsilon\le A\le N^L`$, $`Y=NH`$, $`W=AM`$, $`\sigma=1/(T A^2)`$. Take at most $`N`$ distinct integer labels in $`[Y/2,Y]`$.

Call $`\lambda\ge1`$ admissible if on a measurable set $`E`$ of measure $`\gtrsim \sigma/\lambda^2`$ each time $`t`$ admits the following measurable data.
* A reduced $`a/q`$, $`1\le q\le N^L`$, with $`q|qt-a|\lesssim A/(H\lambda)`$.
* A list $`S_t`$ of $`\asymp_* T`$ hits $`(v,n)`$ at distinct centers $`n/v`$, with $`|vt-n|\lesssim1/(W\lambda)`$ and $`(v,n)\lesssim1`$.

Use real lifts, translating numerators appropriately. Suppose $`1`$ is admissible. On a subsequence there is an admissible $`\lambda`$ at which, for each fixed $`\delta>0`$ and some $`\xi>0`$,

```math
\int_E \sum_{1\le m\le T N^{-\delta}}\ \sum_{\substack{j\bmod m\\ B_{m,j}(t)\ge T N^\delta/m}}
B_{m,j}(t)^2\,dt \le N^{-\xi}\frac{\sigma T^2}{\lambda^2},
  \qquad B_{m,j}(t)=\#\{(v,n)\in S_t:m\mid n+jv\}. \tag{1}
```

There is no restriction on the factors of $`m`$ or on the number of approximating grids.

Step 2 [uses Step 1, THM_LIFT_TAIL]. Two distinct centers give $`1\lesssim Y/(W\lambda)`$ by the nonzero determinant. Choose a maximal limiting exponent of admissible $`\lambda`$ over all subsequences, including their choices of data. It is attained on one subsequence by taking one sufficiently large index from each approximating sequence, with all subpower tolerances tending to zero. The raw tail gives $`|E|\lesssim\sigma/\lambda^2`$, since $`\gtrsim T`$ hits remain after deleting any one center. In any row the sum of the squares with $`B_{m,j}\ge2`$ is $`\lesssim T^2`$ by charging distinct pairs. The nonzero determinant is polynomial and divisible by $`m`$, and there are $`\lesssim1`$ digits $`j`$ per pair since $`(v,m)\mid n`$ on a hit and $`(v,n)\lesssim1`$.

Step 3 [uses Steps 1–2]. If (1) fails, pass to a subsequence and dyadic $`m\in[D,2D)`$, $`B_{m,j}\asymp TC/D`$ retaining $`\gtrsim\sigma T^2/\lambda^2`$ integrated mass. We have $`D\le T N^{-\delta}`$ and $`C\gtrsim N^\delta`$. We first disprove such mass whenever, more generally for fixed $`\eta>0`$,

```math
TC/D\ge N^\eta,\qquad C\ge N^\eta,\qquad D A/(H\lambda)\le C N^{-\eta}. \tag{2}
```

Here $`D,C`$ are polynomial. Pigeonhole also $`q\in[Q,2Q)`$ and $`c=(m,a+jq)\in[C_0,2C_0)`$ retaining this mass. Put $`z=(t+j)/m`$ and $`s=m/c`$. The reduced denominator of $`z_0=(a/q+j)/m`$ is exactly $`q s`$, since $`(a,q)=1`$.

Step 4 [uses Step 3]. At fixed $`z`$ there are $`\lesssim C_0+D A/(H\lambda)`$ possible $`m`$ in the retained events. Indeed each such $`m`$ supplies a lattice point

```math
(k,l)=(m q,a+jq),\quad 0<k<4D Q,\quad |kz-l|\lesssim A/(H\lambda Q).
```

Each point costs at most a divisor count. If the points span dimension two, count by area in the symmetric box, using a triangulation including the origin and all points with each nondegenerate lattice triangle of area at least $`1/2`$. Otherwise they all give the same rational $`z_0`$. For any other modulus $`r`$ we must have $`\operatorname{den}(r z_0)\in[Q,2Q)`$, forcing $`(r,qs)\ge s/2`$. Count multiples of divisors of $`qs`$ of that size to get $`\lesssim D/s\lesssim C_0`$. At fixed $`m,z`$ the original time and digit are unique.

Step 5 [uses Steps 3–4, THM_LIFT_TAIL]. The hits above each retained $`z`$ have width $`\lesssim1/(W\lambda D)`$ and distinct centers, using numerator $`(n+jv)/m`$. Thus these $`z`$ have measure

```math
\lesssim \left(\frac N{W\lambda D}\right)^2
  \left(\frac D{TC}\right)^3=\frac{\sigma D}{\lambda^2 C^3}.
```

The level exceeds the mean by a power since $`A\lambda C`$ grows by a power. Change variables using $`dt=m\,dz`$, count returns by Step 4 and multiply by $`(TC/D)^2`$. The retained mass forces $`C\lesssim C_0+D A/(H\lambda)`$, hence $`C_0\gtrsim C`$ by (2).

Step 6 [uses Steps 2–5]. At each $`t`$ remove a possible hit with $`qn=av`$, at most one and negligible in each retained branch. Restrict to cancellation factors of retained branches, all coprime to $`q`$. Let $`S_t(c)`$ count remaining hits with $`c\mid qn-av`$. Then $`\sum_c S_t(c)\lesssim T`$ by the divisor bound. Each retained branch with cancellation $`c`$ uses only such hits. The pair bound in Step 2 within each such subset bounds the sum of squares in the row by $`\lesssim\sum_{c\sim C_0}S_t(c)^2`$. Hence on measure $`\gtrsim\sigma/\lambda^2`$ some $`c\sim C_0`$ has $`S_t(c)\gtrsim T`$.

Step 7 [uses Step 6]. This $`c`$ is prime to $`q`$, so choose $`j_0\bmod c`$ with $`a+j_0 q\equiv0\bmod c`$. All hits in $`S_t(c)`$ lift to $`u=(t+j_0)/c`$ using numerator $`(n+j_0v)/c`$. Centers remain distinct and contents divide the earlier contents. Their errors are $`\lesssim1/(W\lambda C_0)`$. The approximation $`(a+j_0 q)/(c q)`$ reduces to denominator $`q`$, with the earlier approximation error divided by $`c`$. The union of these $`u`$ has measure $`\gtrsim\sigma/(\lambda C_0)^2`$, since each image map $`u\mapsto c u`$ expands measure by at most $`c`$ and there are $`O(C_0)`$ choices. This makes $`\lambda C_0`$ admissible, contradicting Step 2 by (2). This excludes all bands in (2).

Step 8 [uses Steps 2–3]. Return to the supposed failure of (1). On a set of measure $`\gtrsim\sigma/\lambda^2`$, each row supplies $`\gtrsim T^2`$ in its offending band. Choose one content $`g=(v,n)\lesssim1`$ per branch retaining a subpower fraction of its hits, then one $`g`$ retaining $`\gtrsim T^2`$ of the row. Divide those vectors by $`g`$ to primitive representatives and replace each $`m`$ by $`m'=m/(m,g)`$ and $`j`$ by its reduction. This change and its inverse have subpower multiplicity on branch data because $`g`$ is fixed. The new branches are projective directions modulo $`m'`$ since the first coordinate is a unit on each success. There are $`T'\asymp_*T`$ available primitive points of content before division $`g`$ in this row, by the pair bound of Step 2.

Step 9 [uses Step 8, THM_DENSE_CONDUCTOR]. These points lie in a centered ellipse of area $`\lesssim Y/(W\lambda)=T H/(A\lambda)`$ by the shear $`(v,n)\mapsto(v,n-vt)`$. Set $`R=\max(1,N^{\delta/4}H/(A\lambda))`$. If $`D\le2R`$, Step 3 already gives (2) with $`\eta=\delta/8`$, since $`D\gtrsim N^\delta`$ by $`B_{m,j}\lesssim T`$. Otherwise keep one dyadic band of $`m'`$ retaining $`\gtrsim T^2`$. If its lower endpoint is $`\le R`$ the same argument applies since $`m'\asymp_*D`$. In the remaining case apply THM_DENSE_CONDUCTOR at $`\delta/8`$ to this row. The band lies below $`T'N^{-\delta/8}`$, and $`R`$ dominates the ellipse area times $`N^{\delta/8}/T'`$. Each retained direction carries at least $`T'N^{\delta/8}/m'`$ points. As in Step 4 of that proof, discard cells where the tail exceeds half their count using the power saving in the sum of squared tails. The retained score still exceeds a subpower fraction of the original one. The divisor expansion of the truncated count has subpower many terms with coefficients of size at most the modulus ratio $`r/m'`$. So the cell bound at a divisor $`r\le R`$ is at least $`T N^{\delta-o(1)}/r`$ because the original cells have size $`\gtrsim T N^\delta/m'`$.

Step 10 [uses Steps 7,9]. Thus $`\gtrsim T^2`$ distinct pairs per row have such a witness $`r\mid m'`$. Their first coordinates are units modulo $`r`$, so their direction is a digit and all points in its cell return to successes at that digit in the original list on multiplication by $`g`$. Hence the sum of squares over these high digits at $`r\le R`$ is $`\gtrsim T^2`$. Integrate and pigeonhole dyadic modulus and size again. This band satisfies (2) at $`\eta=\delta/8`$, as $`r\gtrsim N^\delta`$ up to subpowers, $`R A/(H\lambda)=N^{\delta/4}`$, and $`r\le T N^{-\delta}`$ originally via divisibility. This contradicts Step 7 and proves (1).
