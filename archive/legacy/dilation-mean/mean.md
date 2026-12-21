# A unit of winning mass in the sparse remainder

[Main results and proof index](README.md)

This argument uses simultaneous observations at many fixed prime dilations. In a horizontal lattice test the same selected labels hit at every dilation. Averaging the sparse winning counts gives a small conditional mean absolute deviation.

## 1. Hypotheses and result

Write $`V=S\sqcup W`$ for at most $`N`$ distinct positive integers of polynomial size. Suppose

```math
\begin{gathered}
p_N(V)=\Pr_t(\|vt\|>1/N\text{ for all }v\in V)\to0,\\
  \sup_{g\ge1}|V\cap g[CN]|=o_C(N)
  \qquad\text{for every fixed }C,\\
E_+(W)=o(N^3),\qquad
\#\{(v,w)\in W^2:H(v,w)<N^{b-\eta_N}\}=o(N^2)
  \qquad(\eta_N\to0),
\end{gathered} \tag{1}
```

where $`H(v,w)=\max(v,w)/\gcd(v,w)`$ and $`b=2.709974204\ldots`$ is the [fourth-stage exponent](../fourth-stage/README.md#1-weighted-triples). Suppose that for each $`\epsilon>0`$ all but $`\epsilon N`$ labels of $`S`$ lie in a bounded number of progressions of bounded rank and volume $`O(N)`$, with bounds allowed to depend on $`\epsilon`$. It suffices that such approximations exist along a further subsequence of every subsequence. Selections in these progressions are arbitrary.

For a label $`v\in W`$ keep a numerator $`n`$ if $`v`$ is the least speed of $`W`$ having center $`n/v`$ modulo one. Write $`R_v(n)`$ for this internal winning indicator and $`X(t)`$ for the count of those winning hits, at uniform time $`t`$. Thus $`W`$ covers a time exactly when $`X(t)>0`$.

**Theorem.** Under (1) and the approximation hypothesis,

```math
\liminf_N\mathbb E X
  =\liminf_N\frac2N\sum_{v\in W}
  \frac1v\sum_{n\bmod v}R_v(n)\ge1. \tag{2}
```

The same bound holds for winners from $`W`$ in the full list $`V`$. In particular $`|W|\ge(1/2-o(1))N`$. The high-pair hypothesis concerns $`W`$ alone.

Pass to a subsequence with limits $`m=\lim\mathbb E X`$, $`\sigma=\lim|S|/N`$. Necessarily $`\sigma<1`$. Otherwise $`W=o(N)`$ in size and $`V`$ itself admits the approximations. This contradicts [the progression theorem](../progressions/README.md#results) under (1).

## 2. A sparse average at fixed prime dilations

Let $`Z`$ be any joint unmarked lattice observation allowed in [Conditional second moments](../joint-moments/README.md#1-statement), with [the fourth-stage substitution](../fourth-stage/applications.md#2-conditional-moments). We will use such observations later, and may choose them after the primes in this section. Time may be taken modulo $`N!`$ to record the full levels.

For each fixed number $`k`$ and $`\epsilon>0`$, after extracting further, there are distinct fixed primes $`p_1,\ldots,p_k`$ such that in every joint limit with those observations

```math
\mathbb E\left[\left|
  \frac1k\sum_{i=1}^k X(p_i t)-m
\right|\,\middle|\,Z\right]
  \le \sqrt{m/k}+\epsilon\qquad\text{almost surely}. \tag{3}
```

Here and below the expression inside the conditional expectation denotes the limiting random variable. We prove this also for arbitrary restrictions of the winning intervals to subintervals of the original error window, with the same choices of primes, replacing $`m`$ by the corresponding limiting single mean. Each internal winner election is kept unchanged.

For a prime $`p`$ put

```math
D_p=\frac1N\sum_{v\in W}\Delta_{v,p},\qquad
\Delta_{v,p}=\frac1v\sum_{n\bmod v}\big(R_v(n)-R_v(pn)\big).
```

The summands are nonnegative since a smaller speed sharing a center continues to share it upon multiplication by $`p`$. Pass to limits $`D_p^*`$ for all fixed primes.

For a finite prime set $`\mathcal P`$ put $`H=\sum_{p\in\mathcal P}1/p`$. We have

```math
\sum_{p\in\mathcal P}D_p^*/p\le\sqrt H. \tag{4}
```

Indeed a unit $`p`$ modulo $`v`$ preserves the gcd, and for $`p\mid v`$, $`pn`$ is uniform on multiples of $`p`$. Thus the weighted sum for one $`v`$ is

```math
\mathbb E_{n\bmod v} R_v(n)
\sum_{\substack{p\in\mathcal P\\p\mid v}}
(1/p-1_{p\mid n})\le\sqrt H
```

by Cauchy–Schwarz and independence of the divisibility tests. Sum over the labels, divide by $`N`$ and pass to the limit. By divergence of the reciprocal prime sum there are arbitrarily many primes arbitrarily large with $`D_p^*`$ arbitrarily small.

Consider the internally winning hits in $`pW`$ and $`qW`$ for two distinct primes. At labels $`pv,qw`$ the masks are $`R_v(n),R_w(l)`$ respectively. The expected number of simultaneous pairs of such hits with the same center is at most

```math
2 D_p+2D_q+2/p. \tag{5}
```

To see this, if $`v>w`$ and $`n/(pv)=l/(qw)`$ modulo one, then $`qn/v=pl/w`$ modulo one. Hence $`R_v(qn)=0`$. Every hit of the first list can have at most one such partner, because there is just one winner at a center in the second list. The cost is at most $`2D_q`$ by integrating the first hits with $`R_v(n)-R_v(qn)=1`$. The reverse order costs $`2D_p`$. At $`v=w`$ necessarily $`p\mid n`$, of cost at most $`2/p`$ after summing labels. This argument covers equality $`pv=qw`$ as well.

Choose $`k`$ primes so that the sum of the bounds (5) over their unordered pairs has upper limit less than $`k\epsilon/2`$. On the union $`\bigcup_i p_i W`$ elect a single winner at each center, assigning a repeated speed to its first copy. Write $`B`$ for the resulting count. Then $`B\le\sum_i X(p_i t)`$. Every lost hit has a partner in a different copy, since the winning interval in the union contains the lost one. At a center with $`j\ge2`$ contributing copies there are $`j-1\le\binom j2`$ losses. Thus

```math
k m-k\epsilon/2\le m_B=\lim\mathbb E B\le km
```

after extraction. For restricted intervals count in $`B`$ the interval prescribed in the assigned copy, keeping the full union election. Losses are then bounded by the full-window losses just estimated, and the same bounds hold with the corresponding means.

The union remains sparse. Indeed the Fourier $`L^4`$ triangle inequality applied to the sum of the indicator functions of the copies bounds its additive energy by $`k^4 E_+(W)`$. This also bounds the energy of the union. A pair $`p_i v,p_j w`$ has height at least $`H(v,w)/\max(p_i,p_j)`$ by multiplying its reduced ratio by $`p_j/p_i`$. The union therefore satisfies the same high-pair hypothesis with a vanishing change of exponent. The conditional first and second moments apply to $`B`$. The fixed factor $`k`$ in the size causes no change. Split the distinct labels into boundedly many pieces of size at most $`N/2`$, use the theorems on each piece and each union of two, keeping the original containing election. In particular

```math
\mathbb E[B\mid Z]=\operatorname{Var}(B\mid Z)=m_B.
```

For each separate count the conditional first moment is its own mean, by the same argument on the scaled labels. For restricted intervals use [the first moment for translated intervals](../sparse-pairs/mixed.md#the-first-moment-for-translated-intervals) with [the plane extension](../polynomial-marks/plane.md). A fixed endpoint mesh and arbitrary sublists give the label-dependent intervals by sandwiching, with expected error bounded by twice the mesh size per copy. All first moments pass to the limit by bounded second moments. Hence the nonnegative loss has conditional mean at most $`k\epsilon/2`$. Conditional Cauchy–Schwarz for $`B`$ and the triangle inequality now prove (3).

## 3. A common absence event in the structural list

For any fixed primes $`p_1,\ldots,p_k`$ and any $`\eta>0`$ we can arrange the following on a further extraction. Take joint limits of $`Z`$, the sparse counts and the structural counts from this section. There is a probability law absolutely continuous with respect to this limiting law, with density measurable in $`Z`$ alone, such that

```math
\Pr_{\mathrm{test}}\big(\text{no structural hit at any }p_i t\big)
  \ge 1-\sigma-\eta. \tag{6}
```

We emphasize that the law may depend on the entire fixed list of primes. Conditional estimates such as (3) are unaffected.

Use [the progression partition](../progressions/README.md#1-separating-the-speeds) on $`S`$. The approximation hypothesis permits countably many disjoint parts whose limiting densities sum to $`\sigma`$. For instance take the approximating unions for a sequence of errors tending to zero and assign labels to the first progression containing them. Pass to the positive-density parts with their comparable bases grouped as in [Horizontal §1](../progressions/horizontal.md#1-classes-and-rational-layers). In each class a chosen finite prefix can be merged with integral indices. All later parts use the same base and successively enlarged offset lists, with bounded rational denominators and ranges for each fixed part. The hypothesis on grids in (1) excludes zero layers in horizontal dimension one.

For use of the sparse conditional moments we recall why the observed speeds in every fixed enlarged window are polynomially bounded. In a fixed positive-density layer the horizontal row $`a`$ has norm $`O(N^C)`$ if the original speeds are $`O(N^C)`$. Otherwise a fixed ball could supply labels only in a slab of vanishing width, contradicting density by the shrinking horizontal mesh. Each contributing layer then has $`|h^T k|=O(N^C)`$ too. Retain the offset subgroup generated by these finitely many layer indices before adding later parts. In [the merging procedure](../progressions/bases.md#1-presentations), horizontal isomorphisms have bounded norms and inverse norms, and fixed offset changes, including absorbing fixed denominators, preserve the polynomial bounds. This works on every fixed finite subsystem.

Take a finite prefix in finitely many classes so that all remaining parts have total density less than $`\eta/(16k)`$. Integrate over the remaining classes in their ordinary law. In the chosen one-dimensional classes use [the short-vector test](../progressions/horizontal.md#2-independent-extra-offsets-and-dimension-one) on the linear data. Apply it to all the finitely many prefix windows with indices multiplied by each $`p_i`$. This multiplication gives exactly the hits at $`p_i t`$ as ordinary hits at $`t`$ of integral speeds with those multiplied indices. Their layers remain nonzero. The total prefix hit probability in these classes can thus be made less than $`\eta/4`$. Their tails have expected unsigned count at each dilation equal to twice their omitted density by uniform translation.

In each selected class of horizontal dimension $`d\ge2`$, use [the horizontal test (6)–(8)](../progressions/horizontal.md#3-an-absolutely-continuous-horizontal-test-in-dimension-dge2). In local frame coordinates $`(j,n,k_0)`$ for a rational lattice column, its position is

```math
x=A j+v n+Y k_0,\qquad z=\beta^T x+h n+\theta^T k_0,
  \qquad 1+\delta<h<1+2\delta.
```

Here $`h`$ is the local vertical spacing. The finite orientation $`\gamma`$ carries frame coordinates to the original coefficient coordinates at finite primes. Choose the real shear bound so small that

```math
|\beta^T x+\theta^T k_0|<\delta/(2p_{\max}),
  \qquad p_{\max}=\max_i p_i,
```

on all original prefix windows. Impose the finite-prime restriction that $`(\gamma^{-1})_{d+1,d+1}`$ be a unit at every prime through $`P\ge p_{\max}`$.

**On this test every original prefix label hits at precisely the same dilations, all of them or none, including time $`t`$.** Here is the verification. At a hit at $`pt`$ with $`p`$ among the selected primes, divide its scaled column by $`p`$. This gives a rational point of the original lattice with the original integral horizontal and layer indices, vertical integer coordinate divided by $`p`$, and physical vertical error bounded by $`1/p`$. Its frame coordinate $`n`$ lies in $`p^{-1}\mathbb Z`$. The vertical formula forces $`n=0`$ since a nonzero value would give $`|z|\ge h/p-\delta/(2p_{\max})>1/p`$. Now the vertical entry of the inverse finite orientation is a $`p`$-adic unit and all other original entries are integral. Therefore the original vertical integer before division is divisible by $`p`$. The column is integral and gives a hit at $`t`$. Conversely an integral hit at $`t`$ must have $`n=0`$ by the same bound, so $`|z|<1/p_{\max}`$ and it gives a hit at every indicated time.

This reasoning holds in the joint limit for arbitrary selections. Indeed on compact frame sets a failure at finite $`N`$ would witness a point in a bounded window of the denominator-$`p`$ lattice, or an integral point with error at least $`1/p_{\max}`$. On a local frame chart there are only finitely many possible columns. The coordinate divisibilities are recorded at level $`p`$. For the first type of failure the offending rational column would have nonintegral original vertical entry, since an integral one always gives a hit at $`t`$. The closed window bounds and the discrete congruences pass to the limit and violate the strict inequalities above. The argument needs no regularity of the selected indices. Exhaust the compact sets.

Thus the probability of any prefix hit in the higher-dimensional classes at any of the tested times is at most the expected count there at $`t`$ alone. The [horizontal mean bound](../progressions/horizontal.md#5-bounding-all-tails-with-one-test) applied to the prefix gives at most its unsigned density plus $`\eta/4`$ in total, on first choosing $`\delta`$ sufficiently small, then the shear bound, then $`P`$ sufficiently large. In this use the signed expectation bound of twice the unsigned density is divided by two.

For the omitted parts of such a class apply the **tail** estimate (14) of the same proof separately for each $`p_i`$, still in this same observation and test. Simply use the labels with their horizontal and layer indices multiplied by $`p_i`$. They have unchanged cardinality, fixed bounded denominators for each part, and for each fixed $`i`$ remain disjoint across the parts. Thus their summed signed index density is still bounded by one, with integral twice the omitted unsigned density. The tail estimate uses precisely these properties and places no upper bound on the supports or denominators across parts. Extra offset directions have their original conditional Haar law. It follows that the expected unsigned tail count at each $`p_i t`$ is at most twice its omitted density, up to an arbitrarily small error, by the same choices with $`\delta`$ decreased and $`P`$ increased as necessary. This can be done for all the finitely many classes and primes at once.

The fixed parts and the full structural counts agree in the limit after exhausting the parts, since the probability of any hit in the remainder is bounded at each fixed time in the original law by twice its density. This almost sure exhaustion persists under each absolutely continuous test. By taking the product of the indicated class tests, and adding the omitted-class and tail bounds over the $`k`$ times, we obtain (6).

## 4. The mean lower bound

Suppose $`m<1`$. Take $`\eta=(1-\sigma)/2`$ and choose $`k`$ sufficiently large and $`\epsilon`$ sufficiently small that

```math
\sqrt{m/k}+\epsilon < (1-m)(1-\sigma)/2.
```

Choose the primes from §2 and the joint limiting law and test from §3. At each of these finitely many times almost coverage persists in the limiting law by uniformity of the time multiple, and hence persists under the test. On the event in (6) every sparse count is at least one. Thus the test expectation of the absolute deviation in (3) is at least $`(1-m)(1-\sigma)/2`$. This contradicts (3) integrated against the test density.

Finally, a sparse winner lost to the full list shares its center with a slower structural hit. For any fixed finite prefix of parts such a coincidence has vanishing probability by [the progression coincidence estimate](../progressions/coincidence.md). The remaining structural hit probability is arbitrarily small on exhausting the prefix. The sparse count has bounded second moment by the distinct-center pair bound, so the mean loss tends to zero as well. This proves both versions of (2).
