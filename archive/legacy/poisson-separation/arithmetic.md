# Passing to the two parts of the speed list

[Main results and proof index](README.md)

We prove [Theorem 1](README.md#1-a-finite-consequence).

## 1. Joint limits

On either list use the [root construction](../cluster-pairs/process.md#1-roots-and-clusters), with the same $`t,\beta`$ on both. Thus $`t`$ is uniform in $`[0,1)`$ and $`\beta`$ is independently Haar in $`\widehat{\mathbb Z}`$. For every rational $`z`$ record

```math
(s,\ell_v,a)=(NB(t-z),\ell_v,v(\beta-z)),
  \qquad \ell_v=(x_v,u_v),\quad
x_v=v/B,\quad u_v=p^{-a_N}v\in\mathbb Z_p.
```

Ignore any empty part. By (1) the labels here are integral at $`p`$ for all sufficiently large $`N`$.

The joint law has the common real shifts and rational dilations by the compact quotient construction. Translation of $`\beta`$ at $`p`$ by $`p^{-a_N}c`$ for $`c\in\mathbb Q_p`$, interpreted on that quotient, acts by $`a_p\mapsto a_p+c u_v`$ and preserves the law. The raw intensity on each list is exactly

```math
ds\,\sigma_N(d\ell)\,da,\qquad
\sigma_N=\frac1N\sum_v x_v\delta_{\ell_v}.
```

On compact speed ranges in $`(0,\infty)`$ the label measures have bounded mass. Extract joint subsequential limits of the raw counting measures in law for the vague topology and vague limits of the label measures. Tightness follows from the bounded first moments on compact windows. Truncation gives the required raw intensity upper bounds. All symmetries persist by continuity, and the limiting tags $`u`$ are nonzero on $`L`$ and zero on $`H`$ almost surely by (1). Thus the shear acts on the lower process alone.

Here are details that ensure that equal-time grouping passes to the limit, including on the lower list where there need be no reduced pair sparsity. Use a compact speed range and a fixed finite-coordinate window $`a\in d^{-1}\widehat{\mathbb Z}`$, reading $`d a\bmod d^2`$ for the product by $`d`$. Increasing $`d`$ by divisibility permits every compact open test. As in [the finite window construction](../return-history/README.md#31-reading-a-finite-window), subtract $`\beta\bmod d`$ from $`t,\beta`$ and reduce the new real coordinate modulo $`d`$. Multiply it by $`d`$ to get $`T`$ uniform modulo $`M=d^2`$. The observed roots then have the form

```math
s=\frac{NB}d(T-n/v),\qquad d a\equiv -n\pmod M,\qquad n\in\mathbb Z.
\tag{18}
```

For fixed labels $`v,w`$ the expected number of ordered pairs at distinct times in any one interval of length $`\delta\le1`$ is $`O(\delta^2/N^2)`$ with constants depending on the windows. Indeed the two centers in the $`T`$ coordinate must differ by at most $`r=d\delta/(NB)`$. With $`g=\gcd(v,w)`$ the nonzero differences are multiples of $`g/(vw)`$, hence there are at most $`2rvw/g`$ possibilities. Each has $`Mg`$ pairs per period by the linear Diophantine equation, each contributing probability at most $`r/M`$ when integrated over the period, including all periodic translates. This proves the bound.

Summing over labels and covering any compact time interval by $`O(1/\delta)`$ overlapping intervals of length $`\delta`$ gives probability $`O(\delta)`$ for any distinct times within $`\delta/2`$ there. Consequently the grouping into clusters converges jointly in law on finite windows with null boundaries. For example realize the vague convergence almost surely along the subsequence, match the finitely many atoms in a window with multiplicities, and exclude distinct times approaching a common limit by this estimate. The number of clusters in such windows also has bounded second moment by subdivision into boundedly many intervals, the same distinct-time estimate and the raw first moment bound. Hence expected counts of finite-window cluster tests converge.

At a common time in the lower list, $`a_p/u_v=p^{a_N}(\beta_p-z)`$ is common to all roots. On limiting finite windows it remains common since $`u\ne0`$ there almost surely and grouping converges. Exhausting the windows gives the required common $`\lambda`$ property for the lower process $`Y`$.

## 2. Poisson law of the higher process

Consider finite mark tests of clusters in a window as above, using finite bins for the labels with limiting null boundaries and capped counts of the roots by label bin and residue. Use tests vanishing on the empty mark. Assign each observed cluster to its least speed in the window. At a proposed label $`v`$ and center $`n/v`$, put $`g=\gcd(n,v)`$ and $`b=v/g`$. The labels $`w`$ giving the same center are exactly the multiples of $`b`$. The mark of each such root requires just its label and

```math
-\frac{w}{b}\frac{n}{g}\bmod M.
```

Thus both the assignment and all the tests are read from $`g`$ and $`n/g\bmod M`$ at $`v`$.

Use a bounded time interval for each mark class, allowing any fixed finite union of intervals. The required error at the assigned label is $`N(vT-n)=d x_v s`$ by (18), hence lies in a fixed bounded range. The resulting count is covered by the [fixed-period Poisson law](../poisson-rows/levels.md#1-the-level), since (2) is exactly its denominator hypothesis and at most one label is admitted per center. Its unconditional law therefore differs by $`o(1)`$ in total variation from Poisson with its own mean. The first moments converge by §1, so the limiting count is Poisson.

For precision this gives the Poisson law of the **marked process** $`Z`$ on the higher list. For any disjoint finite family of these cells and all their subunions we have Poisson counts, by refining the windows and bins into a single test. The void probabilities of all subunions imply independence of the indicators of nonempty cells by inclusion-exclusion. Subdivide time into finer intervals and add these indicators within each original cell. The sums are independent across the original cells and converge almost surely to their counts by local finiteness and distinctness of the cluster times. Hence the counts are independent as well. The finite mark tests and time intervals generate the process by exhaustion, proving the assertion.

## 3. Avoidance

By [Theorem 2](README.md#2-the-process-theorem), $`Y`$ and $`Z`$ are independent. At a root the ordinary hit test is

```math
a\in\widehat{\mathbb Z},\qquad |sx|\le1.
```

In the finite construction it is exactly the test at the original common time $`t`$ since $`v(\beta-z)`$ is integral precisely when $`vz`$ is an integer. Count a cluster once if any root passes the test. In a compact speed range with null boundaries this is a bounded-window observation whose boundary has zero intensity by the raw first moment bound. Its void probability and mean count pass to the limit by §1. For a Poisson process of clusters the void probability is the exponential of minus this mean.

On the higher list before taking limits the full mean count is exactly $`m_N(H)`$, since intervals at each fixed rational center are nested. Omitting speeds outside $`[1/C,C]`$ in the normalized speed coordinate changes any of these finite hit probabilities or means by at most $`2/N`$ times the number omitted. By tightness the error vanishes on taking $`C`$ large through continuity values. Thus (3) holds on the extracted subsequence. Every subsequence admits this argument, proving the theorem.
