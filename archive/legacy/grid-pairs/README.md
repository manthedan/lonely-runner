# Two sparse hits and a centered grid in Lonely Runner

**AI-assisted research preprint for independent review, 17 December 2026.**

[Repository index](../../../README.md)

At a random time, look for runners very close to the starting point. For a sparse list of at most $`N`$ speeds, the chance of two hits at different rational centers in a window of radius $`\delta/N`$ is $`O(\delta^2)`$. What happens if we also require a hit from a grid of multiples at the same speed scale? We show that the probability divided by $`\delta^2`$ tends to zero, even if the grid hit shares one of the sparse centers. The grid step may grow arbitrarily fast.

## Results

Fix $`0<c<C`$ and $`K>0`$. Let $`N\to\infty`$ and allow any positive integer $`Q=Q_N`$. Take at most $`N`$ distinct positive integer speeds

```math
W=W_N\subset[cQN,CQN].
```

Assume that for every fixed $`L>0`$ the largest intersection of $`W`$ with an arithmetic progression of at most $`LN`$ terms has size $`o(N)`$. The starting point and positive integer step of the progression may vary with $`N`$. This requires just the rank-one case of [progression sparsity](../progressions/README.md).

For $`\delta>0`$ choose $`s`$ uniformly on $`\mathbb R/\mathbb Z`$. A **sparse hit** and a **grid hit** are given respectively by

```math
|vs-m|\le K\delta/N,\quad v\in W,\qquad
|Qjs-k|\le K\delta/N,\quad 1\le j\le CN,
```

where $`m,k,j`$ are integers. Use the same real lift of $`s`$ in both tests. The centers $`m/v`$ and $`k/(Qj)`$ are taken modulo one. For large $`N`$ each speed has at most one hit. Let $`C_\delta`$ count the distinct sparse centers hit, and let $`S_\delta`$ be the event of any grid hit.

**Probability theorem.** With no upper bound on either count,

```math
\boxed{\lim_{\delta\downarrow0}\limsup_{N\to\infty}
  \delta^{-2}\Pr(C_\delta\ge2,\ S_\delta)=0.} \tag{1}
```

More generally, for each fixed nonnegative $`f`$ on the nonnegative integers with $`f(0)=f(1)=0`$ and $`f(n)=o(n^2)`$, the same limit holds for $`\mathbb E[f(C_\delta)\mathbf1_{S_\delta}]`$ in place of the probability.

**Capped pair theorem.** There are two conventions for counting hits in $`W`$. In the raw count use every hit. In the winner count fix a containing list $`V\supseteq W`$ of positive integer speeds, possibly $`V=W`$. Count $`v`$ only if it is the least speed of $`V`$ having that center. Equivalently its [winner indicator](../progressions/README.md) is

```math
r_v(m)=\mathbf1\left\{\frac{v}{\gcd(m,v)}\nmid w
\text{ for every }w\in V\text{ with } w<v\right\}.
```

Choose one convention and write $`A_\delta`$ for the total number of hits it counts in $`W`$. For a fixed integer $`B\ge2`$ count ordered pairs of these hits at two distinct centers whenever **some grid hit is at a third distinct center**. Count each ordered pair once, however many grid rows work. Set this count to zero when $`A_\delta>B`$, and denote the result by $`Z_\delta`$. Then

```math
\boxed{\lim_{\delta\downarrow0}\limsup_{N\to\infty}
  \delta^{-2}\mathbb E Z_\delta=0.} \tag{2}
```

The common window defining $`A_\delta`$ contains both pair windows. Further restrictions on the pairs, including smaller windows or sublists, are allowed with this cap kept fixed. In the winner version retain the original assignment. For either convention we may let the grid center equal one of the sparse centers in (2), by the coincidence estimate below.

The results concern the grid $`Q,2Q,\ldots,\lfloor CN\rfloor Q`$ and sparse speeds on the stated scale. The argument gives no general estimate for translated or higher-rank progressions. The proof leaves open the uncapped quadratic expectation across all ranges. It does not establish independence or settle the Lonely Runner Conjecture.

## Proof index

The proof of (2) starts with three distinct centers. A pair of speeds gives a determinant and a translation parameter. For fixed determinant, a grid hit forces a short vector in a planar lattice.

1. [Pair geometry and the outer ranges](outer.md) proves (2) without a cap in three ranges of the pair parameters. For a single line in the lattice it estimates the chance that **any** multiple works. For small reduced height it replaces two residues by independent uniform lifts and controls the cost of this replacement.
2. [Random divisor logarithms](entropy.md) bounds the expected largest fraction of subset products in any interval of fixed ratio. This allows the interval to depend on the primes that occur.
3. [A sieve on nonzero rows](sieve.md) applies that estimate to divisors of a linear form in a rectangular box.
4. [The remaining range](middle.md) uses the cap to control common prime divisors and to bound two separate distributions, one for the sparse pair and one for a sparse speed and a grid row. It applies the sieve off a shortest lattice line and completes (2).

The rest of this page deals with coincident centers, proves (1) and records a consequence for [conditional pair estimates](../sparse-pairs/README.md).

