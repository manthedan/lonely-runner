# Excluding concentration on six labels

[Main results and proof index](README.md)

Use [the fixed graph](comparison.md#1-one-graph-and-both-orientations) and the constants $`T,d_7,d_6`$ there. All statements hold also on the transpose with inverted slopes.

## 1. A criterion for varying degrees

Consider a subgraph on $`N^{1-u+o(1)}`$ rows, $`N^{1-v+o(1)}`$ columns, of relative density at least $`N^{-r-o(1)}`$, with $`u,v,r\ge0`$. Suppose

```math
\begin{aligned}
  0\le r\le h\le1.01T,\qquad u+v+r&\le35T,\qquad 0\le\eta\le3h,\\
  2.26u+v+14.26r+7\eta&\le78.4T.
\end{aligned}\tag{1}
```

It is impossible that on **every ordered six distinct rows** a nonzero homogeneous polynomial over $`\mathbb Q`$ of degree at most $`N^{\eta+o(1)}`$ vanishes in the six slopes at all their common columns.

Suppose otherwise. Keep a dyadic band of column degrees, writing $`r`$ for the resulting density exponent and $`v`$ for the new column loss, so $`r`$ cannot increase and $`v+r`$ cannot increase in the limit. We have uniform column degrees and can use [the comparison](comparison.md#2-a-comparison-with-a-growing-list). Set $`a=1-u-r-T`$. Use successive cumulative exponents

```math
d_7-\mu,\qquad d_6-\mu,\qquad U=4\alpha-1+u+2r+\eta+T-\mu
```

with increasing small positive margins. The first increment exceeds $`0.11`$ and $`6\eta<0.005`$. The following details justify the use of growing degrees at this first prime.

Choose one polynomial for each ordered six-tuple, of the given degree or less, with controlled height. For degree $`D`$, there are $`O((D+1)^5)`$ monomials. The homogeneous evaluation matrix, cleared of denominators in each row, has entries of size $`N^{O(D)}`$ since slopes have polynomial height. A nonzero kernel vector given by maximal minors has integral entries of size at most $`N^{O((D+1)^6)}`$. At a common column, specializing all but one variable gives coefficient heights of the same order, using a product of the slope denominators to power $`D`$ as common denominator.

A pivot test chooses one variable and asks if this univariate specialization is nonzero at the actual values of the others, as a polynomial. When it is, require a nonzero coefficient to survive at the first prime. When it is not, the remaining slopes satisfy the equation obtained by taking any fixed nonzero coefficient polynomial in the chosen variable. This polynomial is homogeneous. One may repeat with this shorter equation until obtaining a pivot, since a nonzero homogeneous monomial cannot vanish. Use a deterministic choice at each shortening. We use only a bounded number of chains of such tests per incidence of a fixed tuple. Each nonzero test excludes at most $`N^{6\eta+o(1)}`$ primes of the prescribed size, negligible by the first increment. The pivot and shortening patterns are bounded colors. Include all of them in the preparations on the initial block, requiring distinct labels, which costs negligibly by the degree bound on the graph.

### All six variables give pivots

Use ten labels. At the first prime record the full normalized class on the nine nonmissing positions. Its cost exponent is at most

```math
4(d_7-\mu)+4\eta
```

before the margin. Indeed fix one of the nine as reference. On each five among the eight remaining variables use the six-position polynomial with the reference, with primitive coefficients. Setting the reference to one keeps this polynomial nonzero modulo the prime by homogeneity and primitivity. The [monomial reduction](../height-cap/classes.md) gives the bound. Explicitly reduce by those leading monomials and by the individual field equations. Each remaining monomial has at most four exponents at least the degree bound and all exponents less than the prime. The remaining monomials span all functions on the solution set by interpolation.

Use the [two final steps](comparison.md#3-determinants-on-the-restricted-graph) on the ten positions. Whichever position is missing, at the first prime its residue relative to the reference has a list of at most $`N^{\eta+o(1)}`$ choices by the pivot test. Normalization by the reference preserves this test by homogeneity. For each possible earlier class, later lists are bounded. All records use only the nonmissing positions, and normalization can be changed to the final reference. Applying the comparison and sending margins to zero gives

```math
1\le 6+d_6+d_7-4\mu-8t+2u+v+14r+7\eta+4T. \tag{2}
```

Indeed use the first-prime record just bounded and three and two residues over the remaining increments. The term $`7\eta`$ includes $`4\eta`$ from that record, $`2\eta`$ through $`U`$ and $`\eta`$ from pairing the list.

### A failed pivot

In this case one position fails on every six-tuple in the homogeneous block, leaving a fixed five-position equation, possibly involving fewer variables. Each omitted label remains available when forming it. Continue the deterministic chain, obtaining a fixed pivot pattern. Keep fifteen labels with the other five exterior to the ten used at later steps. Place them according to this pivot pattern, so the fixed exterior labels with any one of the ten give the same pattern and the latter is a pivot. Thus the first-prime residue of any missing label can be recovered with the same list size.

At the first prime record the normalized residues on the remaining exterior positions in the pivot equation. At most four such exterior labels are needed since at least one shortening occurred. At least one participates since a homogeneous monomial cannot vanish. This costs at most three residues. For each of the nine nonmissing candidates record its normalized residue as well. At fixed labels and recorded exterior ratios it is among at most $`N^{\eta+o(1)}`$ possible roots. Thus the additional cost is at most $`9\eta`$. No residue is needed at the discarded exterior labels. Now comparison yields (2) with an additional

```math
-(d_7-\mu)+5r+5\eta
```

on the right, which is negative under (1).

Both cases are impossible. In fact $`d_6+d_7=F\alpha+0.26(u+r+T-t)`$ with $`F=f_6+f_7`$, so the right side in (2) is at most

```math
6+F-4\mu+82.66T-(F+8.26)t<1
```

by (1) and the [initial inequalities](comparison.md). This proves the criterion.
