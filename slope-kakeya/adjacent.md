# Neighbors on rich lines

[Main results and proof index](README.md)

Put $`J=X^{7/6}`$, $`r=X^{1/3+\kappa}`$ and $`D=X^{11/6+\kappa}`$ with $`0\le \kappa\le1`$. We use a sequence of planar configurations with $`X\to\infty`$. There are at most $`X^{2+o(1)}r^2`$ integer points in a square of side $`D X^{o(1)}`$, and at most $`X^{4+o(1)}r`$ distinct lines with primitive integer directions of lengths $`J X^{o(1)}`$. A direction carries at most $`X^{2+\kappa+o(1)}`$ lines. Assume we have marked at least $`X^{4-o(1)}r^2`$ incidences.

In inequalities we suppress factors $`X^{o(1)}`$ by writing $`\lesssim`$, $`\gtrsim`$, $`\asymp`$. All unbounded choices of subpower factors can be made along subsequences. In particular to discard any family for which a fixed positive exponent loss suffices, we may take the exponent tending to zero sufficiently slowly. A full family of incidences means one of size $`\gtrsim X^4r^2`$.

## 1. Two square counts

For any common square grid of side $`S`$, $`X\lesssim S\lesssim D`$, let $`n_B`$ be the number of lines passing through each square $`B`$ intersecting the given point region. Then

```math
\sum_B n_B^2\lesssim (X^4r)^2. \tag{1}
```

This remains true if one replaces the lines by strips of width $`O(S)`$ about them. Two strips with direction angle $`\phi`$ meet at most $`O(\min(D X^{o(1)}/S,1/|\sin\phi|))`$ common squares, using the first bound for parallel strips. Primitive directions up to sign are separated in angle by $`\gtrsim 1/J^2`$, by integrality of determinants. For one fixed direction the sum of the common-square bounds over directions is therefore $`\lesssim J^2`$, using $`D/S\lesssim X^{11/6}<J^2`$. Since $`J^2 X^{2+\kappa}=X^4r`$, the direction cap gives (1).

We also use the maximal version. Fix any $`\lesssim r^2`$ occupied squares at the same scale. For each direction let $`m_j`$ be the maximum number of these squares met by any strip of width $`10 S`$ in that direction. Choosing one such strip per direction, their squared multiplicities have sum $`\lesssim J^4`$ by the same argument. Cauchy gives

```math
\sum_j m_j\lesssim J^2r. \tag{2}
```

Consequently we can discard directions having $`m_j`$ larger than $`r`$ by a sufficiently slowly growing subpower factor, retaining a full family of incidences. Indeed the remaining undesirable directions carry an arbitrarily small subpower fraction of the line bound, by the direction cap. The point-line estimate then gives the claim, as its linear terms $`X^2r^2+X^4r`$ are smaller than $`X^4r^2`$ by fixed powers.

Start with a grid of side $`X^{3/2}`$ times a sufficiently large subpower factor, and subdivide any square containing more than $`X^2`$ times a second sufficiently large subpower factor into four equal squares, stopping elsewhere. All final squares have side $`\gtrsim X`$ by the integer point bound. Their number can be made smaller than $`r^2`$ by any required subpower factor. Indeed this holds for the initial squares as $`D=X^{3/2}r`$, and for the children at each step by the total point count and the parent threshold. There are $`O(\log X)`$ steps. By (1) and Cauchy, the sum of $`n_B`$ over all final squares can thus be made negligible compared with the number of marked incidences.

We may also require a surrounding square for each final square with the following properties, for any prescribed fixed $`0<\delta<1/3`$:
* its side is $`\lesssim X^{3/2+\delta}`$, and it contains $`\lesssim X^{2+2\delta}`$ points,
* every marked incidence that we keep has $`\gtrsim X^\delta`$ marked points on its line in the surrounding square.

