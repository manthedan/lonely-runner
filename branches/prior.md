# A preliminary determinant on all rows

[Main results and proof index](README.md)

Retain [the normal-space notation](normals.md), with $`k=7,8`$ and $`d=k-2`$. Let

```math
c_7=\frac{8528094367435635}{3010511040874706},\qquad
c_8=\frac{1019577625654783815}{372499488388604182}.
```

Take

```math
x_*=\mu+[P]>c_k\alpha.
```

We obtain local lists on $`k`$ and $`k+1`$ rows, using only their labels, anchor data and projective class modulo $`P`$. As usual every list is bounded, consisting of homogeneous equations of bounded degrees and integral coefficients of polynomial height. A successful equation here means one vanishing at the actual slopes, supported on at most $`d`$ positions and with all its participating first partials nonzero. Repeated labels are permitted.

First apply the incidence restriction in [the radial determinant](../nine-rows/tangent.md#1-a-restriction-on-the-row-labels) on all subtuples needed, giving a lower bound $`N^{\alpha/(k-1)-o(1)}`$ on the length of every nonzero integer dependence among the $`k`$ product labels $`h_i`$. This can be imposed before any auxiliary primes are chosen. Use this test in forming each local collection of common columns for $`k`$ rows. Other restrictions in later applications may only decrease the column set.

## 1. Equations on all projections

For each choice of $`k`$ rows use [the radial determinant inequality](../nine-rows/tangent.md#3-using-these-directions-in-the-determinant) at a sufficiently large fixed even width $`D_0`$. In its notation, with $`n,w`$ corresponding to $`D_0`$,

```math
x_* w\le kD_0 n\alpha+(x_*-2\alpha-\alpha/(k-1))J
```

on any nonempty collection as above. Consider the homogeneous equations given by the derivatives below order $`j`$ of basis polynomials of $`V_j`$, for all $`j\ge1`$, as in [the derivative determinant](../jet-height/second.md#4-multiplicities-at-the-original-columns).

They are nonempty and have no common irreducible factor depending on at least $`k-1`$ variables. Otherwise either $`J=0`$, or each polynomial of $`V_j`$ is divisible by the $`j`$th power of such a factor $`F`$, by the differentiation argument there. In the latter case dividing by $`F^j`$ embeds $`V_j`$ in a homogeneous slice with at least $`k-1`$ widths bounded by $`D_0-j`$ and the last by $`D_0`$. Thus

```math
J\le(D_0+1)\sum_{j=1}^{D_0}
\Big(b_{k-1}(D_0-j)^{k-2}+O_k((D_0-j+1)^{k-3})\Big).
```

Here $`b_s`$ is the leading central coefficient from that determinant, using unimodality after fixing the last exponent. Writing

```math
M_0=\frac{b_{k-1}}{(k-1)b_k},\qquad W_0=\frac{k}{2}-\frac{1}{2b_k},
```

this gives $`J/(D_0 n)\le M_0+O_k(D_0^{-1})`$, while $`w/(D_0 n)=W_0+O_k(D_0^{-1})`$. The coefficient of $`J`$ is positive, and

```math
\frac{k-(2+1/(k-1))M_0}{W_0-M_0}=
\begin{cases}
  77842/27577 & k=7,\\
  296633/108417 & k=8
\end{cases}
< c_k.
```

This contradicts the determinant inequality for large enough $`D_0`$.

Consequently at every common column either there is a successful equation on at most $`d`$ slots or there are active equations on **every** $`k-1`$ slots. Indeed choose a vanishing irreducible factor of any nonzero member of the derivative list. A factor on at most $`d`$ slots already suffices after [active reduction](../jet-height/nested.md#2-preparing-a-list-of-equations). Otherwise use a member of the list coprime to this factor. Eliminating any slot in the factor by a resultant gives a nonzero equation on the remaining slots. For a slot missing from the factor, just use that factor. Reduce all these equations to active equations, with irreducible representatives over $`\mathbb Q`$. Any reduction to at most $`d`$ slots is a success. All coefficient bounds follow from [the factor and resultant estimates](../jet-height/second.md#5-passing-to-the-cover). Include every bounded choice in the lists.

## 2. An incidence with removed columns throughout

Use [the good-column procedure](normals.md#2-good-columns-and-short-vectors) separately, with $`D=160`$ and $`\delta<\alpha/2`$ to be chosen. Its equation systems are kept alongside those of Section 1.

Suppose in a sufficiently long fixed block at one common column, every $`k`$-subset is in the removed case, and no $`k`$-subset succeeds in Section 1. At every $`k`$-subset choose the active equations on all $`k-1`$ slots. Include also its chosen removal system. Let $`W_I`$ for a set $`I`$ of $`k`$ or $`k+1`$ positions be the span of the corresponding transformed gradients from all contained $`k`$-subsets, using the diagonal scaling of [the normal-space proof](normals.md#2-good-columns-and-short-vectors). For all the bounded choices of systems use the [projection criterion](normals.md#1-a-criterion-for-a-projected-equation) on each $`d`$ slots to add further equations to the local lists. Thus unless some $`k`$ or $`k+1`$ positions succeed, $`W_I`$ contains no nonzero vector of support at most $`d`$.

In that case $`\dim W_I=|I|-d`$. The upper bound follows by cancelling $`|I|-d`$ coordinates in any larger independent family. The lower bound for $`k`$ positions follows from the two nonproportional active gradients on distinct $`k-1`$ slots. On $`k+1`$ positions an additional gradient involving the extra position raises the rank at least once.

Each $`(k-1)`$-subset now has a well-defined gradient up to scaling. Two choices of a completing position lie in at most $`k+1`$ positions, and nonproportional gradients on the same $`k-1`$ positions would give a nonzero combination supported on at most $`d`$. On any $`k`$ positions these gradients span $`W_I`$ by their distinct supports and rank two. By [the common matrix argument](../tangent-rank/local.md#5-from-local-dependencies-to-a-common-matrix), the joint kernel is a $`d`$-dimensional space projecting bijectively onto any $`d`$ coordinates. It contains the tuple $`h`$ by homogeneity.

Take a basis matrix of this kernel. Its entries can be taken of polynomial height with exponent independent of the block length. Indeed prescribe a coordinate basis on the initial $`d`$ positions and solve each further value with a single gradient equation of polynomial height on $`k-1`$ positions. All gradients here have polynomial height independent of the block length, since the local systems use fixed $`k,D,D_0`$. Each $`k`$-subset has a short vector of height at most $`N^\delta`$ in $`W_I`$ from the removal there. Thus the matrix satisfies [the packing lemma](packing.md) with rank $`d`$ and subset size $`k`$. As $`2\delta<\alpha`$, this case can be excluded at a power saving on sufficiently long blocks, as explained at the end of [the local assertion](../tangent-rank/local.md).
