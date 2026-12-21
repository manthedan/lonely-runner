# A positive fraction of the speeds in grids of near-linear length

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Take at most $`N`$ distinct positive integer speeds with reduced maximum at most $`N^{4/3+o(1)}`$. Suppose the probability that some runner is within $`1/N`$ of the starting point tends to one at uniform time. We prove that an absolute positive fraction of the budget $`N`$ lies in a union of $`N^{o(1)}`$ grids of length $`N^{1+o(1)}`$. The conclusion follows from a version of [the single grid bound](../near-linear-grid/README.md) with a uniform constant in the hypothesis on avoidance probability.

## 1. Statements

Use the notation of [Grids](../near-linear-grid/README.md), in particular $`M(V)=\max V/\gcd V`$ and $`p_N(V)=\Pr_t(\|vt\|>1/N\text{ for all }v\in V)`$. Here $`V`$ is a nonempty list of at most $`N`$ distinct positive integers and time is uniform modulo one. A grid $`g[1,L]`$ consists of all positive multiples $`jg`$ with $`j\le L`$, for a positive integer $`g`$.

**Theorem.** There is an absolute $`c>0`$ such that for every $`\kappa>0`$ there exist $`\xi>0`$ and $`N_0`$ with

```math
N\ge N_0,\quad M(V)\le N^{4/3+\xi},\quad p_N(V)<c
  \quad\Longrightarrow\quad
|V\cap g[1,N^{1+\kappa}]|\ge N^{1-\kappa}
  \quad\text{for some }g.
```

**Uniform deletion.** With the same $`\xi,N_0`$, the stronger assumption $`p_N(V)<c/2`$ implies this conclusion on *every* sublist after removing at most $`\delta N`$ speeds, where $`\delta=c/4`$ is independent of $`\kappa`$. Indeed each removal increases $`p_N`$ by at most $`2/N`$ and does not increase the reduced maximum. We can take $`c<1/2`$, in which case $`p_N(V)<c/2`$ already implies $`|V|>\delta N`$ by the union bound.

**Union of grids.** Along every sequence with $`N\to\infty`$, $`M(V)\le N^{4/3+o(1)}`$ and $`p_N(V)\to0`$, a union of $`N^{o(1)}`$ grids of lengths $`N^{1+o(1)}`$ contains at least $`\delta N`$ speeds. Each grid may be chosen to contribute $`N^{1-o(1)}`$ new speeds. Indeed choose $`\kappa\downarrow0`$ sufficiently slowly and repeatedly take the entire intersection of one such grid with the remaining speeds, stopping when more than $`\delta N`$ have been taken. At most $`N^\kappa`$ steps are possible.

One can insist that each new speed wins at least a fixed positive fraction of its centers in the original election, in which the least speed wins each rational center. Indeed for the winning fractions $`\omega_v`$, deleting any set T increases avoidance by at most

```math
\frac2N\sum_{v\in T}\omega_v,
```

since a hit at a center implies a hit by its winner there. First delete all $`v`$ with $`\omega_v<c/16`$, leaving avoidance below $`c/2`$ eventually. Apply the preceding argument to the remaining list. Thus the union can carry at least $`c\delta/8`$ total winning length in the original election.

This allows a vanishing proportion in each individual grid. The only parameter made uniform over $`\kappa`$ here is c. The exponent gain $`\xi`$ need not stay bounded below.

## 2. A finite version of the triple estimates

We specify the change of quantifiers carefully. Write **grid exclusion at $`\kappa`$** for absence of the displayed conclusion, with the reference N unchanged for sublists. Fix an integer $`C\ge2`$. In applications C can be arbitrarily large but remains fixed in the limit. For $`0<\kappa<.01`$, $`J\ge1`$ and $`\xi>0`$ use the following finite data.

