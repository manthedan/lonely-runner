# A dominant group or pair

[Main results and proof index](README.md)

Let $`V\subset[1,N^C]`$ consist of at most $`N`$ distinct integers. Suppose all but $`o(N)`$ speeds partition into $`K\le N^{1-\delta}`$ nonempty groups $`W_i`$, for fixed $`C,\delta>0`$. Use rational numbers $`r_i`$ of reduced denominators $`s_i\le N^{O(1)}`$. Write $`B_i=\max W_i`$ and $`q_v=\operatorname{den}(v r_i)`$ on $`W_i`$. Assume

```math
\sum_{v\in\bigcup_i W_i}\log q_v=o(N\log N),\qquad
\operatorname{lcm}(s_i,s_j)\ge N^{1-o(1)}\min(B_i,B_j)
  \quad(i\ne j). \tag{1}
```

**Theorem.** Use the absolute constant $`\kappa>0`$ of [the comparison at several times](../uniform-turnover/transfer.md#1-a-common-comparison). Suppose $`V`$ almost covers. If one group or a pair of groups leaves at most $`(1/2+\kappa)N`$ speeds outside, then that group or pair alone almost covers, and in the case of a pair the smaller of their individual miss probabilities tends to zero.

One may replace the allowance by $`(1/2+\kappa/2+o(1))N`$ if an unspecified $`o(N)`$ labels are omitted in the count of exceptions. In particular two groups subject to (1) and both of size $`(1/2+o(1))N`$ cannot together almost cover. There is no assumption here that the groups have a positive fraction of rows with $`q_v=1`$.

## 1. A mixed estimate

Delete the exceptional rows and then, by Markov's inequality applied to $`\log q_v`$, another $`o(N)`$ rows to ensure $`q_v\le N^{o(1)}`$ uniformly. This changes any miss probability by $`o(1)`$ and preserves the spacing condition, retaining the old $`B_i`$ as upper bounds. Denote by $`I`$ the chosen one or two indices and put $`W=\bigcup_{k\notin I} W_k`$. Let $`F_i(t)`$ indicate a miss by $`W_i`$ at uniform time $`t`$ on the circle. Write

```math
F_{i,u}(t)=F_i(t)F_i(t+u),\qquad F_u(t)=\prod_{i\in I}F_{i,u}(t).
```

Over $`W`$ retain one interval per real center, choosing the widest. Let $`Z_u(t)`$ count the retained intervals containing both $`t`$ and $`t+u`$, in real lifts. For $`0\le u\le 4/N`$ this is a count on the same centers translated by $`-u/2`$, with new lengths

```math
(2/(Nv)-u)_+.
```

We have $`\|Z_u\|_2=O(1)`$ uniformly, since $`Z_u\le Z_0`$ and [the weighted variance estimate](../fixed-height/scales.md) applies to $`Z_0`$. We claim, uniformly in these $`u`$,

```math
\int F_u Z_u=\int F_u\int Z_u+o(1). \tag{2}
```

First replace each $`F_{i,u}`$ by any trigonometric polynomial $`P_i`$ with

```math
\|P_i\|_\infty\le N^{o(1)},\qquad
\operatorname{den}(nr_i)\le N^{o(1)},\quad |n|\le N^{1+o(1)} B_i
  \quad\text{on its frequencies}. \tag{3}
```

Constants, conjugates and any fixed products on the same index satisfy the same conditions.

For a speed $`v\in W_k`$ with $`k\notin I`$, its retention mask depends only on $`\gcd(j,v)`$ at center $`j/v`$. Expand it by Möbius inversion in the form $`\sum_{d\mid v,\ d\mid j} c_{v,d}`$ with $`|c_{v,d}|\le\tau(v)`$. Keep just $`d\le D=N^{o(1)}`$, choosing $`D`$ so large that

```math
(1+\prod_{i\in I}\|P_i\|_\infty)\max_{v\in V}\tau(v)^2=o(D).
```

The total $`L^1`$ cost on all speeds is $`O(\max_v\tau(v)^2/D)`$ since centers with $`d\mid j`$ contribute at most $`2/(Nd)`$ in mean before multiplying by the coefficient. Thus truncation is negligible on both sides of (2).

For group $`k`$ the truncated expansion has frequencies $`\ell`$ divisible by $`v/d`$ when the corresponding term is nonzero. Therefore $`\operatorname{den}(\ell r_k)\le Dq_v\le N^{o(1)}`$. At each nonzero frequency of polynomial size its Fourier coefficient is bounded in absolute value by

```math
N^{-1+o(1)}\min(1,NB_k/|\ell|). \tag{4}
```

Indeed each subgrid contributes at most $`\tau(v)(v/d)\min(2/(Nv),1/(\pi|\ell|))`$. Only $`N^{o(1)}`$ choices of $`(v,d)`$ occur since $`v/d\mid\ell`$.

Suppose first $`I=\{i,j\}`$. Write $`n,m`$ for the frequencies of $`P_i,P_j`$, so $`\ell=-n-m`$. Use the block $`0<|\ell|\le NB_k`$ with $`T=1`$ and the dyadic blocks $`TNB_k/2<|\ell|\le TNB_k`$ with $`T>1`$. For fixed $`n`$ the number of possibilities for $`m`$ is at most $`T N^{o(1)}`$ per block. Indeed

```math
s_j\mid m d_j,\qquad s_k\mid(n+m) d_k
```

for some $`d_j,d_k\le N^{o(1)}`$. With $`d_j,d_k`$ fixed, the spacing is at least $`\operatorname{lcm}(s_j,s_k)/(d_jd_k)`$. The constraints on $`m,\ell`$ give an interval of length at most $`T N^{1+o(1)}\min(B_j,B_k)`$, proving the bound by (1). The same estimate holds on $`n`$ for fixed $`m`$. By Cauchy and Parseval the sum of $`|\widehat P_i(n)\widehat P_j(m)|`$ over the allowed pairs is at most $`T N^{o(1)}\|P_i\|_2\|P_j\|_2`$. It follows from (4) that the nonzero $`\ell`$ contribution is $`O(N^{-1+o(1)})`$ per group and block. With one index $`i`$ only, take $`m=0`$ and use the same count on $`n`$.

Only $`O_C(\log N)`$ blocks occur by (3), so summing over $`K\le N^{1-\delta}`$ groups costs $`o(1)`$. The $`\ell=0`$ terms give precisely the product of the integrals. This proves (2) for the polynomial tests.

## 2. Replacing the tests

We can choose $`P_i`$ satisfying (3) with $`\|P_i-F_{i,u}\|_2=o(1)`$ uniformly in $`u`$. Indeed the [logarithmic frequency estimate and variation bound](../period-two/spectral.md#1-a-logarithmic-moment) there for $`F_i`$ hold up to absolute constants also for $`F_{i,u}`$. Under any shift a change of the product requires a change of at least one translated factor, and the variation is at most twice the original. Use [the projection and Fejér approximation](../period-two/two.md#6-replacing-the-tests), with the order and frequency cutoffs chosen to dominate the subpower bounds above and still be $`N^{o(1)}`$ and $`N^{1+o(1)}B_i`$ respectively.

The one-factor assertion of (2) passes directly to $`F_{i,u}`$ by $`\|Z_u\|_2=O(1)`$. It applies also to $`|P_i|^2`$, by (3). Hence

```math
\int |P_i-F_{i,u}|^2 Z_u=o(1).
```

Indeed the integrals of $`|P_i|^2`$ and $`F_{i,u}^2=F_{i,u}`$ against $`Z_u`$ differ by $`o(1)`$ by the one-factor estimates. The integral of $`(P_i-F_{i,u})F_{i,u}Z_u`$ is $`o(1)`$ by ordinary Cauchy. Weighted Cauchy now permits replacing both factors in the two-factor assertion since $`\int |P_i|^2 Z_u=O(1)`$. This proves (2).

## 3. Excluding the miss event

Suppose along a subsequence the probability that all the chosen groups miss is bounded below. Apply [the comparison lemma](../uniform-turnover/transfer.md#1-a-common-comparison) to the time circle, using that simultaneous miss as both $`E`$ and $`F`$ there. The outside list $`W`$ has $`\beta=2|W|/N\le1+2\kappa`$ and covers almost all of this miss event. For every $`u`$ in the required range $`F_u`$ indicates $`E_u`$ in that lemma. The common-hit indicator is bounded by $`Z_u`$ since any interval containing both times lies in a widest interval with the same center. Also

```math
\int Z_u\le\sum_{v\in W}v(2/(Nv)-u)_+
  =\beta-\sum_{v\in W}\min(vu,2/N).
```

Equation (2) therefore gives the required upper bound. At $`u=0`$ it implies $`\beta\ge1-o(1)`$, so the chosen groups together have at most $`(1/2+o(1))N`$ speeds. The miss probability is thus at least the absolute $`p_*`$ used in that comparison. The lemma gives a contradiction.

For a pair of chosen groups, apply the one-group assertion anew to the almost-covering pair, choosing its larger group since the other has at most $`N/2`$ speeds. Restoring the discarded rows can only improve coverage. This proves the theorem.
