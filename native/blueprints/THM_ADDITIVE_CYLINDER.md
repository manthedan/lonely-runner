# THM_ADDITIVE_CYLINDER

[THM_ADDITIVE_CYLINDER](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_ADDITIVE_CYLINDER]. Take $`N\to\infty`$, $`\lesssim,\gtrsim,\asymp_*`$ up to uniform $`N^{o(1)}`$, and

```math
1\le h\lesssim\sqrt N,\quad N^\epsilon\le A\le W\lesssim\sqrt N,\quad
T=NA/W,\qquad \sigma=1/(TA^2)
```

for fixed $`\epsilon>0`$. Let $`V\subset[Nh/2,Nh]`$ have $`\le N`$ distinct integers. A sample on a sublist means $`\gtrsim T`$ hits $`|vt-n|\lesssim1/W`$ survive deleting all hits at a most populated center $`n/v`$, on a set of times modulo one of Haar measure $`\gtrsim\sigma`$. Exclude on every subsequence centered integral progressions
$`\{bi+cj: |i|\le I,|j|\le J\}`$ of volume $`(2I+1)(2J+1)\lesssim N`$ containing $`\gtrsim N`$ labels from $`V`$.

Step 2 [uses Step 1]. No sublist $`U\subset V`$ with $`|U+U|\lesssim N`$ supports a sample. Moreover there are $`\delta>0`$ and $`V'\subset V`$ of additive energy at most $`N^{3-\delta}`$ such that, outside a set of measure $`\le\sigma N^{-\delta}`$, $`V\setminus V'`$ contributes at most $`TN^{-\delta}`$ **distinct** centers even at radius $`N^\delta/W`$. Thus any sample on $`V`$ retains a sample on $`V'`$ at the same $`W,A`$.

Step 3 [uses THM_GRID_INPUT, THM_TERMINAL_FLOW]. First take $`hW\le N^{1-\eta}`$ for fixed $`\eta>0`$. Let $`E`$ be any measurable event with $`\gtrsim T`$ distinct centers from $`V`$ at radius $`\lesssim1/W`$, so $`|E|\lesssim\sigma`$. For any measurable $`|F|\le1`$ on the circle with $`\int |F|^2\le1/N`$ we claim, for some fixed integer $`k`$ and $`c>0`$ independent of $`F`$,

```math
\int_E\sum_{1\le m\le W}|F(mt)|^k\,dt\le \sigma A N^{-c}. \tag{1}
```

Step 4 [uses THM_TERMINAL_FLOW Steps 1–3]. For some $`\xi,c_0>0`$ the integral counting terms with $`|F(mt)|\ge N^{-\xi}`$ is at most $`\sigma A N^{-c_0}`$. Otherwise take $`\xi,c_0\downarrow0`$ along a diagonal and choose a dyadic $`P\le W`$ with $`\gtrsim\sigma A`$ integrated marks. Use the common target $`Z=\{|F|\ge N^{-\xi}\}`$ of measure $`\lesssim1/N`$. With $`\mu=NP/W`$ the proof of Terminal Flow Step 3 gives

```math
\mu=P T^2\sigma A\lesssim |Z|\mu^2+|Z|^{1/3}\mu^{4/3}.
```

Indeed its weighted pair count is integrated just on $`Z`$. Equivalently take $`A'=(N/\mu)^{1/3}`$ there, so $`\sigma'=1/N`$. Hence $`P\asymp_* W`$.

Step 5 [uses THM_TERMINAL_FLOW Step 2, THM_LOW_HITS_INPUT]. Now set $`A'=1`$ in Terminal Flow. Its first geometric hypothesis holds by Step 3. We obtain $`R=P/A\asymp_* W/A`$ and $`\gtrsim TR\asymp_*N`$ distinct centers at radius $`\lesssim R/W`$ on measure $`\gtrsim\sigma/R\asymp_*1/(NA^2)`$. This gives a sample at width parameter $`A`$ with excess $`A`$ and quotient one, contradicting Low Hits Input. This proves Step 4. The remaining part of (1) is at most $`N^{-(k-2)\xi}W/N=N^{-(k-2)\xi}\sigma A^3`$ by Haar invariance. Take $`(k-2)\xi>2`$.

Step 6 [uses THM_PRIME_DESCENT, THM_GRID_INPUT]. Suppose $`U`$ as in Step 2 supports a sample. On a subsequence we can suppose $`hW\le N^{1-\eta}`$ with fixed $`\eta>0`$, allowing a change of $`W,A`$ **on this same list $`U`$**. Indeed if $`h,W`$ both have exponent $`1/2`$, use Prime Descent on $`U`$, which yields a sample on $`U`$ at a strictly smaller width exponent with a positive excess exponent. Grid Input now gives $`|U|\asymp_*N`$ and a set $`E`$ of measure $`\gtrsim\sigma`$ as in Step 3 with these hits from $`U`$.

