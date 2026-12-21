# Two sparse hits tested against lattice observations

[Results and proof index](README.md)

## The pair bound

Use the setup of [Mixed](mixed.md). The set $`W=W_N`$ has at most $`N`$ distinct positive integer speeds and is progression-sparse. Assign winners internally or in a containing list. In both cases keep the original masks under all selections. For $`i=1,2`$ select arbitrary sublists $`W_i\subseteq W`$ and fixed bounded error intervals $`I_i`$. At uniform time count winners with $`v\in W_i`$ and $`N(vt-m)\in I_i`$, writing $`X_i`$ for the count and $`X_{12}`$ for the count with both restrictions. At finite $`N`$ we use subscripts $`N`$ as needed. Take limits $`M_i`$ of the means and any joint weak limit of these counts and the permitted lattice observations $`Z`$.

**Theorem.** Put $`Y=X_1 X_2-X_{12}`$. For every nonnegative bounded continuous test $`F`$ on finitely many observation factors at finite levels,

```math
\boxed{\mathbb E[Y F(Z)]\le M_1 M_2\,\mathcal B(F).} \tag{1}
```

Here $`\mathcal B(F)`$ is the larger of the Haar mean and the supremum of the means with one primitive point prescribed in one factor, as in [Escape (1)](escape.md). Section 6 extends the result to measurable tests in the limiting law. In particular

```math
\mathbb E[(X_1)_2 F(Z)]\le M_1^2\,\mathcal B(F),\qquad (x)_2=x(x-1).
```

For a product of nonnegative tests of positive mean on distinct factors, the ratio of $`\mathcal B(F)`$ to the Haar mean is the largest corresponding ratio for an individual factor. Indeed prescribing one point changes only that factor's integral. The theorem allows such a contribution from a single incidence. It does not prove conditional second-moment independence.

## 1. A raw cutoff

Take the sublist with large reduced ratios from [Mixed §1](mixed.md). The deleted winner mass tends to zero, so the joint limiting laws and means are unchanged. Call the retained list $`W`$ again. Take $`K\ge1`$ with $`I_i\subseteq[-K,K]`$. Let $`C_p`$ be the number of original winners from $`W`$ with scaled error in $`[-K/p,K/p]`$ and $`D_p`$ the **raw** count in the same window, ignoring the masks.

For large $`N`$ a speed can hit at most once in the common enlarged window. There is at most one winner at any center. Hence $`Y_N`$ counts precisely the ordered pairs of distinct centers at finite $`N`$. For each integer $`T\ge1`$ we will prove

```math
\limsup_N \mathbb E[Y_N\mathbf1_{D_1\le T}F(Z_N)]
  \le M_1M_2\mathcal B(F). \tag{2}
```

This suffices for (1). For fixed $`L`$, the upper bound for $`\mathbb E[(Y_N\wedge L)F(Z_N)]`$ costs at most an additional $`2KL\|F\|_\infty/T`$ since $`\mathbb E D_1\le2K`$. Pass to the joint weak limit of the bounded truncation, then let $`T\to\infty`$, then $`L\to\infty`$. We make no claim of uniform integrability of $`Y_N`$ or of convergence of the full finite-sequence expectations.

For (2) it suffices to prove the result for nonnegative finite sums of products of constants and continuous compact linear base chart tests with finite Fourier expansions in the offset tori. Only the entire sum must be nonnegative. Indeed a nonnegative compactly supported continuous function can be approximated uniformly by such sums by adding the approximation error as a constant. The cost is controlled by $`\mathbb E Y_N\le4K^2`$ from the [elementary distinct-center estimate](../progressions/coincidence.md) and by the uniform Lipschitz bound for $`\mathcal B`$. For general bounded continuous $`F\ge0`$ use a compact cutoff $`0\le\chi\le1`$ with Haar mean arbitrarily near one. In (2) the cost of replacing $`F`$ by $`\chi F`$ is at most $`T^2\|F\|_\infty\mathbb E[1-\chi(Z_N)]`$, and $`\mathcal B(\chi F)\le\mathcal B(F)`$.

Induct on the number of linear factors plus the total number of offset columns. With no factors, drop the cutoff and use the marked pair estimate of Mixed §1. The same argument applies at every stage to sublists with the original masks. In restricting $`W`$ we may use the raw count on that restricted list for the cutoff, enlarging the integral. We repeatedly use

```math
\mathbb E[(C_p)_2]\le4K^2/p^2,\qquad
\mathbb E[C_p\mid Z]=(\lim_N\mathbb E C_{1,N})/p. \tag{3}
```

