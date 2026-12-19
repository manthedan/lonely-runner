# Packing the possible exceptions

Use (1) of [the statement](README.md#1-setup-and-marked-estimates). For the count of labels take the disjoint union $`V`$ of the three full lists, keeping the position of each label as part of its identity. The same integer occurs at most three times. In this chapter $`\lesssim`$ allows a factor $`N^{o(1)}`$. A size of order $`N`$ up to subpowers is denoted by $`\asymp_* N`$. The notation $`\gg N`$ always requires a fixed positive fraction.

## 1. Planar sets and merging

Consider the following data along a sequence. Take positive integers $`a<s\le N^C`$, with

```math
d=s/(a,s)\ge N^{\epsilon/2}.
```

Let $`S,A`$ be subsets of $`V`$, each label $`v`$ in them represented in the form

```math
v=\frac{r a+n s}q,\qquad |r|,q\lesssim1,\qquad
|n|\lesssim N, \tag{1}
```

with integer coefficients and $`q>0`$. In $`S`$ require $`r\ne0`$ and $`v\asymp_* N s`$. In $`A`$ require $`r=0`$. These are shifted and axis labels of a [rational plane](../rational-planes/README.md#1-planar-data) with

```math
g=(a,s),\qquad (A_{\mathrm{gen}},B_{\mathrm{gen}})=(a/g,s/g).
```

Indeed choose the first coordinate length $`I\lesssim1`$ and the second $`N\le J\lesssim N`$ large enough for all coefficients divided by $`q`$. Then $`B_{\mathrm{gen}} J/N\ge N^{\epsilon/2}`$, and the size and denominator hypotheses there hold. Two different first coordinates with these bounds for the same label are impossible. Clearing both denominators would give a nonzero integer of subpower size divisible by $`d`$. In particular $`S,A`$ are disjoint.

If two choices $`(a,s)`$ and $`(a',s')`$ have at least $`\gtrsim N`$ common shifted labels, then we can unite their shifted sets and also their axis sets using $`(a,s)`$. To see this, fix $`r,q,r',q'`$ for a subpower fraction of the common labels. For distinct common integers the two indices $`n,n'`$ both increase with the label. Their ranges have lengths $`\lesssim N`$. Over the $`\gtrsim N`$ distinct integers with fixed coefficients, some consecutive pair has both index differences $`\lesssim1`$ by summing the two positive differences. Thus

```math
\frac{s'}s=\frac{q'\Delta n}{q\Delta n'}
```

has numerator and denominator $`\lesssim1`$ in lowest terms. Using one common representation from each set we have

```math
a'=\frac{q'r}{q r'}a+
  \left(\frac{q'n}{q r'}-\frac{n'}{r'}\frac{s'}s\right)s.
```

The first coefficient is a nonzero rational of subpower height, and the second has size $`\lesssim N`$ with subpower denominator. Substituting into (1) gives the merger. Repeating along paths of bounded length preserves all bounds, uniformly when the original overlaps and bounds are uniform.

## 2. Selecting maximal sets

Passing to subsequences we can select data $`(a_i,s_i,S_i,A_i)`$ as in §1 with pairwise disjoint shifted sets $`S_i`$ of positive limiting size in units of $`N`$. There may be finitely many or none. They have two properties.

* On the remainder of $`V`$ after the first $`J`$ shifted sets, the largest possible limiting size in units of $`N`$ of any shifted set as in §1, also on further subsequences, tends to zero with $`J`$.
* For any fixed $`i`$, if another choice $`S,A`$ as in §1 meets $`S_i`$ in $`\gg N`$ shifted labels on a further subsequence, then on that subsequence

```math
|S\setminus S_i|+
  |A\setminus A_i|=o(N). \tag{2}
```

For the construction at each stage take the supremum of the limiting normalized shifted sizes on the current remainder over all subsequences and data. If zero, stop. Otherwise attain this supremum on a subsequence by diagonal selection. Indeed all subpower bounds in (1) can be written using a common power loss tending to zero, so one can take successive approximations with both exponent and normalized size errors tending to zero. For the chosen $`a_i,s_i`$ also maximize the limiting normalized size of $`A_i`$ on the **full** $`V`$, by the same diagonal step. Continue on nested subsequences, and diagonalize over the stages with the required limits. The successive shifted suprema are summable, proving the first property. Use all selected data if $`J`$ exceeds the size of a finite family.

For the second property merge the new data into $`(a_i,s_i)`$ using §1. The added axis set has only $`o(N)`$ labels by axis maximality. The added shifted set outside the earlier shifted sets has only $`o(N)`$ labels by shifted maximality at that stage. There cannot be a positive overlap between the new shifted set and any earlier $`S_j`$. Otherwise its merger with $`S_i`$ could in turn be merged into $`S_j`$, increasing the limiting size at that earlier stage by at least the limiting size of $`S_i`$, a contradiction. This proves (2).

For each $`i`$ form the products with two shifted positions from the respective copies in $`S_i`$ and one axis position from $`A_i`$. Use just the orientations in which the axis position occurs as the grid position somewhere in the original family. Omit empty products. These products are disjoint. Within one $`i`$ this follows from disjointness of $`S_i,A_i`$. For different $`i`$ any two products have a common shifted position, and those sublists are disjoint. Write $`\mathcal E_J`$ for their union over $`i\le J`$.

## 3. Forcing one planar set from many relations

We give an intermediate assertion independent of the maximal choices. Suppose on a subsequence there is a submeasure of $`\mu`$ of mass bounded below, supported on triples in $`\mathcal P`$ with

```math
y=b N^{1+o(1)},\qquad
i x+j y\equiv0\bmod b,\qquad
0<\max(|i|,|j|)\lesssim1. \tag{3}
```

Then after a further subsequence some data $`S,A`$ of §1 carry a fixed positive amount of this submeasure with the first two labels in $`S`$ and the grid label in $`A`$, using one fixed ordering of the products. We prove this for arbitrary such submeasures, using only that every pair projection has atoms $`O(N^{-2})`$ by the score cap and distinct-center bound.

Fix one of the at most six orderings retaining positive mass. Both coefficients in (3) are nonzero since $`(x,b),(y,b)\lesssim1`$ and $`b`$ grows as a fixed positive power. At each product and fixed $`y`$, the possible $`x`$ in the support lie in subpower many residue classes modulo $`b`$, by choosing $`i,j`$ and solving for $`x`$. The same is true with $`x,y`$ exchanged.

Restrict the first two lists in each product to the indicated full size range, then split into residue classes. We can keep just $`N^{o(1)}`$ classes per list losing $`o(1)`$ mass. In fact choose $`L=N^{o(1)}`$ so large that $`L^{o(1)}`$ bounds the number of products and the number of possible classes for each fixed partner. Dropping first classes of size less than $`N/L`$ costs at most $`N^2 L^{-1+o(1)}`$ possible pairs in total, by counting at fixed $`y`$. Apply the pair bound and similarly for the second classes.

We are left with subpower many products with fixed residue classes, retaining positive mass. Each such product meeting (3) gives data of §1. Put $`s=G b`$ and choose $`a`$ to be the residue in $`[0,s)`$ of the actual first labels $`G x`$. It is nonzero, and $`s/(a,s)=b/(x,b)\ge N^{\epsilon/2}`$ eventually. All these first labels are shifted. Fix one relation (3) on the class pair. The actual second labels $`G y`$ are also shifted, since

```math
j\, G y=-i a+n s
```

with $`|n|\lesssim N`$. The grid labels are on the axis. These choices also meet the size conditions for §1.

There are only subpower many such local shifted sets. Choose $`L'=N^{o(1)}`$ tending to infinity so the square of their number is $`(L')^{o(1)}`$. Delete all labels in intersections of two such sets of size less than $`N/L'`$. This costs $`o(N)`$ labels and $`o(1)`$ mass. After deletion any two of the original sets still sharing a label therefore had at least $`N/L'`$ labels in common before deletion. Consequently the merger estimates in §1 hold uniformly for any two sharing a surviving label.

Make a graph on the surviving label copies of the first two positions. For each remaining product join every label in its first class to every label in its second. The submeasure on any one edge has mass at most $`C_0/N^2`$ across all products, for some fixed $`C_0`$. Repeatedly discard vertices of degree below $`\alpha N`$ for a sufficiently small fixed $`\alpha>0`$. This costs at most $`2C_0\alpha`$ mass by charging each lost edge on its first deletion. Hence positive mass remains.

The surviving graph has at most $`2/\alpha`$ components and each has diameter at most $`6/\alpha+2`$. Indeed every third vertex of a shortest path has disjoint neighborhoods of size at least $`\alpha N`$. Fix one component carrying mass bounded below. Fix any edge in it and one product giving that edge. Every other product giving an edge in the component is connected to this one by a chain of bounded length of products sharing surviving shifted labels consecutively. By the uniform merger estimates all their participating shifted and axis labels fit (1) for the parameters of the first product. One can transport each representation separately along a shortest chain. Thus the number of products does not enter the exponent losses along the paths. This proves the assertion of §3.

## 4. Passing to the scores

We claim

```math
\limsup_{J\to\infty}\limsup_{N\to\infty}
  \left(
  \mu((\mathcal P\setminus\mathcal E_J)\cap\mathcal L)
  -\pi(\mathcal P\setminus\mathcal E_J)
\right)\le0. \tag{4}
```

Assume otherwise. For some $`c>0`$ there are arbitrarily large fixed $`J`$ with inner upper limit at least $`2c`$. For each such fixed $`J`$ refine $`\mathcal P\setminus\mathcal E_J`$ into disjoint products as in Theorem 2 of [the statement](README.md#1-setup-and-marked-estimates), keeping the original ordering and parameters on all refinements. The number of products is still subpower. Apply [Theorem 1](transfer.md#4-proof-of-theorem-1) with $`\lambda=1/J`$. For infinitely many indices it leaves at least $`c`$ mass in that region with the separation condition failing.

Choose one such index for each successive $`J`$, tending to infinity. The retained measures satisfy (3) since $`y>b N^{1-1/J}`$ and (1) of the statement holds uniformly. Use §3 to obtain $`S,A`$ with positive mass on a further subsequence. In particular $`|S|\gg N`$ by the pair projection bound. By the first property of §2, after taking a further subsequence $`S`$ meets a fixed $`S_i`$ in $`\gg N`$ labels. By (2) here, all but $`o(N)`$ of its shifted labels and all but $`o(N)`$ of its axis labels already belong to the respective sets $`S_i,A_i`$. Omitting those exceptions costs $`o(1)`$ by the same pair bound. This contradicts the exclusion of $`\mathcal E_J`$ for $`J\ge i`$, proving (4).

Finally choose $`J=J_N`$ tending sufficiently slowly to infinity that the inequality in Theorem 2 holds with $`\mathcal E=\mathcal E_{J_N}`$ and an $`o(1)`$ error. Impose also $`J_N=N^{o(1)}`$ and the uniform subpower bounds of §1 for the selected sets. This is possible by (4) and the bounds for every fixed finite selection, using zero entries for missing sets. If the orientations used in $`\mathcal P`$ vary, first pass to a subsequence on which their set is fixed. This proves Theorem 2.
