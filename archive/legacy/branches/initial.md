# Beginning on nine positions

[Main results and proof index](README.md)

Suppose $`\rho_8\alpha<\mu\le c_8\alpha`$, where $`\rho_8=2416/893`$ and $`c_8`$ is [the two-omission threshold](prior.md). We explain how the first prime in [the construction](main.md#2-parameters) can already be handled on nine positions. No earlier projective class is needed.

## 1. Short vectors from the first determinant

Use the [normal-space procedure](normals.md#2-good-columns-and-short-vectors) on every eight labels at $`P=1`$. Thus $`x_*=\mu`$. Since $`\mu<3\alpha`$, fix

```math
\mu-2\alpha<\delta<\alpha.
```

Choose the even width $`D`$ sufficiently large that $`8Dn/w<\mu/\alpha`$, using $`8Dn/w\to\rho_8`$ from [the original determinant](../height-cap/determinant.md#3-the-exponents-for-six-seven-and-eight-rows). There are no good columns. Otherwise

```math
\mu w\le8Dn\alpha+(\mu-2\alpha-\delta)J\le8Dn\alpha,
```

a contradiction. For each eight-subset at the incidence choose a nonzero short integer vector in the transformed gradient span of its removal system. All its entries are bounded by $`N^\delta`$ in magnitude and it annihilates the signed product labels $`h_i`$.

Use a sufficiently long fixed block, homogeneous for the support pattern $`S`$ among the eight slots. Write $`s=|S|`$. We have $`s\ge2`$ since all $`h_i`$ are nonzero. All the recovery rules below use [the gradient criterion](extra.md#1-recovering-by-a-gradient), including its bounded local lists of normalized equations and nonzero derivative tests. Prepare these rules over all choices of removal systems, subsets and pivot positions on up to nine labels before choosing the primes.

## 2. Three independent vectors on consecutive slots

Suppose $`s\ge6`$ and $`S`$ is consecutive. On any ordered nine positions use $`s+1`$ consecutive central positions, with the remaining $`8-s`$ fixed exterior slots distributed before and after them in the numbers prescribed by $`S`$. For every $`s`$ of the central positions we have a selected short vector supported there, by using those exterior slots as fillers in the eight-subset. This includes $`s=8`$, with no fillers.

The rank on the central positions is at least three on a sufficiently long homogeneous block after a packing exclusion. Indeed color every nine-subset also by whether this rank is at least three. If the answer were always negative, fix the same exterior fillers around a long subblock, with the needed numbers on each side. The short vectors on every $`s+1`$ positions in this subblock then have rank two, since distinct supports preclude rank one. By [the common matrix argument](../tangent-rank/local.md#5-from-local-dependencies-to-a-common-matrix) the joint kernel has dimension $`s-1`$, projects bijectively onto every $`s-1`$ coordinates and contains the signed product labels. By [packing](packing.md) with rank $`s-1`$ and subset size $`s`$ this case is exceptional, since $`\delta<\alpha`$. The height condition follows from one short relation per further coordinate after normalizing an initial basis. The exclusion is independent of the primes.

Consequently, on the nine retained positions, for **any** desired missing position $`i`$ in the central set, choose three central coordinates including $`i`$ on which the gradient combinations above have rank three. This is possible since the column at $`i`$ is nonzero in the matrix of selected vectors, so it can be extended to an independent triple of columns. The positions can be fixed by recording the patterns of nonzero minors in the colors. Taking linear combinations gives, for each of these three coordinates, a gradient combination supported on that coordinate and the $`s-2`$ remaining central coordinates, nonzero at the target. These combinations belong to the transformed gradient span of the union of the removal systems used on these nine positions. Thus recording $`s-3`$ residues, normalizing by one of the $`s-2`$ known positions, recovers all $`s+1`$ central slopes up to boundedly many projective classes. The exterior labels are available for forming the lists. Their slopes are never needed in the record.

## 3. The remaining supports and the stages

If $`s\le5`$, just take a support in one eight-subset. For any missing position in it the gradient criterion recovers its slope from the others. This costs $`s-2\le3`$ residues after normalization. The same rule works at each later prime.

If $`s=6`$ or $`7`$ and $`S`$ is not consecutive, take all eight-subsets of the nine positions. Their chosen supports form a connected family under replacing one coordinate, by [the sliding argument](../tangent-rank/sliding.md#4-recording-and-recovering-residues). Their union is $`S\cup(S+1)`$ in the nine slots and has size at least $`s+2`$, since $`S`$ has at least two runs. On each support every position is recoverable from the others by the gradient criterion. Thus $`s-2`$ recorded residues suffice to recover that union, allowing any position in it as the missing one.

Here is the schedule. In each line the first rule always permits any missing position in its recovered set.

* With five residues we recover all nine positions for $`s=8`$, or for nonconsecutive $`s=7`$. Hence the [nine-position middle stage](extra.md) can be used.
* With four residues we recover at least eight positions for consecutive $`s=7`$ or nonconsecutive $`s=6`$. Repeat the same rule at the next prime, again with four residues. Use eight recovered positions for the last stage.
* For consecutive $`s=6`$ or any smaller support use at most three residues by the same rule at all primes.

Every repetition uses the original eight- or nine-label lists and requires unit derivatives at the new prime. In the last case the missing and reference positions can be any distinct positions in the recovered set.
