# Computing the optimal gap from finite windows

[Main results](README.md)

Write $`\nu`$ for the infimum of $`\limsup_i(x_{i+1}-x_i)`$ over strictly increasing positive real sequences with $`x_n/n\to1`$ and

```math
\frac1n\#\{i,j\le n:i\ne j,\ x_j-x_i\in I\}\longrightarrow |I|
```

for every bounded interval $`I`$. We use ordered pairs, including all nonzero differences arbitrarily close to zero.

**Theorem.** The real number $`\nu`$ is computable and the infimum is attained. Restricting to sequences with a uniform bound on the number of points per unit interval gives the same infimum, allowing the bound to depend on the sequence.

Here is an explicit finite approximation. For any integer $`q\ge2`$ set

```math
L=q^2,\quad m=2L,\quad \mu=1/q,\quad
\eta=\frac1{4m},\quad \epsilon=\frac{\eta^2}{100},\quad
T=\lceil100m/\epsilon\rceil.
```

For $`1\le k\le 2q`$ take all words in $`\{0,\ldots,T\}^m`$ with **no $`k`$ consecutive zeros**. Test feasibility of a probability law on these words with

```math
\left|\mathbb E X_i-\mu\right|\le\epsilon,\qquad
  \left|\mathbb E X_i X_j-\mu^2-\mathbf1_{i=j}\mu\right|\le\epsilon
  \qquad (1\le i,j\le m). \tag{1}
```

These are rational linear constraints in the probabilities, decidable for example by variable elimination. Let $`k_q`$ be the first feasible $`k`$. We will prove existence and

```math
\boxed{\displaystyle
  \frac{k_q-1}{q}\le\nu\le(k_q+1)
  \left(\frac1q+\eta+\frac2L\right)}. \tag{2}
```

The interval has width at most $`8/q`$. The construction certifies computability. Even small values of $`q`$ give very large programs.

## 1. A real sequence supplies a finite law

Suppose the limsup gap of an admissible sequence is strictly below $`k/q`$. Past some point every interval of length $`k/q`$ contains a point. Pick a real origin uniformly on $`[A,x_n-m\mu]`$ for sufficiently large fixed $`A`$ and let $`W_i`$ be the counts of the first $`n`$ points in the $`m`$ successive half-open bins of length $`\mu`$ starting there. There is no run of $`k`$ empty bins.

For fixed $`q`$ the means and second moments tend to the targets of (1). Indeed a point contributes length $`\mu`$ in the origin variable. Two points with signed difference $`d`$ contribute

```math
(\mu-|d-(j-i)\mu|)_+
```

to the integral of $`W_i W_j`$, before cutting the range of origins. Distinct points therefore contribute $`\mu^2`$ in the limit after normalization, by interval approximation of the tent and $`x_n/n\to1`$. Equal points contribute $`\mathbf1_{i=j}\mu`$.

For clarity, truncating the origin range costs $`o(n)`$ before normalization. The fixed left boundary involves only boundedly many points. All points in a fixed-length right boundary window have indices larger than $`\lfloor(1-\delta)n\rfloor`$ for any fixed $`0<\delta<1`$ and all sufficiently large $`n`$. Among distinct pairs at distance at most $`m\mu`$, the number involving such indices is at most $`2m\mu\delta n+o(n)`$, by subtracting the two prefix counts. Let $`\delta`$ decrease to zero. This argument allows very large local clusters near the ends.

Take $`n`$ large enough to give errors at most $`\epsilon/4`$. Then for $`R=\max_i W_i`$,

```math
\mathbb E R^2\le\sum_i\mathbb E W_i^2\le 2m.
```

A simple height cutoff could lose second moments. Instead for each word $`w`$ with maximum $`R>T`$ use the new word $`u_i=\lceil Tw_i/R\rceil`$ and **multiply its mass by $`(R/T)^2`$**. This keeps every zero set. The excess total mass is at most $`2m/T^2`$. For a changed word, before multiplication by its old probability, the first and second moment increments are nonnegative with

```math
(R/T)^2u_i-w_i\le 2R^2/T,\qquad
(R/T)^2u_i u_j-w_iw_j\le3R^2/T.
```

