# Subsets carrying short dependencies

[Main results and proof index](README.md)

## 1. Statement on a homogeneous block

Fix $`d\ge2`$, $`k=d+l`$, $`2\le l\le3`$ and $`\delta<2\alpha/(l+1)`$ positive. Take a long fixed ordered block of distinct positions with square labels $`h_i`$ of polynomial magnitude. On each $`k`$-subset there is a selected nonzero integral row vector annihilating the square labels, of sup norm at most $`N^\delta`$. Assume its support always has the same index pattern $`S\subset[1,k]`$, with $`s=|S|\ge d+1`$.

Trim from the ends of $`[1,k]`$ the $`k-k'`$ positions before and after the support, so the remaining pattern of length $`k'`$ uses both ends. Fix corresponding exterior positions at the ends of the long block, leaving a long central block. Each $`k'`$-subset in the center, combined with these exterior positions, now has a selected vector supported inside the $`k'`$-subset. Put $`l'=k'-d`$, so $`1\le l'\le l`$.

On a set $`A`$ of at least $`k'`$ central positions let $`W_A`$ be the span of these vectors on all its $`k'`$-subsets, extending each by zeros elsewhere on $`A`$. Write $`L_A`$ for its kernel. For sizes from $`k'`$ through $`k'+l'`$ assume the ranks and the patterns of coordinate independence on $`L_A`$ depend only on size. This is a finite coloring condition.

Under these hypotheses, one of the following holds.

* At size $`k'+l'`$ and above, $`\dim L_A\le d-1`$ and every coordinate occurs in some row of $`W_A`$.
* There is a long tuple of the square labels of the type excluded by [square packing](packing.md#1-a-strengthened-estimate), with subset size $`k'`$ and rank $`r`$ between $`d`$ and $`k'-1`$.

Here the length required for the second outcome may be any prescribed fixed length if the initial block is sufficiently long. The height bound for the packing is allowed to depend on $`k`$ and the input height bound.

## 2. Ranks

Write $`r_n`$ for the rank of $`W_A`$ on $`n`$ positions, so $`r_{k'}=1`$. Appending a terminal position increases rank by at least one, since the support uses that position. Further, at size $`k'+l'`$ and above every position occurs in some row. In fact, on $`k'+b`$ positions the slot of rank $`i`$ in the pattern can move through ranks $`i,\ldots,i+b`$, and there are at most $`l'-1`$ missing slots inside the pattern.

Suppose the first outcome fails. Then $`r_{k'+l'}\le2l'`$, so some consecutive sizes satisfy

```math
r_{n+1}=r_n+1,\qquad k'\le n<k'+l'.
```

The common kernel dimension at these sizes is $`r=n-r_n\ge d`$, and $`r\le k'-1`$. Every position on $`n+1`$ slots occurs in some row. This follows from the same interval observation for $`n\ge k'+1`$, since $`l'\le3`$. For $`n=k'`$ the only case requiring attention is an incomplete pattern. But on $`k'+1`$ positions its translates obtained by omitting one position have rank at least three. Indeed their union has size $`s`$ plus the number of runs of consecutive slots of the support, at least $`s+2`$. In the order of omitted position the supports change by replacing at most one position at a time, so each newly introduced position contributes another independent vector. This contradicts $`r_{k'+1}=2`$ in that case.

## 3. A common matrix

For any $`n+1`$ positions, restriction of the kernel on them to any $`n`$ of them is therefore injective. By containment and dimension the image is exactly the kernel on those $`n`$. We show that every $`r`$ coordinates are independent there. On $`n`$ positions the independence pattern is common by assumption, and some $`r`$ coordinates are independent. Moving any one of those ranks by one to an unoccupied rank preserves independence. Indeed the two patterns are induced by the same $`r`$-subset of $`n+1`$ positions in two overlapping $`n`$-subsets, by omitting one or the other neighbor of the moving position. The restriction isomorphisms prove the claim. Since all $`r`$-subsets are connected by these moves, all are independent. The same follows on $`n+1`$ positions.

On any $`r+1`$ positions the linear relation on kernel coordinates is now unique up to scale and uses all of them. It is independent of the completing positions used to reach $`n`$, since completions can be changed one at a time using the restriction isomorphisms.

Consequently there are rational rows $`v_i`$ of length $`r`$ on the entire central block representing all these linear relations, every $`r`$ independent. To see this, make fixed $`r`$ rows the coordinate basis, obtaining each further row by its relation with the basis. Change the basis by replacing one position. The new basis is independent by the full support. For any further row the same construction with the new basis expresses it by the prescribed relation, since the union involved has at most $`r+2\le n+1`$ positions, on which all the relations hold in the local kernel. Iterate to reach every basis. This is the [common matrix argument](../tangent-rank/local.md#5-from-local-dependencies-to-a-common-matrix).

The entry heights are polynomial with bounded exponents, by computing each original relation in a single kernel on $`n`$ positions with bounded row entries via minors. The square labels satisfy every relation since their restrictions are in the kernels. Thus they are the evaluations of the $`v_i`$ at a single column. Also, the rows produce the full kernel on each $`n`$ positions by equality of dimension. Hence every selected short vector on $`k'`$ positions gives a dependence among its rows. This is exactly the second outcome in §1, with $`k'-r\le l`$ so the strict inequality on $`\delta`$ suffices.
