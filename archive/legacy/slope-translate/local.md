# Local records on shifted rows

[Main results and proof index](README.md)

## 1. Incidences

Use the rational fractions in [the additive theorem](README.md#1-sums-of-modular-fractions). Write $`\Omega`$ for their set of residues modulo $`M`$, and $`y(x)`$ for the chosen rational fraction at $`x\in\Omega`$. Make a table with row labels $`h\in H=\Omega-\Omega`$, columns $`z\in\Omega`$ and entries

```math
Y(h,z)=y(h+z)
  \qquad\text{if }h+z\in\Omega.
```

Every column has $`|\Omega|=N^{\alpha+o(1)}`$ neighbors. At that column every squared denominator occurs at most $`N^{o(1)}`$ times. Assume $`|H|\le N^{1+o(1)}`$.

Take a fixed large $`K`$ and an incidence of $`K`$ distinct ordered rows with one common column. These incidences number $`N^{(K+1)\alpha+o(1)}`$. A class on some of these rows modulo an auxiliary product $`P`$ records their pairwise entry differences modulo $`P`$. The product starts at $`1`$. All denominators used in a class are to be units there. With the row labels supplied, all common columns in one class have constant differences modulo

```math
M_*=MP,
```

provided $`(M,P)=1`$. Indeed the original differences modulo $`M`$ are the differences of the row labels.

At a step with combined exponent $`x_*=\log_N(MP)+o(1)`$ use parameters from this table, with $`x_*>f\alpha`$.

```math
\begin{array}{c|ccccc}
  d& k & l=k-d & f & n_d & \text{residue budget}\\ \hline
  6&9&3&2.699&14&4\\
  5&8&3&2.795&11&3\\
  4&6&2&2.953& 8&2
\end{array}
```

Apply [the determinant procedure](determinant.md#2-the-column-systems) on each $`k`$-subset, using **all** its common columns in its actual class, with $`\delta,D`$ as in [the threshold comparison](orders.md#4-the-thresholds). At a good incidence we have an active equation on at most $`d`$ slots. At a removed incidence we have an integral short vector annihilating the squared denominators, in the transformed span of the listed gradients. In particular one can use [gradient recovery](orders.md#1-gradients-and-normalized-recovery) on its support with any pivot in that support.

## 2. Choices before recording

We specify why the local operations below are available on many incidences. Fix in advance three positive exponents for three successive auxiliary primes, using the table in order. The value of $`P`$ at a step is the product of the earlier primes.

First exclude the exceptional subtuples from [square packing](packing.md). Use all ranks and subset sizes that can occur in [the rank argument](rank.md#1-statement-on-a-homogeneous-block), with a sufficiently large common polynomial height bound, for each step's $`\delta`$. The resulting tuple lengths are fixed. At a fixed column each exclusion saves a fixed power in the product count of its row choices, including the subpower multiplicity for squared denominators. Thus all these exclusions, at any fixed positions within the $`K`$ rows, cost $`o(1)`$ of the incidences.

Before choosing the next prime include all the bounded lists for the current step on every indicated subtuple. In particular include the following tests, using only the row labels of that subtuple and its earlier class.

1. Include all active-equation lists at good columns and all choices of projections from a single removal system on $`k`$ positions.
2. On any set of at most $`n_d`$ positions include the projection lists of [gradient recovery](orders.md#1-gradients-and-normalized-recovery) from the combined systems on its $`k`$-subsets. Use all choices of the systems from the bounded lists, of the projected coordinates and of reference. The test only uses the fact that the combined gradient span contains a row with specified support restrictions and specified nonzero position. In particular no short vector needs to be transmitted.

The systems are translation-invariant. A reference for any projected coordinates means taking differences from that reference. Before the prime choice, impose unit conditions on the new prime for $`M`$, earlier primes, denominators of all incidence entries and every nonzero value of a participating partial derivative on the true normalized entries from these lists. All relevant nonzero numerators and denominators have polynomial size with bounded exponents. At a given incidence, only boundedly many primes at the prescribed positive exponent are thus prohibited. Choose from a sufficiently large fixed number of disjoint dyadic intervals starting at $`N`$ to that exponent, using Bertrand's postulate and averaging. This retains at least half the current incidences. Repeat for the three steps, keeping the earlier primes fixed.

On each retained incidence thin to a long homogeneous block by finite Ramsey, for all steps together. Color $`k`$-sets by good or removed and by the support pattern of a chosen active equation or a chosen short vector respectively. Include the finite rank and coordinate-independence patterns of [the rank argument](rank.md#1-statement-on-a-homogeneous-block), with all choices of the fixed exterior positions there. They involve at most $`k+l\le n_d`$ positions, including exterior ones. These colors are only used for analysis. All arities and palette sizes are fixed independently of $`K`$, so one sufficiently large fixed $`K`$ works. Require the resulting length large compared with the exceptional tuple lengths of the packing argument.

## 3. A recovery at one step

Use $`n_d`$ positions of this block. We record differences at the new prime. Given all these labels and their earlier class, these records recover a new class on a subset of positions up to boundedly many possibilities. The recorded differences can avoid **any one** position in that subset, called the missing position. The recovered subset can be chosen before deciding which one will be missing.

First suppose we have a fixed support pattern of size $`s\le d`$ on every $`k`$-subset, from an active equation or a short vector. A support always uses at least two slots. On one support record the differences of $`s-1`$ entries from one of them, omitting the trivial zero. Choose these entries to avoid the missing position. The $`s-2`$ residues recover all differences on this support up to bounded choices. At an active equation, the remaining slot is a root of a nonzero specialized polynomial by translation invariance and the derivative unit test. For a short vector use the gradient recovery list in exactly this way.

The supports are connected by changes of one slot at a time. Indeed move the ordered $`k`$-sets by changing one index by one at a time, preserving order. This extends the recovered class to their union at bounded cost by solving successively for each new position. The union has size at least $`s+n_d-k`$, since each support rank ranges over $`n_d-k+1`$ consecutive positions and the initial ranks are distinct.

In the remaining case all $`k`$-subsets are removed with common support size $`s\ge d+1`$. Apply [the rank argument](rank.md), using the prescribed exterior positions at the ends of our $`n_d`$ positions. Its packing outcome is excluded by §2, since the same exterior choices can be made around an arbitrarily long central block and the patterns at the relevant sizes are homogeneous. Write $`A`$ for the remaining central positions, so

```math
|A|=n_d-(k-k')\ge k'+l',\qquad
|A|\ge n_d-(l-1).
```

The selected rows span a space on $`A`$ of codimension $`b\le d-1`$ using every coordinate. Here $`b\ge1`$ since they annihilate the square labels.

Choose $`b`$ coordinate positions giving a basis on the kernel, avoiding the missing position. Indeed this position is used in some row, so deleting it from the coordinate family does not reduce the rank on the kernel. Record the differences from one of these $`b`$ positions on the others, using $`b-1\le d-2`$ residues. Each further coordinate is a linear combination of these basis coordinates on the kernel. Thus some vector in the selected span is supported there and at the further coordinate, with a nonzero entry at the latter. The selected span, extended by zero on the exterior positions, is contained in the transformed gradient span of the combined systems, since the same denominators are used at each slot. Use §2 item 2 and the nonzero derivative tests. This recovers the class on $`A`$ up to bounded choices. Only the support information about the span is used, so its coefficients are unnecessary.

## 4. The three steps

Take $`14`$ positions. The following rules yield records using at most four, three and two residues respectively, and recovering the differences between at least two positions at all three primes.

* For a large short support at $`d=6,5`$ the recovered central set has at least $`12,9`$ positions respectively. Continue on any $`11,8`$ of them at the next step.
* In the small support case with $`s=d`$ and $`d=6,5`$, the union bound in §3 gives at least $`11,8`$ positions respectively, again enough to continue.

* For $`d=6,s=5`$, the union has at least ten positions. Repeat this recovery at the second prime with the same lists, still using only three residues. Use eight recovered positions at the final step.
* At $`s\le4`$ one support suffices and the same recovery may be repeated through the end. The large short support rule at $`d=4`$ recovers at least seven positions.

For repetitions impose the derivative tests of §2 for the earlier systems also at every subsequent prime. Their lists are fixed by the labels and the class from before their first use. At each step the earlier recovered classes on all labels needed by the new systems are therefore available up to bounded choices. All polynomial lists on the true classes are included, and a nonzero polynomial specialization in the unknown slot has boundedly many roots. In trying other candidate classes one takes only nonzero specializations.

Choose a missing position from the final recovered set and a different reference there. All record choices can now be made avoiding the missing position by §3. After all $`14`$ row labels are supplied, the difference of the entry at the missing position from the reference entry is thus recovered modulo the product of the three primes up to boundedly many possibilities.

The subsets, positions and record patterns used here take only boundedly many values. Choose fixed patterns, including the indices of the $`14`$ positions within $`K`$, retaining a constant fraction of the incidences. After forgetting the other positions at least

```math
N^{15\alpha-o(1)}
```

incidences on these $`14`$ rows and one column remain, since at any column each forgotten label costs at most $`N^{\alpha+o(1)}`$. Now the record is literally a list of differences of entries on nonmissing rows. In particular it is defined by these rows and the column, even if several possible missing labels survive.