## Shared centers

At each fixed $`\delta>0`$ the probability of any common hit center of $`W`$ and the grid is $`o_N(1)`$. We give the rank-one argument, including the needed [divisor estimate](../progressions/coincidence.md).

### Divisors in an interval of fixed ratio

For fixed $`A>1`$ the natural density of integers having a divisor in $`[X,AX]`$ tends to zero as $`X\to\infty`$. All divisibility tests in a fixed finite window are periodic, so this density is a probability. By the Chinese remainder theorem, the prime valuations are independent with $`\Pr(p^a\mid n)=p^{-a}`$, as seen by imposing any finite set of prime power conditions.

Fix small $`\xi>0`$ and enlarge the window to $`[X,X^{1+\xi}]`$ for large $`X`$. The mean logarithm of the part of $`n`$ on primes through $`X^b`$ is

```math
\sum_{p\le X^b}\frac{\log p}{p-1}\le b\log X+O(1)
```

by the elementary prime estimates proved in [Random divisor logarithms §1](entropy.md). Apply Markov's inequality at $`b=\xi^{1/10}`$ with threshold $`\log X`$, and at $`b=\xi`$ with threshold $`\xi^{9/10}\log X`$. Outside density $`O(\xi^{1/10})+o_X(1)`$ any eligible divisor must use a prime above $`X^{\xi^{1/10}}`$, and its part at primes through $`X^\xi`$ has logarithm at most $`\xi^{9/10}\log X`$. Discard repeated prime factors in $`I=(X^\xi,X^{1+\xi}]`$ at cost $`\sum_{p>X^\xi}p^{-2}=o_X(1)`$.

Let $`\mathcal D`$ be the set of primes in $`I`$ dividing $`n`$. Its size has mean $`\log(1/\xi)+O(1)`$ by the prime reciprocal sum and variance at most the mean. By Chebyshev we can require $`|\mathcal D|\le J=\lceil1.05\log(1/\xi)\rceil`$ with loss tending to zero as $`\xi\downarrow0`$ after $`X\to\infty`$. If an eligible divisor remains, there are $`p\in\mathcal D`$ above $`X^{\xi^{1/10}}`$ and a subset of $`\mathcal D\setminus\{p\}`$ whose sum $`b'`$ of logarithms divided by $`\log X`$ satisfies

```math
1-\xi^{9/10}\le b'+\frac{\log p}{\log X}\le1+\xi.
```

For each candidate $`p`$ its inclusion is independent of the set with $`p`$ removed. Bound the probability by summing $`1/p`$ times the probability of the subset condition with $`|\mathcal D\setminus\{p\}|\le J`$. Evaluate that sum by expectation over **one common draw** of $`\mathcal D`$. A draw with more than $`J+1`$ primes contributes zero. Otherwise allow all $`2^{J+1}`$ possible subsets as an upper bound. For each subset the sum of $`1/p`$ over the allowed normalized log interval is $`O(\xi^{8/10})+o_X(1)`$ uniformly, by the prime reciprocal sum since the interval has length at most $`2\xi^{9/10}`$ and lower endpoint at least $`\xi^{1/10}`$ after intersection. The result follows from $`1.05\log 2<0.8`$ by taking the two limits in order.

### Applying the divisor estimate

For each grid row the total length of its hit intervals is $`2K\delta/N`$, divided equally among $`k\bmod Qj`$. Discard $`j<\epsilon N`$ at cost $`O_{K,\delta}(\epsilon)`$. Also discard $`(k,j)>J`$ at cost $`O_{C,K,\delta}(1/J)`$, since the sum over rows of the fractions discarded is at most

```math
\sum_{d>J}\frac1d\left\lfloor\frac{CN}{d}\right\rfloor
  \ll_C N/J.
```

Write $`v/Q=z/R`$ in lowest terms. At a shared center choose representatives with $`m/v=k/(Qj)`$, so that $`Rjm=zk`$. With $`g'=(z,j)`$ this implies $`j/g'\mid k`$ and $`r=z/g'\mid m`$. Hence $`j/g'\le J`$, and

```math
r=\frac{v}{Qj}R\,\frac j{g'}\asymp_{c,C,\epsilon,J} R.
```

Since $`R\mid Q`$ we have $`r\mid v`$. For this $`v`$ the fraction of numerators $`m\bmod v`$ divisible by any such $`r`$ is at most the natural density for a fixed-ratio divisor window at scale $`R`$. Indeed the union over these $`r`$ is periodic modulo $`v`$. That density tends to zero as $`R\to\infty`$, while the total length of all sparse intervals is at most $`2K\delta`$.

For bounded $`R`$ all such labels belong to a bounded union of progressions $`(Q/R)\{1,\ldots,\lfloor CNR\rfloor\}`$ with $`R\mid Q`$. They cost $`o_N(1)`$ by sparsity. First take $`N\to\infty`$ with a fixed upper cutoff for this bounded range, then increase the cutoff, then let $`J\to\infty`$ and $`\epsilon\downarrow0`$. This proves the coincidence estimate. Under the cap it costs at most $`B^2`$ times this probability to allow a grid hit at either sparse center. Multiplying by $`\delta^{-2}`$ still gives zero in the inner limit of (2).

