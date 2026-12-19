# An extra coordinate for a family of Fourier tests

[Main results and proof index](README.md)

## 1. Statement

Let $`W`$ contain at most $`N`$ distinct positive integer speeds, with

```math
\max W\ll\min W,\qquad
\#\{(v,w,x,y)\in W^4:v+w=x+y\}=o(N^3).
```

For ordered pairs of distinct speeds use the hits of [the Fourier comparison](displacements.md#1-pair-and-torus-integrals) at uniform time on the circle, with bounded error intervals possibly depending on the pair. Give each hit pair a weight in $`[0,1]`$ depending on the pair of labels and their two numerator gcds. At each rational center require that at most one label may be active there, considering both positions and all partners. For example require both labels to be winners at their respective centers. Thus all weights at equal centers vanish. Let $`Y(t)`$ be the weighted sum of pairs.

Use trigonometric polynomials $`F(t)`$ of modulus at most one and mean zero. Suppose their nonzero frequencies lie in a set $`\Omega`$ of polynomial cardinality and magnitude $`\le N^{O(1)}\min W`$. For an integer $`k\ge1`$ let

```math
P_k(\Omega)=\left\{\sum_{i=1}^j r_i f_i:
0\le j\le k,\quad f_i\in\Omega,\quad
r_i\in\mathbb Q,\quad \operatorname{ht}(r_i)\le N^k\right\},
```

where rational height is the maximum of the absolute entries in a reduced pair. If for every fixed $`k`$,

```math
|W\cap P_k(\Omega)|=o(N), \tag{1}
```

then

```math
\int Y(t)F(t)\,dt=o(1). \tag{2}
```

An individual pair costs $`O(1/N^2)`$ in absolute expectation. Indeed the equal centers contribute zero, and in [the displacement sum (5)](displacements.md#2-displacements-and-a-common-character) at $`f=0`$ there are $`O(A/N)`$ nonzero terms. Thus removing $`o(N^2)`$ ordered pairs has negligible cost in (2).

## 2. Choosing slopes

Take integers $`K=K_N\to\infty`$ sufficiently slowly that deleting all vertices in $`P_{K^5}(\Omega)`$ costs $`o(N)`$ vertices. Use the remaining speeds as vertices. Place a simple edge between any two if

```math
f=\lambda v+\mu w,\qquad
\operatorname{ht}(\lambda),\operatorname{ht}(\mu)
  \le N^K,\quad f\in\Omega\setminus\{0\}. \tag{3}
```

Both coefficients are nonzero by deletion. Remember all such representations on each edge, reversing the two coefficients when necessary. Remove edges by repeatedly removing a vertex of positive degree $`<N/K`$ together with its incident edges. This deletes at most $`N^2/K`$ edges. Keep the vertices as isolated after removing their edges.

Every nontrivial surviving connected component has diameter at most $`3K+3`$, since every third vertex on a shortest path has a disjoint neighbor set of size at least $`N/K`$. In each component choose a rooted shortest-path tree. Choose one representation per tree edge and assign nonzero rational values $`T_v`$ by starting with one at the root and imposing

```math
\lambda T_v+\mu T_w=0 \tag{4}
```

on these tree edges. Give isolated vertices the value one. Then (4) holds for **all** representations of each surviving edge.

In fact if the path assignments disagree with one representation, walk from the root to the first endpoint along the tree, take this representation and return to the root along the tree. In this closed walk of length at most $`6K+7`$, substitution of

```math
w=-(\lambda/\mu)v+f/\mu
```

transports the original label values exactly. The product of the rational slopes on the walk differs from one by the assumed disagreement. Solving the resulting equation for the root expresses it as a rational combination of at most $`6K+7`$ frequencies from $`\Omega`$, each coefficient of height $`N^{O(K^2)}`$. Indeed each product has $`O(K)`$ factors of height at most $`N^{2K}`$ and division by one minus the slope product has the same height bound. This contradicts the initial deletion. Finally multiply all $`T_v`$ by a common positive integer such that $`T_v=v u_v`$ for nonzero integers $`u_v`$. This preserves (4).

## 3. Taking the torus average

Discard from the sum in §1 the pairs of vertices whose edges were removed, including both orders. Keep the pairs having **no** edge to begin with. For any remaining pair and any frequency in the support of $`F`$, implication (1)–(2) of [the Fourier comparison](displacements.md#1-pair-and-torus-integrals) holds on every subsequence, since coefficients of any fixed polynomial height eventually occur in the edge test. Therefore the corresponding scalar and two-coordinate integrals agree up to $`O_D(N^{-D})`$ for every fixed $`D`$, uniformly over those pairs and frequencies. Indeed failure of uniformity would select a contradicting sequence. Each Fourier coefficient has modulus at most one, so we may sum the errors.

The two-coordinate sum uses integral rows $`(v,v u_v)`$ outside the first coordinate axis. Their first coordinates show that they have additive energy $`o(N^3)`$. Each row has content $`v`$, and on every line the primitive orientation $`(1,u_v)`$ is common. Hence the original election keeps active centers disjoint on every line. Pairs on the same line have zero integral against $`F(t)`$ because their common primitive phase $`t+u_v z`$ is independent of $`t`$. For pairs on distinct lines apply [the conditional pair theorem](../conditional-pairs/README.md#1-the-estimate) with the first coordinate axis as the conditioning subspace. It gives $`o(1)`$ for their total integral since $`F`$ has mean zero. This proves (2).