* All labels tested for hits are distinct positive integers within each list, of size at most $`N^{4/3+\xi}`$. The list W has at most $`CN`$ entries, grid exclusion at $`\kappa`$ and additive energy $`E_+(W)\le N^3/J`$. Use any sublists in the two winning roles with elections as in [Aggregation §1](../near-linear-grid/aggregation.md#1-statements), keeping all winning masks from the chosen containing election.
* Fix any $`1\le k\le C`$ and $`1/C\le q\le C`$. Let $`X_q`$ be the corresponding winning count in W at radius $`1/(qN)`$, $`w=2|W|/N`$, $`m=\mathbb E X_1`$, and put

```math
F_k(x)=(x)_2\min((x-2)_+,k),\qquad
U(m,w)=w^3-6(m-1)_+(w-m).
```

* For a third observed role take a box of indices in fixed dimension $`1\le d\le C`$, with

```math
v(j)=v_0+\sum b_i j_i,\qquad
|j_i|\le L_i,\quad
N/C\le\prod_i L_i\le CN,\quad \min_i L_i\ge J.
```

Use integer coefficients, $`\max(|v_0|,\max_i|b_i|L_i)\le N^{4/3+\xi}`$. Assume that a relation

```math
\sum b_i j_i + k' v_0=0,\qquad
|j_i|\le J L_i,\quad |k'|\le J,
```

requires $`j=0`$ and $`k'=0`$, omitting $`k'`$ and requiring just $`j=0`$ when $`v_0=0`$. Write P for the full positive labels in the box. The observed role is a selection $`S\subseteq P`$ with grid exclusion at $`\kappa`$, P itself, or $`P\setminus S`$.
* In the mixed estimate the interval for scaled error $`N(vt-n)`$ in each role lies inside $`[-C,C]`$. The interval can vary freely with the label, except for a common interval in the third role when it is P or $`P\setminus S`$. Use the pair-capped scores and means $`m_i`$ of [Aggregation (3)](../near-linear-grid/aggregation.md#1-statements) on the two winning roles and this raw observed role, with cap at most C and each score in $`[0,1]`$. Write Z for their sum at time t.

**Proposition.** For every $`\varepsilon>0`$ there is a J depending only on $`C,\varepsilon`$ such that for each fixed $`0<\kappa<.01`$ there exist $`\xi>0`$ and $`N_0`$ for which all such data with $`N\ge N_0`$ satisfy

```math
\mathbb E F_k(X_q)\le w^3/q^3+\varepsilon,\tag{1}
```

```math
\mathbb E F_k(X_1)\le U(m,w)+\varepsilon,\tag{2}
```

```math
\mathbb E Z \le m_1m_2m_3+\varepsilon.\tag{3}
```

For (2) take $`|W|\le N`$, $`k\ge8`$ and the election within W.

The proof of this proposition is the main task. We use two successive limits, first within a row of fixed grid exponent and then along selected entries, one from each row. In [the exterior argument](exterior.md) the dependence of the analytic estimates on $`\kappa`$ is harmless. We separate off the hits on small central relations, which will be treated later. In [the planar argument](planes.md) we separate the arithmetic calculation at fixed $`\kappa`$ from the limiting laws for a sparse list. These are combined in [the aggregation](aggregate.md).

## 3. Deduction of the theorem

If the theorem fails, for each positive integer n choose an exponent $`0<\kappa_n<.01`$ at which the conclusion fails for $`c=1/n`$ no matter how small $`\xi`$ and how large $`N_0`$. Use §2 at $`\kappa_n/2`$ for all integers $`C\le n`$ and tolerances $`1/i`$, $`i\le n`$. There are finitely many corresponding bounds on $`\xi`$ and $`N_0`$. We may therefore choose a counterexample with $`\xi\le1/n`$, $`N\ge n`$ satisfying all these requirements, and take N larger still as needed below. After dividing through by the gcd it has

```math
\max V\le N^{4/3+o(1)},\quad p_N(V)\to0,\quad
V\text{ has grid exclusion at }\kappa_n.
```

More precisely take $`\xi`$ at most half every upper exponent furnished by §2 at this n, and N large enough to absorb a factor n in the resulting height margins. Also require $`N^{\kappa_n/100}\ge n`$ and

```math
\max_{v\le N^3}\tau(v)^n\le N^{\kappa_n/100} \tag{4}
```

with $`\tau`$ the divisor function, possible for each n separately.

On this sequence all fixed sublists and finite unions of fixed positive integral dilates inherit grid exclusion at $`\kappa_n/2`$. Indeed $`dv\in g[1,L]`$ implies $`v\in(g/(g,d))[1,L]`$, and a union of boundedly many sets of fewer than $`N^{1-\kappa_n}`$ labels has fewer than $`N^{1-\kappa_n/2}`$ labels eventually. All these lists have negligible proportions of pairs with either reduced entry $`\le N^{1+\kappa_n/4}`$. Fix the opposite label and sum the grid bound over its divisors using (4). Thus the reduced pair heights divided by N tend to infinity in measure. The same deletion and the residue calculations of [Conditioning §1](../centered-rank-two/conditioning.md#1-inputs-to-the-prime-argument) give the marked pair formula there. Indeed the error on the remaining pairs gains $`N^{-\kappa_n/4}`$ with at most a fixed power of the divisor bound and fixed constants, tending to zero by (4). The omitted pairs at distinct centers cost $`o(1)`$ by the elementary bound. Every grid of length $`O(N)`$ meets these lists in $`o(N)`$ labels as well.

For any sparse sublist W arising on this sequence with its permitted election and fixed dilates, the conclusions of Aggregation hold in the needed form. Indeed on each such sequence $`E_+(W)/N^3\to0`$, including for the fixed unions by the Fourier triangle inequality. Thus for each fixed tolerance and C the energy test of §2 holds eventually. The values of J in that test are independent of $`\kappa_n`$. Take $`n\to\infty`$ before sending the tolerance to zero.

Here are the window details for (3). Use a reduced basis for each fixed presentation and one fixed layer. Each fixed observation window is contained in an index box as in §2 with $`\prod L_i\asymp N`$, $`\min L_i\to\infty`$. The bounds excluding relations there hold for every fixed J eventually by the presentation hypotheses, using the chosen offset layer if nonzero. The speed bound including the coefficients multiplied by their lengths follows with a fixed factor times $`\max V`$ by [the slab argument](../centered-rank-two/README.md#2-reduction-and-observations). The same subsequence proof works for fixed mergers, projections and dilations. These fixed factors are absorbed by our choice of exponents. For a narrow observed hit it suffices to take a full bounding box at each sign, increasing the constant in the estimate of order $`q^{-3}`$ for a fixed window. To prove the product identity with an arbitrary selected structural part by complementation, use that same full box for the selection and its complement. Such boxes have the required null-boundary limits by convergence and invertibility of the unit-column matrices in a reduced basis after extraction. Thus (3) as stated suffices.

We may now run [Grids §§2–3](../near-linear-grid/README.md#2-conditional-moments-under-grid-exclusion) on this sequence. Every use of the fixed grid exponent there is through (1)–(3), the marked pair formula and large reduced pair heights, or the exclusion of a positive fraction in grids of length $`O(N)`$. The selected structural sets are sublists, and the linear layer of dimension one is still excluded. All these inputs hold also on the minimal prefix and after further subsequences. Consequently the conditional moments, the sparse mean and cubic bounds, the six-count laws and the return-pair contradiction follow as there. This proves the theorem subject to the proposition.

## 4. Finite checks

The [checker](check.py) uses Python 3.10 or later with assertions enabled.

```sh
python3 -IB check.py
```

It checks the change of hit probability under 5,120 individual deletions, compares greedy grid removals with unrestricted removals on 18,110 families, and bounds the change of election in 26,244 examples. A final test compares the cubic corrections in 8,008 triples of parts. These are finite checks of the stated identities and inequalities. The proof also uses the [earlier certificates](../near-linear-grid/README.md#4-finite-checks).
