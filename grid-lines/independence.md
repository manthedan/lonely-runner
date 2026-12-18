# Three lines in two or three grids

[Main results and proof index](README.md)

## 1. Statement and centering

Use finitely many grid observations

```math
(j,n)\longmapsto (j/N,N(g_i jt+n)),\qquad (j,n)\in\mathbb Z^2,
```

with positive integers $`g_i`$ depending on $`N`$ and $`t`$ uniform modulo $`N!`$. Require $`\max(g_i,g_l)/\gcd(g_i,g_l)\to\infty`$ for $`i\ne l`$. This is [noncomparability](../progressions/bases.md#1-presentations) in this dimension. Write $`Z`$ for all ordinary observations at all principal levels, including the full original coordinate residues. By [joint convergence](../progressions/bases.md#2-joint-haar-law) the limiting law is product Haar.

Choose two anchor lines in different grids and a third line in any grid, using primitive columns in local lattice frames. If two lines are in the same grid, require them to be distinct. On each line take a countable family of arbitrary bounded marks depending on the original horizontal index, allowed to vary with $`N`$. This includes tests at fixed rational multiples, with a convention off the integral indices. Vertical integrality and all fixed vertical residues are supplied by $`Z`$.

**Theorem.** In every joint limit the three line collections are mutually independent given $`Z`$. More generally, for the first two lines, called anchors, allow one arbitrary bounded joint weight $`W_N(j_1,j_2)`$ on the two original horizontal indices. Its limit is conditionally independent of the third collection given $`Z`$. All other grids may be retained in $`Z`$, and the lines may be chosen measurably from $`Z`$ in the limiting assertions.

We extend [Three marks](../three-marks/README.md) to these zero layers, in the [grid setting](jitter.md#1-grid-observations). For the third primitive column $`c`$ with original horizontal index $`j_c`$, take a finite pattern of marks and form a centered remainder $`r_N`$ as in [centering §§1–2](../three-marks/centering.md#1-the-residual-on-the-third-line). More explicitly, on a large bounded window of $`j/N`$ use the empirical limit with mass $`1/N`$ at each $`j`$, recording $`j/N`$ and $`j`$ at all finite levels. Subtract slowly improving continuous finite-level approximations of the pattern's density there. By [the pair input](pairs.md) the subtracted term converges at the column to the conditional mean given $`Z`$. Extend $`r_N`$ by zero off the window. Its signed empirical limit is zero, also for

```math
r_N^{[p]}(j)=1_{\{p\mid j\}}r_N(j/p)
```

at each fixed $`p`$, by pushing forward under multiplication by $`p`$. Products of two such remainders at independent columns in the third grid, allowing conjugation and different fixed multipliers, thus have limiting integral zero against bounded observation tests continuous almost everywhere in charts, by the same pair input.

It suffices to prove

```math
I_N=\mathbb E_t\,\Phi(Z_N(t))W_N(j_1,j_2)r_N(j_c)
  \longrightarrow 0, \tag{1}
```

with all factors bounded in absolute value by one, on a compact chart with fixed frame indices and a continuous test $`\Phi`$ at fixed principal level $`m`$. Indeed [the centering argument](../three-marks/centering.md#3-deduction-of-the-theorem) then gives the joint-weight assertion by bounded approximation. For the two separate anchor collections use [pair incidence](../pair-incidence/README.md#2-conditional-independence), which allows zero layers of different grids. A countable atlas and the countable choices of integral columns give the measurable choices of lines.

## 2. Rational shifts

Write $`v_i=g_i j_i`$ for the speed of a column. Use primes $`p\equiv1\bmod m`$. As in [the activity reduction](../three-marks/shifts.md#1-active-positions), for any finite cutoff divide all $`g_i`$ by their common prime powers at the primes in the cutoff. This preserves the law at every fixed level, with the same horizontal marks, by multiplication of time on the circle. It also preserves all grid ratios. Pass to subsequences to stabilize divided rows modulo each fixed prime, allowing further extraction at fixed cutoff. A grid is active if its divided generator is a unit. Division by the common powers at other primes does not change activity.

If infinitely many primes have none of the three grids active, use [the inactive case](../three-marks/shifts.md#2-primes-at-which-no-position-is-active), inducting on the number of observed grids. Indeed along a subsequence the nonempty set of active grids is fixed and disjoint from the three chosen ones. Under $`t\mapsto t+s m/p`$, $`0\le s<p`$, the chosen grids are unchanged at level $`m`$, their vertical integers changing by multiples of $`m`$. The [product shift lemma](../marked-pairs/shifts.md#2-statement) averages the test in reference $`L^2`$ to its projection off the active grids, preserving the three weights. At each fixed $`p`$ the error norm passes to that law on a finer principal cover. The projected test is handled by induction, with the same empirical centering. If every observed grid has a chosen line, this case is impossible.

If infinitely many primes have the third grid active and both anchor grids inactive, the three grids must be different. Use [the third-position shift](../three-marks/shifts.md#3-when-only-the-third-position-is-active). Omitting $`p\mid v_c`$ costs $`O(1/p)`$ in upper limit by the single-column count. Each anchor is fixed physically and horizontally under the shifts. The third column at shift $`s`$ pulls back after multiplication by $`p`$ to

```math
(p j_c,p n_c+s m v_c).
```

For different $`s`$ these source columns are independent whenever both tests contribute. Their ratios of vertical integer to speed are $`n_c/v_c+s m/p`$, distinct since $`p\nmid m v_c`$ at each occurrence. Thus the cross integrals in [the shift square (6)](../three-marks/shifts.md#3-when-only-the-third-position-is-active) vanish by §1. The diagonal costs $`O(1/p)`$ there. Letting $`p`$ grow proves (1). In these uses of fixed shifts or fixed dilations below, the pullbacks of the chart are compact and the selections are read on finer levels as in [centering §2](../three-marks/centering.md#2-the-cancellation-to-prove). Integrate over the full period before splitting into finer charts.

## 3. Two primes in the active case

We may now suppose at least one anchor grid is active for each sufficiently large prime in the progression. Use [the simultaneous lifts](../three-marks/lifts.md#1-lifting-only-the-anchors), with $`H_P=\sum_{p\le P}1/p`$ over these primes. We recall the comparisons to specify precisely which conditions to keep.

Use target time $`t'=pt\bmod m`$ and require distinct anchor centers, a unit among $`v_1,v_2`$ modulo $`p`$, and

```math
n_i-s m v_i=0\bmod p\quad(i=1,2),
  \qquad pt=t'+s m. \tag{2}
```

Write $`I_{p,N}`$ for the resulting integral of the target integrand in (1) over source time $`t`$. At target time there is one admissible lift out of $`p`$ exactly when the unit condition holds and

```math
v_1 n_2-v_2 n_1=0\bmod p. \tag{3}
```

The comparison there gives

```math
\limsup_N\left|I_N-H_P^{-1}\sum_{p\le P}p I_{p,N}\right|
  \ll H_P^{-1/2}+H_P^{-1}. \tag{4}
```

Indeed the [height and distinct-center estimates](../pair-incidence/positions.md#1-uniform-integrability) apply because the anchors lie in different grids. Thus (8) of the cited proof applies verbatim. The nonunit omission there costs $`O(1/p^2)`$ at share $`1/p`$ by activity, and the bounded third test is common to all primes on the target side.

The source anchors have errors divided by $`p`$. The third test pulls back to $`r_N^{[p]}`$ at the source column

```math
c_p=(p j_c,n_c-s m v_c)
```

in original indices. By [the content deletion](../three-marks/lifts.md#2-the-third-column) we can require $`c_p`$ primitive, obtaining $`I^*_{p,N}`$ at cost $`O(1/p^2)`$ in $`p I_{p,N}`$ in upper limit. Indeed content $`p`$ gives three source columns with bounded horizontal positions and vertical sizes $`O(1/p)`$. If they lie in three different grids, this has probability $`O(1/p^3)`$ in upper limit by the product of first moments. If the third shares an anchor grid, its divided pullback and that anchor are independent in the source lattice, as they are the images of independent target columns under the same invertible linear map. Their determinant would be a nonzero integer of size $`O(1/p)`$, impossible for large $`p`$.

Consider $`Q\le p<2Q`$ in (4), allowing a partial block. As in [the prime comparison](../three-marks/lifts.md#3-comparing-different-primes), let $`\sigma_N`$ be source time times counting measure on distinct-center anchor pairs $`B`$ in the common bounded horizontal windows with errors $`O(1/Q)`$. Its mass is $`O(Q^{-2})`$. Factoring out the common anchor weight gives

```math
\left|\sum_p p I^*_{p,N}\right|^2
  \ll Q^{-2}\int\left|\sum_p p\, A_p(t,B) r_N^{[p]}(j(c_p))\right|^2d\sigma_N.
\tag{5}
```

Here $`A_p`$ includes all the selections above and the transformed chart test. It has absolute value at most one and uses at most one $`B`$ per source time at each prime. The diagonal in the integral is $`O(Q)`$. For distinct $`p,q`$ with $`c_p,c_q`$ independent, the limiting cross integral is zero by §1. At fixed cutoff all source selections use fixed finer levels. Coincident source anchor centers may be ignored when computing this limit, by their vanishing probability on compact charts in different grids.

If the columns are proportional, primitivity gives $`c_p=\pm c_q`$, forcing $`q\mid j_c`$ at the $`p`$-target. Keep **both** the unit condition and (3) there. Before multiplication by $`p q`$, the absolute contribution is bounded by $`1/p`$ times the $`p`$-target probability of

```math
\text{the level-}m\text{ chart},\qquad
p\nmid\gcd(v_1,v_2),\qquad (3),\qquad q\mid j_c. \tag{6}
```

This uses only the unique lift in (2) and discards all remaining $`q`$-restrictions.

The events in (6) are invariant under $`t'\mapsto t'+m`$. In particular $`n_i`$ changes by $`-m v_i`$, leaving (3) unchanged. We may therefore compute their probability with time modulo $`mpq`$, using the full vertical residues. Given the real frames and level $`m`$, the limiting orientations at $`p,q`$ are independent by [the principal-level law](../progressions/bases.md#observations). In either anchor grid the original pair $`(j_i,n_i)`$ modulo $`p`$ is uniform off the zero vector by transitivity on nonzero vectors, independently between the two grids. For unrestricted uniform vectors the last two vertical variables satisfy (3) with probability $`1/p`$ at fixed horizontals meeting the unit condition. Conditioning both vectors to be nonzero thus bounds the probability of the two $`p`$-conditions by $`(1-p^{-2})^{-2}/p`$. Similarly the $`q`$-condition costs at most $`(1-q^{-2})^{-1}/q`$. Independence at the two primes holds also when the third line shares an anchor grid, since the anchor conditions only use $`p`$ and the third only $`q`$. These are bounds on the unmarked law after dropping the other weights.

Consequently the proportional term before multipliers is $`O(1/(p^2q))`$ in upper limit. After multiplication the sum over the block is $`O(Q)`$, as for the diagonal. By (5) the upper limit of the absolute block sum is $`O(Q^{-1/2})`$. These bounds are summable over dyadic blocks. Sending $`P`$ to infinity in (4) proves (1) since $`H_P\to\infty`$.