Indeed each rounding adds at most one and $`w_i\le R`$. On dividing by the new total mass the change from each original moment is thus at most $`6m/T+4m/T^2`$, since the original moments are at most two. This proves (1).

To see directly that $`2q`$ is feasible, split the $`m`$ sites into independent blocks of $`q`$ sites. In each put $`T`$ marks with probability $`1/[T(T-1)]`$ and one mark otherwise, assigning the marks to uniform sites independently with replacement. Every $`2q`$-window contains a full block. The count $`C`$ per block has mean $`1+1/T`$ and $`\mathbb E C(C-1)=1`$. Thus mean and diagonal errors are $`\mu/T`$, second moments on different sites within a block are exact, and cross-block errors are $`\mu^2(2/T+1/T^2)\le 3/(4T)`$. All errors are below $`\epsilon`$.

If $`k_q>1`$ the preceding test at $`k_q-1`$ implies the lower bound in (2). For $`k_q=1`$ that bound is automatic.

## 2. Small moment errors can be corrected by adding points

Take a feasible $`X`$ at $`k=k_q`$. Put $`a_i=\mathbb E X_i`$, $`b_i=\mu+\eta-a_i`$, and

```math
F_{ij}=b_i b_j+a_i a_j-\mathbb E X_iX_j+\mathbf1_{i=j}a_i.
```

Then

```math
.99\eta\le b_i\le 1.01\eta,\qquad
.9\eta^2\le F_{ij}\le 1.1\eta^2.
```

In fact $`|a_i a_j-\mu^2|\le(2\mu+\epsilon)\epsilon`$ and the next two errors cost at most $`2\epsilon`$ together. In particular $`\sum_j F_{ij}<b_i`$ and $`\sum_i b_i<1`$.

Define an independent vector $`Y`$ using the coordinate unit vectors $`e_i`$. Give mass $`F_{ii}/2`$ to $`2e_i`$, mass $`F_{ij}`$ to $`e_i+e_j`$ for $`i<j`$, mass $`b_i-\sum_j F_{ij}`$ to $`e_i`$, and put the remainder at zero. Then

```math
\mathbb E Y_i=b_i,\qquad
\mathbb E[Y_i(Y_j-\mathbf1_{i=j})]=F_{ij}.
```

It follows by independence that $`Z=X+Y`$ has means $`\mu+\eta`$ and covariance matrix $`(\mu+\eta)\mathrm{Id}`$. It still avoids $`k`$ consecutive zeros.

## 3. Joining the words

We want independent words without a long gap across a join. Build the joins first, using an extra point process whose means and covariances have exactly the same form as those of $`Z`$.

Partition sites $`0,1,\ldots`$ into consecutive blocks of $`L`$ sites. Independently in each block put $`C`$ marks at independent uniform sites with replacement, where $`C`$ is one with probability $`2/3`$ and four with probability $`1/3`$. Since $`\mathbb E C=\operatorname{Var} C=2`$, the site counts of marks have mean $`2/L`$ and covariance $`(2/L)\mathrm{Id}`$. Indeed $`\mathbb E C(C-1)=4`$.

Start a new piece at every distinct marked site, also starting at zero. End each piece immediately before the next start. Every length is at most $`2L=m`$ since every block has a mark. Conditional on the marks fill each piece with the corresponding prefix of a fresh independent copy of $`Z`$. Add the counts of the marks themselves. Each run of $`k`$ sites inside a piece contains a point. Any such run crossing a join contains the mark at the join.

Let $`H_s`$ be the final counts. The conditional means and covariances of the word contributions are constant for every partition, also for pairs of sites in distinct pieces. Thus

```math
\rho=\mu+\eta+2/L,\qquad
\mathbb E H_s=\rho,\qquad
\mathbb E H_s(H_t-\mathbf1_{s=t})=\rho^2\quad(s,t\ge0). \tag{3}
```

The counts are bounded by $`T+6`$. They depend only on independent randomness in a bounded neighborhood. For instance preassign independent words to all possible starts. To find a site's word and position one need look back at most $`m`$ sites. Away from the initial boundary the law is invariant under translation by $`L`$ sites.