Indeed run the same adaptive construction first with initial side multiplied by $`X^\delta`$ and point threshold multiplied by $`X^{2\delta}`$. Its final square count is smaller than $`r^2X^{-2\delta}`$ by an arbitrarily large subpower factor. By (1) and Cauchy we may discard all incidences on lines with fewer than $`X^\delta`$ incidences in their respective square. For the subsequent finer construction keep the grids nested. Subdivide these surrounding squares, as needed, to reach the original starting side up to a factor of two. There are still at most the original starting grid count plus the surrounding square count before applying the original recursive population threshold. This gives the required refinement.

It follows that for any fixed $`k\ge3`$ we may retain a full family consisting of incidences on lines having at least $`k`$ marked points in their respective final square. Group those points on each such line within that square into disjoint ordered $`k`$-tuples, discarding the last fewer than $`k`$ points. We have $`\gtrsim X^4 r^2`$ tuples. Within each square each fixed pair of positions projects them injectively onto ordered pairs of points, since two points prescribe the line and the tuples on it are disjoint. Thus a contributing square contains $`\lesssim X^4`$ tuples, also $`\lesssim1`$ times the square of its number of points.

## 2. Popular integer steps

In any square of side $`\lesssim X^{3/2}`$ take at most $`\lesssim X^2`$ integer points. Consider a simple graph on them, labeling each edge $`p,q`$ by the positive integer $`t=\gcd(q-p)`$, with $`t\lesssim X^{1/3}`$. We show that all except at most $`X^{2-\eta^2}`$ neighbors at each end, with a small exceptional set of vertices, use short lists of labels. Here and below the gcd of a vector is the gcd of its coordinates.

More precisely, for fixed $`0<\eta<1/1000`$ call a neighbor at a vertex rare if its label occurs there at most $`X^{2-2\eta}`$ times. There are $`\le X^{2-\eta^2}`$ vertices with more than $`X^{2-\eta^2}`$ rare neighbors. Otherwise, at each such vertex $`p`$ sample $`k_0=\lceil 4/\eta\rceil`$ rare neighbors independently and uniformly. Each label has probability $`\le X^{-\eta}`$. With probability $`1-o(1)`$, before the running lcm of the labels exceeds $`X^{1+1/20}`$, each new label increases it by a factor at least $`X^{\eta/2}`$. Indeed for a running lcm $`l`$ there are $`\lesssim X^{\eta/2}`$ possible labels $`t`$ with $`t/\gcd(t,l)\le X^{\eta/2}`$ by the divisor bound, and the number of steps is fixed. Stop at the first crossing. The final lcm $`L`$ satisfies

```math
X^{1+1/20}<L\lesssim X^{1+1/20+1/3}.
```

For some stopping length $`a\le k_0`$, we get $`\gtrsim X^{(2-\eta^2)(a+1)}`$ ordered stars with center $`p`$ and $`a`$ neighbors. This follows by summing the probabilities at all lengths over all centers, since at fixed length all ordered samples from the same center have the same probability. Fix the neighbors first at cost $`\lesssim X^{2a}`$. For each $`L`$, the labels are divisors of $`L`$ and give $`\lesssim1`$ possibilities. They determine $`p\bmod L`$ by the coordinate congruences. Thus at most

```math
\lesssim\sum_{X^{1+1/20}<L\le X^{1.45}}\frac{X^3}{L^2}
  \lesssim X^{2-1/20}
```

centers are possible. This contradicts $`(a+1)\eta^2<1/20`$ and proves the assertion.

Discard the rare incidences at both ends and the edges through exceptional vertices at cost $`\lesssim X^{4-\eta^2}`$. Each surviving endpoint has a list of $`\lesssim X^{2\eta}`$ frequent labels. If a label occurs on fewer than $`X^{2-5\eta}`$ lists, edges with this label have both ends in that small set. Their total over all such labels is $`\lesssim X^{4-3\eta}`$ by summing list sizes. Thus the remaining labels belong to a global list in this square of size $`\lesssim X^{7\eta}`$.