The first inequality holds at finite $`N`$ by summing the elementary distinct-center estimate. The second is in a joint limit, by [External (1)](../progressions/external.md) with the interval extension in Mixed §1. It applies at every fixed enlarged level and on any sublist with its own mean. The winner counts themselves have bounded second moment for each fixed $`p`$ by the first bound and $`\mathbb E C_p\le2K/p`$.

## 2. Removing observations by shifts

Suppose the complexity in the induction is positive. Fix a common old principal level $`m_0`$ and use **only the tail** of the prime set in [Escape §2](escape.md) on which $`p\equiv1\bmod m_0`$. Its reciprocal sum still diverges. Let $`e=e(p,N)`$ be the minimum $`p`$-adic order of all coefficients of the horizontal rows $`a_i B_i`$ and **all** offset entries $`h_{ij}`$. The horizontal rows are nonzero eventually. At each fixed prime we can pass to a subsequence fixing the relevant comparisons and normalized residues at any specified finite precision.

Restrict both lists to labels divisible by $`p^{e+1}`$. Replace the raw target cutoff by the raw count on this restricted family, which only increases the integral. The new cutoff and the pair locations are unchanged by

```math
t\longmapsto t+\frac{m_0 u}{p^{e+1}}\pmod{T_N},
  \qquad 0\le u<p. \tag{4}
```

A winner mask may change only if the numerator is divisible by $`p`$ before or after translation. By the arithmetic of [Mixed §1](mixed.md) the total absolute cost for the pair against bounded tests is $`O_{F,K}(1/p)+o_N(1)`$ at each fixed $`p`$. Other labels of the containing list need have no such divisibility.

The average of the shifted tests differs by $`o(1)`$ in $`L^2`$ from a nonnegative test $`G`$ on a permitted system of lower complexity, with

```math
\mathcal B(G)\le\mathcal B(F). \tag{5}
```

We mean first the upper limit as $`N\to\infty`$, then $`p\to\infty`$. For a fixed test sum there are only finitely many possible reductions. Here are the details.

### A factor whose linear lattice changes

In each factor with a horizontal coefficient of valuation $`e`$, integrate out the entire factor. To justify this expand into constant and centered parts there. For a term with a centered part on a changing factor, expand the squared shift average. Different shifts give correlation $`o(1)`$ by the transvection argument of [Mixed §3](mixed.md). That argument uses level $`m_0p^2`$, the diagonal orbit of the two lattices with intersection of index $`p`$ in each, and orthogonality on the common offset cover for nonzero modes. It holds along every sequence of the normalized coefficient rows and unequal shifts. Other factors have bounded correlations independent of this one in the joint Haar limit at the enlarged level. Equal shifts cost $`O(1/p)`$.

### A factor whose linear lattice stays fixed

In each such factor write a chart mode in local dual coordinates as an integer matrix with one column per offset. For the mode to remain unchanged as a function of the extra orientation, every row $`c`$ of this matrix, viewed as a column on the offset indices, must satisfy

```math
p^{e+1}\mid h_i^T c.
```

In fact the added phase is $`u/p`$ times the pairing of the distinguished vector modulo $`p`$ with the frequency matrix applied to $`p^{-e} h_i`$, in the character convention of Mixed §2. If any row fails, this is a nonzero linear functional of a uniform nonzero vector. Its largest atom is $`O(1/p)`$. The phases add independently across the retained factors conditional on the old observations. Averaging in $`u`$ therefore kills every term with a failing row up to a vanishing $`L^2`$ error.

In a retained factor take the rational span of the finitely many test rows satisfying the congruence. Its intersection with the integer lattice, the saturation, also satisfies the congruence for all sufficiently large $`p`$. Indeed for each possible subset of test rows express a fixed integral basis of this intersection as rational combinations, clear the denominators and omit the finitely many prime divisors of all those denominators. Thus every test row in the span satisfies the condition as well. Extend the saturated basis to a unimodular basis. Retain the corresponding first offset combinations and integrate over the remaining offset tori. This retains precisely the modes with every row in the span. Integrating over entire factors and these tori preserves nonnegativity of the **whole** test.

If all linear factors remain, some normalized $`p^{-e}h_i`$ is nonzero modulo $`p`$. The saturation in that factor is proper, so at least one offset dimension has been removed. The changes of integral basis come from finitely many fixed choices. A bounded nonzero relation in the reduced system would give one in the original system. Horizontal noncomparability is unchanged among the remaining factors.

To lift an incidence of a reduced system to the original one, extend the layer by zero in the omitted columns and undo the unimodular change in both the layer and residue. Primitivity is preserved. The omitted offsets have independent Haar law on this incidence, since none occurs in the extended layer. Whole omitted factors are independent Haar as well. This proves (5), including the case of the ordinary mean.