Place $`H_s`$ points independently uniformly in $`[s\rho,(s+1)\rho)`$, with independent jitters across all sites. The resulting sequence is simple and has all consecutive gaps strictly below $`(k+1)\rho`$. It has density one and the required pair law almost surely. Here are details. For each fixed bounded rational-endpoint interval $`I`$ the numbers of ordered pairs beginning in each site and with difference in $`I`$ are bounded functions of finitely many nearby random inputs. Group sites into residue classes modulo a sufficiently large multiple of $`L`$ to get independent identically distributed variables after an initial segment. Apply the strong law to each class, also for point counts. By (3) the limiting pair count per unit length is

```math
\frac{\rho^2}{\rho}\sum_{j\in\mathbb Z}
\int_I\frac{(\rho-|y-j\rho|)_+}{\rho^2}\,dy=|I|.
```

The equality uses the partition of unity by the normalized tents. Only boundedly many boundary pairs are lost by cutting at any real endpoint. Intersect the probability-one events for rational endpoints and squeeze to get all intervals. Ordering the points and cutting at the $`n`$th point gives the required prefix limits. This proves the upper bound in (2), including approximation with bounded local counts.

## 4. Attaining the infimum

For each integer $`j\ge2`$, take a realization from Section 3 for $`q=j`$ with the stated limits. All its gaps are bounded by $`G_j`$, the upper endpoint of (2), and $`G_j\to\nu`$. Enumerate all open bounded rational-endpoint intervals. From the $`j`$th realization take a finite initial segment of $`M_j`$ points, placing it in a tile of length $`d_j`$ with margin $`1/j`$ at either end. Use only the internal ordered pairs of the tile when choosing its length. We can make $`d_j`$ arbitrarily large with the point count and each of the first $`j`$ pair counts, divided by $`d_j`$, within $`1/j`$ of their targets.

Take $`d_j`$ also larger than $`j`$ and than the maximum absolute endpoint $`R_j`$ for these intervals. Any edge strip of width $`R_j`$ in this tile has a point count bounded independently of $`M_j`$, by the local bound for this realization. We may therefore require that the sum of the squares of the two edge-strip counts be at most $`d_j/j`$.

Concatenate finitely many copies of each tile in increasing order of $`j`$. Choose the multiplicities in advance, after choosing the tiles, so the total length through stage $`j`$ exceeds $`(j+1)(1+M_{j+1}^2+d_{j+1})`$. Then in any prefix ending in stage $`j`$, the unfinished tile contributes negligible length, count and internal pair counts as $`j\to\infty`$. For any one fixed test interval all sufficiently late tiles are longer than its range. Pairs crossing a join between two such tiles are bounded in number by the sum of the two facing edge counts squared individually, since $`2ab\le a^2+b^2`$. Summing costs $`o(1)`$ per unit length by the choice of tiles, with the last partial tile covered by the same bounds. The finitely many exceptional initial joins cost a bounded amount. The internal counts divided by length converge to the targets by weighted averaging. Hence point density and pair correlations hold for arbitrary prefixes, again using rational approximation for intervals.

Every new seam gap tends to zero along the stages, and every internal gap is bounded by the corresponding $`G_j`$. Thus the limsup is at most $`\nu`$, proving attainment by its definition. We make no assertion that this last concatenation has a uniform local bound.

### A computable rational minimizer

All choices of tiles can be made effectively. Use an effective enumeration of rational intervals. For tile $`j`$ search finite increasing rational lists with first point $`1/j`$, tile length the last point plus $`1/j`$, and internal gaps strictly below $`G_j`$. Use strict tolerances for all the prefix-independent tests on the tile above, including the edge budget, with both edge strips closed.

This search terminates. The jitter construction in Section 3 has strict gap bounds, and almost surely none of the differences between distinct points is rational. After translation of a sufficiently long prefix to the prescribed first point, all tests have strict slack. A small perturbation of the other points preserves every difference test, and the two closed-strip counts cannot increase under sufficiently small perturbations. This leaves room to use rational points throughout. The multiplicities can then be chosen successively with one tile of lookahead. This computes each point of a sequence attaining $`\nu`$ in finite time.