Step 7 [uses Step 6]. Write $`S_j=jU`$ for the sum of $`j`$ copies. For every fixed $`j`$ we have $`|S_j|\lesssim N`$. To verify, choose a nonempty $`D\subset U`$ minimizing $`L=|D+U|/|D|\lesssim1`$. Then $`|D+C+U|\le L|D+C|`$ for each finite $`C`$: order its elements and denote by $`D_c`$ the elements giving new sums $`d+c`$. The number of new sums in $`D+C+U`$ at that step is at most $`|D+U|-|(D\setminus D_c)+U|\le L|D_c|`$. Iterate with $`C=S_j`$. This is the argument of [Peak Energy §3](../../archive/legacy/peak-energy/progressions.md#3-bounded-repeated-sums-and-the-converse) with the other sign.

Step 8 [uses Steps 3–7]. Take $`k`$ from (1) and form the nonnegative function on the integers

```math
\nu=|U|^{-k} 1_{S_{k+1}}*1_{-U}^{*k},\qquad F(t)=N^{-1}\sum_{v\in U}e^{2\pi i vt}.
```

Every $`v\in U`$ has $`\nu(v)=1`$ by considering all $`k`$ summands. Its mass is $`\lesssim N`$ and its Fourier transform has modulus $`\lesssim N |F(t)|^k`$. Parseval gives $`\int |F|^2\le1/N`$. Choose an integer $`K\le W`$, $`K\asymp_*W`$, so the retained hits satisfy $`|vt-n|\le1/(4K)`$. With the Fejér kernel of order $`K`$, constant coefficient one, we get throughout $`E`$

```math
A\lesssim KT/N\lesssim N^{-1}\sum_{v\in\mathbb Z}\nu(v)\mathcal K_K(vt)
  \lesssim 1+\sum_{1\le m<K}|F(mt)|^k.
```

The kernel is nonnegative and $`\gg K`$ on the retained hits. Since $`A`$ grows by a power and $`|E|\gtrsim\sigma`$, (1) gives a contradiction.

Step 9 [uses Step 8]. At the **original** scales there is $`\gamma\in(0,\epsilon/4)`$ such that every $`U\subset V`$ with $`|U+U|\le N^{1+\gamma}`$ contributes $`\ge TN^{-\gamma}`$ distinct centers at radius $`N^\gamma/W`$ only on a set of measure $`\le\sigma N^{-\gamma}`$. Otherwise take $`\gamma\downarrow0`$ on a diagonal and delete one of the distinct centers. This gives the sample excluded in Step 8.

Step 10 [uses Step 9]. Greedily remove sublists of size $`\ge N^{1-\gamma/4}`$ satisfying this sumset bound until none remain. There are at most $`N^{\gamma/4}`$ removals, so the discarded union satisfies the claim of Step 2 with any $`\delta\le\gamma/2`$ by subadditivity for distinct centers. Denote the remainder by $`V'`$.

Step 11 [uses Step 10]. Its energy $`\sum_d |V'\cap(V'+d)|^2`$ saves a power. Otherwise on some subsequence it is $`\gtrsim N^3`$. The elementary [four-step proof](../../archive/legacy/peak-energy/progressions.md#2-a-subset-with-few-differences) supplies $`B\subset V'`$ with $`|B|\gtrsim N`$, $`|B-B|\lesssim N`$. Indeed keep popular differences at half the energy divided by $`|V'|^2`$, giving a bipartite graph of density $`\rho\gtrsim1`$. A random neighborhood has expected size $`\rho|V'|`$ and at most $`\rho^3|V'|^2/256`$ ordered pairs with fewer than $`\rho^3|V'|/256`$ common neighbors in expectation. Choose one of size at least half its mean and at most a sixteenth of its squared size in such pairs. Delete vertices bad with more than a quarter of the neighborhood. Between any two remaining vertices there are $`\gtrsim N^3`$ four-step walks via a good intermediate vertex and common neighbors on each side. Each difference has that many representations by four signed popular differences, proving the bound. By Step 7 applied with $`-B`$ as the summand and $`D\subset B`$, $`|B+B|\lesssim N`$, contradicting termination.

Step 12 [uses Steps 10–11, THM_GRID_INPUT]. Reduce $`\delta`$ to give the energy bound too. On any original sample retain $`\gtrsim T`$ distinct centers on measure $`\gtrsim\sigma`$ by Grid Input. After removing the exceptional set and the discarded labels, $`\gtrsim T`$ distinct centers remain, proving the last assertion.
