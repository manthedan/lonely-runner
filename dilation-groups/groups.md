# Conditional pair moments for bounded groups of ratios

[Main results and proof index](README.md)

This note applies [the real dilation lemma](spectral.md) to the averages of sparse counts. We need an extra condition controlling the rational ratios in the sparse list. Everything below concerns **conditional moments in a limiting law**.

## 1. Statement

Use the polynomial size, energy and sparse pair assumptions on $`W`$ from [the dilation mean theorem](../dilation-mean/README.md#1-the-theorem). Almost coverage and the other list $`S`$ are unnecessary for the proof of the moment calculation. We first impose the following condition on $`W`$ itself. An approximation extension is given below.

**Bounded groups.** Partition $`W`$ into disjoint groups. Within each group write the labels as $`b_c a`$, with $`b_c`$ a common positive integer for that group $`c`$ and $`a`$ in a fixed finite set of positive integers. Require

```math
\frac1N\sum_{v\in W}\frac1v\#\left\{0\le n<v:
\begin{array}{l}
  \text{some }w<v\text{ in another group}\\
  \text{satisfies }v\mid nw
\end{array}\right\}=o(1). \tag{1}
```

Thus the total lengths lost across different groups are negligible. In particular the case of singleton groups applies if $`2|W|/N-M_W(W)\to0`$, in the notation of the mean theorem.

Use the internal election in $`W`$. For each of a fixed finite set of families $`I`$ let $`I_v`$ be an error interval in $`[-K,K]`$ for fixed $`K`$, allowing empty intervals. Let $`X_I(s)`$ count hits at winning numerators $`n`$ with $`N(vs-n)\in I_v`$. Write $`m_I`$ for their limiting mean. Allow subsequences whenever needed for these limits.

Consider finite nonempty sets $`J_l\subset\mathbb N`$ such that

```math
\frac{|qJ_l\triangle J_l|}{|J_l|}\to0
  \quad\text{for each fixed }q\in\mathbb N. \tag{2}
```

For instance take all products of the first $`l`$ primes with each exponent between zero and $`l`$. At every fixed $`l`$ take any joint limit as $`N\to\infty`$ of the counts at the times $`jt`$ for $`j\in J_l`$, together with arbitrary ordinary unmarked observations $`Z`$ allowed in [the conditional moment theorem](../joint-moments/README.md#1-statement), using [the five-prime threshold](../three-omissions/applications.md#1-at-the-endpoint). Uniform time can be taken modulo $`N!`$. Use a test probability absolutely continuous with respect to this limit, with density measurable in $`Z`$ alone. All observations and tests may depend on $`l`$.

**Theorem.** In these test probabilities as $`l\to\infty`$,

```math
\begin{aligned}
  |J_l|^{-1}\sum_{j\in J_l} X_I(jt)&\longrightarrow m_I,\\
  |J_l|^{-1}\sum_{j\in J_l} Y_{I,L}(jt)&\longrightarrow m_I m_L
\end{aligned} \tag{3}
```

in $`L^1`$, with $`Y_{I,L}=X_I X_L-X_{I\cap L}`$ counting ordered pairs of distinct winners. In particular the errors still tend to zero when multiplied by any common event indicator, even one using arbitrary colors.

The same conclusions hold if for every $`\epsilon>0`$ we may discard $`\epsilon N`$ labels and make a bounded-group description satisfying (1) on what remains. The finite set can depend on $`\epsilon`$. Another subsequence of any given subsequence suffices throughout. The counts in (3) still use the original list.

## 2. The cross moment at two dilations

Take any fixed $`j,k\in\mathbb N`$. We first determine the covariance of $`X_I(jt),X_L(kt)`$ after conditioning on $`Z`$. Each separately has its original mean conditionally, and conditional variance equal to that mean, by [the clipped moment argument](../dilation-mean/mean.md#2-a-sparse-average-at-fixed-prime-dilations). We show their conditional covariance equals the **unconditional** limiting mean count of pairs at the same center.

A center for a hit from the first count in the $`t`$ variable is $`n/(jv)`$ and in the second it is $`n'/(kw)`$. If they agree modulo one, then

```math
kn/v=jn'/w\pmod1.
```

Suppose $`v>w`$ are in different groups. The hit at $`v`$ has $`kn`$ modulo $`v`$ in the exceptional set of (1). As $`n`$ varies, multiplication by $`k`$ increases the relative size of an inverse image by at most $`k`$. Thus the expected number of affected hits from such larger labels is $`o(1)`$, using intervals of radius $`K`$ in scaled error, by (1). The reverse order is identical. This bound concerns labels before any election, with every larger hit counted only once. In particular the probability of any such coincidence tends to zero. The same calculation applies to hits in one copy.

### Different groups

Assign each group independently with probability one half to each of two roles. Keep the assigned labels multiplied by $`j`$ in the first role and by $`k`$ in the second. Elect in this combined list and use intervals $`I,L`$ in the respective roles. Repeated speeds can be assigned to their first copy. The conditional moment theorem applies. The size is at most $`N`$, the additive energy stays $`o(N^3)`$ by the Fourier triangle inequality and the pair heights lose at most a factor $`\max(j,k)`$.

The counts differ with probability $`o(1)`$ from simply restricting the two original counts to their assigned groups. In fact a change in winning status requires a coincidence with a different group at that center, with the other label in its full error window of radius $`K`$ since the changed hit has a rival no faster than itself. This includes a hit suppressed originally by an omitted group. The larger original label in such a pair thus supplies a full-window witness, even when it is the unchanged one. The same comparison holds in expectation for the counts and for their product. The counts have bounded second moments and their squares are uniformly integrable by the conditional pair theorem on the respective lists, since each square is its count plus the distinct-pair count. A restricted original count is dominated by the original one. All errors here are uniform over deterministic assignments, by choosing a failing sequence otherwise.

The conditional pair theorem against any bounded continuous observation test now gives the product of the means of the two restricted counts times the expectation of the test, up to $`o(1)`$. The two roles have disjoint labels after resolving ties. Average over the assignments. On the left each ordered pair from different groups survives with probability $`1/4`$, each same-group pair with probability zero. On the right we obtain $`m_I m_L/4`$ times the test expectation in the limit, since each group contributes only $`O(1/N)`$ to either mean. This proves that the original product restricted to different groups has conditional expectation $`m_I m_L`$ in the limit. Bounded continuous tests suffice by approximation on finite factors and levels.

### One group

In one group distinct centers cannot both hit for large $`N`$. Their distance modulo one is bounded below by a fixed positive multiple of $`1/b_c`$, whereas both hit radii are $`O(1/(Nb_c))`$. At the same center each original count has at most one winner. We must identify also the conditional mean of these paired hits.

By the coincidence calculation it suffices to elect within each group. To justify this also in the mean for the paired hits, observe that within-group winners at a single designated center can change only when the faster such hit has a slower rival across groups. The expected number of affected hits is $`o(1)`$ by (1), so the change costs $`o(1)`$ even after summing the pair terms, with at most one partner per hit inside its group.

Split by group type, meaning the finite set of multipliers $`a`$. For fixed labels $`b_c a,b_c a'`$ in the two roles, the common centers lie in the subgroup of order $`b_c\gcd(ja,ka')`$. Exclude all centers lying in subgroups for smaller labels of either role of that group. Inclusion-exclusion thus expresses the result using subgroups of orders $`d_c=b_c l`$ for fixed positive integers $`l\mid ja`$, each time in the intersection of the two real error intervals around its center. This interval becomes a bounded interval in scaled error at speed $`d_c`$. For each such term the conditional mean equals its unconditional mean in the limit. Indeed the speeds $`d_c`$ are all a common rational multiple of the speeds $`b_c a`$, so they are distinct, sparse, and have unchanged pair heights. Their raw hits differ from internal winners by $`o(1)`$ in expectation. A removed hit maps to a coincidence among the labels $`j b_c a`$ in different groups, with the same larger-label ordering and with bounded enlarged errors since $`ja/l`$ is fixed. Apply (1) again and the conditional first moment to the elected list. This proves the mean assertion.

We have used only convergence against bounded tests before conditioning. All the original products are uniformly integrable, so the conditional covariance just computed holds in every joint limit and hence after each absolutely continuous test above.

## 3. Realizing the covariance by radial functions

Use the notation of [the real dilation lemma](spectral.md). For a group $`c`$ with multiplier set $`A_c`$ put

```math
f_c^I(z,a)=
  \sum_{h\in A_c} 1_{\{hz\in I_{b_c h}\}}1_{\{ha\in\widehat{\mathbb Z}\}}
\prod_{\substack{h'\in A_c\\ h'<h}}
(1-1_{\{h'a\in\widehat{\mathbb Z}\}}).
```

This uses physical error normalized at speed $`b_c`$ and a finite coordinate recording what other multipliers give integral numerators. The conditional covariance in §2 is the limit of

```math
\frac1N\sum_c\langle U_j f_c^I,U_k f_c^L\rangle. \tag{4}
```

Indeed expand the common-center tests of §2. If the subgroup order is $`b_c l`$, the finite coordinate condition is exactly $`la\in\widehat{\mathbb Z}`$, of additive volume $`l`$. The real integral of that term is the intersection length in units of $`1/(N b_c)`$. The contribution after division by $`N`$ thus counts all $`b_c l`$ equally long intervals.

Take limits of the type and interval data on the groups in the measure assigning mass $`1/N`$ per group. These parameters range over a compact space of finite types and ordered endpoints in fixed compact intervals, using a degenerate interval for the empty one. Then (4) converges to

```math
\langle U_j f^I,U_k f^L\rangle \tag{5}
```

on $`\mathcal H`$ tensored with the $`L^2`$ space of this limiting parameter measure. Indeed interval intersections give continuous lengths. Here $`f^I`$ means the same formula with the indicated parameters.

Enlarge the given finite interval families by their pairwise intersections, then by all simultaneous scalings $`e^{-n}I`$ for nonnegative integers $`n`$. The corresponding vectors obey $`f^{e^{-n}I}=e^{-n/2}D_n f^I`$. We can retain these countably many data by diagonal extraction, without changing the joint laws already used. If an extra event is already prescribed, keep its conditional probability given those original data when adjoining the new counts. The data for different $`l`$ may come from different extractions as $`N\to\infty`$. In that case pass to a further subsequence in $`l`$ along which their parameter measures converge and use that final measure in (5). All that is required below is convergence for each fixed pair of rational multiples, since

```math
\langle U_{jq} f^I,U_{jr} f^L\rangle
  =\langle U_q f^I,U_r f^L\rangle
```

whenever $`q,r`$ are fixed positive rationals and $`jq,jr`$ are integers. At a given $`l`$ the corresponding identity uses the measure for that $`l`$.

## 4. Averaging with an event

At each $`l`$ take any event $`F_l`$ in the test probability. Write $`\mathbb E_l`$ for expectation there, and pass to a subsequence with $`\Pr_l(F_l)\to\gamma`$. For a fixed rational $`q>0`$, the times $`jq`$ with $`j\in J_l`$ are also in $`J_l`$ except for a vanishing proportion, by (2) applied to a numerator and denominator of $`q`$. Denote by $`\overline{\mathbb E}`$ the limit of $`\mathbb E_l`$ averaged uniformly over $`j\in J_l`$, using only terms for which all required times are in $`J_l`$. Use denominator $`|J_l|`$ and make every omission contribute zero. For the countably many linear and quadratic expressions below take limits by a common subsequence. The first and second moment bounds give boundedness uniformly in the times for each fixed family, so extra omissions of vanishing proportion make no difference.

Associate $`U_q f^I`$ to $`B_{q,I}=X_I(jqt)-m_I`$, centering with the actual limiting mean at the given $`l`$. With no event present the Gram form of these centered variables under $`\overline{\mathbb E}`$ is precisely (5). Let $`\mathcal K`$ be the closed linear span of the indicated vectors in the Hilbert space of §3, with inner product linear in the first argument. On this span define

```math
\begin{aligned}
  \lambda(U_q f^I)&=\overline{\mathbb E}\,1_{F_l} B_{q,I},\\
  \langle C U_q f^I,U_r f^L\rangle
  &=\overline{\mathbb E}\,1_{F_l} B_{q,I} B_{r,L}.
\end{aligned} \tag{6}
```

Extend linearly and sesquilinearly, respectively. By the Gram identity and Cauchy–Schwarz the functional and operator are well-defined with norm at most one. The elementary reindexing (2) shows that the functional is invariant under every $`U_q`$, and the sesquilinear form is invariant under applying the same $`U_q`$ to both arguments. Indeed this multiplies the running index $`j`$ by a fixed rational, while the event $`F_l`$ remains the same for the whole average.

The subspace $`\mathcal K`$ and its orthogonal complement are invariant under the group of all $`U_q`$. Extend $`\lambda,C`$ by zero on that complement. The functional vanishes. Indeed its representing vector would be fixed by every $`U_q`$, whereas in the spectral calculation of the dilation lemma even one prime has no atom at eigenvalue one. The operator $`C`$ commutes with every $`U_q`$, hence with every $`D_u`$ by that lemma.

Taking $`q=1`$ proves the first average identity against $`1_{F_l}`$. For the second, since the intersection family has the same first identity, (6) gives

```math
\overline{\mathbb E}\,1_{F_l}\big(Y_{I,L}(jt)-m_I m_L\big)
  = \langle (C-\gamma\,\mathrm{Id}) f^I,f^L\rangle.
```

Indeed $`\langle f^I,f^L\rangle=m_{I\cap L}`$ by the same-label covariance calculation. The absolute value of the left side is at most $`m_I m_L`$ by nonnegativity and the unweighted average second factorial identity. Now use the families $`e^{-n}I,e^{-n}L`$. This upper bound decreases by $`e^{-2n}`$, while the right side changes by the factor $`e^{-n}`$ by commutation with $`D_n`$. Sending $`n`$ to infinity proves that both sides are zero.

This proof works on a further subsequence of any subsequence, for any chosen events. Taking the event where each average exceeds its mean, and then its complement, proves (3).

## 5. Deletions

Suppose we discard at most $`\epsilon N`$ labels and elect afresh within the retained list. The two counts for any one family differ in absolute value by at most the count of original winners among the discarded labels, using the full interval $`[-K,K]`$. Indeed at any center which changes winner, the new test is contained in this full error window of the original winner by speed ordering. This dominating count has conditional second moment at most $`2K\epsilon+(2K\epsilon)^2`$ by the conditional first and second moment theorem, also after applying any fixed dilation, with original elections retained for this sublist. This bound survives every test probability used above. The two products thus differ in $`L^1`$ by $`O_K(\sqrt\epsilon)`$ by Cauchy–Schwarz, uniformly at every stage, and all single means change by $`O_K(\epsilon)`$. Apply (3) on the retained list and let $`\epsilon`$ tend to zero.
