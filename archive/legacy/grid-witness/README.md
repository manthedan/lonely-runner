# Conditional sparse pair counts for ordinary progressions of arbitrary size

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Two hits at different rational centers typically cost two powers of the width of a small window. We prove that an additional hit from a grid of multiples costs a factor tending to zero, provided the first two speeds come from a set sparse in ordinary arithmetic progressions. The grid step and all the speeds may grow arbitrarily fast. We deduce that the first two factorial moments of the winning count stay unchanged after conditioning on the lattice observations of any number of ordinary progressions, including arbitrary offsets.

## 1. A grid witness

Let $`N\to\infty`$ and $`W=W_N`$ be a set of at most $`N`$ positive integers. Assume that for every fixed $`C>0`$,

```math
\sup_{P}|W\cap P|=o_C(N), \tag{1}
```

where $`P`$ ranges over arithmetic progressions of at most $`CN`$ terms with arbitrary integer starting point and positive integer step. Let $`g=g_N`$ be any positive integer. Fix constants $`K,C>0`$.

At uniform time $`t`$ modulo one, a sparse hit at speed $`v\in W`$ and a grid hit at row $`j`$ mean respectively

```math
|vt-m|\le K/(qN),\qquad |gjt-n|\le K/(qN),\quad 1\le j\le CN,
```

where $`m,n,j`$ are integers and $`q\ge1`$ is real. The centers are $`m/v`$ and $`n/(gj)`$ modulo one. Write $`A_q`$ for the number of distinct sparse centers hit and $`S_q`$ for the event of any grid hit.

**Theorem 1.** We have

```math
\lim_{q\to\infty}\limsup_N q^2\Pr(A_q\ge2,\ S_q)=0. \tag{2}
```

Consequently the same limit holds for $`q^2\mathbb E[f(A_q)1_{S_q}]`$ for every fixed nonnegative function with $`f(0)=f(1)=0`$ and $`f(a)=o(a^2)`$. In particular any count of ordered pairs at different sparse centers subject to a fixed cap on the total number of counted hits satisfies the analogous estimate.

The grid center may coincide with either sparse center. This extends [Two sparse hits and a centered grid](../grid-pairs/README.md) by removing the bounds $`c g N\le v\le C g N`$. In the proof, a large common factor of two sparse speeds can hinder the two-dimensional sieve. Averaging over the common lifts shows that the only costly grid witness must have an index divisible by almost the entire extra common factor. This reduces the size of the sieve region. The new row estimate also covers coefficients with arbitrarily many small prime factors.

## 2. Conditional second moments

In $`W`$, or in a prescribed containing list, elect the least speed at each rational center. Keep that election under all choices of sublists and intervals. Denote by $`\omega_v`$ the fraction of numerators modulo $`v`$ elected at $`v`$. At each $`v\in W`$ take two possibly empty intervals $`I_v,J_v\subset[-K,K]`$, allowed to vary with $`N`$ and $`v`$. Let $`X_I`$ count the elected hits with $`N(vt-m)\in I_v`$. Let $`Y_{I,J}`$ count ordered pairs of elected hits at different centers for the two interval families in order. Write

```math
\mu_I=N^{-1}\sum_{v\in W}\omega_v|I_v|,
  \qquad \mu_J=N^{-1}\sum_{v\in W}\omega_v|J_v|.
```

Use time modulo $`N!`$ for all fixed congruence levels. Observe any finite or countable collection of lattices

```math
L_i(t)=\{(j/N,N(g_i jt-n)):\ j,n\in\mathbb Z\}
```

