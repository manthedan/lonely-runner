# Sparse hits in planar progressions with varying denominators

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

In a planar progression allow each label its own rational coordinates, requiring just a subpower bound on the denominators individually. The least common multiple need not have polynomial size. We prove a centered triple estimate with a cap on the number of completions and a sharp mixed estimate for two sparse winners and a selection in a progression. The mixed estimate allows an election in a larger set, including labels outside the plane.

## 1. Planar data

Let $`N\to\infty`$. All lists have $`O(N)`$ distinct positive integer labels and the labels have polynomial size. A **plane** in this note is specified by $`1\le I\le J`$, positive integers $`g,A,B`$, and

```math
IJ=NK,\qquad K=N^{o(1)},\qquad
n=(A,B),\quad \gcd(A,B)=1,\qquad
N^\epsilon\le H=\max(AI,BJ)/N\le N^C. \tag{1}
```

Here $`\epsilon>0`$ and $`C`$ are fixed, $`g`$ has polynomial size, and both $`K`$ and its reciprocal are subpower. Signs of generators may be absorbed in the coordinates. The labels in a list assigned to this plane are represented by

```math
v=g\, n b_v,\quad b_v\in\mathbb Q^2,\quad
|b_{v,1}|\le I,\quad |b_{v,2}|\le J,\qquad
\operatorname{den}(b_v)\le D_0=N^{o(1)}. \tag{2}
```

The denominator is the least positive integer clearing both coordinates. A row is **shifted** when its first coordinate is nonzero. Fixed enlargements of the box are allowed. In all applications with several planes take the bounds uniform, with a common $`\epsilon,C,D_0`$ and common subpower majorants for $`K,1/K`$.

Call a list $`W`$ sparse if

```math
E_+(W)=\#\{(a,b,c,d)\in W^4:a+b=c+d\}=o(N^3).
```

Time $`t`$ is uniform on $`\mathbb R/\mathbb Z`$. At a hit on $`v`$ take the numerator $`m_v`$ using a common lift of time. Its center is $`m_v/v`$ modulo one and its scaled error is $`N(vt-m_v)`$. Every test will require the error to belong to a fixed bounded window, so that each numerator is unique for large $`N`$.

A score $`S(x,y,z;t)\in[0,1]`$ on an ordered triple of labels is measurable and periodic in time, requires three hits at three **different centers**, and has **pair cap** $`L`$ if, fixing the time and two of the three labels in any two slots, the sum over the remaining label is at most $`L`$. Use a fixed $`L`$ unless specified otherwise. The sum of scores is over all triples under consideration.

## 2. Centered estimate

Use shifted lists $`W_1,W_2`$ and an arbitrary list $`U`$ in one plane. At least one list is sparse. Require the errors to belong to fixed centered intervals $`[-r_i,r_i]`$ respectively, for positive constants $`r_i`$.

**Theorem 1.** The raw scores satisfy

```math
\mathbb E\sum S\le\frac{8r_1r_2r_3}{N^3}|W_1||W_2||U|+o(1). \tag{3}
```

No elections are required. The same conclusion with the product summed over the planes holds for $`N^{o(1)}`$ planes if, in each of the first two roles, the labels of that role are partitioned among the planes. Each participating triple uses its own plane and $`U`$ may have a separate sublist for each plane. All lists across planes in a role are contained in one list of $`O(N)`$ labels. At least one such full list must be sparse, and the pair caps hold on the total scores.

The proof in [centered tests](centered.md) also gives the estimate on the specific scores used to restore discarded hits. In particular suppose $`W_1=W_2=U=W`$ in a single plane, every label shifted and $`W`$ sparse of size at most $`N`$. Elect the least speed in $`W`$ at every rational center. Write $`X`$ for the number of winning hits at radius $`1/N`$. Along subsequences with limits

```math
m=\lim\mathbb E X,\qquad w=\lim2|W|/N
```

we have, for each fixed integer $`k\ge8`$,

