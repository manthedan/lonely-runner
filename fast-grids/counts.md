# The limiting counts

[Theorem](README.md) · [Changes of interval](changes.md) · [Balance](balance.md)

## 1. Passing to a sublist

Suppose along a subsequence we have an almost cover satisfying [the hypotheses](README.md#1-result). Condition (1) there is inherited by sublists and by division by a common integer $`k`$, multiplying the displacement by $`k`$ in the latter case. We keep the original $`N`$. Use the [polynomial height reduction](../fixed-height/README.md). Sparsity and the grid lengths persist, since the surviving multiples of $`g`$ become multiples of $`g/\gcd(g,k)`$ of no larger index. The indices on a translate which give multiples of $`k`$ form one residue class if nonempty, so the translated length bound for $`L`$ persists as well. Tightness of $`R`$ follows from the equivalent [absence of a positive-proportion sparse sublist](../palm-exterior/README.md#2-application-to-almost-covers).

Use the [prefix and presentation reduction](../grid-blocks/cover.md#1-what-is-needed-at-arbitrary-heights). Minimize the limiting size divided by $`N`$ among almost-covering prefixes in increasing speed order, allowing subsequences. Henceforth no prefix leaving behind a positive proportion can almost cover on a further subsequence, even after deletions preserving almost coverage. An earlier prefix of the original list would already suffice.

Keep $`W`$ as the sparse list. Apply the [progression decomposition](../progressions/README.md#1-separating-the-speeds) to $`R`$, discarding its $`o(N)`$ sparse remainder. Write $`G,P`$ for the classes of horizontal dimension one and at least two, respectively, after merging comparable bases. Fixed finite parts of $`G`$ are covered by finitely many translated progressions of length $`O(N)`$.

Only $`o(N)`$ labels of $`L`$ can occur in $`P`$. In fact [the exclusion of linear grids, (3)](../mixed-subcover/setup.md#1-lists-and-presentations) works with any translate. If a positive proportion of a fixed layer in dimension $`d\ge2`$ lies on one translate of step $`g`$ and length $`O(N)`$, take differences in dense coordinate fibers. For speed coefficients $`b_i`$ on a box of side lengths $`L_i\to\infty`$ with $`\prod L_i\asymp N`$, two indices at bounded distance give $`g\mid q_i b_i`$ with $`q_i`$ a bounded positive integer. Two at distance $`\gg L_i`$ give $`|b_i|L_i=O(gN)`$. A fixed enlargement by $`A`$ therefore gives $`O(AN)`$ possible speeds on a translate of step $`g/\prod q_i`$, against $`\gg A^dN`$ distinct speeds by injectivity on fixed enlargements. The constants are independent of $`A\ge1`$. Take large fixed $`A`$, then use tightness to reach the claim about $`L`$. Drop this negligible intersection.

Prune $`W\cup P`$ by the same reduction through [its pair bound (4)](../mixed-subcover/setup.md#1-lists-and-presentations). Thus for every fixed $`J>0`$ just $`o(N^2)`$ pairs in that union have reduced height $`\max(v,w)/\gcd(v,w)\le JN`$. Use the [nested enlargements](../gap-grids/README.md#2-preparing-the-lists) on $`W`$, deleting $`o(N)`$ more labels there. This leaves three grids $`C_i`$, of length at most $`N^{4/3+o(1)}`$, such that every outside sparse label passes the divisibility or speed test of [the outside estimate](../relative-affine/conclusion.md#3-the-outside-estimate-with-translated-progressions). Repeat a nonempty grid if needed. An empty $`W`$ cannot work by (1) and the union bound. We take subsequences for the limits below.

Every enlarged grid contains strictly less than $`N/2`$ of the sparse labels in limiting proportion. Otherwise the nonmultiples of its step and, separately, the labels larger than its top speed have raw means at most $`1+o(1)`$, counting all labels. The [simultaneous cut](../projection-cuts/README.md#2-simultaneous-restrictions-by-winning-mass) with slow subpower losses gives an almost cover on one grid of length $`N^{4/3+o(1)}`$. The [single-grid reduction at this height](../mixed-subcover/README.md#1-the-theorem) gives an almost cover on some $`g[N H_N]`$ for arbitrarily slowly growing $`H_N\to\infty`$. But for fixed $`C`$, every $`g[CN]`$ contains $`o(N)`$ sparse labels uniformly by Cauchy–Schwarz on pair sums. Use a slow diagonal. The remaining raw mean is at most $`2/5+o(1)`$, a contradiction.

## 2. The displacement

Increase the displacement in (1) if necessary so that it is positive and the first left side tends to $`2/5`$, using the current lists. The fully saturated sum is at least $`1-o(1)`$ by coverage, so this follows by continuity. The second condition in (1) only improves. In particular

```math
\sum_{v\in P}(2/N-\tau v)_+\to0.
```

The variables $`N\tau v`$ are tight with weight $`1/N`$ per label on the entire list. If a positive proportion escapes, pass to a subsequence with slow labels at scaled speeds at most $`A_N`$ and fast labels at least $`B_N`$, where $`A_N,B_N\to\infty`$, $`A_N/B_N\to0`$ and only $`o(N)`$ labels lie between. The fast raw mean is at most $`2/5+o(1)`$ by (1). The slow miss event has at most $`2A_N/\tau`$ boundary points. For each fast label the raw hit probability on this event differs from the product by $`O(A_N/(NB_N))`$, by counting full periods. Almost coverage now forces the slow prefix to almost cover, contradicting minimality.

Order the enlarged grids greedily, at each step choosing one with maximal total remaining width $`\sum (2/N-\tau v)_+`$ among unassigned sparse labels. Assign all such labels of the chosen grid to it, calling the resulting lists $`W_i`$, $`0\le i\le2`$. Define

```math
\begin{aligned}
  H_i&=\lim\sum_{v\in W_i}(2/N-\tau v)_+,&
  a_i&=\lim\sum_{v\in W_i}\min(\tau v,2/N),\\
  b&=\lim 2|P|/N,& c&=\lim 2|G|/N.
\end{aligned}
```

Write $`a=\sum_i a_i`$, $`s=a+b`$. We have

```math
H_0\ge H_1\ge H_2\ge0,\quad \sum_i H_i\le 8/5,\quad H_i+a_i\le1,\qquad
s+c=2/5. \tag{2}
```

For $`i<j`$, the width from $`W_i\cap C_j`$ is at most $`H_i-H_j`$ in the limit since these labels and $`W_j`$ were available on $`C_j`$ when $`C_i`$ was chosen.

## 3. Laws on a mesh

Use times $`\theta+j\tau/J`$ for fixed positive integer $`J`$ and integer sites $`j`$. At each rational center elect the least speed, separately within each $`W_i`$ and each retained class of $`P`$. Its interval contains all the others in that election. Use $`e_j`$ for the indicator that any speed in $`G`$ hits at site $`j`$. Take joint limits along further subsequences. The binary path is stationary. Write

```math
F=\{e_0=0\},\qquad \pi=\Pr(F)\ge 1-c,\qquad
\Pr_F(\cdot)=\Pr(\cdot\mid F).
```

In the limit every site is covered almost surely. On any fixed finite set of sites, use one real lift of the intervals, so that presence of an interval is consecutive. To do so first cut at $`N\tau v\le K`$, leaving the elections unchanged, then remove this restriction by tightness. For fixed $`K`$ and finitely many sites the differences in $`v\theta`$ coordinates are $`O_K(1/N)`$ with a constant depending also on the sites. Thus a label can use only one center on this set. Also $`\tau=O(1/N)`$ by (1) and coverage. We extract all finite observations together, including the tests on intervals used below.

The elections of the $`W_i`$ agree with a common election of $`W`$ up to vanishing error in the limit. For $`i<j`$ apply [outside projection](../relative-affine/conclusion.md#3-the-outside-estimate-with-translated-progressions) without a translated test, to the $`W_j`$ count against the $`W_i`$ count at scaled radius $`\sigma>0`$. Truncate the latter count first, then remove the cutoff by uniform integrability of the squares from [the two-count theorem](../slope-colors/README.md#1-statement). The product expectation is $`O(\sigma^2)`$ in the limit. Each center lost in a joint election contributes to this product at least $`\sigma`$ times its losing length at radius one. Send $`\sigma`$ to zero as in [the shrinking-radius argument](../palm-exterior/cuts.md#1-conditioning-by-one-sparse-count). This gives agreement for every fixed scaled radius and hence for the mesh tests.

We use the following moment rules for positions that specify interval histories at finitely many sites and may restrict labels. Repeated positions of one type ($`W`$ or $`P`$) count distinct winning intervals, enforced by factorial counts or disjoint tests.

* Given the binary path the product rule holds for one or two positions, and for one $`W`$ and two $`P`$ positions. The mean is the product of the unconditional single means.
* For two $`W`$ and one $`P`$ positions the product rule holds **unconditionally**.
* At each fixed finite stage of the progression approximations condition on the ordinary lattice and structured coefficient observations, with all the required horizontal colors on the one-dimensional classes. Call this data the profile. On $`P`$ each rational line of a class can supply at most one winning interval across the finite observations. Given the profile, histories on any three distinct lines are independent. The conditional mean of any single sparse position stays equal to its unconditional mean after also observing the histories on any two lines.

For the first two assertions use [the displacement rules](../mixed-subcover/setup.md#3-displacements-and-mixed-products), with [the polynomial-height substitution](../free-colors/README.md#3-adding-the-colors-and-passing-to-the-counts). The extra identity (5) required there for the second assertion is proved for every fixed finite number of such sparse grids in [the progression test, §§2–4](../palm-exterior/application.md#2-the-mixed-test). No conditioned version of that identity is used. A fixed collection of displaced tests is allowed by §2, by applying the rules to the disjoint categories of bounded scaled error intervals first. Exhaustion for these rules is as in the displacement proof. Conditioning on finite binary observations suffices by increasing those observations.

For the last assertion use [the finite line laws](../line-probabilities/finite.md#1-columns-and-occupied-lines) and [the conditional substitution](../free-colors/README.md#1-substitution-lemma). Within the enlarged window of a finite test, proportional integral columns have the same center. Their selected speed of least size determines the entire interval on the line, since all other intervals there are nested in it. The color tests are patterns of the horizontal marks of the columns and their multiples on the given line. The same conditional independence proof applies to these patterns. In particular a finite collection of early and late tests on one winner still uses only one line. Fixed positive-density layers have bounded scaled velocities by the slab argument in the displacement rules, so a fixed enlarged window suffices. The error boundaries have zero measure. The estimate below that uses these profiles is made at the finite stages, before passing to the whole $`P`$.

## 4. Pair bounds

Let $`X_i`$ count winning intervals of $`W_i`$ at both sites $`0,J`$, and write

```math
X=\sum_i X_i,\qquad h_i=\mathbb E X_i\le H_i,\qquad h=\sum_i h_i,\qquad
B_i=1_{\{X_i>0\}},\qquad q_i=\Pr_F(B_i=1).
```

Fix a lower bound $`0<p\le\pi`$. We will take $`p=1-c`$ or $`1-b-c`$. We use

```math
\begin{aligned}
  h_i-h_i^2/2&\le q_i\le h_i-h_i^2/2+H_i^3/(6p),\\
  Q_i^*&=h_i+a_i-(h_i+a_i)^2/2+(H_i+a_i)^3/(6p),\\
  \mathbb E_F[B_i B_j]&\ge q_i h_j-H_j(h_j-q_j)-(H_i-H_j)H_j^2/(2p)
    \qquad(i<j).
\end{aligned} \tag{3}
```

Here $`Q_i^*`$ bounds the probability given $`F`$ of any $`W_i`$ hit at any one site. These are [the three-grid pair estimates (5), (6), (9)](../gap-grids/pairs.md), with $`a_i`$ for the raw losses. We detail their applicability.

* The upper bound for the second-degree expression in the ordinary mean uses $`h_i+a_i\le1`$. The unconditional cubic estimates within one grid and on the shared part of two grids use just the length bound and the sparse pair cutoff, as in [the cubic argument](../gap-grids/laws.md#3-unconditional-cubic-costs). They are divided by $`p`$ for conditioning.
* Equations (7) in the pair estimates use [projection against a translated miss event](../relative-affine/conclusion.md#3-the-outside-estimate-with-translated-progressions), first with a finite part of $`G`$. The limit over the rest uses bounded second moments of the exterior count against a bounded inside event, then truncation removal as in §3. Use the greedy bound in §2 on the shared part. This is precisely [the transfer for three arbitrary steps](../relative-affine/conclusion.md#4-three-sparse-grids). These bounds use no coverage assumption concerning $`G\cup W`$ alone.