On the restricted raw cutoff the multiplier of the shifted tests is bounded by $`T^2`$. Thus the $`L^2`$ approximation suffices. Applying the induction hypothesis for the reduced system bounds the restricted contribution to (2) by the product of the two restricted limiting means times $`\mathcal B(F)`$, plus an error tending to zero as $`p\to\infty`$ for fixed $`T`$. The error estimates are uniform in the chosen sublists.

## 3. Choosing the first label

Take a finite initial segment $`\mathcal P`$ of the tail specified in §2, and put $`H=\sum_{p\in\mathcal P}1/p`$. At a prime in it call $`v`$ usable if $`v_p(v)\le e(p,N)`$. For $`0<\delta<1/4`$ let

```math
d_v=\frac1H\sum_{\substack{p\in\mathcal P\\v\ \mathrm{usable}}}1/p,
  \qquad L=\{v\in W:d_v\ge\delta\},\qquad U=W\setminus L.
```

Start on a subsequence attaining the upper limit in (2). For each fixed finite prime segment extract the relevant residue data and comparisons in the observation system, and all the sublist means and normalized sizes needed below. These include the proportions of $`U`$ usable at each prime, measured relative to $`N`$. Individual memberships may still vary with $`N`$.

For pairs in $`U\times U`$ choose a prime in the latter half of the reciprocal mass at which at most $`3\delta N`$ labels in $`U`$ are usable in upper limit. Indeed the sum of these limiting proportions weighted by $`1/p`$ is at most $`\delta H`$. The latter part has weight at least $`H/2-O(1)`$, so such a prime exists for large $`H`$ and escapes every fixed range. Discarding those labels on either side costs $`O_{F,K}(\delta)`$ by the elementary distinct-center bound. Apply §2 to the remaining pairs. This gives the product of the means on $`W_1\cap U,W_2\cap U`$ times $`\mathcal B(F)`$ as an upper bound, up to $`O_{F,K}(\delta)+o_{H\to\infty}(1)`$.

Use the other two ordered rectangles

```math
(W_1\cap L)\times W_2,\qquad (W_2\cap L)\times(W_1\cap U),
```

switching the two intervals for the latter. After undoing that reversal the three rectangles partition the original ordered pairs. Their products of unweighted limiting means sum to $`M_1M_2`$ for each fixed segment. In either of these two rectangles denote the corresponding means by $`m_1,m_2`$ and the labels by $`v,w`$ in that order. The coefficient

```math
b_v=1/d_v\le1/\delta
```

depends only on the first label.

## 4. From determinant divisibility to narrow windows

For numerators $`m,n`$ set $`g=\gcd(v,w)`$ and $`D=(v/g)n-(w/g)m`$. In the target integral for the rectangle insert the factor

```math
H^{-1}b_v\sum_{\substack{p\in\mathcal P\\v\ \mathrm{usable}}}\mathbf1_{p\mid D}.
```

In the independent integer model this has mean one since $`b_vd_v=1`$. Its mean absolute discrepancy from one is at most $`1/(\delta\sqrt H)`$ by the determinant variance calculation of [Mixed (4)](mixed.md). At each pair take the absolute discrepancy before dropping the cutoff and all marks. The distinct-center arithmetic then bounds the upper limiting cost by $`O_{F,K}(1/(\delta\sqrt H))`$.

For each usable prime of $`v`$ apply the maps of [Mixed (5)](mixed.md) with $`\beta=\min(v_p(v),v_p(w))\le e`$. This is permitted separately for each ordered pair. Exactly one shift works at the target when $`p\mid D`$. The transformed test at the source equals $`F(Z_N(pt))`$, since the further translation adds an old-level integral shear on all linear and offset columns. The two source errors lie in $`I_i/p`$.

Replace the two pulled-back winner masks by their original source masks. The aggregate normalized cost in upper limit is $`O_{F,K}((H^{-1/2}+H^{-1})/\delta)`$ by [Mixed (6)](mixed.md) applied to each label. In particular when $`\beta<v_p(v)`$ the shift $`c=m_0u v/p^{\beta+1}`$ can depend on both labels. Its truncated valuation test is covered by the fixed-residue comparison of Mixed §1. At precision $`k'`$ the omitted error requires a single residue modulo $`p^{k'}`$, of probability $`p^{-k'}`$ in the model and the same integrated bound in upper limit. The terms $`\Delta_{v,p}`$ and $`\Delta_{w,p}`$ depend on only one label each. All mask comparisons use distinct centers.

### Sorting the hits before dropping the cutoff

