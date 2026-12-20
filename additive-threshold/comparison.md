# Shifts and the comparison

[Main results and proof index](README.md)

We prove Theorem 1 for $`\mu\ge b=2.694`$ and $`0.952\le\alpha\le1`$.

## 1. A full set of shifts

We need only a set of shifts $`Z`$ with

```math
|Z|=N^{1+o(1)},\qquad |\Omega-Z|\le N^{1+o(1)}. \tag{14}
```

This follows from the stated hypothesis on all fixed sums and differences. Write $`A=\Omega\cup(-\Omega)\cup\{0\}`$ and $`tA`$ for its additive $`t`$-fold sum. By the hypothesis we can take $`t=t_N\to\infty`$ sufficiently slowly with $`|tA|\le N^{1+o(1)}`$. Some $`i\in[1,t-1]`$ has $`|(i+1)A|\le N^{o(1)}|iA|`$ by multiplying the consecutive ratios. Enlarge $`iA`$ by taking its union over $`\max(1,\lceil N/|iA|\rceil)`$ translates modulo $`M`$. Choose the translates so the union has size $`N^{1+o(1)}`$. Indeed the expected pairwise overlap loss under independent translations is $`O(N^{2+o(1)}/M)=o(1)`$. This union supplies (14).

Use $`H=\Omega-Z`$ as row labels and $`Z`$ as columns, as in [the local steps](rows.md). Thus the incidences on any fixed number $`K`$ of distinct ordered rows with a common column number $`N^{1+K\alpha+o(1)}`$.

## 2. The primes

Use (13), starting at the smallest $`d_0`$ from $`5,6,7`$ with $`f_{d_0}\alpha<b`$. More explicitly, if $`f_5\alpha=b`$ start at 6 and if $`f_6\alpha=b`$ start at 7.

Write $`L=1+2\alpha-b`$ and $`n=d_0+4`$. At the step for $`d`$, prescribe a prime so that the cumulative auxiliary exponent including this prime equals

```math
\begin{cases}
  f_{d-1}\alpha-b+i\epsilon&d>4,\\
  L+i\epsilon&d=4,
\end{cases}
```

where $`i`$ counts the steps starting at one and $`\epsilon=10^{-5}`$. These increments are positive since $`L-(f_4\alpha-b)\ge3-f_4`$. The lower exponent $`x`$ before each step, using $`b`$ plus earlier cumulative exponents, satisfies $`f_d\alpha<x<3\alpha`$.

With the budgets of (13), the number of records is at most $`N^{S+o(1)}`$, with

```math
S=2L+\sum_{d=4}^{d_0-1}(f_d\alpha-b)+20\epsilon.
```

In particular

```math
S+(n+1)(1-\alpha)+2\epsilon<1. \tag{15}
```

Indeed the left side is affine in each of the three ranges, and the [endpoint check](check_sections.py) bounds it by $`0.997`$. Denote the full product of auxiliary primes by $`P`$, so $`[P]\ge L+\epsilon`$ using brackets for an exponent.

## 3. Two columns

After [fixing the positions and records](rows.md#4-reading-the-record), then forgetting the unused positions, there remain at least $`N^{1+n\alpha-o(1)}`$ incidences on the selected $`n`$ rows with one column. Group by the $`n-1`$ nonmissing labels and the record, with at most $`N^{n-1+S+o(1)}`$ groups. In a group let $`A`$ count columns and $`D`$ incidences, that is, pairs of column and missing label. The sum of $`A`$ over the groups is at most $`N^{1+(n-1)\alpha+o(1)}`$, since the nonmissing labels and the column specify the record.

Thus some group satisfies both

```math
D\ge N^{2-n(1-\alpha)-S-o(1)},\qquad D\ge A N^{\alpha-o(1)}.
```

Each failure costs a vanishing fraction of the total incidences if the two losses are taken to zero sufficiently slowly. At each missing label $`h`$ keep a most common residue of its entry difference from the reference modulo $`P`$. This retains a positive fraction by bounded recovery.

As in the [two-column count](../slope-translate/comparison.md#1-the-selected-group), Cauchy now gives $`D^2N^{-1-o(1)}`$ or more ordered pairs of columns with a common missing label, counting the label. Write $`C,C'`$ for the two entry denominators at this label. Remove those pairs with

```math
(C,C')>N^{2\alpha-1-\epsilon}.
```

For each occurrence in the first column there are only subpower many choices of this divisor of $`C`$, hence at most $`N^{1-\alpha+\epsilon+o(1)}`$ choices for $`C'`$. For fixed $`h`$, each denominator allows subpower many columns. The removal is negligible by the first lower bound on $`D`$ and (15), and removes equal columns.

Now fix two surviving columns $`z,z'`$. The rational difference of their entries in the common missing row has a fixed residue modulo $`MP`$. Indeed its residue modulo $`M`$ is $`z-z'`$, and modulo $`P`$ it equals the difference at the reference row. For $`G\le(C,C')<2G`$, the [rational spacing bound](../slope-translate/comparison.md#2-rational-spacing) gives at most

```math
N^{o(1)}(G+N^{4\alpha-\mu-[P]}/G)\le N^{2\alpha-1-\epsilon+o(1)}
```

common missing labels in this band. This uses $`\mu+[P]\ge1+2\alpha+\epsilon`$. Summing over dyadic bands and $`A^2`$ column pairs contradicts the Cauchy bound by the second lower bound on $`D`$. This proves Theorem 1.
