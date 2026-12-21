# Recovering the missing row

[Main results and proof index](README.md)

The [local assertion](support.md#1-local-assertion) gives an equation with small ordinary support from any appropriate short list of rows. We use it at successive primes to prescribe a slope on an omitted row from a record that does not depend on that row.

## 1. Primes and incidences

Use [the numerical schedule](numbers.md#2-record-sizes). The stages are consecutive, descending to $`5`$ from $`8`$ in the progression case or from $`7`$ or $`6`$ in the fixed case. Each stage has its own auxiliary prime, with $`P`$ the product of earlier primes. Its exponent $`p=[P]`$ already reaches the required $`p_j`$ at the start of stage $`j`$.

Count ordered tuples of $`K`$ ordinary rows with a common column, starting with $`K`$ sufficiently large but fixed. Allow repetitions. Since the number of retained pairs is at least $`N^{1+d-o(1)}`$ on at most $`N^{1+o(1)}`$ columns, the number of such incidences is at least $`N^{1+Kd-o(1)}`$ by the power mean. The exclusions on any fixed set of $`u`$ positions in [the local argument](support.md#2-exclusions-at-one-column) cost a power less than $`N^{uk}`$ in product weight at each column. Thus in counting measure they cost a power less than $`N^{ud}`$ per column, by undoing the factor $`N^{-u\ell}`$. Extension to the other positions costs at most $`N^{(K-u)d+o(1)}`$ per column. This makes the total loss negligible.

Prepare the local lists at each stage on all relevant position sets with their actual residues at the earlier primes. Choose a new prime at the required exponent, retaining a positive fraction of incidences for which $`X,v,y_i,a_i,b_i,z_i`$ and all the nonzero active derivative values required so far are units. All tested values have polynomial height, so each incidence forbids boundedly many primes in a dyadic range of fixed positive exponent. Averaging works also when excluding the finitely many earlier primes.

After the last prime use [finite Ramsey thinning](../tangent-rank/sliding.md#3-preparing-the-incidences-and-local-lists) for all stages to obtain the conclusions of the local assertion. Retain $`m`$ positions in a homogeneous block, chosen together with the support patterns at constant cost, where $`m`$ is given below. Forgetting each other position costs at most $`N^{d+o(1)}`$ by the column degree bound. Thus we still have $`N^{1+md-o(1)}`$ incidences on the chosen positions.

## 2. How many positions to retain

At a fresh stage $`j`$ take $`m_j=2j-4`$ positions with all earlier residues recovered up to bounded choices. Initially $`m`$ is $`m_j`$ for the first stage. The record budget is $`j-3`$ residues of actual slopes at the prime of stage $`j`$. The scalar $`X`$ is given. To recover an omitted position from an active equation containing it, substitute all the other participating values modulo that prime. The unit derivative test ensures a nonzero univariate polynomial. Try all the bounded choices and list all roots of nonzero specializations. The positions used in the record must avoid one distinguished missing label, chosen backwards through the stages.

In the direct case a success on each $`j`$ positions has a common ordinary support pattern of size $`s\le j-2`$. If $`s\le3`$, select one such support and repeat its equation at every remaining prime, including its earlier unit tests. Choose the missing label in it and record the other $`s-1`$ residues at each prime. Otherwise apply [the sliding rule](../tangent-rank/sliding.md#4-recording-and-recovering-residues) to that support across all $`j`$-subsets. Start with $`s-1`$ residues on a support containing the missing label and recover its residue there. The supports are connected by single changes, so further equations can recover all residues in the union. Repeat this same rule down through stage $`s+2`$, costing $`s-1`$ residues per prime and requiring only the classes available at the first of these tests. The covered union has size at least

```math
s+m_j-j=s+j-4\ge2s-2=m_{s+1}.
```

Use $`m_{s+1}`$ of its positions for the next fresh test.

In the other case choose the success from any $`j+1`$ positions. Record $`s-1`$ residues there, reserving an active position for recovery. Reserve the eventual missing position if it participates. Record another $`j-2-s`$ arbitrary residues outside this support, avoiding the missing label. This supplies $`j-2`$ known positions after recovery, so every additional position can be recovered individually by the preliminary equation on that position and the $`j-2`$ known ones, using one further position to complete its list. All earlier classes are available throughout the block. Thus in this case every position is recovered. Use any $`m_{j-1}`$ positions in the next stage if needed.

These choices of positions are fixed by the retained patterns. A missing position in the final coverage is also covered at all preceding stages, and one may choose each starting support as required. The record is determined by the other labels and the column. Once the missing label is given as well, the bounded recovery lists give boundedly many possibilities for its slope modulo the final product of primes by the Chinese remainder theorem.

## 3. The incidence comparison

Write $`S`$ for an exponent upper bound on the number of possible records. We use $`md=m-mt`$ with $`t=1-d`$ and $`mt+S<1`$ by [the record budget](numbers.md#2-record-sizes).
Group by the $`m-1`$ labels outside the missing position and the record. There are at most $`N^{m-1+S+o(1)}`$ groups. The sum of their column counts is at most $`N^{1+(m-1)d+o(1)}`$, since the record is fixed by the other labels and the column. In each group, at each missing label, keep a residue of its slope with greatest number of incidences. This costs only a bounded factor by the recovery. Consequently some group has

```math
D_0\ge N^{2-mt-S-o(1)},\qquad D_0\ge A N^{d-o(1)}.
```

Indeed groups failing either estimate with a sufficiently slowly vanishing exponent allowance have negligible combined count by the respective totals. With $`D_0`$ the group size and $`A`$ its number of columns this gives [condition (3)](determinant.md#2-what-the-record-must-do) for some fixed $`\eta>0`$. The final modulus meets (4) there. This contradiction proves the determinant theorem.