At the source keep the target condition $`D_1(t')\le T`$ for the transformed time $`t'=pt+m_0u/p^\beta-j'T_N`$. Fix the source time and prime. A winner counted by $`C_p(t)`$ with label $`s`$ of order $`v_p(s)\ge\beta`$ and numerator $`n_s`$ gives an integer numerator

```math
p n_s+m_0 u\,s/p^\beta-j'T_N s
```

at $`t'`$, with scaled error multiplied by $`p`$. Thus **all** these hits are counted by the raw $`D_1(t')`$ for every shift $`u`$. They need not remain winners. If the cutoff holds, there are at most $`T`$ of them. Both pair labels are among these hits, including all ties at the order threshold. In particular the pair belongs to the first $`T`$ hits of $`C_p(t)`$ sorted by decreasing valuation at $`p`$, breaking ties by label. This sorted list depends only on the source and the prime, even though $`\beta`$ and $`t'`$ can depend on the pair.

There are at most $`T^2`$ such ordered pairs, each with at most $`p`$ shifts. The inverse branch multiplicity cancels the Jacobian as in Mixed §4. Consequently for an integer $`B\ge2`$ the cost of $`C_p>B`$ is bounded by

```math
\frac{\|F\|_\infty T^2}{\delta H}
\sum_{p\in\mathcal P}p\,\Pr(C_p>B)
  \ll_{F,K}\frac{T^2}{\delta B^2}, \tag{6}
```

using $`(C_p)_2\ge B^2`$ there and (3).

### A common source cutoff

On $`C_p\le B`$ we can now drop the target cutoff by nonnegativity. Write $`Q_{p,N}(t)`$ for the weighted count of distinct source pairs in the rectangle with narrow error intervals and usable first label at $`p`$, with weights $`b_v`$ and with the common cutoff $`\mathbf1_{C_p\le B}`$. The remaining integral is at most

```math
\frac1H\sum_{p\in\mathcal P}p\,\mathbb E[Q_{p,N}(t) F(Z_N(pt))]. \tag{7}
```

At each fixed prime segment,

```math
\limsup_N\frac1H\sum_{p\in\mathcal P}p\,\mathbb E Q_{p,N}
  \le m_1m_2. \tag{8}
```

Indeed for this mass bound drop the source cutoff as well. The marked pair estimate at each fixed prime gives each pair's product of original mean contributions divided by $`p^2`$, before the weight $`b_v`$ and with negligible error after summing. The $`p`$ shifts give the weight $`1/p`$. Sum for each first label using $`b_v d_v=1`$. This proves (8).

## 5. Averaging the test at the source

### Centered differences

Subtract the conditional prime average $`T_pF(Z_N(t))`$ defined in [Escape §2](escape.md). Here the average uses the Haar orientation law, evaluated at the finite observation. For a dyadic block $`q\le p<2q`$ partition the first label set by its binary pattern of usability in this block. For pattern $`a`$ put

```math
L_a=\max_{q\le r<2q}
  \left|\sum_{\substack{q\le p\le r,\ p\in\mathcal P\\p\ \mathrm{usable\ in}\ a}}
p\big(F(Z_N(pt))-T_pF(Z_N(t))\big)\right|.
```

In the limiting Haar law, conditional on the old observation, the summands at these primes are independent, centered and bounded by $`O_F(q)`$. In the sixteenth moment expansion of the final sum only index tuples with no singleton survive, hence at most eight distinct indices occur. The bound is $`O_F(q^{8+16})`$. The martingale maximal inequality gives the same order for $`\mathbb E[L_a^{16}]`$. Thus $`\Pr(L_a>q^{7/4})\ll_F q^{-4}`$ uniformly in the patterns in the limiting model. Use $`L_a^{16}/q^{28}`$ as an upper bound for the exceptional indicator when passing through a weak limit. At each fixed block this is a bounded continuous test on the enlarged levels.

For a given finite source pair the two narrow membership restrictions cut out an interval of primes. The condition $`C_p\le B`$ cuts out a terminal interval since the centered windows are nested. Therefore the absolute block sum for this pair is at most $`2b_vL_a`$. On $`L_a\le q^{7/4}`$ use all pairs of $`C_q`$, at expected cost $`O_{F,K}(q^{-1/4}/\delta)`$ by (3).

On the exceptional event use the deterministic bound $`L_a\ll_F q^2`$. For each first hit there are at most $`B`$ possible partners over the entire block. In fact the first centered set of size at most $`B`$ contains every subsequent candidate. For each pattern apply (3) to its first-label count at scale $`q`$ against the power majorant just given, at all the fixed additional levels in the block. The pattern first moments sum to at most $`2K/q`$. The upper limiting cost of the exceptional events is therefore