## Removing the cap for probabilities

Choose winners internally to $`W`$. Each sparse center hit has exactly one such winner, since the least label at that center has the largest interval there. Thus $`A_\delta=C_\delta`$. By (2) with shared centers allowed,

```math
\lim_{\delta\downarrow0}\limsup_N\delta^{-2}
\mathbb E\big[(C_\delta)_2\mathbf1_{\{C_\delta\le B\}}
\mathbf1_{S_\delta}\big]=0,
  \qquad (x)_2=x(x-1).
```

For any two speeds $`v,u`$, the joint raw probability at distinct centers is at most $`(2K\delta/N)^2`$. To see this, let $`L=\operatorname{lcm}(v,u)`$ and $`g=(v,u)`$. The displacements of the full two grids have spacing $`1/L`$ with multiplicity $`g`$ on the circle. On the line the overlap $`a(x)`$ of intervals of radii $`K\delta/(Nv)`$ and $`K\delta/(Nu)`$ at displacement $`x`$ is even and nonincreasing on the positive half-line. Summing over lifts of distinct displacements gives at most

```math
2g\sum_{i\ge1}a(i/L)\le gL\int_{\mathbb R}a(x)\,dx
  =vu\,\frac{2K\delta}{Nv}\frac{2K\delta}{Nu}.
```

Summation over the sparse labels gives $`\mathbb E(C_\delta)_2\le4K^2\delta^2`$. Therefore the upper limit in (1) is at most $`4K^2/(B(B-1))`$. Let $`B\to\infty`$. For the stated extension to $`f`$, bound $`f(n)/(n)_2`$ by a fixed constant for $`2\le n\le B`$ and use the tail bound

```math
\delta^{-2}\mathbb E[f(C_\delta)\mathbf1_{\{C_\delta>B\}}]
  \le 4K^2\sup_{n>B}\frac{f(n)}{(n)_2}.
```

The right side tends to zero. This step would require additional information for $`f(n)=(n)_2`$.

## Application to conditional pairs

In [Two sparse hits §§3–5](../sparse-pairs/pairs.md) consider a centered rank-one observation at the matching scale, with source lattice

```math
\left\{y=\left(\frac jN,N(Qjs-k)\right):j,k\in\mathbb Z\right\}.
```

Let $`E_{R,p}`$ be the event that this factor has a nonzero point with $`|Jy|\le R`$, for $`J=\operatorname{diag}(1,p)`$ and fixed $`R>0`$, as in [Superlattices §2](../sparse-pairs/escape.md). For large $`N`$ a nonzero vertical point is too long. Reversing signs if necessary gives $`1\le j\le RN`$ and $`|Qjs-k|\le R/(pN)`$.

Write $`\rho>0`$ for the **fixed** usability threshold called $`\delta`$ in Two sparse hits. There the weighted count $`Q_{p,N}`$ at the source uses ordered winner pairs in windows contained in $`[-K/p,K/p]`$ in scaled error, with a common count cap $`B`$ and each weight at most $`1/\rho`$. Under our hypotheses on $`W`$, apply (1) to the full list with width parameter $`\delta=1/p`$ and constants increased to $`\max(K,R)`$ and $`\max(C,R)`$. In the enlarged windows,

```math
Q_{p,N}\mathbf1_{E_{R,p}}
  \le \frac{B^2}{\rho}
\mathbf1_{\{C_{1/p}\ge2\}}\mathbf1_{S_{1/p}}.
```

The cap here is the one on the original source. The event on the right imposes no cap, so this comparison is uniform over the sublists chosen for each prime segment. Consequently

```math
\lim_{p\to\infty} p^2\limsup_N
\mathbb E[Q_{p,N}\mathbf1_{E_{R,p}}]=0.
```

The estimate also holds if the source is sampled over an integer number of periods, by periodicity of the event on the right. In an average with weights $`p/H`$ and $`H=\sum_{p\in\mathcal P}1/p\to\infty`$, the contribution vanishes even with a uniformly bounded test. Indeed the fixed initial primes cost $`O(1/H)`$ and the remaining terms are controlled by a reciprocal-weighted average of a sequence tending to zero. This removes the bounded incidence in that matching factor. Other factors and the equidistribution arguments in the conditional estimate require their separate hypotheses.

## Finite checks

Run [check.py](check.py) and [check_middle.py](check_middle.py) here with Python 3.10 or later and its standard library.

```sh
python3 -IB check.py
python3 -IB check_middle.py
```

The first script checks pair and lattice identities, relative residue projections, cancellation of sign tests over complete periods and recombination of the signed weights for small lattice boxes. The second checks winner orbits including caps with slower labels outside the sparse set, common centers, interval overlap, sieve weights, marked-prime removal, divisor windows of ratio two and binary rank and antichain bounds. They do not verify the limiting estimates or the Fourier argument.
