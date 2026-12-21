# Three short coefficients and a common grid

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Three lists of integers admit many short relations. In the first list every integer has a known divisor $`Q_1`$, and similarly in the other two. We consider divisors on the scale of the coefficient bound, with small common factors between roles. We prove that many of the relations come from a single arithmetic grid after removing the three given divisors.

## 1. Main result

Let $`N\to\infty`$, fix $`0<\alpha\le1`$ and put $`H=N^\alpha`$. Suppose the three integers $`Q_i`$ are positive, of size $`H N^{o(1)}`$, with pairwise gcds $`N^{o(1)}`$. For $`i=1,2,3`$ take a list $`\mathcal L_i`$ of at most $`N^{1+o(1)}`$ distinct positive integers at most $`N^C`$ for fixed $`C`$. Consider triples $`(n_1,n_2,n_3)`$ from these lists carrying a chosen relation

```math
Q_1 a_1 n_1+Q_2 a_2 n_2+Q_3 a_3 n_3=0
```

with nonzero integers $`a_i`$ satisfying

```math
|a_i|\le H N^{o(1)},\qquad
\gcd(a_i n_i,Q_j)=N^{o(1)}\quad(i\ne j).
```

Count each triple of entries once, regardless of the number of possible relations.

**Theorem.** If there are at least $`N^{2+\alpha-o(1)}`$ such triples, some positive integer $`d`$ has the following property. At least $`N^{2+\alpha-o(1)}`$ of the triples obey

```math
\boxed{\quad n_i\in d[1,N^{1+o(1)}]\qquad(i=1,2,3).\quad}
```

Here $`d[1,X]`$ means the positive multiples of $`d`$ with quotient at most $`X`$.
 Each list contributes $`N^{1-o(1)}`$ entries on this grid. The triple count in the hypothesis is maximal up to subpower factors, by the count at fixed pairs in [the proof](common.md#1-one-list-at-a-time).

Equivalently, fix $`C`$, $`\alpha_0>0`$ and $`\epsilon>0`$. There exists $`\eta>0`$ such that for every sufficiently large $`N`$ and $`N^{\alpha_0}\le H\le N`$ one may impose

```math
\begin{aligned}
  &H N^{-\eta}\le Q_i\le H N^\eta,\qquad
    \gcd(Q_i,Q_j)\le N^\eta\quad(i\ne j),\\
  &|\mathcal L_i|\le N^{1+\eta},\qquad
    0<|a_i|\le HN^\eta,\qquad
    \gcd(a_i n_i,Q_j)\le N^\eta\quad(i\ne j)
\end{aligned}
```

with the same height bound on entries. From at least $`N^{2-\eta}H`$ triples the conclusion then gives at least $`N^{2-\epsilon}H`$ triples on $`d[1,N^{1+\epsilon}]`$. Indeed a sequence of violations as $`\eta`$ tends to zero has a subsequence on which $`\log_N H`$ tends to a fixed $`\alpha\in[\alpha_0,1]`$, contradicting the theorem. All asymptotic hypotheses in this article are uniform within the families at a given $`N`$.

### Application and sharpness

In [the weighted short-relation setting](common.md#3-consequence-for-the-weighted-reduction), suppose that after dividing each triple by its gcd the remaining entries have respective divisors of the coefficient size, selected from subpower lists. Total weight of exponent two then forces the maximum normalized entry to have exponent $`1+\alpha`$ on any such family with a uniform limiting exponent.

[The examples](examples.md) attain this exponent at every $`\alpha`$ with total weight $`\gg N^2`$. They also give $`\gg N^{2+\alpha}`$ disjoint intervals of times, of total measure bounded below. On each interval precisely the three indicated speeds from the union of the lists have distance to the nearest integer smaller than $`\rho/N`$, for any prescribed $`0<\rho\le1`$. These examples concern triple events and make no assertion of almost coverage. The theorem leaves open the general case of smaller divisors and the Lonely Runner conjecture.

## 2. Structure of the proof

The hard step is to obtain a grid in just one of the lists. We reduce this to a statement on multiplying a label $`n`$ by a short positive integer $`h`$. Write $`T=N/H`$, and let $`q,r=H N^{o(1)}`$ be coprime positive integers. Suppose there are $`N H N^{-o(1)}`$ pairs satisfying

```math
M n h=F(nh\bmod q)+G(nh\bmod r)+q r u,\qquad
u\in U, \tag{1}
```

where $`M`$ is a nonzero integer constant across pairs, $`F,G`$ are integer functions, $`h=H N^{o(1)}`$, $`\gcd(nh,qr)=1`$, and $`n`$ ranges over at most $`N^{1+o(1)}`$ positive integers of polynomial height. Assume $`|U+U|,|U-U|\le T N^{o(1)}`$. We prove that $`N^{1-o(1)}`$ of these $`n`$ lie on a grid $`d[1,N^{1+o(1)}]`$.

* [Residue triangles](cells.md) derive (1) from the original relations. Three matched residues have joint entropy as large as possible to first order. A graph argument then gives functions of the two residues and one common error set. The chapter also proves a simultaneous shift estimate.
* At $`\alpha=1`$ the error set can be reduced to a singleton and absorbed into $`F`$. [Paths of residue comparisons](paths.md) turn repeated affine maps into short linear constraints on the labels. [A Fourier estimate](twist.md) then gives many equal sums of graph points. This forces many labels to have small pairwise ratios in lowest terms.
* For $`\alpha<1`$ we place the errors in a translate of $`M L[-T N^{o(1)},T N^{o(1)}]`$ for one positive integer $`L`$ after restriction. For $`\alpha>1/3`$ [the four-determinant argument](compress.md) uses pairs of labels with exchanged multipliers. For $`\alpha<1/2`$ [a counting argument](small.md) uses the lattice of relations in one residue class. The ranges overlap.
* [Paths with interval errors](wide.md) compare both the sizes and the divisibility of differences of the two residue functions, giving the grid throughout $`0<\alpha<1`$.
* [The main proof](common.md) applies these conclusions successively to the three lists and compares the resulting divisors. The [elementary estimates](tools.md) include the incidence, sumset and counting inputs.

## 3. Finite checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_paths.py
python3 -IB check_twist.py
python3 -IB check_hits.py
```

The checks test lattice minors and four-point identities, twisted affine products and multiplicities over composite moduli, and an explicit example with 250 isolated triple intervals. They supplement the asymptotic arguments.