```math
O_{F,K}\big(B q^2 q^{-4}/(\delta q)\big).
```

Both dyadic bounds are summable. Their total divided by $`H`$ tends to zero for fixed $`B,\delta`$. This step uses the prime pattern of just the first label and a common source cutoff for all patterns. It needs no independence of the actual pair count from the extra prime levels.

### The conditional average

At fixed primes extract joint limits $`Q_p`$ of $`Q_{p,N}`$ with the counts and observations. These counts with weights are bounded by $`B^2/\delta`$. The deterministic inequalities

```math
Q_{p,N}\le BC_p/\delta,\qquad Q_{p,N}\le(C_p)_2/\delta
```

pass to their joint limits. With $`f_p=\mathbb E[Q_p\mid Z]`$ we have

```math
\|f_p\|_\infty\ll_K B/(\delta p),\qquad
\|f_p\|_1\ll_K 1/(\delta p^2),\qquad
\|f_p\|_2\ll_{B,\delta,K}p^{-3/2}.
```

Use (3) for the first bound and the limiting factorial bound by Fatou for the second. The third follows by interpolation. The bounds are uniform over sublists.

For fixed $`\epsilon>0`$, Cauchy–Schwarz and [Escape (2)](escape.md) give

```math
\begin{aligned}
  \mathbb E[Q_p\,T_pF(Z)]-(\mathcal B(F)+\epsilon)\mathbb E Q_p
  &\le \|f_p\|_2\|(T_p F-\mathcal B(F)-\epsilon)_+\|_2\\
  &=o_{F,B,\delta,K,\epsilon}(p^{-2}).
\end{aligned}
```

The transformed mean at each fixed prime is continuous in the old observation by the finite correspondence, so this bounds the corresponding limiting integral. Summed with weights $`p/H`$ the upper errors tend to zero. Use (8) for the remaining constant.

Take $`N\to\infty`$ at each fixed segment and then $`H\to\infty`$ for fixed $`T,B,\delta,\epsilon`$. The three products of means from §3 sum to $`M_1M_2`$ at every segment. Send $`B\to\infty`$ in (6), then $`\epsilon,\delta\downarrow0`$. This proves (2) for each fixed $`T`$. The bounded truncation argument of §1 now proves (1).

## 6. Measurable tests in a limiting law

For a finite system define $`\mathcal B`$ for nonnegative measurable $`F`$ by taking the **essential** supremum in position separately for each factor, layer and admissible old residue in [Escape (1)](escape.md). This depends only on the Haar equivalence class by disintegration of unmarked incidences. It agrees with the previous definition for bounded continuous tests.

Let $`\nu(E)=\mathbb E[Y\mathbf1_{\{Z\in E\}}]`$. It is finite by (1) with $`F=1`$ and absolutely continuous with respect to product Haar $`\mu`$. For nonnegative bounded Borel $`F`$ of compact support convolve on the left with a nonnegative continuous compactly supported approximate identity on the product of real observation groups. These averages $`F_j`$ are continuous and compactly supported, uniformly bounded and convergent to $`F`$ in Haar $`L^1`$.

The action carries the incidence law at $`(i,k,\eta,y)`$ to that at $`(i,k,\eta,g_i\cdot y)`$, acting on frames and preserving the original coefficient residue. On the fixed layer the position map is affine volume preserving. Fubini therefore gives $`\mathcal B(F_j)\le\mathcal B(F)`$, first for almost every position and then using continuity. Bounded $`L^1(\mu)`$ convergence implies $`L^1(\nu)`$ convergence by truncating the density of $`\nu`$. Apply (1) to $`F_j`$ and pass to the limit. Increasing truncations and compact exhaustion yield (1) for nonnegative measurable tests with $`\mathcal B(F)<\infty`$.

For countably many permitted observations and levels include the ordinary mean and take the supremum over all fixed finite systems, layers and residues of the essential position bounds. In the incidence means for such a system, integrate over the omitted factors with independent Haar and over all compatible higher levels and omitted offsets with their conditional Haar laws. Equivalently apply the finite bound $`\mathcal B`$ to the conditional expectation of $`F`$ on each such system and take the supremum. These descriptions agree by disintegration, since summing the unmarked designated incidences of the finite system uses only that system, and extending the layer by zeros preserves the incidence in the larger system. For an integrable nonnegative $`F`$ with finite bound use conditional expectations on an increasing exhaustion. Martingale convergence and Fatou give (1). This extension tests the **limiting law**. It gives no finite-sequence assertion for arbitrary measurable tests. $`\square`$
