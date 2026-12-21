# LEM_ADELIC_PREFIX

[LEM_ADELIC_PREFIX](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_CENTER_PACKET].** Let $`W_N\subset\mathbb N`$, $`|W_N|\le N`$. Give each speed an arbitrary color in a fixed compact metric space, including its value in $`K=\widehat{\mathbb Z}`$. For uniform $`t`$ modulo $`N!`$ using $`[0,N!)`$, take all $`(v,n)\in W_N\times\mathbb Q`$ with

```math
(z,n)=(N(vt+n),n)\in B=[-R,R]\times d^{-1}K,\quad d\in\mathbb N,\ R>0.
```

Group by equal $`-n/v`$ and order each nonempty group by increasing speed. Keep the word of real and finite coordinates and colors. Write $`X_G`$ for the sum over these packets of a bounded score $`G`$, continuous separately at each fixed word length. The scores may be complex. Each assertion below concerns a fixed finite number of gates, using their common enlargement when necessary.
2. **Step 2 [uses INPUT_DISTINCT_UI].** Counts of packets have uniformly integrable squares by [Cluster Pairs §1](../../archive/legacy/cluster-pairs/README.md#1-the-theorems), using $`t'=dt`$, radius $`dR/N`$ and numerators $`dn`$. Distinct real lifts reduce to distinct centers modulo one for this count once $`2dR<N`$. The mean number of letters is $`2Rd|W_N|/N`$. Packets longer than $`J`$ therefore have probability $`O_{d,R}(1/J)`$ of occurring. Their contribution to bounded-score first and second moments vanishes uniformly as $`J\to\infty`$.
3. **Step 3 [uses 1].** Work at $`d=1`$. At anchor $`(v,n)`$ the earlier eligible speeds are $`P=\{w\in W_N:w<v,\ v\mid wn\}`$. Their letters have coordinates $`((w/v)z,wn/v)`$, and all hit whenever the anchor hits. For $`j\ge0`$, fixed $`M`$ and an arbitrary predicate $`A`$ of the speed list $`P\cup\{v\}`$ and its numerators **modulo $`M`$**, use

```math
R_v(n)=1_{\{|P|<j\}\ \cup\ \{|P|=j,\ A\}}.
```

For every prime $`p\equiv1\bmod M`$ one has $`R_v(pn)\le R_v(n)`$: $`P`$ can only increase and at equal size its contents and all read residues are unchanged. The period divides $`Mv`$, and at most $`j+1`$ labels are retained at any center.
4. **Step 4 [uses 2,3].** A size-$`j+1`$ word score equals the score on the prefix through rank $`j`$ minus the same score on the preceding prefix at rank $`j+1`$ (ranks start at zero, missing ranks contribute zero). For the second term keep the original preceding coordinates. The two terms cancel on every longer word. Each fixed-rank term uses differences of Step 3 masks. Indeed approximate finite coordinates at level $`M`$ and mesh the anchor $`z`$, which approximates all earlier errors uniformly since $`w/v\le1`$. On each mesh interval approximate bounded values by finite levels of predicates. Uniform continuity holds at each fixed length; Step 2 controls the error.
5. **Step 5 [uses 2–4, INPUT_GRID_MEAN].** Suppose $`\sup_g|W_N\cap g[CN]|=o_C(N)`$ at every fixed $`C`$. For every fixed finite product $`H`$ of bounded regular chart tests of finitely many separated marked grids, with bounded horizontal marks and allowing uniform mean-square approximation, as in [Grid Remainder, first moment](../../archive/legacy/grid-remainder/moment.md#1-setup),

```math
\mathbb E X_G H=\mathbb E X_G\,\mathbb EH+o(1).
```

Use compact chart tests before passage to the limit. The extension to arbitrary bounded measurable chart tests in Step 7 is on the limiting process only. To check the extension to Step 3, enlarge the old level by $`M`$ in [External (7)–(8)](../../archive/legacy/progressions/external.md#1-reducing-to-a-conditional-prime-step). The same CRT inequality holds by downward retention and period $`Mv\mid N!v`$. Replace every distinct-count majorant by $`j+1`$ times that majorant, including the small-window bound [Grid Remainder (3)](../../archive/legacy/grid-remainder/moment.md#2-coincident-centers). Nested radii and fixed one-sided intervals still give consecutive prime ranges in the maximal-sum step. Thus §§3–4 there apply unchanged up to fixed factors; arbitrary intervals are differences of one-sided intervals. For $`d>1`$, time $`t'=dt`$ is uniform over $`dN!`$; the original marked grid is read on this grid by multiplying the vertical coordinate and original vertical residues by $`1/d`$ on rational columns. Every fixed test uses only a fixed enlarged window and level.
6. **Step 6 [uses 2–4, INPUT_MARKED_PAIRS].** If $`\#\{v,w\in W_N:\max(v,w)/\gcd(v,w)\le LN\}=o_L(N^2)`$ for each fixed $`L`$, then

```math
\mathbb E\!\sum_{C\ne C'}G(C)H(C')=(\mathbb E X_G)(\mathbb E X_H)+o(1)
```

for two packet scores on a common gate. In Step 3 eligibility depends only on $`\gcd(v,n)`$. To read $`wn/v\bmod M`$, discard anchors with $`p^k\mid n`$ for any $`p\mid M`$, at first-moment cost $`\le 2dR\sum_{p\mid M}p^{-k}`$ in integral coordinates. The product error tends to zero by Step 2. On the remainder $`wn/v`$ at each such prime is known modulo $`p^{v_p(M)}`$ from $`n\bmod p^{k+v_p(M)}`$ and the labels, since a denominator of larger $`p`$-order cannot occur. These are admissible marks in [Scale Mass §3 and appendix](../../archive/legacy/scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers). For clarity, divide $`t'`$ by a fixed common residue level $`m`$, replacing speeds by $`mv`$; the old gcd and all read residues are available. For fixed error intervals the intersection length as a function of signed center separation is a translated trapezoid. On each sign it has bounded variation on the longer scale after division by the shorter length. Applying (6) in both orders, excluding zero, gives the product since the integral of this intersection over both signs is the product of the lengths. Take $`k\to\infty`$ after $`N`$ and then remove all approximations.
7. **Step 7 [uses 2,5,6].** Restrictions to smaller gates have a.s. no real boundary hits in limits by the raw letter mean bound. Hence these identities pass to all limiting bounded measurable packet scores supported on meeting one fixed gate, by cylinder approximation and monotone classes, including scores also reading larger gates. Only the first identity conditions on the marked grids.
