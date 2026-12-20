# Normalization and two remaining ranges

[Theorem 1](README.md#1-results) · [Two preimages](systems.md)

## 1. Fixed hypotheses first

Suppose the assertion fails for every $`\epsilon>0`$. Use a family of counterexamples, one sequence for each of a succession of positive $`\epsilon`$ tending to zero. Initially work with one such sequence and take $`\alpha=4/11+\epsilon`$ with $`\epsilon`$ sufficiently small. Given a failure fix $`[h]`$, the assignment exponent $`c_0`$ and a positive lower bound on $`[\ell]`$. Minimize $`[P]`$ among the violating sequences with these parameters, then minimize $`[\lambda]`$ there, where

```math
\lambda=P/\ell,\qquad R=K/\lambda^2.
```

This is the [diagonal minimization in Dense Completion](../dense-completion/entropy.md#1-two-minimal-exponents). Any fixed hypotheses here may depend on the member of the family.

Use exponents to base $`P`$ for the remainder of the proof. Write

```math
\nu=1/[P],\quad \beta=3-\nu,\quad
a=\nu[h],\quad k=2+a,\quad t=\nu[\lambda].
```

Thus $`K=P^{k+o(1)}`$ and $`\ell=P^{1-t+o(1)}`$. All new exponents refer to powers of $`P`$ on subsequences, retaining $`\lesssim`$ for subpower losses.

Take the [minimal graph of Prime Paths Setup §1](../prime-paths/setup.md#1-degree-and-prime-factors), with the following details of the parameters. For $`[P]\le1/3`$ and $`[h]>0`$ [Dense Completion Lemma 1](../dense-completion/README.md#1-a-graph-lemma) directly rules out the graph. In all other cases the steps in Setup §1 give

```math
t\le\max(0,\beta).
```

For clarity, if $`t>\max(0,\beta)`$ then $`KP/(\lambda Y)=P^{\beta-t+o(1)}`$ saves a power. Compression at a common divisor preserves (1) by [the assignment comparison](../dense-completion/assignments.md#2-compression). As in [Dense Completion Entropy §§2–3](../dense-completion/entropy.md#2-products-at-most-rows), the completion estimate at the two minima implies that a typical pair of labels at a row lies in a product cell with $`\asymp_*P\lambda`$ projected incidences. Conditional entropy forces $`t=0`$. These steps after the minima need only $`K/Y=P^2/N`$ saving a power and the strict comparison just given. They do not require $`[h]>0`$.

The exclusion of small factors in Setup §1 also applies. It uses $`P^{1.2}K/X`$ saving a power, valid since $`\nu\ge1/\alpha>2.6`$, and the application at a first factor $`D`$ with $`0<\log_P D\le .6`$ in limiting exponents has $`h'=K/D^2`$ of positive exponent even at $`a=0`$. Thus we may take all labels $`p`$ to have a prime factor $`p^\sharp`$ with $`p/p^\sharp\lesssim1`$.

Pass further to prime labels. Keep a single common cofactor $`d=p/p^\sharp`$ on $`\gtrsim K\ell`$ edges, retaining $`\gtrsim K`$ rows with $`\gtrsim\ell`$ labels. Replace $`x`$ by $`d x\bmod1`$ and each label by $`p/d`$. Retain a spaced subset at scale $`1/X`$, at subpower cost by $`d\lesssim1`$ and the old spacing. The assignment hypothesis persists since an arc family at $`(e,U)`$ pulls back to a subfamily of the arcs at $`(d e,U)`$ and $`d\lesssim1`$. This step is after the uses of minimality. The label scale remains $`P`$ up to subpowers.

By [centered projection (2)](../dense-completion/completion.md#1-a-centered-estimate) the squared counts of rows per label and bin sum to $`\lesssim KP`$, using $`K P/X=P^2/N`$. Thus we may cap each fixed label and bin at $`\lesssim\lambda`$ edges by discarding excessively large counts as in Prime Paths Setup §1. We now have $`\asymp_*K`$ rows, with $`\asymp_*\ell`$ labels each, and bins of degree $`\lesssim P\lambda`$.

## 2. Pairs and classes

Let $`x,y`$ denote a row and a bin center in $`[0,1)`$ and write

```math
r x-y=I+O(P^{o(1)}/Y)
```

at an edge to $`y`$ with label $`r`$, with $`I`$ an integer. At $`y`$ the class of a rational $`f`$ of height at most $`P^{1000}`$ consists of the edges with

```math
f\equiv-I\pmod r, \tag{2}
```

requiring a unit denominator. Here height uses the absolute numerator and positive denominator in lowest terms. Each class has $`\lesssim1`$ edges per label by the branch and row spacing. Two distinct classes share $`\lesssim1`$ edges by a nonzero cross determinant.

Choose $`\gtrsim K\ell^2=R P^2`$ pairs of labels at rows by [Prime Paths Setup §2](../prime-paths/setup.md#2-the-pairs-to-be-used). Each pair has two distinct primes and one designated first edge. For $`t=0`$ take all such pairs. For $`t>0`$ take a family $`\Omega`$ such that for fixed first bin, fixed second label and any class (2), fewer than

```math
P^{1-\xi} \tag{3}
```

pairs have their first edge in this class, with some fixed $`\xi>0`$. The construction uses only the two intersection bounds, the degrees and the number of rows. In particular for $`t\ge.05`$ and $`k\le3.1`$ take the same $`\xi=10^{-5}`$ throughout. In the cited calculation 100 independent labels suffice since $`2\xi<1-t`$ and $`k+100^2\xi<100t`$ in our range.

## 3. The comparison for four edges

Project pairs to coarse bins $`z`$ of width comparable to $`P/Y`$ by the product of the labels applied to the row. Write $`m_{r,z}`$ for the number of original bins $`b`$ with $`\|r b-z\|\lesssim P/Y`$, using enough common slack for the incidence equations, and $`A_z=\sum_r m_{r,z}`$ over all integer labels in the common range. Use [Prime Paths Bins](../prime-paths/bins.md) to select a dyadic band $`A_z\asymp_* P^{1+\sigma}`$ accounting for $`\gtrsim RP^2`$ pairs. Put

```math
\zeta=(\beta-2t)_+,\qquad
\rho_0=\max(\zeta,\sigma),\qquad
\delta=\begin{cases}\rho_0&\text{if }\sigma>\zeta,\\
  0&\text{otherwise.}\end{cases}
```

Thus either $`\rho_0=\delta\le t`$, or $`\rho_0=\zeta,\delta=0`$. At the chosen pairs each of the two counts $`m_{r,z}`$ for the two labels is $`\lesssim P^{\rho_0}`$ after pruning.

We use [Branch Parity Paths §§2–3](../branch-parity/paths.md#2-counts-at-fixed-endpoints) with $`n=4`$ starting at this graph with $`\Omega`$. There $`T=t`$ and the path parameter called $`k`$ there is 2. The pair count, branch bounds and all degree hypotheses hold by the construction above for $`t,\rho_0<1/3`$.

In the notation of [its two margin inequalities](../branch-parity/margins.md#1-inequalities-at-the-two-ends) these give, with $`\theta\in[\delta,\rho_0]`$ and $`w=\min(t,\rho_0)`$,

```math
\begin{aligned}
  2u-g &\ge 1-4(t+\rho_0)-2w+2\theta+6\delta,\\
  m-2(g-u)&\ge2-a-2t-3\rho_0-2w+2\theta+5\delta.
\end{aligned} \tag{4}
```

The right sides cannot both be positive. Otherwise that determinant argument applies, then [the assignments](../branch-parity/assign.md) contradict (3) or, for $`t=0`$, (1). The height cutoff here exceeds the required $`P^{200}`$. This uses the proof with the displayed margins, without invoking the final statement outside its parameter range.

In particular $`\beta>0`$. For $`\beta\le0`$ only $`a=0`$ remains, and $`t=\rho_0=0`$ makes both inequalities strict. Also $`\beta\ge1/4`$. Indeed for $`0<\beta<1/4`$ we have $`a\le3\alpha<1.11`$, and [the same comparisons](../branch-parity/margins.md#1-inequalities-at-the-two-ends) give lower bounds $`1-4\beta`$ and $`2-a-3\beta`$ in (4).

## 4. Order of limits

As $`\epsilon`$ tends to zero in the outer family, $`\beta\to1/4`$ and $`\limsup k\le3`$. Thus for all sufficiently late members

```math
1/4\le\beta\le .251,\qquad 2\le k\le 3.01,\qquad 0\le t\le\beta.
\tag{5}
```

One remaining case is $`t\le .05`$. We [exclude this case](dense.md) within each sequence satisfying (5), so retain the fixed power $`c_0`$ in (1) there. In this case take the first label $`r`$, second $`q`$, with first bin $`y`$, second bin $`b`$.

For $`t>.05`$, pass to an outer limit of the parameters. The second lower bound in (4) stays positive by (5). If $`\delta=\rho_0`$ the first one is at least $`1-4t+2\rho_0`$. If $`\delta=0`$ and $`\rho_0>0`$ it is at least $`1-4\beta+2t`$. For $`\delta=\rho_0=0`$ use $`1-4t`$. Consequently in the outer limit we must have

```math
t=\beta=1/4,\qquad
\sigma=\rho_0=0,\qquad 2\le k\le3. \tag{6}
```

Take one sufficiently late instance of each such member, so all indicated exponents converge and all uniform subpower losses stay subpower. This gives a single sequence satisfying (6) and the chosen-band hypotheses, with (3) for the fixed $`\xi=10^{-5}`$. We do not need (1) after this diagonal. For this case take the first label $`q`$, second $`r`$, with first bin $`b`$, second bin $`y`$. We use [unrestricted choices of the second multiplier](mixed.md) as well.

Both cases will use [the same lift](systems.md).