```math
\limsup\mathbb E\left[(X)_2\min((X-2)_+,k)\right]
  \le w^3-6(m-1)(w-m). \tag{4}
```

Here $`(X)_l`$ is the falling factorial. In a larger global application one can use the estimate on the restoration scores directly, as explained in [§4 of the proof](centered.md#4-restoring-hits).

## 3. Mixed estimate

In a single plane let $`W`$ be sparse and shifted. Elect in any containing list of positive integer speeds, keeping only the least speed at each center. Write $`\omega_v`$ for the winning fraction of numerators at $`v`$. There is no planar requirement on competitors outside $`W`$. Each of two sparse roles may use any sublist of $`W`$ with these same masks. Encode the sublists by allowing empty intervals.

For a third raw role take one [lattice presentation](../planar-moments/mixed.md#1-hypotheses) with horizontal basis $`P`$ of determinant $`1/N`$, shrinking columns, integral speeds and no bounded relations on fixed bounded windows. The horizontal and offset dimensions are fixed. Require a linear lift

```math
v_{j,k}=g\,n(C_1j+C_2k)
```

with rational matrices. Their entries have denominators $`N^{o(1)}`$, and the rows $`C_1j+C_2k`$ are bounded in fixed multiples of the original box on each fixed bounded window of $`(Pj,k)`$. Select a set $`U`$ of positive labels at one fixed layer and in a fixed bounded horizontal window. Its rows need not be shifted. The lift requirement follows from positive-density representation within the plane as described [below](transfer.md#1-lifting-a-presentation). Fixed simultaneous scalings clearing any fixed denominators in a presentation are allowed throughout.

In each role require the scaled error at label $`v`$ to lie in an interval $`I_{i,v}`$ chosen separately for every label and contained in a fixed bounded interval. Put

```math
\mu_i=\frac1N\sum_{v\in W}\omega_v |I_{i,v}|\quad(i=1,2),\qquad
\tau=\frac1N\sum_{u\in U}|I_{3,u}|.
```

**Theorem 2.** For any pair-capped scores on the two sparse winners and one raw hit in $`U`$,

```math
\mathbb E\sum S\le \mu_1\mu_2\tau+o(1). \tag{5}
```

Moreover in any joint limiting count law with convergent means, if $`Y`$ counts ordered pairs of distinct winners in the first two roles and $`T`$ all raw hits in the third,

```math
\mathbb E[YT]=\lim\mu_1\mu_2\tau. \tag{6}
```

The last expectation is in the limiting law. We assert no convergence of untruncated finite cubics. A bounded finite sum of third roles follows by addition.

The [comparison](transfer.md) uses separate denominator choices for each tuple, so that the power savings absorb all splittings. To keep the winner masks in one high model for the entire list, we give that model a large common factor. The [high model argument](high.md) works directly at this unrestricted size. Its nonzero levels use the compact exhaustion of [Level pairs](../level-pairs/cutoff.md), in particular to handle triples for which the shortest relation has height comparable to $`N`$. We do not assume that such triples are rare.

The [application to almost covers](axis.md) shows that when the normalized generators have polynomial separation as in (1), a positive fraction of the labels of an almost cover lie on the longer axis. The application also treats generators beyond polynomial size, under its stated assumptions.

## 4. Finite checks

Run `python3 -IB check_rational.py` in this directory with Python 3.10 or later. The [exact checks](check_rational.py) cover the following examples.

* On 259 labels they check the common scale and numerator shifts, 33,200 independent pairs, 211 pairs on shared rays, and 2,442 triples with all three minors nonzero.
* They compare the conditional congruence formula (12) with 25,920 enumerated marginals, test 116,872 nonnegative divisor squares, and check 500 coset calculations on integral levels, including an extra linear congruence.
* They test the centered upper bound by exact inclusion-exclusion for the areas of sections in 1,600 examples.

These finite tests concern the arithmetic and geometric identities. The limiting estimates use the arguments in the proof chapters.
