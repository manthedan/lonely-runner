# Residue relations for one grid and two other lists

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

The marked estimate of [One grid](../one-grid/README.md#1-the-estimate) uses a bound on the number of first labels in a single residue class modulo the grid step. We remove that hypothesis for the centered sparse problem. In the general problem we identify a specific family of planar products containing any possible excess. This also gives a mixed estimate with a structural raw position on the grid.

## 1. Setup and marked estimates

Take three lists $`V_i`$ of at most $`N`$ distinct positive integer labels per position, bounded by $`N^C`$ for fixed $`C`$. Use the hits, intervals, marks $`p_v`$, pair-capped scores and single means $`m_v`$ of [One grid](../one-grid/README.md#1-the-estimate). Thus the hit test is $`N(v t-n)\in I_v`$ with uniform time $`t`$ and a deterministic interval in $`[-R,R]`$ for fixed $`R`$. A score lies in $`[0,1]`$, is bounded by the product of the marks and requires distinct centers. Assume the total score is uniformly integrable. Let $`\mu`$ be the resulting expected score measure on triples and $`\pi`$ the product measure of the three marked single means. Let $`\pi_0`$ use raw single means $`|I_v|/N`$. For fixed $`\delta>0`$ let $`\mathcal L`$ denote the event that every pair of labels has height $`\max(v_i,v_j)/(v_i,v_j)>N^{1+\delta}`$.

Take $`N^{o(1)}`$ disjoint products of sublists, with union $`\mathcal P`$. For each product allow an ordering of the three positions, and positive integers $`G,b`$ such that the ordered product is

```math
G X\times G Y\times G b Z.
```

Here $`G X=\{Gx:x\in X\}`$, with the analogous conventions elsewhere. The third is called the grid position of this product. Require for fixed $`\epsilon>0`$

```math
\begin{gathered}
N^\epsilon\le b\le N^{5/14-\epsilon},\\
x=b N^{1+o(1)},\qquad y\le b N^{1+o(1)},\qquad
z\le N^{1+o(1)},\\
(x,b),(y,b)\le N^{o(1)}.
\end{gathered} \tag{1}
```

All subpower bounds are uniform. Take any fixed $`\lambda>0`$. Call a triple separated if either

```math
y\le b N^{1-\lambda}
```

or

```math
i x+j y\equiv0\bmod b,\quad |i|,|j|\le N^\lambda
  \quad\Longrightarrow\quad i=j=0. \tag{2}
```

The coefficients are integers. The product determines the ordering and the parameters in these tests.

**Theorem 1.** Under (1),

```math
\mu(\mathcal P\cap\mathcal L\cap
\{\text{separated}\})
  \le\pi(\mathcal P)+o(1). \tag{3}
```

There is a version that gives disjoint accounting of the products requiring separate treatment. In the following assertion one can pass to a subsequence starting on any subsequence. A plane uses the definition in [Rational planes §1](../rational-planes/README.md#1-planar-data). The first coordinate length is $`N^{o(1)}`$, the second $`N^{1+o(1)}`$ and the height parameter in that definition is at least $`N^{\epsilon/2}`$. A row off the long axis is called shifted.

**Theorem 2.** There is a family of $`N^{o(1)}`$ pairwise disjoint products of sublists of the $`V_i`$, with union $`\mathcal E`$, such that

```math
\mu\big((\mathcal P\setminus\mathcal E)\cap\mathcal L\big)
  \le \pi(\mathcal P\setminus\mathcal E)+o(1).
\tag{4}
```

Each product of $`\mathcal E`$ has one axis position and two shifted positions on one plane. The plane may vary by product. For each fixed choice of axis position, the sublists in either shifted position are pairwise disjoint over the products with that choice. Each axis position used occurs as a grid position in the original family. In particular we can use the same axis position throughout if there is only one grid position in the original order.

The set $`\mathcal E`$ may enlarge the part of $`\mathcal P`$ that it covers. In all cases the difference of any product of the full lists by $`\mathcal E`$ is a disjoint union of $`N^{o(1)}`$ products. To see this for a fixed axis position, partition each other role by membership in the disjoint sublists for that position, also allowing a remaining class. For each resulting pair of classes there is at most one axis sublist to remove. Repeat this at most three times, one for each orientation of the axis.

## 2. Two consequences

We call a list sparse when its additive energy is $`o(N^3)`$.

**Centered scores.** Assume at least one full list $`V_i`$ is sparse and all interval tests are centered at zero, allowing the widths to vary by label. Then

```math
\mu(\mathcal P\cap\mathcal L)
  \le \pi_0(\mathcal P\cup\mathcal E)+o(1)
  \le \pi_0(V_1\times V_2\times V_3)+o(1).
\tag{5}
```

In particular the last bound holds on the whole large-pair test whenever the products cover it. To prove this apply [Rational planes, Theorem 1](../rational-planes/README.md#2-centered-estimate) to $`\mu(\mathcal E)`$, separately at each of the at most three axis positions. Its two shifted lists are partitioned as required by Theorem 2 here. The score bound by one suffices. Round radii up to multiples of a fixed small mesh, using at least one mesh unit, and partition each role by the rounded radius. Each of these finitely many comparisons keeps the same cap.

The total increase of raw product masses is $`O_R(1/J)`$ for mesh $`1/J`$ by disjointness and the full list sizes. Let $`J\to\infty`$ after the upper limit. This gives $`\mu(\mathcal E)\le\pi_0(\mathcal E)+o(1)`$. Together with (4) and $`\pi\le\pi_0`$ it proves (5).

**Mixed scores.** Suppose the third position is always the grid position. In it use any raw positive selection from one enlarged layer of a lattice presentation, with the hypotheses of [Rational planes, Theorem 2](../rational-planes/README.md#3-mixed-estimate) except for the lift requirement. Use sublists of one sparse list in the first two positions, with the winning masks of any common containing list. Then

```math
\mu(\mathcal P\cap\mathcal L)
  \le \pi(\mathcal P\cup\mathcal E)+o(1)
  \le \pi(V_1\times V_2\times V_3)+o(1).
\tag{6}
```

Indeed we can bound $`\mu(\mathcal E)`$ by its product mass for the same masks. Fix a small $`\alpha>0`$. The products of $`\mathcal E`$ with either shifted position of size less than $`\alpha N`$ cost $`O(\alpha)`$ in total by disjointness in the other shifted position and the pair projection bound $`O(N^{-2})`$ at distinct centers. For the remaining at most $`1/\alpha`$ products take limits of their normalized sizes after subsequences. Omit products of vanishing normalized third size by the same bound. The positive-density third sublist on each remaining plane implies the required full lift by [the lifting proof](../rational-planes/transfer.md#1-lifting-a-presentation). The two shifted sublists together are sparse and have the same containing election. Apply the cited mixed estimate on each such plane with the specified sublists, by allowing empty interval tests, and send $`\alpha\downarrow0`$. This proves (6) by (4).

The same reasoning also yields the mixed estimate with a sparse axis and a shifted raw presentation if both of these conditions hold.

* The raw role is never the grid position, and the two sparse positions have the same election assumptions.
* Each sparse list has only $`o(N)`$ labels in every grid of length $`N^{1+o(1)}`$, also after passage to subsequences.

Indeed at each axis orientation use the same size cuts on the two shifted positions, omitting also negligible axis lists among the finitely many surviving products. Apply [Axis pairs §1](../axis-pairs/README.md#1-statement) with the sparse axis and the shifted sparse position. The same lifting argument applies on the raw position.

These consequences are estimates on scores. Identification of mixed moments in a limiting law can require the additional steps of removing the cutoffs and using an unmarked identity. No such identification is assumed in (6).

## 3. Proof outline and checks

* [The short list](short.md) changes the angular scale in the projected sampling estimate, using coarser cells for the smaller speed.
* [Two translated lists](translated.md) detects the modular relation (2) from simultaneous large Fourier entries when both lists occupy fixed residue classes.
* [Transfer](transfer.md) applies these estimates to the scores and separates the products left for the planar argument.
* [Packing](packing.md) puts those products in disjoint planar rectangles, proving Theorem 2.

Run the exact checks with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
