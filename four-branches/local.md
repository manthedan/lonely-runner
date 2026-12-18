# Conjugacy on four extra positions

[Main results and proof index](README.md)

Use [the three-omission setup](../three-omissions/branches.md) with $`d=4,5,6`$ and

```math
p=d+2,\qquad k=d+3,\qquad m=d+5.
```

Thus $`m=9,10,11`$, respectively. Our thresholds are

```math
f_6=\frac{1843278661}{619634649},\qquad
f_7=\frac{2481544970831731}{879752233213599},\qquad
f_8=\frac{47316817313997889}{17381517847713381}.
```

Here $`x_*=\mu+[P]`$ uses the earlier product of primes $`P`$. Suppose

```math
f_p\alpha<x_*<3\alpha.
```

We need an active homogeneous equation on at most $`d`$ positions. The data for a bounded list of such equations may include all the labels and the earlier projective class on the $`m`$ positions used. All equations have bounded degree and polynomial coefficient height. A successful equation means one in these lists vanishing at the actual slopes, with every participating partial nonzero there. We work on a sufficiently long fixed ordered block of rows at a common column, using the preliminary exclusions, list preparations and finite colorings of [the earlier recovery proof](../three-omissions/recovery.md#1-the-comparison-and-preparations).

## 1. Local systems

Use [the preliminary rank argument](../three-omissions/branches.md#1-a-preliminary-rank-calculation) at $`p`$ slots, since $`f_p>\rho_p`$ for $`p=6,7,8`$. Short vectors supported on at most $`d`$ positions already supply success by the gradient criterion. So does a consecutive short support of size $`p-1`$ on using one more label and the [rank-three rule](../three-omissions/recovery.md#2-recovering-supports). Indeed the three independent vectors on the $`p`$ core positions can be combined to cancel any two pivot slots. We will use these support cases directly in the recovery.

For a full preliminary support or a nonconsecutive support of size $`p-1`$, the argument gives either success on $`k`$ labels, or full-support active irreducible equations on **every** $`d+1`$ among each $`k`$. In the latter case we prove success on some $`m`$ positions, so on all $`m`$ of a sufficiently long homogeneous subblock. Suppose to the contrary there is no such success on any $`m`$ positions, including by padding a shorter list.

Use [the consistency and packing step](../three-omissions/branches.md#2-consistency-and-packing) with $`\delta<\alpha/3`$ sufficiently close to $`\alpha/3`$ and sufficiently large fixed even width $`D`$. Two completing pairs for the same $`d+1`$ positions have union with them of size at most $`d+5=m`$. Thus the irreducible equations agree up to scaling by elimination, or we would have success. The rank tests on $`k,k+1`$ positions and short-vector packing are unchanged, with $`3\delta<\alpha`$. This leaves a long block with all $`k`$-subsets good and with the same leading exponent sets $`E_q`$ for the order-$`q`$ vanishing spaces on each. Use the [normal inequality](../branches/normals.md#2-good-columns-and-short-vectors)

```math
x_*w\le kDn\alpha+(x_*-2\alpha-\delta)J,\qquad
J=\sum_{q\ge1}|E_q|,\qquad
  \frac{w}{Dn}\longrightarrow W_k=\frac{k-1/b_k}{2},
```

with $`n`$ the central monomial count and $`b_k`$ the density at $`k/2`$ of the sum of $`k`$ independent uniforms on $`[0,1]`$.

## 2. Compatible roots

Take $`d`$ free positions with at least five extras in each gap, including at the ends. Write $`Y`$ for their slopes, and $`F_i(Y,U_i)`$ for the chosen irreducible equation of each extra. Prepare branches on **each set of one through four extras**. They can use the same $`F_i`$ everywhere by Section 1. At every algebraically independent complex $`Y`$ a branch prescribes one orbit of root tuples under conjugacy over $`\mathbb Q(Y)`$.

Here are details extending [the pair construction](../branches/branches.md#2-a-finite-family-of-algebraic-branches). For $`a\le4`$ extra positions choose positive bounded integral weights $`1,c,\ldots,c^{a-1}`$ so their linear combination separates all tuples of roots of the individual equations over the rational function field. Each two different tuples forbid at most $`a-1`$ values of $`c`$. Take the first admissible $`c`$, determined by these equations. Form a polynomial in $`Y,Z`$ for the weighted sum by eliminating the extra variables successively from the linear equation for $`Z`$ against the $`F_i`$ by resultants. Over $`\mathbb Q(Y)`$ the result has precisely the indicated sum roots and is nonzero, by the product formula for resultants. It vanishes at the actual values by the common-root test at each elimination. As in the pair proof it is homogeneous and of bounded degree and polynomial height. Choose an irreducible factor vanishing at the actual sum. A factor using only $`Y`$ already gives success. Otherwise the condition that the sum be a root of this factor, together with the $`F_i`$, defines the required branch by irreducibility and separation. Fix these choices throughout this finite block.

For any three through five extras impose the individual equations, all the chosen branches on contained subsets of size at most four, and the good systems on the free positions with each three extras. Each $`F_i`$ can be listed from these labels alone since there are at least two other extras to complete it. Include all choices and [specialization tests](../tangent-rank/local.md#3-a-specialization-fact) in the local lists. There is no success on the free positions. Thus every algebraically independent complex $`Y`$ extends to a simultaneous solution. Moreover **any prescribed roots on up to four of the extras in their chosen joint branch** extend to such a solution on the same set. Indeed transport the relevant part of one solution by conjugacy, extending the embedding through the remaining algebraic values. All imposed equations over the base field are preserved.

## 3. Signs for triples

Use the real weights and algebraically independent complex specializations tending to zero in [the last-gap argument](../three-omissions/branches.md#4-one-representative-per-gap). The sign of an extra is zero for normalized absolute value at most one, and one otherwise. The last gap is forced to sign one. Pass to a subsequence fixing the attainable sign sets in all systems. Call a gap flexible when some one of its positions allows both signs among its individual roots.

If at most one gap is flexible, use the full one-word bound of that argument. In each nonflexible gap choose three positions with the same fixed sign. In the flexible gap, if present, solve simultaneously on five positions and take three with the same sign. Any pair of their assigned values extends to another position by Section 2, so together with the individual extension property this realizes the word on every placement of three extras, including repetitions of gaps.

Now suppose at least two gaps are flexible. In each of the first $`d`$ gaps select one representative. In a flexible gap choose one with both signs. In any other gap choose one with at least two more positions of the same forced sign, possible since each gap has at least five positions. We produce a set of words on the representatives and the forced last gap. For each word the prescribed signs can be realized on **any three distinct gaps**, with the good system on those three extras. Every selected flexible bit will vary in the set of words.

For $`d\le5`$ use the simultaneous solutions on the representatives. Each possible individual root can be prescribed. To include the last gap, extend the assigned pair to any position there. For $`d=6`$ choose one of the six representatives to omit, and solve on the other five. At the omitted position consider ten tests for a proposed bit. For each pair among the five, the assigned values on that pair must extend with a root of the proposed bit to a solution on these three extras.

Each two tests allow a common bit. Their assigned positions have union of size at most four, and their values belong to the branch chosen on this union. Use Section 2 to extend to the union with the omitted position. The bit of the new root passes both tests by restriction. Since pairwise intersecting nonempty subsets of $`\{0,1\}`$ have common intersection, a single bit passes every test. This extends the signs to the six representatives for every placement of three distinct gaps among them. Any pair of signs realized this way uses a pair in the chosen branch, so we may also extend it to the last gap. Vary the choice of omitted representative and the five-position solution. Every flexible bit varies, since it may be kept among the five and its root prescribed. This proves the claim.

Consequently there are two words differing in at least two bits. Otherwise the family varies in at most one bit. Repetitions of the last gap remain possible in every word by the individual extension property, or by using an arbitrary solution for three last-gap positions.

## 4. Order bounds

For a word $`s`$ on the $`d+1`$ gaps, numbered from zero, and a placement $`I=(i_0<i_1<i_2)`$ among $`k`$ slots numbered from zero, put

```math
c(x,s,I)=\sum_{j=0}^2|x_{i_j}-s_{i_j-j}|.
```

Let $`X`$ be uniform on $`\sum X_i=k/2`$ in the unit cube. Use

```math
M_7=\frac{92720237}{118681920},\qquad
M_8=\frac{90810695595467}{129884160000000},\qquad
M_9=\frac{5078021051}{8064000000}.
```

For a single word with all placements, $`\mathbb E\min_I c(X,s,I)\le M_k`$ by [the seven- and eight-slot bounds](../dense-shift/slices.md#1-three-bounds) and [the nine-slot bound](../three-omissions/clipping.md#1-clipping-and-the-constants). For two words take the minimum over both and all the permitted placements. For $`k=9`$ use the same nine-slot bound on distinct gaps. For $`k=8`$ take distinct gaps with repetitions allowed in the last gap, using the midpoint split of [the order calculation](../three-omissions/clipping.md#2-orders-and-the-midpoint-split). The [integer check](check_words.py) gives an upper bound $`2706502448714623/3896524800000000<M_8`$.

For $`k=7`$ use [the signed order calculation](../three-omissions/clipping.md#3-orders-of-distances-to-the-midpoint) with the same placements. Encode words by $`\sum_i 2^i s_i`$ and complement all words for the calculation, so the last bit is zero. The section law respects this by $`X\mapsto1-X`$. Every pair differing in at least two bits gives a bound below $`M_7`$ except $`\{1,7\}`$. If no other such pair is present, every additional word has distance at most one from each of $`1,7`$. Thus only bits one and two vary in the family. In particular the first gap is not flexible. We may also realize repetitions of the first gap with its indicated sign, by our choice of three positions there. For two such positions and a third elsewhere, prescribe the sign at the latter using individual extension. For three positions in that gap use any solution. With these additional placements the exceptional pair gives $`130042051990171/169545600000000<M_7`$.

For every leading exponent $`e\in E_q`$, every realized placement gives $`q\le D c(e/D,s,I)`$ by [the limiting monomial argument](../three-omissions/branches.md#4-one-representative-per-gap). The same $`E_q`$ is in use throughout the block. Summation and central Riemann approximation give $`J/(Dn)\le M_k+o_{D\to\infty}(1)`$. But

```math
f_{k-1}=\frac{k-(7/3)M_k}{W_k-M_k},\qquad W_k>M_k.
```

Thus the normal inequality of Section 1 contradicts $`x_*>f_{k-1}\alpha`$ for the chosen cutoff near $`\alpha/3`$ and large enough width. This proves success on $`m`$ positions.
