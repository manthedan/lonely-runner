# Projecting sets of hits

[Statements](README.md) · [First reduction](reduction.md) · [Subsets](branches.md)

Fix $`\delta_1>0`$ from [Lemma 3](transverse.md#using-the-transverse-prime-test), decreasing it to less than one if necessary. Use the intervals of [Projective digits, Theorem 2](../product-branches/README.md#2-simultaneous-bounds) for $`\delta_0=\delta_1/2`$. From now on the prime exponents are fixed as in Theorem 1. All comparisons allow $`N^{o(1)}`$.

## 1. Data selected from a failure

Suppose (3) fails with any power saving, so we may pass to a failure subsequence of [Reduction §4](reduction.md#4-comparable-levels). Take the bands of (9), with $`a_3\ge\delta_1u,\ a_2\ge a_3/2`$. Denote the positions by $`\mathcal P`$; for each subset $`S`$ use

```math
u_S=\sum_{i\in S}d_i,\qquad q_S=\prod_{i\in S}p_i.
```

Thus $`u=u_{\mathcal P}`$ and $`d=q_{\mathcal P}`$. At any contributing $`t,d`$ in (9) some $`J\subseteq\mathcal P`$ satisfies

```math
|R_2(q_Jt;P/q_J)|\gtrsim A_2.
```

Select a common $`J`$. Also take a dyadic band for each prime, say $`p_i\asymp D_i`$, and one for $`|H_d|\asymp N^{b_0+o(1)}`$, retaining (9) up to subpowers. Write $`D_S=\prod_{i\in S}D_i`$. Here and below $`D_\emptyset=1`$.

In cells of length comparable to $`1/X`$ choose one point maximizing the number of these contributing products, omitting empty cells. Record **all** contributing pairs $`(t,d)`$ there. Then

```math
\#\text{records}\gtrsim K N^{-a_2-a_3-b_0}.
\tag{20}
```

Each row has many third-role hits after one deletion by (5) and its proof. The hits persist across their cells on enlarging widths by a subpower. By the raw estimate there are $`\lesssim K N^{-3a_3}`$ such cells. Since a point supplies $`\lesssim N^u`$ products, (20) yields $`b_0\ge2a_3-a_2-u\ge-u`$.

For each record count hits in role 3 at $`t`$, using the subpower enlargement in the proof of (5), and in role 2 at $`q_Jt`$ using the corresponding enlargement at scale $`P/q_J`$. After one largest center is deleted, the respective counts are at least

```math
\gtrsim (N/P)N^{a_3},\qquad \gtrsim(N D_J/P)N^{a_2}.
```

In each role keep a dyadic band of the content $`\gcd(v,n)`$ still obtaining this lower bound up to subpowers. The band may be taken within $`[1,N^{.4}]`$. To check this, the original points lie in a strip cut by the label bound, contained in a centered ellipse of area $`\lesssim Y D_J/P\le N^{1.003}`$. Before deletion, all bands with content $`g>N^{.4}`$ whose primitive representatives span the plane give just $`\lesssim N^{1.003}/g`$ points per band of dyadic lower end $`g`$, by triangulation as in [the transverse test](transverse.md#5-moment-contradiction). A band of at least $`N^{.62}`$ remaining points on a single line is impossible too. The deleted center would also have at least that many points. Each of the two independent primitive representatives then lies in the original ellipse scaled by $`N^{-.62}`$, contradicting the integer lower bound one on their determinant. This proves the assertion.

## 2. Stable widths

Keep common content bands $`[G_i,2G_i)`$, $`1\le G_i\le N^{.4}`$, still with (20). In role 3 use all subsets $`S`$, and in role 2 use $`S\supseteq J`$. Count hits among these bands at angle $`q_St`$, **without** now deleting any center, with width

```math
B D_S/P,\qquad B\asymp_*1.
```

After further selection the counts are

```math
\asymp_* T_{i,S}=(N/P)D_S N^{a_{i,S}},
\tag{21}
```

with common limiting exponents, unchanged on multiplying the width by any factor between $`1/C`$ and $`C`$, where $`C=100\cdot 4^k`$ suffices. We may use a common lift of time or reduce angles modulo one. The corresponding change of numerator by a multiple of $`v`$ preserves the content.

For the selection start above the previous subpower enlargements in §1. Use an increasing number of successive radii of ratio $`C^3`$, tending to infinity sufficiently slowly that the largest remains subpower. At any one record each of finitely many counts is nondecreasing in radius and at most $`N`$. All are $`\ge1`$ for large enough initial radius. Indeed an earlier hit at $`q_Tt`$ persists under multiplication by $`q_{S\setminus T}`$, up to fixed width factors. Its content is preserved by the unit hypotheses on $`v`$. The sum of all logarithmic increments is $`O_k(\log N)`$, so each record has an adjacent pair where the increments are all $`o(\log N)`$. Pigeonhole the pair and dyadic counts, taking $`B`$ in between for (21). Thus $`a_{2,J}\ge a_2,\ a_{3,\emptyset}\ge a_3`$, and $`u_S+a_{i,S}`$ is nondecreasing with $`S`$ in its stated domain.

Use equal bins of length at most $`D_S/X`$ and comparable to it for the angle $`q_S t`$. Use the original cells at $`S=\emptyset`$. In each occupied bin take its midpoint $`y`$ and for each record there the integer $`j`$ with

```math
q_S t=y+j+O(D_S/X).
```

At $`y`$ form the points $`(v,n)`$ of the indicated list with content in its band and $`|vy-n|\le B D_S/P`$. For $`T\subseteq S`$ in the domain of the role, the number of these points meeting

```math
n+jv=0\bmod q_{S\setminus T}
\tag{22}
```

is $`\asymp_*T_{i,T}`$. Indeed for $`b=q_{S\setminus T}`$ the correspondence to hits at $`q_T t`$ uses numerator $`(n+jv)/b`$ with unchanged content. The resulting width is at most $`C B D_T/P`$. Conversely all hits at width $`B D_T/(CP)`$ lift by this formula, taking $`B`$ at least a sufficiently large fixed constant. These facts follow by substitution since $`b/D_{S\setminus T}`$ is between 1 and $`2^k`$, and the bin error in label phase is $`O(D_S/P)`$. This includes $`T=S`$. In particular a single collection of points at $`y`$ works for every one of those restrictions. The ellipse in (2) of [Projective digits](../product-branches/README.md#1-branches-and-points) again suffices by $`Y D_S/P\le N^{1.003-o(1)}`$ with a power margin.

Every center in the chosen band holds at most $`2G_i`$ hits. Thus a most populated center can always be removed with at most negligible loss from (21) at these enlarged widths, even if the election uses all hits of the full list.

## 3. Recording degrees by entropy

Take the uniform probability law on the retained records. All entropies below are in base $`N`$ and denote the limits along a further subsequence. The alphabets have polynomial size, so these limits can be taken simultaneously. Let $`Z_S`$ denote the bin just used, $`Q_S`$ the tuple of prime choices on $`S`$, and define

```math
\begin{aligned}
  n_S&=\mathrm H(Z_S),\\
  b_S&=b_0+\mathrm H(Q_{\mathcal P\setminus S}\mid t,Q_S).
\end{aligned}
```

The exponent $`b_0`$ without a set subscript is from (20). Since the initial bin determines the point, (20) gives

```math
n_\emptyset+b_\emptyset\ge [K]-a_2-a_3.
\tag{23}
```

For $`T\subseteq S`$ write

```math
\begin{aligned}
  \lambda_{T,S}&=\mathrm H(Q_{S\setminus T}\mid Z_T),\\
  \rho_{T,S}&=\mathrm H(Q_{S\setminus T},j\bmod q_{S\setminus T}\mid Z_S),
\end{aligned}
```

where $`j`$ is the branch in (22). These are forward and reverse degrees on the logarithmic scale. Then

```math
n_S=n_T+\lambda_{T,S}-\rho_{T,S},\qquad
b_S\ge b_T-\lambda_{T,S}.
\tag{24}
```

Indeed the pairs of data $`(Z_T,Q_{S\setminus T})`$ and $`(Z_S,Q_{S\setminus T},j\bmod q_{S\setminus T})`$ determine each other up to bounded multiplicity by multiplication and the specified inverse branch, since the meshes have the corresponding ratio up to fixed constants. This proves the first identity by the entropy chain rule. For the second, $`(t,Q_T)`$ determines $`Z_T`$, so conditioning further can only reduce the entropy of the appended positions.

For each $`S`$ we have

```math
n_S\le[K]-2u_S-2b_S.
\tag{25}
```

To see this, for each occupied bin $`z`$ let $`m_z`$ be the maximum number of suffix tuples occurring at one fixed $`(t,Q_S)`$ mapping into that bin. At the maximizing sample angle the majorant in (8), now with prefix $`q_S`$, is $`\gtrsim N^{b_0}m_z`$. Take separated colors and dyadic ranges of $`m_z`$. By (6)

```math
\sum_z m_z^2\lesssim K N^{-2u_S-2b_0},
```

using $`b_0\ge-u`$ to verify its scale condition. The conditional entropy in $`b_S`$ is bounded by $`\mathbb E\log_N m_{Z_S}`$. Concavity of the logarithm gives

```math
\mathrm H(Z_S)+2\mathbb E\log_N m_{Z_S}
  \le \log_N\sum_z m_z^2
```

before passing to limits, by averaging the logarithm of $`m_z^2/\Pr(Z_S=z)`$. This proves (25).

If $`a_{i,S}>0`$, thickening each represented point to its bin and using the [raw tail](../raw-center-tail/tail.md#1-statement) in the same way as after (20) gives

```math
n_S\le[K]-2u_S-3a_{i,S}.
\tag{26}
```

In fact that bound holds on the exponent of the number of occupied bins and therefore on the entropy. At $`S=\mathcal P`$ we also have

```math
n_{\mathcal P}\le[K]-2u-3b_{\mathcal P}
  \quad\text{if }b_{\mathcal P}=b_0>0.
\tag{27}
```

Use the first list here. Any represented point has $`|H_d|=N^{b_0+o(1)}`$. By the proof of (5) this gives the necessary hits even after deleting one center, and the change across a bin costs only a subpower enlargement of the width.

## 4. Simultaneous projection

For $`T\subseteq S`$ in the domain of role $`i`$, put

```math
\theta_i(T,S)=u_S-u_T+a_{i,S}-a_{i,T}
  =[T_{i,S}/T_{i,T}]\ge0.
```

By (22) for the third role,

```math
\rho_{\emptyset,J}\le u_J+\theta_3(\emptyset,J).
\tag{28}
```

Indeed given $`Z_J`$, each tuple $`Q_J`$ allows at most $`\lesssim T_{3,J}/T_{3,\emptyset}`$ digits, by disjointness for distinct digits at that tuple since the label is a unit. Use $`\lesssim N^{u_J}`$ possible tuples.

For either role we have

```math
\rho_{T,S}\le2\theta_i(T,S).
\tag{29}
```

At each bin $`Z_S`$ count pairs among the $`\lesssim T_{i,S}`$ points in §2. Each reverse branch requires $`\gtrsim T_{i,T}^2`$ nonparallel pairs by (22), since the content bound makes each parallel class negligible. Each such pair identifies $`q_{S\setminus T}`$ up to subpowers, by the divisor bound on the nonzero determinant, and then fixes the digit. This bounds support and hence entropy.

In particular for all $`S\supseteq J`$,

```math
n_S+b_S\ge[K]-2u_S-a_{2,S}-a_{3,S}.
\tag{30}
```

Indeed (23), (24) and (28) give this at $`J`$ since $`a_{2,J}\ge a_2`$ and $`a_{3,\emptyset}\ge a_3`$. To pass from $`J`$ to $`S`$, use (24) and average the two bounds (29).

Whenever $`S\supseteq J`$ and $`a=\max(a_{2,S},a_{3,S})>0`$, we obtain

```math
b_S>a.
\tag{31}
```

Indeed (26) and (30) give $`b_S\ge3a-a_{2,S}-a_{3,S}\ge a`$. Equality forces both exponents to equal $`a`$ and (26) to be sharp. Thus we have $`\gtrsim K N^{-2u_S-3a}`$ bins with both counts. Their full intervals have these counts up to subpowers in enlarged widths even after one deletion, as in §2. This is (1) with $`W=P/D_S`$ and $`A=N^a`$ (capped by $`W`$ if necessary, a subpower change since the counts are at most $`N`$). This proves the strict inequality.

We must therefore have

```math
\max(a_{2,\mathcal P},a_{3,\mathcal P})\le0.
\tag{32}
```

Otherwise (30) and (27) give $`2 b_{\mathcal P}\le a_{2,\mathcal P}+a_{3,\mathcal P}`$, contradicting (31).
