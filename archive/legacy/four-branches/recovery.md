# Four primes on twelve labels

[Main results and proof index](README.md)

Use the [weighted preparation](../three-omissions/recovery.md#1-the-comparison-and-preparations) on a family of weight at least $`N^{2-o(1)}`$ with uniform limiting exponents $`\mu=[D],\alpha=[h]`$, where $`D`$ is the triple height and $`h`$ the primitive relation height. Define

```math
C=f_6+f_7+f_8,\qquad b=(5+C)/5,\qquad
t=1-\alpha,\qquad L=1+2\alpha-\mu
```

using [the local constants](local.md). Suppose $`\mu\ge b-2^{-14}`$. These reductions require only $`\mu>5/2`$ and give $`0\le2t\le3-\mu`$. On fixed row labels with a common column the projective class records all slopes up to multiplication by a common unit, modulo a product of auxiliary primes. If on $`m`$ labels the recorded ratios cost $`N^{S+o(1)}`$ choices and recover the slope of one missing label relative to a reference modulo an auxiliary product of exponent greater than $`L`$, we need

```math
mt+S\ge1. \tag{1}
```

As in [the comparison](../branches/main.md#5-comparison), a bounded list suffices. Records must be made without the missing label, and recovery can use all $`m`$ labels.

Use that preparation with the new tuple sizes and lists, choosing auxiliary primes by averaging at each successive step. Include the packing exclusions on every required subtuple before the primes are chosen, including radial exclusions for the initial test below. At each stage include every bounded choice of local lists on the specified labels, with actual previous classes in the order required. Impose unit tests for slopes, anchor modulus and nonzero partials used in recovery at that prime. Each incidence excludes only boundedly many primes by polynomial height. Choose the block length first, sufficiently large to make all required finite colors homogeneous by Ramsey after the prime selections. The homogeneous choices include successes, supports, types of the normal systems, pivot choices and the common leading exponent sets in the local tests. We may then fix the positions and patterns at bounded cost and forget all but the indicated $`m`$ labels as in the cited preparation.

## 1. First test on nine positions

Suppose $`\mu\le f_8\alpha`$, which in particular gives $`\mu<3\alpha`$. On each nine positions take the [initial short-vector construction](../branches/initial.md), with $`\mu-2\alpha<\delta_0<\alpha`$. Since $`\rho_9<\mu/\alpha`$ there are no good columns at this cutoff. We therefore have a short-vector support on each nine.

We also apply [the two-omission argument](../branches/branches.md) with $`k=9`$ and seven free positions, at earlier modulus one. We detail the numerical changes. For [the preliminary determinant](../branches/prior.md#1-equations-on-all-projections) use

```math
A_0=b_8/(8b_9),\qquad
  \frac{9-(2+1/8)A_0}{W_9-A_0}<2.672.
```

Use [the nine-slot two-omission bound](../dense-shift/slices.md#1-three-bounds) in the good case, with

```math
A=\frac{4062817}{12000000},\qquad
  \frac{9-(5/2)A}{W_9-A}<2.667.
```

Thus the same proof works at $`\mu/\alpha\ge b-2^{-14}`$, using sufficiently large fixed even width and cutoff $`\delta<\alpha/2`$ sufficiently close to $`\alpha/2`$. As in [the earlier change of thresholds](../three-omissions/recovery.md#1-the-comparison-and-preparations) the Riemann sums for the one-word bound are at most $`A+o(1)`$ in the ratio $`J/(Dn)`$, contradicting the good-case lower bound. The compatibility and packing use at most ten labels for local equations. This yields either success on at most seven slots using nine labels, or such a success using ten labels together with full-support active equations on every eight of each nine. All these lists are independent of later residue classes.

## 2. The schedule

Still suppose $`\mu\le f_8\alpha`$. Keep twelve labels. Take auxiliary primes with the following cumulative exponents, adding $`j\epsilon`$ at step $`j`$ for sufficiently small fixed $`\epsilon>0`$.

| Step | Cumulative exponent before margins | Residues | Labels available |
| --- | --- | ---: | ---: |
| 1 | $`f_8\alpha-\mu`$ | 5 | 12 |
| 2 | $`f_7\alpha-\mu`$ | 4 | 11 |
| 3 | $`f_6\alpha-\mu`$ | 3 | 10 |
| 4 | $`L`$ | 2 | 9 |

All increments are positive with the margins, since $`f_6<3`$ and $`\mu+L=1+2\alpha\ge3\alpha`$. Step 1 uses Section 1 and steps 2 through 4 use [the new local argument](local.md) with $`d=6,5,4`$ respectively. Their combined exponents exceed $`f_p\alpha`$ and are below $`3\alpha`$.

We give one recovery rule for all steps. At step 1 put $`d=7`$, and in every step write

```math
n_0=d+5,\qquad p=d+2,\qquad k=d+3.
```

There are $`n_0`$ labels available, and $`d-2`$ residues budgeted. In step 1 take the initial short vectors on $`p=9`$ and the additional projection test also on nine from Section 1. In later steps take the preliminary short vectors on $`p`$ and the further projection tests on $`k`$ and $`n_0`$ in the local argument. A recovery for $`j\ge3`$ residues will give at least $`j+6`$ positions. It can be repeated through the step with budget $`j`$ and followed by the next step on $`j+6`$ labels. A recovery for at most two residues may simply be repeated through the end. Repetitions use the original lists and earlier classes from before their first use.

### Short supports

Use [sliding and the rank-three rule](../three-omissions/recovery.md#2-recovering-supports), including the version with several fixed exterior fillers in [the four-stage proof](../fourth-stage/recovery.md#2-the-record-and-the-missing-position). A support of size $`s\le4`$ always costs at most two residues. Suppose $`5\le s\le p-1`$ is the preliminary short-vector support size on $`p`$-subsets. For a consecutive support fix the $`p-s`$ exterior fillers, leaving $`s+3`$ positions. The rank-three rule recovers these with $`s-3`$ residues, within budget. In fact one can recover any $`s+1`$ of the core by choosing three independent pivots, starting with a set and pivots including the missing position if required. Further positions are recovered by including each with $`s`$ known ones.

For a nonconsecutive support with $`s\le d`$ slide across all $`p`$-subsets. This recovers at least $`s+n_0-p+1=s+4`$ positions at cost $`s-2`$, as needed. Short supports here use the gradient criterion directly for a chosen slot.

### Full preliminary support or a nonconsecutive support of size $`p-1`$

Both these patterns use the two ends. First suppose we have a success on every $`a`$-subset, where $`a=p`$ in step 1 and $`a=k`$ otherwise. Take its active support of size $`s\le d`$. For $`s\ge5`$ slide across these subsets at cost $`s-2`$. We need at least $`s+4`$ positions.

In step 1 the union has at least $`s+3`$ slots and is an interval if it has only this minimum size. In later steps the occupied slots $`i`$ of the pattern give intervals $`[i,i+2]`$ in the union. The size is at least $`s+2`$, and if it is less than $`s+4`$ the union is an interval. Indeed an internal gap in the union would require some successive occupied indices to differ by at least four, contributing two more positions than the minimum. In all deficient cases there are at least $`p-1`$ recovered positions. In step 1 this follows from $`s+3\ge8`$, in step 2 from $`s+2\ge7`$, and in step 3 from $`s+2\ge7`$. Step 4 needs no such case.

Consequently every missing outer position can be adjoined to $`p-1`$ positions of the recovered interval. The preliminary short vector uses that end, so the gradient criterion recovers the new position with no more residues. This yields the required count.

If there is no success on $`a`$ labels, we have a success on ten labels in step 1 or on $`n_0`$ labels in later steps. Pad the support to $`d`$ slots by recording extra normalized residues, for a total of $`d-2`$. Recover the other positions from the full-support active equations on every $`d+1`$ positions, using any one extra filler in the first step or two in the later steps. These equations are available on every such set of labels by Section 1 or [the local construction](local.md#1-local-systems).

### Record and comparison

Take the missing and reference positions in the final recovered support. At each earlier step the missing position can be omitted from the record. If it lies on the initial support solve for it there, and otherwise solve for any slot of that support. Padding avoids the missing position, and the same convention applies to the three-pivot recovery. The initial normalization uses another label on the support. Change to the final reference after each recovery. A nonzero active partial gives a nonzero univariate specialization at the true other residues, so taking all roots in bounded lists suffices. Every new test uses earlier classes only on recovered labels. Thus the Chinese remainder theorem gives the required bounded list of normalized missing slopes. Letting $`\epsilon`$ decrease to zero in (1) gives

```math
1\le 12t+2L+C\alpha-3\mu
  =1+5(b-\mu)-(C-8)t. \tag{2}
```

## 3. Other ratios

Suppose $`f_8\alpha<\mu`$. Use [the earlier four-prime argument and shorter schedules](../three-omissions/recovery.md#5-larger-ratios-of-exponents). Write $`c_6,c_7,c_8`$ for the old two-omission thresholds there and $`C_0=c_6+c_7+c_8`$. For $`f_8\alpha<\mu\le c_8\alpha`$ the bound is

```math
1\le9t+2L+C_0\alpha-3\mu
  =1+5+C_0-5\mu-(C_0-5)t.
```

Here $`t>1-\mu/f_8`$. Substituting this lower bound gives a strict contradiction at $`\mu=b-2^{-14}`$ and the resulting upper bound decreases with $`\mu`$. For $`\mu>c_8\alpha`$ the same three upper bounds as in the cited schedules are

```math
6+c_6+c_7-4\mu,\qquad
6+c_6-3\mu+(4-c_6)(1-\mu/c_6),\qquad
9-3\mu.
```

All are below one at the lower endpoint and decrease thereafter, as verified in [the exact comparisons](check_score.py). Thus only (2) remains and implies the claimed result.