Apply this argument to each pair of positions in the tuples of §1. The step bound holds because a difference is $`t`$ times a primitive direction of length $`\asymp J`$. Taking $`\eta\downarrow0`$ sufficiently slowly, we may retain $`\asymp r^2`$ squares and in each $`\asymp X^4`$ tuples with **all** pairwise steps fixed within the square. Indeed there are $`\lesssim r^2`$ squares and only a fixed number of pairs of positions, so the discarded tuples are negligible at each fixed $`\eta`$. Pigeonhole the list of steps and discard squares with too few surviving tuples.

Orient each line by one choice of primitive direction $`j`$. In each square the tuples have the form

```math
p+s_i j,\qquad 0=s_1<s_2<\cdots<s_k,
\tag{3}
```

for fixed integers $`s_i\lesssim X^{1/3}`$ within the square.

## 3. Two sets with small difference sets

Use $`k=3`$ in (3). Within any retained square make a bipartite graph from the first and second points $`x,y`$ of each triple. The endpoints are in sets of size $`\lesssim X^2`$ with $`\gtrsim X^4`$ edges. For the nonzero integers $`a=s_2-s_3,\ b=s_3`$ the set of edge values $`a x+b y`$ has size $`\lesssim X^2`$, since the value is $`s_2`$ times the third point. We record the short argument giving sets $`A,B`$ on the two sides with

```math
|A-A|,\ |B-B|,\ |A+c B|\lesssim X^2
  \qquad\text{and}\qquad \#\{(x,y)\text{ edges in }A\times B\}
\gtrsim X^4. \tag{4}
```

Here $`c=b/a=s_3/(s_2-s_3)`$ and $`c B`$ denotes dilation.

Write $`M=X^2`$. Discard first vertices of degree below a sufficiently small subpower multiple of $`M`$, keeping $`\gtrsim M^2`$ edges. For a fixed $`\epsilon>0`$ mark a pair of remaining first vertices bad if they have fewer than $`M X^{-\epsilon}`$ common neighbors. The neighborhood of a uniform second vertex has expected size $`\gtrsim M`$ and expected number of ordered bad pairs $`\lesssim M^2 X^{-\epsilon}`$. Hence some such neighborhood has size $`\gtrsim M`$ and fewer than $`M^2 X^{-\epsilon/2}`$ bad pairs. Retain the vertices in that neighborhood bad with fewer than $`M X^{-\epsilon/4}`$ others there, giving a set $`A`$ of size $`\gtrsim M`$.

Any two elements $`x,x'`$ of $`A`$ now have $`\gtrsim M^3 X^{-2\epsilon}`$ walks of length four between them. Choose an intermediate first vertex good with both, then a common neighbor in each step. The alternating sum of the edge values is $`a(x-x')`$, and at fixed $`x`$ the four values recover the walk. Choosing one representative pair for each difference therefore gives

```math
|A-A|\lesssim M X^{2\epsilon}.
```

Take $`\epsilon\downarrow0`$ slowly. The degree cutoff retains $`\gtrsim M^2`$ edges between $`A`$ and the original second side. Take $`B`$ to be all second vertices with $`\gtrsim M`$ neighbors in $`A`$, choosing the threshold to keep $`\gtrsim M^2`$ edges. Every pair in $`A\times B`$ has $`\gtrsim M^4`$ walks of length five between them, by taking one of these neighbors for the penultimate vertex and using the four-step count. The alternating sum of the five values gives $`a x+b y`$ and the values recover the walk given $`x`$. This proves the sumset bound in (4). Two vertices of $`B`$ have $`\gtrsim M^5`$ six-step walks by the same concatenation, giving the remaining difference bound. This construction is uniform over the squares by the stated subpower bounds.

Every retained pair satisfies

```math
y-x=t j,\qquad t=s_2,
```

where $`j`$ is the primitive direction oriented as in (3). We may and do take $`A`$ and $`B`$ in one common residue class modulo $`t`$ in both coordinates. Indeed by disjointness of classes, those with either population below a small enough subpower multiple of $`M`$ contribute negligibly, and only subpower many classes remain. Restrict to one carrying $`\gtrsim M^2`$ edges. All difference-set bounds persist. The point sets in this residue class project upon translation and division by $`t`$ to integer sets, with their cardinalities and difference-set cardinalities unchanged.