with their full basis data at all fixed principal levels as in [Progressions, Bases](../progressions/bases.md#observations), using columns indexed by $`(j,-n)`$. Here $`g_i=g_{i,N}`$ are positive integers. For any two different indices require the height of the reduced ratio $`g_i/g_{i'}`$ to tend to infinity. These are precisely the pairwise noncomparable centered grids on every subsequence. Allow each factor a finite column of integral offsets $`h_i`$, observing the extended lattice

```math
\{(j/N,N((g_i j+h_i^\top k)t-n),k):\ j,n\in\mathbb Z,\ k\in\mathbb Z^{r_i}\}
```

with the same level convention. Require that on each fixed bounded range of $`j/N,k`$ eventually the only zero of $`g_i j+h_i^\top k`$ is at $`(j,k)=0`$. Write $`Z_N`$ for the observations and $`Z`$ for their joint Haar limit.

**Theorem 2.** Under (1), for any bounded continuous test $`F`$ on finitely many factors and levels,

```math
\begin{aligned}
  \mathbb E[X_I F(Z_N)]&=\mu_I\,\mathbb E F(Z_N)+o(1),\\
  \mathbb E[Y_{I,J} F(Z_N)]&=\mu_I\mu_J\,\mathbb E F(Z_N)+o(1).
\end{aligned} \tag{3}
```

The counts in (3) are uniformly integrable. In any joint weak limit along which the means converge, the conditional expectations given $`Z`$ are $`\lim\mu_I,\lim\mu_I\mu_J`$. In particular the conditional mean and variance of $`X_I`$ are both $`\lim\mu_I`$.

For these observations this removes both height conditions in [Conditional second moments](../joint-moments/README.md), and sparsity need only hold for progressions of rank one. It does not give the conditional law of $`X_I`$, or an estimate for conditioning on arbitrary marks selected on the grids. Lattices with two or more horizontal dimensions remain outside this argument. Neither theorem assumes almost coverage or proves the exact Lonely Runner conjecture.

## 3. A bound without the cap

Let $`P_N`$ be any arithmetic progression of at most $`C N`$ terms and positive integer step. Write $`S_q(P_N)`$ for a hit from any of its nonzero terms, with either sign, at the radius of Theorem 1. Then for every fixed $`q\ge1`$ we have

```math
\limsup_N\mathbb E\left[(A_q)_2 1_{S_q(P_N)}\right]
  \le 8 C K^3/q^3. \tag{4}
```

This includes $`S_q`$ of Theorem 1. More precisely, the expectation in (4) is the product of the two means up to $`o_N(1)`$.

Indeed use Theorem 2 with the internal election in $`W`$ and both intervals $`[-K/q,K/q]`$. Take any subsequence, writing the progression as $`a+g j`$ with $`j`$ in an initial interval of nonnegative integers. Pass to further subsequences with its length divided by $`N`$ converging. If the pair $`g,a`$ satisfies the absence of bounded relations, observe the grid with one offset $`a`$, using layer one. Otherwise on a subsequence $`a/g=r/s`$ is reduced with bounded positive denominator $`s`$ and $`|r|=O(N)`$. Use the linear grid of step $`g/s`$ on the indices $`r+s j`$, omitting zero. We may fix $`s`$, the residue of $`r`$ modulo $`s`$ and the limit of $`r/N`$. Thus this is a bounded horizontal range with a single congruence restriction at a fixed level. In either case the event is read off the observation by testing a bounded window whose endpoints converge. All boundaries are Haar null for the points involved, by Siegel's formula or uniform translation. One may use fixed larger and smaller windows and let the enlargement tend to zero. Uniform integrability gives the product assertion by (3), and the bound follows from $`\mathbb E(A_q)_2\le4K^2/q^2`$ and $`\Pr(S_q(P_N))\le2 C K/q`$.

This proof first uses the probability estimate (2) for centered grids. The stronger expectation bound (4) is a consequence of the conditional result, and does not enter its proof.

## 4. Proof index

1. [Averaging common lifts](lifts.md) bounds the contribution from all but one direction of primitive grid points and restricts the exceptional row.
2. [Prime factors at an adjustable scale](regular.md) gives two marginal estimates for typical integers, and a concentration sum for an arbitrary subset of the prime bins of [Random divisor logarithms](../grid-pairs/entropy.md).
3. [Divisors on nonzero rows](sieve.md) bounds the mean number of eligible divisors in a fixed-ratio interval for a primitive linear form on a rectangle of arbitrary shape.
4. [Pair geometry at arbitrary scales](pairs.md) proves Theorem 1 by applying the sieve off a single line. It controls that line by the common-translation calculation of [Pair geometry, §2](../grid-pairs/outer.md#2-directions-and-random-divisors).
5. [Passing to the conditional moments](conditional.md) deduces Theorem 2 without offsets using prime averages and the uniform integrability of distinct returns.
6. [Affine offsets](affine.md) extends the result to all stated observations by the affine part of the [witness argument](../cusp-pairs/README.md).
## 5. Exact checks

Run the [lift checks](check_lifts.py), [sieve checks](check_sieve.py) and [affine checks](check_affine.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_affine.py
python3 -IB check_lifts.py
python3 -IB check_sieve.py
```

The checks cover 112,581 affine shear samples, 88,209 competing primitive columns, 93,665 incidence residues and 16,464 translated progressions. They test 56,439 coprimality counts, 586,296 common lifts, 30,999 shortest multiples on 4,000 primitive directions, 26,568 scale comparisons, 896 missing-prime comparisons, 4,662 residue rows, 32,768 short-coordinate cutoffs and 660 Bonferroni bounds. The cutoff tests use enlarged prime ranges to exercise the reductions on small integers. The arguments for the limiting estimates are separate from the checks.

OpenAI Codex and collaborating AI agents developed this argument and the checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
