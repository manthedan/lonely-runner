# THM_STATIONARY_WORDS

[THM_STATIONARY_WORDS](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_STATIONARY_WORD_LP, OBJ_MU_STAR_G2].** For each $`n\ge2`$ take $`M=n^2,\ K=512n`$. For integers $`n\le j\le2n`$ put $`p=j/n^2`$. Test feasibility of a probability law on words $`(X_i)_{0\le i<2M}`$ of integers in $`[0,K]`$ such that every consecutive subword of length $`n`$ has positive sum. The linear constraints on word probabilities are

```math
p-p^2/K\ \le\ \mathbb E X_i\ \le\ p,\qquad
\mathbb E[X_i(X_k-1_{\{i=k\}})]\le p^2
  \quad(0\le i,k<2M). \tag{1}
```

Let $`j_n`$ be the least feasible $`j`$. No consistency or stationarity of subword distributions is required.

2. **Step 2 [uses 1, THM_ADJACENT_JITTER]. Theorem.** The infimum $`\mu_*`$ for stationary simple point processes on $`\mathbb R`$ with intensity $`\mu`$, ordered factorial measure at most $`\mu^2\,dx\,dy`$ and almost surely nonempty $`(0,1)`$ is attained. It is the computable real

```math
\mu_*=\lim_{n\to\infty}j_n/n,\qquad
  \frac{j_n-1}{n}\le\mu_*\le
  (n+1)\frac{j_n+5/4}{n^2}. \tag{2}
```

Thus finite rational linear programs give both upper and lower approximations with error at most $`5/n`$ between the bounds. The number of words is large. This gives no closed form for the value.

3. **Step 3 [uses 1]. Lower bound.** Every $`\mu>\mu_*`$ is admissible by compressing a process of smaller intensity, since the compression preserves the factorial bound and retains coverage. Take $`\mu=j/n`$ and count points in the consecutive cells $`[i/n,(i+1)/n)`$. The counts have mean $`p`$, the factorial bounds in (1), and cover every required subword by stationarity. Cap each at $`K`$, losing mean at most $`p^2/K`$ by $`(a-K)_+\le a(a-1)/K`$ for integer $`a\ge0`$. All pair upper bounds persist. Thus every $`j/n>\mu_*`$ passes, including $`j=2n`$ by [Adjacent Jitter](THM_ADJACENT_JITTER.md). As $`\mu_*\ge1`$ by the first moment on a unit window, the lower bound in (2) follows.

4. **Step 4 [uses 1]. Restoring intensity.** For any feasible word add to cell $`i`$ an independent Bernoulli count with mean $`\delta_i=p-\mathbb E X_i`$. These are probabilities since $`p\le1`$. This gives constant mean $`p`$ on the word. Each ordered factorial expectation, including at the same cell, increases by at most

```math
p(\delta_i+\delta_k)\le 2p^3/K\le1/(32M^2). \tag{3}
```

For unequal cells the increase is $`p(\delta_i+\delta_k)-\delta_i\delta_k`$, and at equal cells it is $`2\delta_i(p-\delta_i)`$.

5. **Step 5 [uses 4].** Make a stationary binary sequence on $`\mathbb Z`$ by splitting into consecutive blocks of $`m`$ cells with a uniform shift modulo $`m`$ and marking one independently uniform cell per block. Its mean is $`1/m`$ and at positive distance $`h`$ the product expectation is

```math
\frac{1-(1-h/m)_+}{m^2}, \tag{4}
```

since the probability of being in the same block is $`(1-h/m)_+`$. At distance zero the factorial expectation is zero, also given by (4). Use two independent such sequences $`C,D`$ with respective block lengths $`M,4M`$.

6. **Step 6 [uses 4,5]. Assembly.** Cut at every cell marked by $`C`$, starting a new segment at that cell. Each segment has at most $`2M-1`$ cells. On each use the prefix of an independent restored word of the required length, independently of the cuts. Write $`Y`$ for this stationary sequence of counts, with the words chosen independently of $`D`$. Then $`Z=Y+C+D`$ has no $`n`$ consecutive empty cells: any $`n`$ cells not meeting a cut lie in one segment. Its mean is

```math
p'=p+1/M+1/(4M).
```

7. **Step 7 [uses 6].** Conditional on the cuts each cell in $`Y`$ has mean $`p`$, so even its cross terms with $`C`$ are products of means. At distance $`h`$ the two-cell factorial expectation for $`Y`$ is at most $`p^2+1_{\{h<2M\}}/(32M^2)`$ by (3) and independence of different words. The $`C`$ term is at most $`1/M^2`$, and the $`D`$ term in (4) falls short of $`1/(4M)^2`$ by at least $`1/(32M^2)`$ for $`h<2M`$. Thus at every distance, including zero, $`Z`$ has ordered factorial expectation at most $`(p')^2`$.

8. **Step 8 [uses 3,7].** Place $`Z_i`$ independent uniform points in $`[i,i+1)`$, independently over cells given $`Z`$. This gives a simple locally finite process with density $`p'`$ and ordered factorial density bounded by $`(p')^2`$, since conditional on counts the cell-pair intensities are the count products off the diagonal and factorial products on the diagonal. A uniform global phase makes the process stationary, as in Adjacent Jitter Step 3. All gaps are strictly below $`n+1`$ almost surely. Divide locations by $`n+1`$ for the upper bound (2). Subtracting the lower bound gives at most $`(17/4+5/(4n))/n\le5/n`$. There are finitely many rational tests at each $`n`$, decidable for example by elimination.

9. **Step 9 [uses 8]. Attainment.** Take the processes of Step 8. Their laws are tight on locally finite counting measures with the vague topology, allowing multiplicities. Indeed on an exhaustion by bounded open intervals use the mean bound to impose simultaneous count bounds of arbitrarily high probability, giving compact sets by diagonal extraction. In a subsequential weak limit stationarity persists. Uniform second moments of local counts give uniform integrability for the intensity, hence the limiting intensity $`\mu_*`$. For a continuous nonnegative compactly supported pair test, the ordered factorial integral is continuous on counting measures, being the integral against the product minus the one-point diagonal. Lower semicontinuity of expectation passes the bound $`\mu_*^2\,dx\,dy`$, in particular ruling out multiplicities. The event that $`[0,1]`$ is empty is open and had probability zero, so its limit probability is zero. Endpoints are null by intensity. This gives the claim.

10. **Step 10 [uses 1,4–8].** The [oracle](../oracle.py) checks finite capping, restoration and guard inequalities, including joint probabilities at all relevant cut offsets in small cases. These tests avoid enumerating the exponentially large sets of words.


11. **Step 11 [uses 1]. Small exact instance.** At $`j=n`$ every length-$`n`$ sum must equal one almost surely by the upper means, so the word is binary with period $`n`$, and the lag-$`n`$ product expectation is $`1/n>1/n^2`$. Hence $`j_n>n`$. For $`n=2`$, take nine independent fair bits and let each word cell be the indicator of a nondecrease from its bit to the next. There cannot be two consecutive zeros. Each mean is $`3/4`$, each adjacent product has mean $`1/2`$ and more distant cells are independent. This proves $`j_2=3`$.
