# Comparing two residues by a common descendant

[Action](action.md) · [Symmetry](returns.md)

Under the [bounded-width transformation](action.md#3-keeping-the-width-bounded), consider the **real** family at a time $`j`$. Write $`a_j`$ for the total multiplier from time zero, including $`a_0=1`$. Use common rational coordinates and write

```math
L^j_\ell=a_j^{-1}K_\ell(D_{a_j}\omega).
```

For two lattices $`M,N`$ in the same local space put

```math
D(M,N)=[M:M\cap N]\,[N:M\cap N].
```

This also applies to the full products outside any finite set, with $`D`$ the product of the corresponding local integers. Write

```math
w_S(j,k)=\sum_i\sum_{\ell\notin S}
\log D(L^j_{i,\ell}, L^k_{i,\ell}),
```

using all the selected real indices. With no such indices it is zero.

## 1. Comparing the endpoints

Given arbitrarily small $`\delta,\eta>0`$ choose a large finite initial set of primes $`S`$ containing $`p,q`$. We construct a set of good points of probability at least $`1-\eta`$. We allow the original lift of the current law, as in [Action §2](action.md#2-the-induction-assertion). For any good endpoints $`j,j+l`$, $`l\ge1`$,

```math
w_S(j,j+l)\le C l,\qquad
\|A_\ell\|_\ell,\ \|A_\ell^{-1}\|_\ell \le \exp(C l)
  \qquad(\ell\in S), \tag{7}
```

where $`A_\ell`$ is the matrix of (4) over the interval and the constants can depend on the chosen set. Also for any integer $`l\ge1`$

```math
\mathbb E[1_{\{0,l\ \mathrm{good}\}}w_S(0,l)]\le\delta l+C_* \tag{8}
```

with a fixed constant $`C_*`$.

We give the proof. Work in each real factor under its original law with the real selection and prescribed $`J_\infty`$, before domination or the additional finite selections. Use [the good endpoint tests](../real-hulls/cost.md#1-endpoint-estimates) simultaneously for the two individual prime paths at $`p,q`$. Recall their content.

* Outside $`S`$ there is a chosen set contained in one coset of $`\prod_{\ell\notin S} K_\ell`$ with density of the marginal of the typical hidden location at most two there, relative to uniform probability on that coset.
* At each $`\ell\in S`$ a chosen set is within at most $`B`$ cosets of $`K_\ell`$ with marginal density at most $`B`$ in units giving this module volume one.
* Each set has mass at least $`9/10`$ now and after conditioning on the zero label modulo any power of either prime, in the current units.

Indeed tail approximation and truncation give the first two tests with masses arbitrarily close to one. Choose $`S`$ first and then $`B`$ for those places. For the last property apply the maximal inequality along the prefixes of a uniform residue at each of the two primes. This gives the same probability estimate for the zero-label paths in the original law by a common uniform translation in $`K`$, as in the cited tests. The choices of sets can be made intrinsic up to translation. Thus we can achieve any prescribed initial probability of success below one, and pass to the dominated law afterward.

Compare the two good endpoints using (6). There is a common sample

```math
D_{1/p^l}D_{a_j}\omega
  = D_{1/q^m}D_{a_{j+l}}\omega.
```

Its typical hidden location law is the posterior at the indicated prefix from either endpoint, after the two scalings and translations. Use the same units by pulling the law back by its total multiplier. Then each endpoint test applies to that law up to translation with the modules $`L^j_\ell,L^{j+l}_\ell`$ respectively. In particular the intersection of the two test sets has posterior probability at least $`4/5`$.

At a place in $`S`$ the intersection lies in at most $`B^2`$ cosets of the intersection module. Hence its probability in either endpoint marginal is at most $`B^3`$ divided by the corresponding index. The posterior costs at most $`p^l`$ or $`q^m`$ times this probability by conditioning on that prefix. Thus both indices are at most $`2 B^3\max(p^l,q^m)`$, bounding denominators in the basis changes in both directions. The same argument for the whole tail uses one coset and density two in place of $`B^3`$. This proves (7), without requiring the common sample itself to be good.

For (8), let $`R_p,R_q`$ be the relative entropies of the two tail posteriors with respect to their own original tail marginals at the endpoints. The same intersection, of posterior mass $`\ge4/5`$, gives

```math
R_p+R_q\ge (4/5)\log D(L^j_{S^c},L^{j+l}_{S^c})-4\log 2
```

in this factor by testing it and its complement. These entropies concern the corresponding initial states and their zero-label projections, with each posterior taken in its original coordinates.

By [the chain rule for the tail](../real-hulls/cost.md#2-little-information-at-high-places), under the original law at fixed initial $`h`$ the means are $`l b_{S,p}`$ and $`m b_{S,q}`$ respectively. Here $`b_{S,r}`$ denotes the mean one-digit mutual information at prime $`r`$ and tends to zero with increasing $`S`$. For the second endpoint this uses invariance under the fixed multiplier (6) when the initial width is given. Dropping the good indicators on the entropies and using domination costs a fixed factor. Now (8) follows by choosing $`S`$ large enough in advance, using (6) and summing over the real tuple.

## 2. Choosing the times after the constants

Fix a small desired cost $`\epsilon>0`$. Choose $`\delta`$ sufficiently small in (8) and $`\eta`$ small. We may further require good times to belong to any one sufficiently high probability set chosen after the constants in (7). This preserves (7)–(8). After this extra choice fix any desired $`\rho>0`$, however small compared to $`1/C`$.

For all sufficiently large fixed integers $`D`$ the following holds on a set of positive probability with time zero good, for every sufficiently large $`n`$. Take zero and a list of good times up to $`n`$, with at most $`n/D+1`$ times in all. They can be chosen with

* total length at most $`\rho n`$ in gaps longer than $`2D`$, including the final distance to $`n`$ in this test,
* sum of $`w_S(j,k)`$ over consecutive chosen times bounded by $`\epsilon n`$.

To prove this, on the high-probability invariant set where the limiting bad frequency is less than $`1/4`$, the probability of fewer than half the times being good in a block of length $`D`$ tends to zero by ergodic averaging. Use successive disjoint blocks of length $`D`$ starting at time $`D`$. Call a block deficient if fewer than half its times are good. By the ergodic theorem for $`T^D`$ and Markov's inequality, for sufficiently large $`D`$ the limiting proportion of deficient blocks can be made as small as desired on a set of probability close to one. This uses the restriction to the indicated invariant set when bounding the mean. The invariant set can have probability arbitrarily close to one by the initial allowances.

Use one uniformly chosen good time in each nondeficient complete block, independently given the trajectory. For two adjacent such blocks the mean cost of their selected endpoints, taken as zero if either block is deficient, is bounded in expectation over the trajectories by

```math
4(2D\delta+C_*).
```

Indeed any endpoint pair has conditional probability at most $`4/D^2`$ and (8) applies by stationarity to each pair of potential good endpoints. Apply the ergodic theorem for $`T^D`$ to this conditional mean cost. For sufficiently small $`\delta`$, then sufficiently large $`D`$, its average is eventually below $`\epsilon D/2`$ on a set of high probability by Markov's inequality. Hence there are choices with total adjacent cost at most $`\epsilon n/2`$.

The sum of lengths of gaps involving deficient blocks, including gaps to the initial or final endpoints, is at most $`4D`$ times one plus the number of deficient blocks, including an allowance for incomplete end blocks. Other gaps have length at most $`2D`$. By (7) and the preceding choice of a sufficiently small deficient fraction this gives both conclusions. Here the initial transition from zero can always be charged separately at cost $`O(D)`$ if its endpoint is in the first complete block. This proof makes the missed fraction small **after** all the constants of the good sets have been fixed.
