# Approximate returns on a sublinear number of rational directions

[Main results and proof index](README.md)

This combines [the conditional cubic inequality](finite.md), [the estimate for small groups](many.md) and [the result on dominant groups](pruning.md).

**Theorem.** Fix $`C,\delta>0`$. Let $`V\subset[1,N^C]`$ consist of at most $`N`$ distinct positive integers and have $`p_N(V)\to0`$, where $`p_N`$ is the miss probability at uniform time with hit tests $`\|vt\|\le1/N`$. Suppose all but $`o(N)`$ rows partition into $`K\le N^{1-\delta}`$ groups $`W_i`$ with rational numbers $`r_i`$ of denominators $`s_i`$. Write $`B_i=\max W_i`$. Assume

```math
\sum_i\sum_{v\in W_i}\log\operatorname{den}(v r_i)
  =o(N\log N). \tag{1}
```

Assume also one of the following.
* The $`r_i`$ are distinct and there is a real $`\theta`$ with $`B_i|\theta-r_i|\le N^{-1+o(1)}`$ for each $`i`$.
* We have $`K^2\le N^{1-\delta}`$ and

```math
\operatorname{lcm}(s_i,s_j)\ge N^{1-o(1)}\min(B_i,B_j)
  \quad(i\ne j). \tag{2}
```

* Condition (2) holds and the groups partition into two families of sizes $`K_1,K_2`$. Within each family the directions are distinct and satisfy $`B_i|\theta-r_i|\le N^{-1+o(1)}`$ with a common $`\theta`$ for that family. The two families may use different real numbers. We require

```math
\max(K_1\sqrt{K_2},K_2\sqrt{K_1})\le N^{1-\delta}.
```

Then $`\min_i p_N(W_i)\to0`$. The first alternative implies (2) by rational spacing.

## 1. Fixed groups and the remaining small groups

Discard the exceptional $`o(N)`$ labels. By (1) discard another $`o(N)`$ labels to ensure $`\operatorname{den}(vr_i)\le N^{o(1)}`$ uniformly on each remaining group. This can only decrease $`B_i`$ and preserves both spacing assumptions when present. Omit empty groups. Suppose all groups have avoidance probabilities bounded below on some subsequence. Order them by decreasing $`u_i=2|W_i|/N`$, appending empty groups as necessary. Pass to a subsequence where every fixed $`u_i`$ converges, writing $`u_i^*`$ for its limit. Take $`J_N\to\infty`$ so slowly that

```math
\sum_{i\le J_N}|u_i-u_i^*|\to0.
```

Call $`i\le J_N`$ the first groups and $`i>J_N`$ the tail. A fixed group below means a fixed index, eventually among the first groups. The remaining first groups after any fixed $`j`$ have total raw mass at most $`\sum_{i>j}u_i^*+o(1)`$, tending to zero as $`j\to\infty`$.

