# All roots at a given time

[Deletion theorem](README.md) · [Fixed periods](periods.md) · [Combining valuation bands](../poisson-deletion/bands.md)

## 1. Reduction to finite parts

We prove [the theorem](README.md#1-a-local-deletion-theorem) in its more general form. Fix $`\epsilon>0`$ and choose a partition as there. In addition to the omitted labels $`U`$, discard from every piece using (2) the labels with $`\alpha_v<\epsilon`$. Make all these deletions at once. The sum of the **original** $`\alpha_v`$ on the deleted set is at most $`2\epsilon N`$. The changes in $`p_N(V),m_N(V),p_N^{\mathrm{old}}(L)`$ are each at most $`4\epsilon`$, since at a center whose original winner is deleted every other interval is contained in its interval. The list $`L`$ has not changed. All remaining pieces using (2) now satisfy that hypothesis with every weight replaced by one. This last hypothesis and the denominator condition on the other pieces are inherited by all further sublists.

Use the [reduction to compact speeds and valuation bands](../poisson-deletion/bands.md#1-reductions-and-decomposition) at a single fixed prime $`p`$, say $`2`$. On a further subsequence, after $`O(\epsilon N)`$ more deletions, we have a fixed compact speed range

```math
1/K\le x_v=v/B\le K
```

and a list $`S\subseteq L`$ with $`\max S=o(B)`$, taking zero for the empty maximum. The compact range splits into finitely many parts ordered by $`\nu_p(v)`$ with gaps tending to infinity. In a dispersed part no one valuation occurs more than $`o(N)`$ times, uniformly. Each other part is a band

```math
0\le e_v=\nu_p(v)-b_N\le C
```

with $`C`$ fixed and $`b_N`$ its least valuation. Deleting $`r`$ more labels, consistently in the full and remaining lists, changes all miss probabilities and means in (3) by at most $`2r/N`$ each, by the same interval argument. It therefore suffices to prove the formulas on these reduced lists with no loss depending on $`K`$ or on the numbers of bands and pieces.

## 2. Joint observations

Take the [joint limits of root processes](../poisson-separation/arithmetic.md#1-joint-limits) on the compact range, retaining the part, piece and $`L`$ labels. On each band include $`u_v=p^{-b_N}v`$ in $`\mathbb Z_p`$ as an extra tag. For the common sample with $`t`$ uniform in $`[0,1)`$ and $`\beta`$ independently Haar on $`\widehat{\mathbb Z}`$, record for every rational $`z`$ the root

```math
s=NB(t-z),\qquad a=v(\beta-z)
```

with its labels. Here $`a`$ is a finite adele. At each time group **all** roots there into one mark, with multiplicity. Use the raw intensity bounds, convergence of this grouping in finite windows and bounded second moments of the numbers of distinct times there, all from the cited construction. The limits admit simultaneous real shifts and positive rational dilations. On each band the common shear

```math
a_p\longmapsto a_p+c u_v,
  \qquad c\in\mathbb Q_p
```

preserves the joint law with the higher parts fixed, since the corresponding translation of $`\beta_p`$ by $`c p^{-b_N}`$ acts with coefficients tending uniformly to zero on those parts. All roots at one band time share $`\lambda=a_p/u_v`$ in the finite processes and in the limit. The tags stay away from zero on this band.

For clarity, use a fixed denominator window $`a\in d^{-1}\widehat{\mathbb Z}`$ and read $`d a\bmod M`$ for any fixed positive multiple $`M`$ of $`d`$. Put $`J\equiv\beta\bmod (M/d)`$ with integer representative and use $`T=d(t-J)`$ modulo $`M`$. This is uniform there. With consistent lifts we have

```math
n=dv(z-J)\in\mathbb Z,\qquad
s=\frac{NB}d(T-n/v),\qquad d a\equiv-n\pmod M. \tag{5}
```

Indeed $`d v\beta`$ is integral and $`d v(\beta-J)`$ vanishes modulo $`M`$. Conversely all integer $`n`$ occur. Increasing $`M`$ for a fixed $`d`$ lets us take finer readings without enlarging the window.

## 3. Distinct times in one band

In every band, almost surely no two distinct times have a common $`\lambda`$. This uses no hypothesis on any divisibility law or denominator, or on the heights of pairs.

Fix $`d`$ and an interval of $`s`$ of length $`T_0`$. For integer $`k\ge1`$ test

```math
\lambda-\lambda'\in p^k\mathbb Z_p.
```

For given $`k`$ this test is continuous as an indicator on the window, and can be read using (5) with $`\nu_p(M)\ge k+2C+\nu_p(d)`$. In the finite process the test implies

```math
u_w n-u_v m\equiv0\pmod {p^{k+\nu_p(d)+e_v+e_w}}
```

by multiplying the difference by $`d u_vu_w`$. Consequently

```math
p^k\mid D_{vw},\qquad D_{vw}=\frac{wn-vm}{\gcd(v,w)},
```

since $`p^{-b_N}\gcd(v,w)`$ has valuation $`\min(e_v,e_w)`$.

At different times $`D_{vw}\ne0`$. Put $`r=dT_0/(NB)`$ and $`l=\operatorname{lcm}(v,w)`$. We have $`|D_{vw}|\le rl`$, so there are at most $`2rl/p^k`$ possible nonzero multiples. Each has $`M\gcd(v,w)`$ pairs of numerators modulo simultaneous period translation, each costing at most $`r/M`$ in expected count by intersection of the two real intervals. Hence the expected number of these pairs for fixed $`v,w`$ is at most

```math
2r^2vw/p^k\le 2d^2 T_0^2 K^2/(N^2 p^k).
```

The bound is independent of the precision $`M`$. Sum over labels and pass to the limit on the fixed window by grouped convergence, using truncation or just testing existence. Send $`k\to\infty`$ and exhaust $`d`$ by divisibility and the real line by bounded intervals. This proves the assertion.

## 4. One band and several pieces

Within a band let $`A_j`$ be the restriction of the $`j`$th piece of $`H`$ to that band. Write $`Z_j`$ for the limiting process of times with at least one $`A_j`$ root, retaining all the roots of the whole band there. We first show that $`Z_j`$ is marginally Poisson.

For bounded real windows and finite mark tests at level (5), require an $`A_j`$ witness in that denominator window. Use the **least speed of $`A_j`$** giving the center, without restricting the witness by any further residue or label tests. At a proposed speed $`v`$ put

```math
g=\gcd(n,v),\qquad b=v/g.
```

At the same center the other labels $`w`$ available in the window are precisely those in the band divisible by $`b`$. Their residues $`d a_w\bmod M`$ are

```math
-(w/b)(n/g)\bmod M.
```

Thus the finite mark tests, including all capped counts in deterministic label bins with null boundaries and residue classes, are readable from $`v,g,n/g\bmod M`$. A time test on a finite union of bounded intervals uses the real error $`N(vT-n)=d x_v s`$.

Apply [the fixed-period proposition](periods.md) on the pieces using (2) and the [denominator version](../poisson-rows/levels.md#1-the-level) on the others. Each finite test gives a Poisson count in the limit, with its own limiting mean by the second moment bound. The same holds on all subunions of finitely many disjoint cells. This gives independent Poisson counts, since the occupied-cell indicators are independent by inclusion-exclusion, and after subdividing time their sums converge to the counts. Finally keep the original tests fixed with each requiring some nonempty mark observation, and increase the witness window by divisibility. Use common finer levels in (5) at each step. The limiting counts increase to the desired counts with bounded means, by the first moment bound on roots in the original test windows. Independence and the Poisson laws therefore pass to all these observations. They generate the full process as in [the original enrichment argument](../shared-shear/enrichment.md#3-poisson-marks-read-from-the-first-list).

The complementary times in the band, with all their marks, have disjoint $`\lambda`$ values from $`Z_j`$ by §3. By [the common shear theorem](../shared-shear/README.md#1-independence-from-a-common-shear), $`Z_j`$ is independent of those complementary times jointly with all higher parts. The splitting by the presence of a piece commutes with the shears, shifts and dilations, and the required symmetries and raw bounds hold by §2.

Assign a time carrying any $`H`$ root to the **first** piece index $`j`$ present, keeping every mark there. Write $`Z'_j`$ for these times. This is a deterministic restriction by mark of $`Z_j`$, hence is itself Poisson and independent of the rest of $`Z_j`$. The independence just proved implies $`Z'_j`$ is independent of the entire remaining band and higher parts jointly. In particular this holds with all other assigned processes and the unassigned times as separate observations. Applying the assertion for each $`j`$ gives the product law of the $`Z'_j`$ and their joint independence of the unassigned and higher observations. This handles centers shared by different pieces.

## 5. Combining the parts

We now have exactly the band conclusion used in [the downward induction](../poisson-deletion/bands.md#2-a-downward-induction). To recall the steps, in each part place all times with some $`H`$ root in $`Z`$ and the remaining times in $`Y`$, retaining all marks. Distinct parts have no common times in the limit. Indeed a common center in (5) would give a numerator at the higher label divisible by $`p`$ to at least the gap power, at negligible raw cost. Grouped convergence handles the distinct times.

Suppose the accumulated higher processes $`Z_+,Y_+`$ have $`Z_+`$ Poisson and independent of $`Y_+`$. For a dispersed next part its whole process is Poisson independent of those above by [the dispersed process theorem](../poisson-deletion/dispersed.md#4-marked-processes). For a band, its $`Z_0`$ is Poisson and independent of $`(Y_0,Z_+,Y_+)`$ by §4. Moreover $`Z_+`$ is independent of $`(Y_0,Y_+)`$ by [the ordered ranges theorem](../poisson-separation/layers.md#1-the-process-statement), since the band shear on $`Y_0`$ fixes the higher parts. Either step preserves the induction hypothesis. Thus on the entire compact range $`Z`$ is Poisson and independent of $`Y`$.

The [miss-probability argument](../poisson-deletion/bands.md#3-miss-probabilities) now applies verbatim. The miss bit of the slow list $`S`$ is shift-invariant in the limit. By mixing of the Poisson process $`Z`$, it and $`Y`$ together are independent of $`Z`$. If $`b`$ is the probability of missing $`S`$ and all hits of $`Y`$, and $`z,z_L`$ are the mean numbers of times in $`Z`$ with any ordinary hit and with an ordinary $`L`$ hit respectively, we get

```math
p_N(V)\to b e^{-z},\qquad p_N(L)\to b e^{-z_L},\qquad
  \limsup_N p_N^{\mathrm{old}}(L)\le b.
```

Here an ordinary hit has $`a\in\widehat{\mathbb Z}`$ and $`|s x|\le1`$. For the last inequality an $`L`$ hit at a time with no ordinary-level $`H`$ root entails a hit by a winner from $`L`$, as does any slow hit. This uses only a bounded window for testing ordinary-level roots.

The difference $`m_N(V)-m_N(L)`$ tends to $`z-z_L`$ by counting ordinary hit times on the compact range, where the $`Y`$ terms cancel. At centers shared with $`S`$ the compact interval lengths after election are at most $`K\max S/B`$ times the longest slow interval there, so adding $`S`$ changes the difference by $`o(1)`$. Since $`z\le2`$, both assertions of (3) follow on the reduced lists. By §1 the original errors have upper limits $`O(\epsilon)`$ with an absolute constant along a further subsequence of every subsequence, using the positive part of the discrepancy for the inequality. Sending $`\epsilon`$ to zero gives the theorem.