On each first group use its own retained count $`C_i`$ as in [the finite proof](finite.md). On the tail as a whole retain a single longest interval per center and pass to the reduced list of [the small-group argument §§1–2](many.md#1-spacing-and-common-grids), preserving the masks, deleting retained mass $`o(1)`$. This is possible since the maximum raw mass of a tail group tends to zero, and the common-grid exclusion and marked pair correlation there require no almost-covering hypothesis. Denote each remaining tail count by $`C_i`$ as well. Moreover, by [the dominant group result](pruning.md), every fixed group or pair of fixed groups has limiting raw mass at most $`1-\kappa`$, since otherwise all but at most $`(1/2+\kappa)N`$ speeds lie in it. Put

```math
Y_i=\mathbf1_{C_i>0},\quad E_i=C_i-Y_i,\quad
m_i=\int C_i,\quad e_i=\int E_i,\quad
Z=\sum_{i>J_N} C_i,\quad t_0=\sum_{i>J_N}m_i,\quad
M=\sum_i m_i.
```

All these symbols stand for the varying quantities unless limits are indicated. Use (3) and (8) of the finite proof, valid also within each tail group since all $`u_i\le1`$ eventually. The probability of $`\sum_iY_i=0`$ tends to zero. For a fixed group whose original retained mean tends to zero we may drop that group at negligible probability cost when testing a limiting inequality, or simply keep its zero limit.

The estimates (4), (5) and (7) in [the small-group proof](many.md) apply to the tail. In particular $`Z^2`$ is uniformly integrable,

```math
\int Z(Z-1)=t_0^2+o(1),\qquad
\int\left(\sum_{i>J_N} E_i\right)^2=o(1). \tag{3}
```

Indeed the sum of the excesses vanishes outside a set of probability $`o(1)`$ by (4) there and is bounded by $`Z`$.

## 2. Mixed estimates with the tail

We use the nonnegative majorants $`C_i^+`$ of [the small-group proof §2](many.md#2-counts-and-a-fourier-majorant) on all groups. Its construction requires only decreasing gcd masks, valid separately for each part here. Write $`m_i^+=\int C_i^+`$. We have $`m_i^+\le(1+o(1))u_i`$ and $`\sum_i(m_i^+-m_i)=o(1)`$. Besides (3), we need

```math
\begin{aligned}
  \int T_i Z&=t_0\int T_i+o(1),\\
  \int T_i T_j Z&=t_0\int T_i T_j+o(1),\\
  \int T_i Z(Z-1)&=t_0^2\int T_i+o(1)
\end{aligned}\tag{4}
```

for fixed distinct $`i,j`$ and bounded functions $`T_i,T_j`$ of the respective counts. In the first two identities one bounded factor may be replaced by the corresponding count.

For clarity first take low-order trigonometric polynomials $`P_i`$ in place of $`T_i`$, with supremum norms $`N^{o(1)}`$, $`\operatorname{den}(n r_i)\le N^{o(1)}`$ and $`|n|\le N^{1+o(1)}\max W_i`$ throughout their supports, and use $`C_k^+`$ in the tail. As in (5) of [the finite proof](finite.md#1-moments), the frequency matrix for three distinct groups has at most $`N^{o(1)}`$ entries per row and per column. This includes the case with fewer than three factors by the two-group spacing estimate. Hence for $`Z^+=\sum_{k>J_N} C_k^+`$,

```math
\begin{aligned}
  \int P_i Z^+ &=\int P_i\int Z^+ + O(K N^{-1+o(1)}),\\
  \int P_i P_j Z^+ &= \int P_iP_j\int Z^+ + O(K N^{-1+o(1)}).
\end{aligned}\tag{5}
```

Indeed the terms with a nonzero frequency on the tail factor cost $`N^{-1+o(1)}`$ for each tail index. Similarly for

```math
U^+=\sum_{\substack{k,\ell>J_N\\k\ne\ell}} C_k^+ C_\ell^+,\qquad
U=\sum_{\substack{k,\ell>J_N\\k\ne\ell}} C_k C_\ell
```

we have

```math
\int P_i U^+=\left(\sum_{\substack{k,\ell>J_N\\ k\ne\ell}}m_k^+m_\ell^+\right)\int P_i
  +O(H N^{-1+o(1)}). \tag{6}
```

Here $`H=K`$ in the first alternative, $`H=K^2`$ in the second, and $`H=K+\max(K_1\sqrt{K_2},K_2\sqrt{K_1})`$ in the third. For triples with all frequencies nonzero apply [the incidence bound](many.md#3-distinct-groups-in-the-third-moment) globally. Its hypotheses hold on $`P_i`$ too, since it satisfies the same order and frequency bounds and the group itself obeys the same spacing assumptions. Use $`N^{-1+o(1)}`$ on one tail factor and Cauchy on the other and $`P_i`$. For a triple meeting both families in the third case, choose that bounded coefficient on a tail factor in the repeated family, always possible since there are two tail factors. For triples with one zero frequency and a nonzero tail frequency, use common frequency spacing as in the same proof. If the zero frequency is on $`P_i`$, sum the bound $`N^{-2+o(1)}`$ over the $`K^2`$ pairs. Otherwise sum $`N^{-1+o(1)}`$ over the at most $`K`$ choices of nonconstant tail factor and use the bounded total of the tail means. Smoothing truncation errors are negligible in these estimates. In particular $`Z^+\ge Z`$, $`U^+\ge U`$ and

```math
\int(Z^+-Z)+\int(U^+-U)=o(1)
```

by (3), since $`\sum_{k>J_N}\int C_k(C_k-1)=o(1)`$ and $`\sum_{k>J_N}(m_k^+)^2=o(1)`$.

Take $`P_i`$ to approximate $`T_i`$ in ordinary $`L^2`$ as in [the finite proof](finite.md#1-moments). The uniform denominator bounds permit all additional factors in the Fourier support cutoffs to be $`N^{o(1)}`$ as used above. The same support conclusions apply to any fixed power or product of $`P_i`$ and its complex conjugate. Thus (5) and (6) apply with $`|P_i|^2`$ in place of $`P_i`$ and $`|P_j|^2`$ in place of $`P_j`$. All the main terms for these second moments are bounded by the ordinary $`L^2`$ bounds, except possibly for $`\int |P_i|^2 |P_j|^2`$. This latter quantity might have large spikes on the intersection of the two sets of frequencies, so we make the replacement one factor at a time.

In fact $`\int |P_i-T_i|^2 Z^+=o(1)`$. To verify this, $`Z^+`$ is uniformly integrable since $`Z`$ has bounded second moment and $`\|Z^+-Z\|_1=o(1)`$. First moments against $`P_i`$ can be replaced by first moments against $`T_i`$ at cost $`o(1)`$ by convergence in probability and the bounded second moment of $`P_i`$ under $`Z^+`$. Consequently the first line of (4) holds for every fixed bounded $`T_i`$, in particular for $`|T_i|^2`$. Equation (5) applied to $`|P_i|^2`$ now gives

```math
\int |P_i|^2 Z^+=\int |T_i|^2 Z^++o(1).
```

The mixed term converges by the same first-moment replacement, since $`T_i`$ is bounded. This proves the weighted $`L^2`$ convergence, so the product $`P_iP_j`$ can be replaced by $`T_i T_j`$ in (5) by weighted Cauchy. Equation (6) needs just the first-moment replacement, since $`U^+`$ is uniformly integrable by comparison with $`U\le Z^2`$ and the vanishing $`L^1`$ difference. Finally $`Z(Z-1)-U`$ is nonnegative with integral $`o(1)`$. This proves (4) for the bounded factors.

We have $`\int C_i Z\le m_i t_0+o(1)`$ by the majorants and the two-group frequency estimate, summing over the tail. On the other hand $`\int\min(C_i,M_0) Z=t_0\int\min(C_i,M_0)+o_{M_0}(1)`$ for each fixed $`M_0`$ by the first line of (4). The difference is at most $`O(1/M_0)+o_{M_0}(1)`$ by the ordinary second moment of $`C_i`$. This proves the asserted extension of the first two lines with one count as factor.

## 3. Summing the cubic inequalities

Here is the passage from (4) to the inequalities of [the finite proof](finite.md). As there, condition on a miss of group $`1`$ in the case of a larger mass, writing $`A=1-Y_1`$. Use the remaining indices $`I`$ in that case, all indices otherwise. Write $`B`$ for $`A`$ or $`1-A`$ when conditioning, or identically one without conditioning. Put $`\lambda=\sum_{i\in I}m_i`$ and $`n=\sum_{i\in I}Y_i`$. Then

```math
\begin{aligned}
  \int B n&=\lambda\int B-\sum_{i\in I}\int B E_i+o(1),\\
  \sum_{i\ne j\in I} c_{ij}\int B Y_i Y_j
  &\ge\sum_{i\ne j\in I} c_{ij}
    \left(m_i m_j\int B-m_i\int B E_j-m_j\int B E_i\right)-o(1),\\
  \int(n)_3&\le
    \sum_{i\ne j\in I}(\lambda-m_i-m_j)\int Y_iY_j+o(1).
\end{aligned}\tag{7}
```

Here $`\sum_{i\ne j\in I}`$ means ordered distinct indices in $`I`$, the coefficients $`c_{ij}=c_0-(\lambda-m_i-m_j)`$ are nonnegative with $`c_0`$ fixed, and $`(n)_3=n(n-1)(n-2)`$. Also in the conditional case $`\int A E_i\ge(1-m_1)e_i-o(1)`$ with errors summable against bounded coefficients in the lower bounds.

To verify the summation, terms with all indices fixed follow from [the moment rule there](finite.md#1-moments). For the first two lines involving the tail, we can replace $`\sum_{i>J_N}Y_i`$ by $`Z`$ with vanishing $`L^2`$ cost by (3), so also in squared expressions. Sums of diagonal corrections replace $`\sum_{i>J_N}Y_i^2`$ by $`Z`$, since those indicators square to themselves.

Thus (4) proves the required estimates for two tail indices and for one fixed and one tail index. In the latter case the first moments against a fixed test $`B Y_i`$ or $`B E_i`$ are covered by (4). Indeed $`E_i=C_i-Y_i`$. One may drop $`m_j`$ within coefficients when $`j`$ ranges over the tail, since $`\max_{j>J_N}m_j=o(1)`$ and all corresponding pair sums are bounded. The sum of tail excess means tends to zero.

For the last line write its left side as an ordered sum of $`\int Y_i Y_j Y_k`$ over distinct indices. It is enough to replace the third factor by its corresponding mean in the upper bound, after summing.
* If exactly one of the indices is in the tail, replace its aggregate by $`Z`$ and apply (4). If the third index $`k`$ is fixed use $`Y_k\le C_k`$ and the identity with one count as a factor.
* If exactly two are in the tail, their aggregate pairs multiplied by a fixed indicator $`Y_i`$ have integral $`t_0^2\int Y_i+o(1)`$ by (3)–(4). This suffices whichever index is the third, since $`\int Y_i\le m_i`$.
* For three tail indices use the upper bound $`t_0^3+o(1)`$ from [the distinct triple estimate](many.md#3-distinct-groups-in-the-third-moment). The right side restricted to three tail indices is $`t_0^3+o(1)`$ by (3) and $`\max_{j>J_N}m_j=o(1)`$.

Finally terms involving first groups outside any fixed prefix have total cost bounded by a constant times the total raw mass of those groups plus $`o(1)`$. Indeed replace indicators and excesses by counts for upper bounds, and use the nonnegative majorants on distinct pairs and triples. Their main terms are products of masses bounded by $`(1+o(1))u_i`$. The sum of the absolute Fourier errors tends to zero as in [the triple estimate](many.md#3-distinct-groups-in-the-third-moment). This also justifies ignoring those terms in the first two lines and in the excess estimate. Let the fixed prefix grow. This proves (7).

## 4. Conclusion

Pass to further subsequences for the total retained mass and every fixed mass, avoidance probability and excess mean. We keep the same notation for their limits in this section. By the bound in §1 every fixed mass is below one and every pair of fixed masses has sum below one.

Take a largest limiting mass if any is positive, reindexing fixed groups if needed. By §1 the omitted first groups after any fixed large cutoff have arbitrarily small total mass, so the limiting largest mass is attained if positive.

If there is no positive fixed mass but some $`u_i^*>0`$, the total retained mass is strictly below two. If also all $`u_i^*=0`$, the [small-group theorem](many.md) already gives a contradiction.

Apply the cubic arguments of [the finite proof §§3–5](finite.md#3-no-mass-exceeds-one-half) using (7) above. The count of hit groups $`n`$ need not be bounded, but the polynomials there are nonpositive away from the event of no hit and bounded above on that event. Their means are controlled by (7). We give details of the limiting arithmetic.
* If every fixed mass is at most $`1/2`$, the limit of $`S_j=\sum_i m_i^j`$ for $`j=2,3`$ is the sum over the fixed masses only, while $`M`$ includes the tail. The limiting excess terms are also supported only on fixed groups, by (3) and (8) of the finite proof. The same square concentration bounds hold for these sums, using $`\sum_{\text{fixed}}m_i\le M`$. Thus (9) there gives a contradiction when $`d=2-M>0`$. When $`d=0`$ and some fixed mass is positive, equality in the square concentration bound at any positive mass would require two fixed masses of $`1/2`$ and at least one further fixed positive mass. This was ruled out above. Thus if any fixed mass lies strictly between zero and $`1/2`$, the strict bound $`(-L_i)_+<1-2m_i`$ there gives the contradiction. If the only positive fixed mass is one copy of $`1/2`$, then $`S_2\le1/2`$ and $`S_2-2S_3=0`$. At each positive fixed mass, $`L_i=1-S_2\ge1/2`$ and $`e_i>0`$ by the packing gap since $`d=0`$. Keep the resulting positive term in the lower bound (9) of the finite proof. This again gives a contradiction.
* If the largest mass $`1-r`$ exceeds $`1/2`$, the pair constraint bounds every other fixed mass by $`r`$. The remaining sum $`\lambda`$ includes the tail. In $`v,w`$ only the fixed masses contribute in the limit, giving $`D\ge0`$ and $`J=rv-w\ge0`$ as before. The lower bound (10) there follows from (7), including the excess bound from conditioning on the largest group. The polynomial parameter is chosen using limiting quantities, so all coefficients are fixed or convergent. The same calculation through (12) gives a strictly positive lower bound if $`d>0`$ or $`J>0`$. For $`d=0`$, the first group has no repeated-center loss in the limit, so the packing gap gives $`p=\int(1-Y_1)>r`$. The derivative of $`G`$ in $`p`$ is strictly positive in §5 there. This gives the contradiction even if $`J=0`$.

This proves the theorem.
